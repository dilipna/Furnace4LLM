# furnace-bench report `e42967da9a53`

- **Target:** `vllm` · model `lab` · http://127.0.0.1:53325/v1 · Real Qwen GPU telemetry smoke; no overload claim
- **Engine:** vllm 0.30.0 · model root `7ae557604adf67be50417f59c2c2f167def9a775`
- **Host:** Windows-11-10.0.26300-SP0 · GPU NVIDIA GeForce RTX 3050 Ti Laptop GPU (driver 610.91)
- **Workload:** `gpu-pressure-smoke-512x32` (**synthetic**)
- **Plan:** closed_loop, levels 1, 4, 16, 16 req/level (+4 warmup), 2 repeat(s), length mode `fixed`, stream=True, seed 1234
- **SLO:** TTFT ≤ – ms · TPOT ≤ – ms · E2E ≤ – ms (per request)
- **furnace-bench** 0.1.0 · git `2934c69083` · 2026-12-04T07:07:57.089236+00:00

## Latency (ms; p95/p99 with 95% bootstrap CI)

| level | rep | ok/n | TTFT p50 | TTFT p95 | TTFT p99 | TPOT p50 | TPOT p95 | E2E p50 | E2E p95 | E2E p99 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 16/16 | 109.6 | 121.3 | 123.7 | 16.76 | 19.50 | 630.2 | 721.9 | 742.8 |
| 4 | 0 | 16/16 | 330.1 | 338.2 | 338.3 | 21.33 | 28.54 | 986.4 | 1018.3 | 1018.9 |
| 16 | 0 | 16/16 | 819.6 | 1041.7 | 1042.3 | 25.42 | 36.31 | 1607.6 | 1609.3 | 1609.4 |
| 1 | 1 | 16/16 | 108.7 | 120.9 | 124.6 | 17.29 | 20.77 | 644.5 | 755.7 | 766.6 |
| 4 | 1 | 16/16 | 329.6 | 340.8 | 341.2 | 18.50 | 25.75 | 903.4 | 910.6 | 910.9 |
| 16 | 1 | 16/16 | 814.7 | 1047.3 | 1065.7 | 26.06 | 36.73 | 1622.1 | 1630.7 | 1631.2 |

## Throughput, goodput, server

| level | rep | req/s | out tok/s | in tok/s | SLO goodput req/s | goodput % | fail % | prefix-cache hit | KV max | GPU util | tok/chunk |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1.55 | 49.5 | 843.1 | – | – | 0.0 | – | 0.4% | 61.5% | 1.04 |
| 4 | 0 | 4.05 | 129.7 | 2209.8 | – | – | 0.0 | – | 1.6% | 86.8% | 1.03 |
| 16 | 0 | 9.93 | 317.6 | 5409.2 | – | – | 0.0 | – | 6.6% | 95.0% | 1.03 |
| 1 | 1 | 1.51 | 48.3 | 822.8 | – | – | 0.0 | – | 0.4% | 59.8% | 1.02 |
| 4 | 1 | 4.43 | 141.7 | 2413.7 | – | – | 0.0 | – | 1.6% | 81.1% | 1.04 |
| 16 | 1 | 9.79 | 313.3 | 5345.6 | – | – | 0.0 | – | 6.6% | 95.0% | 1.02 |

## Single-server pressure

Highest tested level within every configured p95 bound, with complete repeats and no failures: **not established**.
This is a descriptive tested point, not a safe admission limit or proof of a memory bottleneck.

![Concurrency, latency and sampled pressure; missing values are gaps](pressure.svg)

| level | rep | GPU used max (MiB) | KV max (%) | running max | waiting max | sampled preemptions |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 3099.77 | 0.41 | 1.00 | 0.00 | 0.00 |
| 4 | 0 | 3125.58 | 1.64 | 4.00 | 0.00 | 0.00 |
| 16 | 0 | 3239.58 | 6.57 | 16.00 | 7.00 | 0.00 |
| 1 | 1 | 3230.83 | 0.41 | 1.00 | 0.00 | 0.00 |
| 4 | 1 | 3230.46 | 1.64 | 4.00 | 0.00 | 0.00 |
| 16 | 1 | 3230.46 | 6.57 | 16.00 | 7.00 | 0.00 |

GPU allocation and occupied KV cache are different quantities. Gauge maxima are sampled, not guaranteed peaks.
Preemptions count events, not distinct requests. Deltas approximate the request window using samples at/before its boundaries; short windows, gaps, stale samples and observed resets are unavailable, never zero-filled.
Latency percentiles describe successful requests; failure rates remain separate. Repeats are drawn separately, not pooled. Small samples do not establish reliable p99 behavior.

## Notes

- vLLM telemetry targets one dedicated engine; metrics with multiple label series are omitted, not summed.
- Prompt lengths calibrated with the server tokenizer (1.000 words/token).
- Workload 'gpu-pressure-smoke-512x32' is SYNTHETIC (source: synthetic).
- GPU telemetry from NVML on the benchmark host: NVIDIA GeForce RTX 3050 Ti Laptop GPU. Valid only if the endpoint is served from this host.
- Small synthetic smoke workload, not a memory-overload experiment
- Two passes share one server startup
- Other projects are running; clocks are uncontrolled
- Eager execution; no comparison with historical compiled runs
- No answer-quality or robust p99 claim

## Definitions

- **TTFT**: request send → first chunk carrying generated output (role-only chunks excluded).
- **TPOT**: (E2E − TTFT) / (output tokens − 1), output tokens from server usage.
- **SLO goodput**: successful requests per second that individually met every configured SLO bound, over the window from first send to last completion.
- **prefix-cache hit**: Δhits / Δqueries of the server's prefix-cache counters over the level window.
