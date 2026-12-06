# furnace-bench

Standalone async load generator for OpenAI-compatible LLM inference servers.
Measures TTFT, TPOT, inter-chunk latency, tail latency, throughput and **SLO goodput**.
Part of [Furnace](../../README.md); has no dependency on the rest of Furnace.

## Single-server pressure report

Use this optional researcher tool to observe what happens as concurrent requests
increase. It does not change Studio, start or stop models, implement admission
control, or infer that a latency increase was caused by GPU memory.

A [source-bound real-GPU smoke check](../../experiments/gpu-pressure/README.md)
verifies the inference and telemetry path. It did not establish an overload point.

From the repository root, after installing the source environment with
`uv sync --frozen`:

```sh
# No GPU or model: derive new views from an existing raw report.
# Choose a NEW output directory. The original report is never rewritten.
uv run furnace-bench report bench/results/2026-10-06/rq4/runs/15f96289b645/report.json --out dist/pressure-historical
```

This creates `report.md` and `pressure.svg`: throughput, successful-request p95
latency, sampled GPU memory, KV occupancy, preemptions and failures. Each repeat
stays separate. Missing evidence leaves gaps; observed zero remains zero. The
Markdown also reports p50/p95/p99 latency and records the source report's SHA-256.
Rendering old records is **not a new inference run** and cannot recover metrics
that the original run did not retain.

For a new measurement, first run a dedicated **single-model, single-engine vLLM**
server, with the model cached and the inference/metrics endpoints reachable:

```sh
uv run furnace-bench run --config packages/inference/examples/gpu-pressure.yaml --out dist/pressure-runs
```

The example sends 100 measured requests plus eight warmups per level, at five
concurrency levels, repeated three times. Review/edit it before running. Set actual
server flags, image digest and model revision in your campaign records; the config's
`server_flags` is metadata, not a launcher. Select any SLO bounds before measuring.
The default empty SLO deliberately yields no capacity recommendation. A server
startup failure must be retained separately rather than reported as a successful run.

Plans are validated before endpoint traffic: closed-loop concurrency uses positive
whole numbers; open-loop arrival rates may be fractional. Empty levels, zero
requests/repeats, negative warmups and invalid/nonfinite timing settings are refused
with CLI exit code 2. They cannot silently produce mislabeled or empty experiments.

New runs write `report.json`, `requests.jsonl`, `telemetry.jsonl`, `report.md` and
`pressure.svg`. Stream chunks are not treated as verified token counts for output
throughput or TPOT. Timeouts and failures stay in the denominator; latency
percentiles themselves describe successful requests.

### Interpreting pressure

- GPU memory usage comes from optional NVML (`furnace-bench[gpu]`) on the
  **benchmark host**, currently device zero. Run the benchmark on the serving
  host for valid attribution. For a remote endpoint, pass `--no-gpu`; do not
  label your laptop's memory as the remote server's usage.
- vLLM metrics include occupied KV-cache fraction, running/waiting requests,
  prefix-cache counters and `vllm:num_preemptions_total` where exposed. Metric
  aliases include older names; the existing lab pins vLLM 0.30.0 by image digest.
  Multiple series for a metric are omitted rather than summing engine cache
  fractions. This is not a multi-replica monitor.
- Counter deltas use the last samples at/before each measured-window boundary.
  They approximate that window. Two distinct samples are required, with no
  missing values, observed decreases or sampling gaps greater than 2.5 times the
  configured interval, including boundary staleness. Empty scrapes are retained.
  Missing/reset/stale evidence is unavailable, not zero. Resets between samples
  and spikes shorter than the sampling interval can still be missed.
- The highest tested SLO point requires every planned repeat and request,
  zero failures and all configured p95 bounds satisfied. It is descriptive;
  it does not guarantee an admission limit. No automatic overload knee or
  GPU-memory causation is claimed. Small samples do not establish robust p99s.
- Memory allocation is different from occupied KV cache. Queueing, compute,
  clocks, client contention and recomputation can all affect latency. A genuine
  memory-pressure investigation must vary prompt/output lengths as well as
  concurrency and retain failures, startup problems and negative results.

### Requirements and next experiment

The standalone client supports Python 3.10+; this monorepo's source environment
uses Python 3.12. No vLLM/PyTorch package is added to the client or Windows app.
Direct HTTP scraping needs no Prometheus/Grafana deployment. Charts use standard
library SVG generation with no chart dependency or remote assets.

GPU experiments require a compatible Linux vLLM environment (including Linux
containers/WSL on Windows), NVIDIA driver/runtime and a model that fits. The
legacy Compose lab binds port 8100 without a loopback restriction, mounts a
writable cache and uses host IPC; it does **not** inherit Studio's hardened
managed-server contract. Inspect/restrict it before using it on a shared network.
Do not replace the accepted Studio installer to try this optional source tool.

Start with the existing small-model baseline. Only after fresh measurements,
compare bounded admission control, prefix-cache settings and chunked prefill,
holding the workload and pinned engine constant. Preserve every attempt and
report "no overload observed" when that is what happened. Multi-replica routing
and Slurm/Apptainer support are deferred until a real deployment needs them.

References: [pinned vLLM metrics](https://github.com/vllm-project/vllm/blob/v0.30.0/vllm/v1/metrics/loggers.py),
[vLLM tuning](https://docs.vllm.ai/en/v0.30.0/configuration/optimization/),
[existing experiment protocol](../../experiments/prefix-cache/protocol.md).

## Verify without a GPU

```sh
uv run pytest -q packages/inference/tests
```

These checks include the real HTTP/SSE client against a deterministic mock server,
request counts, queueing and timeouts, metric resets/gaps, chart generation and
preservation of existing reports. They do not establish vLLM inference performance.
