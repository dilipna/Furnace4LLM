"""Tiny Prometheus text-format parser (enough for vLLM / SGLang /metrics).

Returns finite values, skipping histogram buckets and ``*_created`` timestamps.
By default label sets are summed for compatibility. Single-engine consumers can
instead omit ambiguous metrics rather than summing utilization fractions.
"""

from __future__ import annotations

import math


def parse_prometheus(text: str, *, sum_labels: bool = True) -> dict[str, float]:
    out: dict[str, float] = {}
    seen: set[str] = set()
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "{" in line:
            if "}" not in line:
                continue
            name = line[: line.index("{")]
            rest = line[line.rindex("}") + 1 :].strip()
        else:
            name, _, rest = line.partition(" ")
        if name.endswith(("_bucket", "_created")):
            continue
        if not sum_labels and name in seen:
            out.pop(name, None)
            continue
        seen.add(name)
        value_str = rest.split()[0] if rest else ""
        try:
            value = float(value_str)
        except ValueError:
            continue
        if not math.isfinite(value):
            continue
        out[name] = out.get(name, 0.0) + value
    return out
