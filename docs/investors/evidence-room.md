# Evidence room — scope before totals

[Provenance](provenance.json) binds copied bytes to original paths, exact commits and
SHA-256. This docs-only branch retains evidence without changing product code.
Historical snapshots come from `git show COMMIT:PATH`; the new external adapter
trial was committed separately before being referenced. Local attributes preserve
original bytes so a fresh checkout keeps their hashes. The new trial is distinct
from historical installed/GPU records below.
[Numerical registry](claims.json), [primary excerpts](sources.json).

| Raw evidence | Observed | Not established |
| --- | --- | --- |
| [Qwen installed CPU](evidence/qwen-cpu.json) | Quality 11/12; equality 12/12 across relaunch; crash/interruption/recovery, metrics/export/cleanup | Fresh downloads, clean account, general support or adoption |
| [Granite installed CPU](evidence/granite-cpu.json) | Quality 7/12; equality 12/12; hybrid via llama.cpp; same lifecycle | Arbitrary PythonAdapter proof or perfect quality |
| [Older installed document GPU](evidence/installed-document.json) | 31/36 rules; attack failure retained | Final candidate acceptance or solved injection |
| [Later source document GPU](evidence/qwen3-gpu.json) | Raw 40/42; failures retained | Same suite/build as previous row, or installed acceptance |

Keep the raw GPU score even though later scorer corrections can score the same
outputs differently. Rescoring is not new inference. Hardware, source-dirty status,
recipe revisions and hashes stay in raw files; quote no mixed-trial speedup.
Reproducibility uses actual identical/compared fields, quality uses passed/failed.
The checker resolves those fields, not just the overall label. No outside-user onboarding minutes have been measured. [Maintainer timing and its limits](adapter-proof.md) are separate.

## Editing rules

Deck/memo numbers use Markdown links with a `claim:ID` title matching claims.json.
Each points to a raw JSON value, primary excerpt, proposal or recomputed assumption
projection. Unregistered numerical text is rejected; slide positions are structural.
All investor-authored Markdown links are checked. Historical source-text byte copies
use their original provenance URL for relative-link context.

The November NeurIPS HTTP fetch returned a bot challenge although the browser
research tool displayed the article. The December refresh captured the actual
article; the original failure remains in [verification history](verification.md).
Online checks must report each execution separately. A manual
read is not successful automated fetching. The validator guards editing errors;
semantic accuracy and honest generalization still need human review.

Historical document snapshots use `.txt` so their original relative references are
literal source text, not broken rendered navigation in this room. Open their original
GitHub provenance URLs for navigation in the original repository context.

## New maintainer custom-model trial

[RWKV raw trial](evidence/rwkv4/result.json), [later failed launch](evidence/rwkv4/runtime-controls.json),
[diagnostic](evidence/rwkv4/direct-load.json) and [full interpretation](adapter-proof.md).
Native recurrent-model lifecycle/repeat/restart worked; the later unexplained load
failure prevents calling the integration qualified. No customer participated.
The original release is separately frozen and machine-accepted at main d3d6836:
[exact installer evidence](https://github.com/dilipna/Furnace4LLM/blob/fb1d1536a0de98b8c6aedc8b09259013842dc0da/docs/release/installer-verification/candidate-d3d6836/README.md).
That document-only evidence draft does not replace the selected binary. Historical
trials above retain their original provenance, scores and limits.
