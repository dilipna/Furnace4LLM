"""Single-server pressure views, derived only from recorded measurements."""

from __future__ import annotations

import math
from collections.abc import Callable
from html import escape

from furnace_bench.schema import ArrivalMode, BenchReport, LevelSummary


def highest_slo_level(report: BenchReport) -> float | None:
    """Highest tested level with complete repeats, no failures and all p95 bounds met.

    Descriptive only: no new threshold, extrapolated capacity or memory attribution.
    """
    bounds = (
        ("ttft_ms", report.plan.slo.ttft_p95_ms),
        ("tpot_ms", report.plan.slo.tpot_p95_ms),
        ("e2e_ms", report.plan.slo.e2e_p95_ms),
    )
    bounds = tuple((name, bound) for name, bound in bounds if bound is not None)
    if not bounds or report.plan.repeats < 1 or report.plan.requests_per_level < 1:
        return None
    eligible = []
    for level in set(report.plan.concurrency_levels):
        rows = [r for r in report.levels if r.level == level]
        if not math.isfinite(level) or level <= 0 or len(rows) != report.plan.repeats:
            continue
        if {r.repeat for r in rows} != set(range(report.plan.repeats)):
            continue
        if any(
            r.n != report.plan.requests_per_level or r.n_ok != r.n or r.failure_rate != 0
            for r in rows
        ):
            continue
        if all(
            bound is not None
            and math.isfinite(bound)
            and bound > 0
            and (value := getattr(r, name).p95) is not None
            and math.isfinite(value)
            and value <= bound
            for r in rows
            for name, bound in bounds
        ):
            eligible.append(level)
    return max(eligible) if eligible else None


