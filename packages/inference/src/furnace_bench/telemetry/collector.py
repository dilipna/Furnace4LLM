"""Background telemetry sampling and per-window aggregation.

Samples are (t, metrics) with t in seconds relative to the run start, on the
same clock as request send timestamps, so they can be joined to requests.

Canonical metric names:
  gauges   : running, waiting, kv_cache_usage, gpu_util_pct, gpu_mem_used_mb,
             gpu_power_w, gpu_temp_c, gpu_sm_clock_mhz
  counters : prefix_cache_queries, prefix_cache_hits, preemptions
"""

from __future__ import annotations

import asyncio
import contextlib
import math
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from itertools import pairwise

from furnace_bench.telemetry.nvml import NVMLSampler

COUNTERS = ("prefix_cache_queries", "prefix_cache_hits", "preemptions")
GAUGES = (
    "running",
    "waiting",
    "kv_cache_usage",
    "gpu_util_pct",
    "gpu_mem_used_mb",
    "gpu_power_w",
    "gpu_temp_c",
    "gpu_sm_clock_mhz",
)


@dataclass
class Sample:
    t: float
    metrics: dict[str, float]


@dataclass
class TelemetryCollector:
    t0: float  # perf_counter at run start
    scrape: Callable[[], Awaitable[dict[str, float]]] | None
    nvml: NVMLSampler | None
    interval_s: float = 0.25
    samples: list[Sample] = field(default_factory=list)
    _task: asyncio.Task[None] | None = None

    async def _loop(self) -> None:
        while True:
            metrics: dict[str, float] = {}
            if self.scrape is not None:
                with contextlib.suppress(Exception):
                    metrics.update(await self.scrape())
            if self.nvml is not None and self.nvml.available:
                metrics.update(self.nvml.sample())
            # Timestamp completion, not the start of a potentially slow scrape.
            # Retain empty samples: a failed scrape is a gap, not zero activity.
            self.samples.append(
                Sample(
                    time.perf_counter() - self.t0,
                    {k: v for k, v in metrics.items() if math.isfinite(v)},
                )
            )
            await asyncio.sleep(self.interval_s)

    def start(self) -> None:
        if self.scrape is None and (self.nvml is None or not self.nvml.available):
            return
        self._task = asyncio.create_task(self._loop())

    async def stop(self) -> None:
        if self._task is not None:
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task

    def aggregate(self, start: float, end: float) -> tuple[dict[str, float], list[str]]:
        """Sampled gauges/deltas; missing includes incomplete evidence in this window.

        Deltas run from the last sample at/before start to the last at/before end.
        Require distinct, recent samples without missing values or observed resets.
        These sampled windows approximate request windows, not exact event attribution.
        """
        inside = [s for s in self.samples if start <= s.t <= end]
        out: dict[str, float] = {}
        available: set[str] = set()
        for g in GAUGES:
            vals = [
                s.metrics[g]
                for s in inside
                if g in s.metrics and math.isfinite(s.metrics[g]) and s.metrics[g] >= 0
            ]
            if g == "kv_cache_usage":
                vals = [v for v in vals if v <= 1]
            if vals:
                out[f"{g}_mean"] = sum(vals) / len(vals)
                out[f"{g}_max"] = max(vals)
                available.add(g)

        prior = [s for s in self.samples if s.t <= start]
        baseline = prior[-1] if prior else None
        window = ([baseline] + [s for s in inside if s.t > baseline.t]) if baseline else []
        max_gap = self.interval_s * 2.5

        def counter_delta(name: str) -> float | None:
            if len(window) < 2 or start - window[0].t > max_gap or end - window[-1].t > max_gap:
                return None
            if any(b.t - a.t > max_gap for a, b in pairwise(window)):
                return None
            vals = [s.metrics.get(name) for s in window]
            if any(v is None or not math.isfinite(v) or v < 0 for v in vals):
                return None
            numbers = [v for v in vals if v is not None]
            if any(b < a for a, b in pairwise(numbers)):
                return None
            return numbers[-1] - numbers[0]

        deltas: dict[str, float] = {}
        for c in COUNTERS:
            delta = counter_delta(c)
            if delta is not None:
                deltas[c] = delta
                out[f"{c}_delta"] = delta
                available.add(c)
        queries, hits = deltas.get("prefix_cache_queries"), deltas.get("prefix_cache_hits")
        if queries is not None and queries > 0 and hits is not None and hits <= queries:
            out["prefix_cache_hit_rate"] = hits / queries
        not_exposed = [m for m in (*GAUGES, *COUNTERS) if m not in available]
        return out, not_exposed
