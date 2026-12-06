"""Pressure evidence must survive scraping without manufacturing zero activity."""

import asyncio

import httpx
import pytest

from furnace_bench.adapters.engines import VLLMAdapter
from furnace_bench.schema import BenchTarget
from furnace_bench.telemetry.collector import Sample, TelemetryCollector
from furnace_bench.telemetry.prom import parse_prometheus


@pytest.mark.asyncio
@pytest.mark.parametrize("metric", ["num_preemptions_total", "num_preemptions"])
async def test_vllm_scrape_retains_preemptions_and_refuses_ambiguous_pressure(metric):
    body = """
vllm:num_preemptions_total{engine="0",model_name="lab"} 7
vllm:kv_cache_usage_perc{engine="0",model_name="lab"} 0.6
vllm:kv_cache_usage_perc{engine="1",model_name="lab"} 0.7
"""
    body = body.replace("num_preemptions_total", metric)
    adapter = VLLMAdapter(BenchTarget(base_url="http://127.0.0.1:8100/v1", model="lab"))
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(lambda _: httpx.Response(200, text=body))
    ) as client:
        values = await adapter.scrape(client)
    assert values["preemptions"] == 7
    assert "kv_cache_usage" not in values


def test_nonfinite_prometheus_values_are_not_evidence():
    assert parse_prometheus("a NaN\nb +Inf\nc -Inf\nd 0\nbroken{ 3") == {"d": 0}


@pytest.mark.asyncio
async def test_scrape_failure_retains_a_gap_at_completion_time(monkeypatch):
    clock = [3.0]
    attempted = asyncio.Event()

    async def scrape():
        clock[0] = 9.0
        attempted.set()
        raise OSError("unreachable metrics")

    monkeypatch.setattr("furnace_bench.telemetry.collector.time.perf_counter", lambda: clock[0])
    collector = TelemetryCollector(t0=0, scrape=scrape, nvml=None)
    collector.start()
    try:
        await asyncio.wait_for(attempted.wait(), 2)
        assert collector.samples == [Sample(9, {})]
    finally:
        await collector.stop()


def test_preemption_delta_and_observed_zero_are_distinct_from_missing():
    collector = TelemetryCollector(t0=0, scrape=None, nvml=None, interval_s=1)
    collector.samples = [Sample(0, {"preemptions": 5}), Sample(1, {"preemptions": 8})]
    values, missing = collector.aggregate(0, 1)
    assert values["preemptions_delta"] == 3
    assert "preemptions" not in missing
    values, missing = collector.aggregate(0, 0.1)
    assert "preemptions_delta" not in values
    assert "preemptions" in missing
    collector.samples[1].metrics["preemptions"] = 5
    assert collector.aggregate(0, 1)[0]["preemptions_delta"] == 0


@pytest.mark.parametrize(
    "samples,end",
    [
        ([Sample(0, {"preemptions": 8}), Sample(1, {"preemptions": 2})], 1),
        # Reset then recovery past the old value: endpoint subtraction alone misses it.
        (
            [
                Sample(0, {"preemptions": 8}),
                Sample(1, {"preemptions": 2}),
                Sample(2, {"preemptions": 9}),
            ],
            2,
        ),
        ([Sample(0, {"preemptions": 8}), Sample(1, {}), Sample(2, {"preemptions": 9})], 2),
        ([Sample(0, {"preemptions": 8}), Sample(9, {"preemptions": 9})], 9),
        ([Sample(0, {"preemptions": 8}), Sample(1, {"preemptions": 9})], 9),
    ],
)
def test_reset_missing_and_stale_counters_are_unavailable(samples, end):
    collector = TelemetryCollector(t0=0, scrape=None, nvml=None, interval_s=1, samples=samples)
    values, missing = collector.aggregate(0, end)
    assert "preemptions_delta" not in values
    assert "preemptions" in missing


def test_absent_prefix_hits_do_not_become_a_zero_hit_rate():
    collector = TelemetryCollector(t0=0, scrape=None, nvml=None, interval_s=1)
    collector.samples = [
        Sample(0, {"prefix_cache_queries": 100}),
        Sample(1, {"prefix_cache_queries": 200}),
    ]
    values, missing = collector.aggregate(0, 1)
    assert "prefix_cache_hit_rate" not in values
    assert "prefix_cache_hits" in missing


def test_chunk_fallback_is_not_published_as_token_throughput_or_tpot():
    from furnace_bench.client import RequestTiming
    from furnace_bench.generator import GeneratedRequest
    from furnace_bench.metrics import summarize_level
    from furnace_bench.runner import _to_record
    from furnace_bench.schema import BenchPlan

    plan = BenchPlan()
    timing = RequestTiming(ok=True, send=0, first_token=0.1, end=1, chunk_times=[0.1, 0.9])
    request = GeneratedRequest(
        messages=[], max_tokens=16, target_input_tokens=16, prefix_group=None, extra={}
    )
    record = _to_record(0, 1, 0, request, timing, 0, plan)
    assert record.token_count_source == "chunk_count" and record.output_tokens == 2
    assert record.tpot_ms is None
    summary = summarize_level([record], level=1, repeat=0, slo=plan.slo)
    assert summary.output_tok_s is None and summary.total_tok_s is None
    assert summary.request_throughput_rps == 1
