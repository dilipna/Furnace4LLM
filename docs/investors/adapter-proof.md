# Real custom-model trial — mixed, qualification incomplete

## Result first

On November 30, 2026, the maintainer supplied an RWKV-4 adapter module and a
hash-locked CPU dependency image to **unchanged Studio at
`d3d683684e6c48be435c507be70efface5274523`**, outside the frozen installer.
The full lifecycle completed: serving, twelve actual completion tasks, repeat,
injected server crash, explicit restart, identical outputs, hard Studio crash/reopen,
export and cleanup. **A subsequent separate launch failed with
`server_load_failed`. The cause remains undetermined.** This is mixed evidence,
not a qualified default model, a customer deployment or arbitrary-architecture support.

[Raw lifecycle](evidence/rwkv4/result.json), [later failed control launch](evidence/rwkv4/runtime-controls.json),
[actual operation log including that failure](evidence/rwkv4/operations-after-extra-launch.jsonl),
[summary](evidence/rwkv4/summary.json), [captured file hashes](evidence/rwkv4/artifact-index.json).
No Furnace source, dependency, threshold or frozen installer changed.

| Actual observation | Result |
| --- | --- |
| Native factual prefix completions, cases archived before inference | 12/12 executed; **3 rule passes, 9 failures**; no case removed |
| Repeat evaluation | 12/12 output hashes equal |
| Evaluation after server crash and explicit restart | 12/12 output hashes equal to the first evaluation |
| Injected crash during evaluation | Actual running state observed; final state interrupted with an error; new evaluation refused with HTTP 409 until explicit restart |
| Hard Studio crash/reopen | Orphan containers removed; launch marked interrupted; no automatic reconnect; explicit restart succeeded |
| Export and cleanup | Kit ZIP exported; original launch key absent from its contents; managed containers/networks absent after stop |
| Serving launches in this recorded session | Three ready, one later `server_load_failed`; not a population reliability estimate |
| Separate adapter-only load diagnostic after that failure | Exit 0, `LOAD_COMPLETED`; **does not explain or erase the Studio failure** |
| Additional authentication/public-destination control check | Not completed; helper first raced crash/reopen, later explicit launch failed before probes. No new egress/auth success is claimed |

## Why this model