def pressure_markdown(report: BenchReport) -> list[str]:
    level = highest_slo_level(report)
    unit = "concurrency" if report.plan.arrival == ArrivalMode.closed_loop else "offered requests/s"
    summary = f"{level:g} ({unit})" if level is not None else "not established"
    lines = [
        "",
        "## Single-server pressure",
        "",
        f"Highest tested level within every configured p95 bound, with complete repeats and no failures: **{summary}**.",
        "This is a descriptive tested point, not a safe admission limit or proof of a memory bottleneck.",
        "",
        "![Concurrency, latency and sampled pressure; missing values are gaps](pressure.svg)",
        "",
        "| level | rep | GPU used max (MiB) | KV max (%) | running max | waiting max | sampled preemptions |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in report.levels:
        values = [
            row.telemetry.get("gpu_mem_used_mb_max"),
            (row.telemetry["kv_cache_usage_max"] * 100)
            if "kv_cache_usage_max" in row.telemetry
            else None,
            row.telemetry.get("running_max"),
            row.telemetry.get("waiting_max"),
            row.telemetry.get("preemptions_delta"),
        ]
        cells = [
            f"{v:.2f}" if v is not None and math.isfinite(v) else "unavailable" for v in values
        ]
        lines.append(f"| {row.level:g} | {row.repeat} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "GPU allocation and occupied KV cache are different quantities. Gauge maxima are sampled, not guaranteed peaks.",
        "Preemptions count events, not distinct requests. Deltas approximate the request window using samples at/before its boundaries; short windows, gaps, stale samples and observed resets are unavailable, never zero-filled.",
        "Latency percentiles describe successful requests; failure rates remain separate. Repeats are drawn separately, not pooled. Small samples do not establish reliable p99 behavior.",
    ]
    return lines


def render_pressure_svg(report: BenchReport) -> str:
    """Independent axes per panel; gaps stay gaps and every repeat remains visible."""
    panels: tuple[tuple[str, Callable[[LevelSummary], float | None]], ...] = (
        ("Successful requests/s", lambda r: r.request_throughput_rps),
        ("Output tokens/s", lambda r: r.output_tok_s),
        ("TTFT p95 (ms; successful requests)", lambda r: r.ttft_ms.p95),
        ("End-to-end p95 (ms; successful requests)", lambda r: r.e2e_ms.p95),
        ("Occupied KV cache max (fraction)", lambda r: r.telemetry.get("kv_cache_usage_max")),
        ("GPU used max (MiB; benchmark host)", lambda r: r.telemetry.get("gpu_mem_used_mb_max")),
        ("Sampled preemption events", lambda r: r.telemetry.get("preemptions_delta")),
        ("Failed requests (fraction)", lambda r: r.failure_rate),
    )
    rows = sorted(
        [r for r in report.levels if math.isfinite(r.level) and r.level > 0],
        key=lambda r: (r.repeat, r.level),
    )
    unit = "Concurrency" if report.plan.arrival == ArrivalMode.closed_loop else "Offered requests/s"
    colors = ("#0072b2", "#d55e00", "#009e73", "#cc79a7", "#000000")
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1080" role="img" aria-labelledby="title desc">',
        f'<title id="title">Single-server pressure: {escape(report.run_id)}</title>',
        '<desc id="desc">Each line is one repeat. Axes are independent. Missing measurements are gaps. No GPU-memory cause is inferred.</desc>',
        '<rect width="1000" height="1080" fill="white"/>',
        '<g font-family="sans-serif" font-size="12" fill="#222">',
        '<text x="25" y="25" font-size="18">Single-server pressure — observed measurements</text>',
        '<text x="25" y="47">Each line is a repeat; missing values are gaps. This chart does not establish a memory bottleneck.</text>',
        f'<text x="25" y="66">{escape((f"Model: {report.target.model}; {report.target.label or report.target.adapter.value}; workload: {report.workload_name}" + (" (synthetic)" if report.workload_synthetic else ""))[:135])}</text>',
    ]
    for i, (title, get_value) in enumerate(panels):
        svg.append(f'<g aria-label="{escape(title, quote=True)}">')
        left, top = 60 + (i % 2) * 495, 95 + (i // 2) * 240
        width, height = 385, 145
        valid = [
            (r, v) for r in rows if (v := get_value(r)) is not None and math.isfinite(v) and v >= 0
        ]
        svg.append(f'<text x="{left}" y="{top - 12}">{escape(title)}</text>')
        svg.append(f'<path d="M {left} {top} v {height} h {width}" fill="none" stroke="#777"/>')
        if not valid:
            svg.append(f'<text x="{left + 15}" y="{top + 65}">Unavailable</text>')
            svg.append("</g>")
            continue
        xmax = max(r.level for r in rows)
        ymax = max(v for _, v in valid) or 1
        svg.append(f'<text x="{left - 5}" y="{top + 4}" text-anchor="end">{ymax:.3g}</text>')
        svg.append(f'<text x="{left - 5}" y="{top + height}" text-anchor="end">0</text>')
        for level in sorted({r.level for r in rows}):
            x = left + level / xmax * width
            svg.append(
                f'<text x="{x:.2f}" y="{top + height + 18}" text-anchor="middle">{level:g}</text>'
            )
        svg.append(f'<text x="{left}" y="{top + height + 38}">{unit}</text>')
        for repeat in sorted({r.repeat for r in rows}):
            color = colors[repeat % len(colors)]
            segment: list[str] = []

            def flush(points: list[str], stroke: str) -> None:
                if points:
                    svg.append(
                        f'<polyline points="{" ".join(points)}" stroke="{stroke}" fill="none" stroke-width="2"/>'
                    )
                    points.clear()

            for r in (r for r in rows if r.repeat == repeat):
                value = get_value(r)
                if value is None or not math.isfinite(value) or value < 0:
                    flush(segment, color)
                    continue
                x, y = left + r.level / xmax * width, top + height - value / ymax * height
                segment.append(f"{x:.2f},{y:.2f}")
                svg.append(
                    f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" fill="{color}"><title>repeat {repeat}, level {r.level:g}: {value:.4g}</title></circle>'
                )
            flush(segment, color)
        svg.append("</g>")
    for i, repeat in enumerate(sorted({r.repeat for r in rows})[:5]):
        x = 25 + i * 180
        color = colors[repeat % len(colors)]
        svg.append(f'<path d="M {x} 1040 h 25" stroke="{color}" stroke-width="2"/>')
        svg.append(f'<text x="{x + 32}" y="1044">Repeat {repeat}</text>')
    svg.append(
        '<text x="25" y="1068">Hover a point for its repeat, level and value. Axes are independent; gauge peaks may occur between samples.</text>'
    )
    svg.append("</g></svg>")
    return "\n".join(svg)
