"""Integrity checks for recorded evidence; these do not execute inference."""

import hashlib
import json
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "experiments/gpu-pressure/runs/2026-12-04-smoke"


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def test_pressure_smoke_artifact_index_covers_unchanged_bytes():
    index = load(RUN / "artifact-index.json")
    assert index["schema"] == "furnace.pressure-evidence/v1"
    indexed = set()
    for entry in index["files"]:
        relative = Path(entry["path"])
        assert not relative.is_absolute() and ".." not in relative.parts
        data = (RUN / relative).read_bytes()
        assert len(data) == entry["bytes"]
        assert hashlib.sha256(data).hexdigest() == entry["sha256"]
        indexed.add(relative.as_posix())
    assert indexed == {
        p.relative_to(RUN).as_posix()
        for p in RUN.rglob("*")
        if p.is_file() and p.name != "artifact-index.json"
    }


def test_pressure_smoke_source_inputs_and_cleanup_are_recorded():
    manifest = load(RUN / "manifest.json")
    assert manifest["source_commit"] == "2934c690836f11f4f6f9a0d0bd6f27d64e871666"
    assert manifest["source_dirty"] is False
    for name, key in (("protocol.md", "protocol_sha256"), ("driver.py.txt", "driver_sha256")):
        assert hashlib.sha256((RUN / name).read_bytes()).hexdigest() == manifest[key]
    assert (RUN / "protocol.md").read_text() == (
        ROOT / "experiments/gpu-pressure/smoke-protocol.md"
    ).read_text()
    inputs = load(RUN / "model-inputs.json")
    assert inputs["vllm"] == "0.30.0" and len(inputs["files"]) == 7
    weights = next(f for f in inputs["files"] if f["file"] == "model.safetensors")
    assert weights["sha256"] == "fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe"
    assert manifest["status"] == "passed"
    assert manifest["container_removed"] and manifest["preexisting_container_set_unchanged"]
    assert manifest["power_before"]["on_ac"] and manifest["power_after"]["on_ac"]


def test_pressure_smoke_reports_all_requests_and_observed_metrics():
    manifest = load(RUN / "manifest.json")
    report_path = RUN / manifest["report"]
    report = load(report_path)
    requests = [
        json.loads(line)
        for line in report_path.with_name("requests.jsonl").read_text().splitlines()
    ]
    assert len(requests) == manifest["measured_requests"] == manifest["successful_requests"] == 96
    assert all(
        r["ok"] and r["token_count_source"] == "server_usage" and r["output_tokens"] == 32
        for r in requests
    )
    assert Counter((r["level"], r["repeat"]) for r in requests) == {
        (level, repeat): 16 for level in (1, 4, 16) for repeat in (0, 1)
    }
    assert len(report["levels"]) == manifest["preemption_delta_levels"] == 6
    for level in report["levels"]:
        telemetry = level["telemetry"]
        assert level["n"] == level["n_ok"] == 16
        assert telemetry["preemptions_delta"] == 0
        assert 0 <= telemetry["kv_cache_usage_max"] < 0.07
        assert 0 < telemetry["gpu_mem_used_mb_max"] < 4096
        assert math.isfinite(level["output_tok_s"]) and level["output_tok_s"] > 0
    assert "vllm:num_preemptions_total" in (RUN / "metrics-after.prom").read_text()
