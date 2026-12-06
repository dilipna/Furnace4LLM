# GPU pressure telemetry: real smoke-test evidence

The optional FurnaceBench pressure report was exercised against **real Qwen2.5-0.5B
GPU inference**, not the deterministic mock. It completed 96/96 measured requests,
all with server-reported 32-token outputs, on December 4, 2026.
The configured input target was 512 tokens; actual server-reported inputs were
544–546 tokens (median 545), including the serving template. Total measured
output was 3,072 tokens. Input targets are not exact server token counts.

**No memory-overload point was established.** Throughput increased at every tested
level, occupied KV cache remained below 7%, and sampled preemption deltas were zero
in all six level/repeat windows. Higher latency alone does not prove memory pressure.

## Recorded results

Medians of two pass-level statistics on the same server, not independent cold-start
repetitions. KV is the largest sampled occupancy across those passes.

| Concurrency | TTFT p95, median (ms) | Successful requests/s, median | Output tokens/s, median | KV max | Sampled preemptions |
|---:|---:|---:|---:|---:|---:|
| 1 | 121.09 | 1.53 | 48.93 | 0.41% | 0 in both passes |
| 4 | 339.53 | 4.24 | 135.74 | 1.64% | 0 in both passes |
| 16 | 1044.47 | 9.86 | 315.45 | 6.57% | 0 in both passes |

[Report with every pass](runs/2026-12-04-smoke/measured/e42967da9a53/report.md)
and [chart](runs/2026-12-04-smoke/measured/e42967da9a53/pressure.svg).
GPU used-memory samples reached 3239.58 MiB on the 4096 MiB device. Allocated GPU
memory and occupied KV-cache fraction are different quantities; both are retained.

## Source, hardware and boundaries

- Executed source: `2934c690836f11f4f6f9a0d0bd6f27d64e871666`, clean at startup.
  This measurement predates the subsequent invalid-plan input-validation fix;
  it is not a GPU revalidation of every later checkout.
- Engine: pinned vLLM 0.30.0 image; model revision
  `7ae557604adf67be50417f59c2c2f167def9a775`. All seven cached model/tokenizer files
  were fully hashed in an offline CPU preflight before startup. The engine used
  CUDA, BF16, eager execution, prefix caching off and chunked prefill on.
- Hardware: RTX 3050 Ti Laptop GPU, 4096 MiB, driver 610.91, Windows client and
  Docker Desktop Linux engine 29.6.1. AC was confirmed before and after the run.
- Other projects remained running: the same seven container IDs were present
  before and after. This was not an idle host; clocks were uncontrolled.
- The test container used a private, Docker-assigned loopback port, read-only
  weights, offline model settings and explicit resource limits. No Docker Desktop
  settings changed. Its removal was confirmed; it is not left serving requests.
- No SLO was set. This is a small instrumentation smoke test, not a production
  capacity recommendation, answer-quality evaluation, robust p99 estimate, cache
  comparison, chunked-prefill comparison or admission-control result.
- The engine ran on a normal Docker bridge. The test does not establish Studio's
  no-egress isolation, a cloud service or a new downloadable app build.

## Evidence and reproduction

The [frozen protocol](smoke-protocol.md) was committed before model startup.
The [manifest](runs/2026-12-04-smoke/manifest.json) records actual launch arguments,
source/protocol/driver identities, hardware observations, acceptance and cleanup.
[Model hashes](runs/2026-12-04-smoke/model-inputs.json), raw request records,
telemetry, Prometheus snapshots and full server/operator logs are retained under
[the attempt](runs/2026-12-04-smoke/). The container state snapshot was captured
before removal; final cleanup status is in the manifest.

The captured [operator driver](runs/2026-12-04-smoke/driver.py.txt) is the exact
script used, not a new installed launcher. To reproduce, follow its pinned inputs
and [protocol](smoke-protocol.md), adapt the read-only cache bind to your machine,
and use a new output directory. Do not reuse the captured attempt's directory.
The existing [benchmark instructions](../../packages/inference/README.md) explain
ordinary source setup and the reusable client; nothing starts automatically.

A read-only preflight initially failed because this image has no `python` alias;
its actual executable is `/usr/bin/python3`. That diagnostic is retained alongside
the corrected probe. It was not a failed inference request. There was one model
startup and one GPU smoke campaign, with no altered settings or discarded attempts.

Verify artifact hashes, request counts and the source-bound evidence without a GPU:

```sh
uv run pytest -q packages/inference/tests/test_pressure_evidence.py
```

Historical prefix-cache results remain separate and unchanged. A future pressure
experiment must vary live-token demand, preserve failed attempts and establish
whether overload actually occurs before testing prevention or replica routing.
