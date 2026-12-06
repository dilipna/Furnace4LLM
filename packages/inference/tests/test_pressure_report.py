"""Pressure reports preserve failed runs, missing evidence and original artifacts."""

import json
from xml.etree import ElementTree

import pytest

from furnace_bench.cli import main
from furnace_bench.mock_server import MockConfig, MockServer
from furnace_bench.report.pressure import highest_slo_level, render_pressure_svg
from furnace_bench.report.writer import render_markdown, write_result
from furnace_bench.runner import run_benchmark
from furnace_bench.schema import (
    BenchPlan,
    BenchReport,
    BenchTarget,
    EnvManifest,
    LevelSummary,
    Percentiles,
)
from furnace_bench.workload_spec import SLO, Distribution, WorkloadSource, WorkloadSpec


def report_fixture() -> BenchReport:
    def row(level, repeat, ttft, *, ok=2):
        return LevelSummary(
            level=level,
            repeat=repeat,
            n=2,
            n_ok=ok,
            window_s=1,
            ttft_ms=Percentiles(p50=ttft / 2, p95=ttft, p99=ttft * 2),
            tpot_ms=Percentiles(),
            e2e_ms=Percentiles(p95=ttft * 3),
            inter_chunk_ms=Percentiles(),
            request_throughput_rps=ok,
            failure_rate=(2 - ok) / 2,
            timeout_rate=(2 - ok) / 2,
        )

    return BenchReport(
        run_id="synthetic-report",
        target=BenchTarget(base_url="http://127.0.0.1:1/v1", model="mock"),
        plan=BenchPlan(
            concurrency_levels=[1, 4], requests_per_level=2, repeats=2, slo=SLO(ttft_p95_ms=100)
        ),
        workload_name="synthetic",
        workload_synthetic=True,
        env=EnvManifest(
            furnace_bench_version="0.1.0",
            python="3.12",
            platform="test",
            started_at="2026-12-04T00:00:00Z",
        ),
        levels=[row(1, 0, 40), row(4, 0, 80), row(1, 1, 50), row(4, 1, 90)],
    )


def test_highest_level_requires_all_repeats_bounds_and_no_failures():
    report = report_fixture()
    assert highest_slo_level(report) == 4
    report.levels[-1].ttft_ms.p95 = 101
    assert highest_slo_level(report) == 1
    report.levels[-1].ttft_ms.p95 = 90
    report.levels[-1].n_ok = 1
    report.levels[-1].failure_rate = 0.5
    assert highest_slo_level(report) == 1
    # Failed requests cannot disappear behind successful-request percentiles.
    text = render_markdown(report)
    assert "50.0" in text and "1/2" in text
    report.levels.pop()
    assert highest_slo_level(report) == 1


def test_no_invented_slo_or_tpot_and_duplicate_repeats_do_not_qualify():
    report = report_fixture()
    report.plan.slo = SLO()
    assert highest_slo_level(report) is None
    report.plan.slo = SLO(tpot_p95_ms=10)
    assert highest_slo_level(report) is None
    report.plan.slo = SLO(ttft_p95_ms=100)
    report.levels[-1].repeat = 0
    assert highest_slo_level(report) == 1
    report.levels[0].ttft_ms.p95 = float("nan")
    assert highest_slo_level(report) is None


def test_svg_is_valid_escaped_and_missing_metrics_are_not_zero_points():
    report = report_fixture()
    report.run_id = '</title><script>alert("x")</script>'
    svg = render_pressure_svg(report)
    root = ElementTree.fromstring(svg)
    assert root.tag.endswith("svg")
    assert "<script>" not in svg
    assert svg.count(">Unavailable</text>") == 4  # tokens/s, KV, GPU memory, preemptions
    report.levels[0].telemetry["preemptions_delta"] = 0
    assert render_pressure_svg(report).count(">Unavailable</text>") == 3
    assert "unavailable" in render_markdown(report)


def test_missing_pressure_sample_breaks_line_instead_of_implying_a_measurement():
    report = report_fixture()
    report.levels = [report.levels[0], report.levels[1].model_copy(deep=True), report.levels[1]]
    report.levels[1].level = 2
    report.levels[0].telemetry["preemptions_delta"] = 0
    report.levels[2].telemetry["preemptions_delta"] = 3
    root = ElementTree.fromstring(render_pressure_svg(report))
    panel = next(
        node for node in root.iter() if node.attrib.get("aria-label") == "Sampled preemption events"
    )
    lines = [node for node in panel if node.tag.endswith("polyline")]
    assert len(lines) == 2
    assert all(len(node.attrib["points"].split()) == 1 for node in lines)


def test_report_command_reads_legacy_schema_without_overwriting_history(tmp_path):
    report = report_fixture()
    source = tmp_path / "original.json"
    original = report.model_dump_json().encode()
    source.write_bytes(original)
    output = tmp_path / "derived"
    assert main(["report", str(source), "--out", str(output)]) == 0
    assert source.read_bytes() == original
    assert (output / "pressure.svg").is_file()
    assert "not a safe admission limit" in (output / "report.md").read_text(encoding="utf-8")
    chart = (output / "pressure.svg").read_bytes()
    assert main(["report", str(source), "--out", str(output)]) == 2
    assert (output / "pressure.svg").read_bytes() == chart


@pytest.mark.asyncio
async def test_actual_mock_sweep_writes_chart_and_all_request_records(tmp_path):
    server = MockServer(MockConfig(ttft_ms=2, tpot_ms=1, max_concurrency=1))
    await server.start()
    try:
        result = await run_benchmark(
            BenchTarget(base_url=server.base_url, model="mock"),
            WorkloadSpec(
                source=WorkloadSource.synthetic,
                synthetic=True,
                input_tokens=Distribution(p50=16, mean=16),
                output_tokens=Distribution(p50=4, mean=4),
            ),
            BenchPlan(
                concurrency_levels=[1, 4], requests_per_level=8, warmup_requests=0, cooldown_s=0
            ),
            sample_gpu=False,
        )
        output = write_result(result, tmp_path)
    finally:
        await server.stop()
    assert len(server.records) == len(result.records) == 16
    assert all(r.ok and r.token_count_source == "server_usage" for r in result.records)
    assert all(s.n == s.n_ok == 8 for s in result.report.levels)
    saved = json.loads((output / "report.json").read_text())
    assert [s["level"] for s in saved["levels"]] == [1, 4]
    assert len((output / "requests.jsonl").read_text().splitlines()) == 16
    assert (output / "pressure.svg").is_file()
    assert "unavailable" in (output / "report.md").read_text(encoding="utf-8")
    assert highest_slo_level(result.report) is None  # no SLO was configured
