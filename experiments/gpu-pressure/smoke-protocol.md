# Real vLLM pressure-telemetry smoke test

Frozen before model startup, December 4, 2026. This is an execution and instrumentation
check, not a memory-overload experiment or an admission-control comparison.

## Fixed inputs

- Software: the `bench/gpu-pressure-report` commits containing the single-server report.
- Engine: vLLM 0.30.0, image
  `vllm/vllm-openai@sha256:8a69ffad015f138d7170c4ddc429e230a3bc1c1719f67e14324749df200a4b90`.
- Model: cached `Qwen/Qwen2.5-0.5B-Instruct`, revision
  `7ae557604adf67be50417f59c2c2f167def9a775`. Hash all cached model/tokenizer files
  before startup; retain those hashes. No model download, model code or weights edits.
- GPU: the existing 4 GiB RTX 3050 Ti laptop GPU. AC power must be connected.
- One newly named container; do not stop or modify any existing container.
- Publish only to a Docker-assigned loopback port. Read-only model cache,
  offline Hub/Transformers settings and usage reporting disabled. This lab has
  a normal Docker bridge and does not claim Studio's no-egress isolation.
- Container limits: 4 GiB memory with swap disabled, four CPUs, 512 PIDs,
  private IPC with 256 MiB shared memory, dropped capabilities and no new privileges.
- Engine flags: served name `lab`, GPU utilization `0.70`, context `4096`,
  maximum sequences `16`, batched token budget `4096`, seed `7`, prefix cache
  explicitly off, chunked prefill explicitly on, eager execution explicitly on.
  Eager mode bounds startup work; results are not compared with earlier compiled runs.

## Fixed workload

Use the existing `run_benchmark` client against the actual OpenAI-compatible HTTP
endpoint, streaming with usage counts and fixed outputs (`ignore_eos`).

- Synthetic input target: 512 tokens, calibrated through the server tokenizer.
- Output: 32 tokens per request. No answer-quality claim.
- Concurrency: `1, 4, 16`, 16 measured requests and four warmups per level.
- Two repeat passes on the same server: 96 measured requests, 24 warmups.
  These are not independent cold-start repetitions.
- Seed `1234`, one-second cooldown, 0.25-second telemetry interval.
- TTFT timeout 30 seconds; total request timeout 120 seconds.
- No SLO configured. Infer no safe admission limit or capacity recommendation.

## Execution and acceptance

Retain the source/configuration identity, full launch arguments, model hashes,
readiness observations, raw before/after Prometheus snapshots, container/server
logs, NVML observations, raw request and telemetry records, report and chart.
Record other running containers and AC/thermal conditions as confounders; this
is not an idle or clock-controlled machine.

Startup is bounded to five minutes; the client run to ten minutes. On failure,
retain the attempt and inspect the reason. Do not alter the protocol or quietly
repeat until it succeeds. Always remove only this test's own container.

Instrumentation passes if every planned request is recorded, inference actually
completes with server-reported output counts, metrics are from the pinned engine,
the new reports render, and cleanup is confirmed. Request failures remain failures.
Missing metrics stay unavailable and do not become zeros. Report whether preemption
counter evidence was sufficient, not merely whether the endpoint exposed its name.

A tiny workload can legitimately show no preemptions or overload. Do not increase
load to force a positive result. No prevention, GPU-memory bottleneck, robust p99,
production capacity, privacy isolation or multi-replica result follows from this test.