Model: [RWKV/rwkv-4-169m-pile at pinned revision](https://huggingface.co/RWKV/rwkv-4-169m-pile/tree/46bdc280eb97b6141d5d51a935e0c4870ecaefcc).
The native model is a recurrent language model, not a chat-tuned assistant. This is
an architecture new to Furnace's executed trials, not a claim that RWKV-4 is recent.
The [original author's checkpoint card](https://huggingface.co/BlinkDL/rwkv-4-pile-169m/blob/2900f79e41922ca3f7af86e0b1a13fb9dbfbb348/README.md)
declares Apache-2.0. The converted repository card describes its original RWKV source
but omits licence metadata; we retain that distinction, not claim a new legal clearance.
Weights and the dependency image are not redistributed in this PR.

The frozen engine is llama.cpp b12004, source
`3c809f44383bcebc318b8cddd8c6d11aaa861e9b`. Its architecture table and converter
registry cover RWKV-6/7 variants and do not register this model's `RwkvForCausalLM`.
[Pinned-source audit and retrieval hashes](evidence/rwkv4/engine-audit.json).
This is source inspection, not a deliberately failed inference/conversion attempt or
a statement about every serving engine.

The initial candidate was MDLM OWT. Its [published implementation](https://huggingface.co/kuleshov-group/mdlm-owt/blob/d0958fa851335ece6c15260ce0025f030673c0fb/modeling_mdlm.py)
imports FlashAttention and CUDA attention operations. Rather than add a GPU run or port
a denoiser during the release freeze, we selected the documented RWKV CPU path.
MDLM was not executed and is not counted as a failed Furnace integration.

## What the researcher supplied

- [Adapter snapshot](evidence/rwkv4/researcher_adapter.py.txt): existing `load`,
  `generate` and `reset` contract; native Transformers RWKV generation. Greedy
  decoding with per-request reset; stop at the first generated sentence/newline
  or the 32-token cap. No canned answers, remote code or Furnace monkeypatch.
- [Pinned base Dockerfile](evidence/rwkv4/Dockerfile),
  [dependency input](evidence/rwkv4/requirements.in), [full hash lock](evidence/rwkv4/requirements.lock),
  [actual image](evidence/rwkv4/image.json). PyTorch 2.6.0+cpu and Transformers 4.51.3;
  a locally built image pinned by its content ID, not a mutable tag at launch.
- [Download procedure](evidence/rwkv4/download.py.txt),
  [actual preparation/hash receipt](evidence/rwkv4/preparation.json): pinned checkpoint
  and tokenizer, 677,440,778-byte checkpoint matched the upstream LFS SHA-256.
  Runtime uses local files, `trust_remote_code=False` and `weights_only=True`.
  These options are not a guarantee against malicious dependencies/model files.
- [Suite](evidence/rwkv4/suite.json): factual continuation expectations and existing
  `contains` rules, fixed before inference. Poor quality remains in the denominator.
- CPU resources: four CPUs, 3,072 MiB container limit, 1,024-token native context.
  Studio's manifest accurately says `weights_verified_before_launch: false`:
  PythonAdapter inventories names/sizes, while this preparation separately checked
  the download hash. Do not generalize recipe weight verification to custom adapters.

## Measured time and reproduction boundary

[Raw times](evidence/rwkv4/summary.json): **8.07 minutes** from creating the model
folder through the first complete evaluated run; **11.61 minutes** through the core
lifecycle stop. The separately recorded investigation clock through first evaluation
was **10.80 minutes**. Earlier repository review was not timed. Optional later controls
are outside the core lifecycle interval. These are maintainer timings, not measured
outside-user onboarding or a promise of setup speed.

The model and dependency image were not initially present; the Python base image and
Docker setup were cached. Download, dependency resolution/build, adapter/driver writing
and the first driver correction are included in the folder clock. Work overlapped;
do not sum download/build durations or call this cold-machine installation timing.

[Executed driver](evidence/rwkv4/run_trial.py.txt) uses the unmodified frozen checkout's
HTTP helper. It creates a project, registers the adapter, saves cases, explicitly
prepares/starts, evaluates, repeats and exercises failure/recovery. Source-mode execution
here is **not a new installed-binary acceptance run**. Snapshots have `.txt` suffixes to
preserve their exact bytes without treating forensic scripts as product modules.
They contain the recorded directory layout and refuse existing result paths: adapt
paths and use a new scratch workspace before reproducing. This is not a turnkey new
installer or an additional shipped recipe.

## Failures retained and next bounded investigation

- [First driver attempt](evidence/rwkv4/attempt-01-result.json) wrongly treated project
  creation's correct HTTP 201 as failure. No inference ran. The driver was corrected,
  with a fresh workspace; its original script/log/record remain.
- Optional concurrent controls found no active container during intentional
  crash/reopen intervals and sent no requests. Their scripts/logs and
  [not-executed note](evidence/rwkv4/runtime-controls-not-run.json) remain.
- The later separate explicit Studio launch recorded `server_load_failed`. Its
  helper failed before saving the response body; the actual operation log establishes
  that failure. **Do not assign a dependency, Docker or Furnace root cause from that
  label.** One [standalone load](evidence/rwkv4/direct-load.json) with the same image,
  adapter and model succeeded under non-root/read-only/offline limits. That is diagnostic
  information, not a successful rerun of the failed Studio control check.

Qualification remains blocked on capturing and explaining that load failure and then
running a predeclared repeat-start check. A useful post-release proposal is safe load
failure diagnostics retained before teardown: bounded/allowlisted error categories,
without arbitrary exception text, request bodies, credentials or unsafe tracebacks in
API/export records. First determine whether the adapter/dependency code needs fixing;
no Furnace patch has been established as necessary or made during this timebox.
Keep the frozen December 4 candidate unchanged. No GPU run, spending, deployment,
image publication, outside participant or human comprehension is claimed.

Later read-only Docker queries returned a daemon error and then timed out. The
[verification note](verification.md#later-local-host-health--unresolved-not-assigned-as-root-cause)
separates that host-health blocker from the unexplained earlier load failure and
from the trial's original cleanup observations. No fresh current cleanup claim.
