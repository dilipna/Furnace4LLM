# Frozen local MVP — executed installed acceptance

November 30, 2026. Researcher infrastructure is the product; documents is an example
workload. Both journeys ran from **one actual installation of the same frozen file**.
The checker reports `machine_evidence_consistent`. Human acceptance and publication
are not authorized by this result.

## Exact bytes

- Source: `d3d683684e6c48be435c507be70efface5274523` (main after #18 → #19 → #20 → #15 → #16).
- File: `Furnace-0.1.0-d3d683684e6c-windows-x64.exe`, 33,561,383 bytes, unsigned.
- SHA-256: `cef2bfa185d4b6888b5a3f66b9662e20e7195e2861622f609851586e690514d2`.
- [Ubuntu Python/web/API image](https://github.com/dilipna/Furnace4LLM/actions/runs/46310203019),
  [saved evidence](https://github.com/dilipna/Furnace4LLM/actions/runs/46310203048),
  [Windows build/checks](https://github.com/dilipna/Furnace4LLM/actions/runs/46310279776): successful on this source.
- Windows artifact ID `15330195354`; downloaded artifact archive SHA-256
  `64aac96fc5a9bf05b7460e9d3b1d4683dfa6362ea9c9d7f8014a6c56449eae95`.

[freeze.json](freeze.json) is the original pre-execution declaration: its
“not yet executed” field describes that moment. [installer.json](installer.json),
[install.json](install.json) and [execution-status.json](execution-status.json)
record the build, actual installation and subsequent execution. Both installation
references in [inputs.json](inputs.json) intentionally use the same receipt.
No binary is committed here. A later documentation build does not replace these bytes.

## Measured results

| Journey | Execution evidence | Quality, with failures retained |
| --- | --- | --- |
| Installed starter kit | [Smoke](installed-smoke.json): CLI export, browser import/save/re-export, identity/navigation/reload, bundled runtime, quit | Metadata/fixture checks do not establish model compatibility |
| Qwen2.5-0.5B CPU | [Raw record](qwen-cpu.json): serving, isolation checks, evaluation, injected crash/restart, Studio recovery, export/stop | 11/12 rule passes; 1 failure; 12/12 repeat/relaunch output equality |
| Granite-4.0-H-350M CPU | [Raw record](granite-cpu.json): same installed lifecycle | 7/12 rule passes; 5 failures; 12/12 repeat/relaunch output equality |
| Qwen2.5-1.5B document CPU | [Raw record](everyday-cpu.json), [exact installed suite](suite.json): 42/42 operationally complete | 38 pass, 4 fail, 0 unscored; 8/8 fixed injection cases pass |
| Actual document UI | [Browser record](browser/record.json): real PDF extraction, summary, deadline, missing information, set-aside warning, receipt, clear/reload/stop | All four existing task rules pass; stopped request refused before inference without restart |
| Installed distribution notices | [Inventory](notices/inventory.json), [collected text](notices/notice-texts.zip) | 53 distributions, 80 loose notice files, 1 unexpanded embedded archive; **not legal approval** |
| Cleanup | [Uninstall](uninstall.json), [resource check](resource-check.json) | QA application/registration removed; no managed model containers/networks remain; shared assets retained |

The four document failures are **Simplify wording**, **Bank account suffix**,
**Form deadline reference**, and **Long Q&A: Form deadline reference**. Outputs and
scoring reasons remain in the raw record. Rules, thresholds and the denominator
were unchanged. Equality after restart is reproducibility, not correctness.
The historical 9598d6d trial's 37/42 remains in its own directory; this new 38/42
run is not a controlled improvement experiment. Phase durations in the execution
log include setup/lifecycle overhead and are not model TTFT or benchmarks.

## Inspect or reproduce

[run_acceptance.py.txt](run_acceptance.py.txt) preserves the orchestration used from the
frozen checkout. It contains that machine's paths and refuses existing output
files; review and choose fresh test paths before executing it. Installed model
validators used the bundled interpreter with `-I`; the browser driver used the
locked checkout environment. It is a record of execution, not a portable installer.
The copied records, logs, screenshots, synthetic PDF, suite and notices retain their
original bytes. [artifact-index.json](artifact-index.json) hashes the captured
files; `.gitattributes` prevents checkout newline conversion. README and the index
itself are deliberately outside that captured-file list.

With the original EXE available locally, from the repository root:

```powershell
.venv/Scripts/python.exe scripts/check_installed_acceptance.py --metadata docs/release/installer-verification/candidate-d3d6836/installer.json --installer PATH_TO_ORIGINAL_EXE --records docs/release/installer-verification/candidate-d3d6836/inputs.json --expected-commit d3d683684e6c48be435c507be70efface5274523
```

This was rerun against the copied evidence and original EXE successfully;
[record-consistency.log](record-consistency.log) preserves the original result.
The checker validates consistency, not authorship or cryptographic attestation.
A replacement installer must repeat both journeys even at the same source commit.
See [acceptance procedure](../../final-acceptance.md) for the failure conditions.

Actual screenshots: [answer/receipt](browser/summary.png),
[set-aside before inference](browser/set-aside.png),
[injection warning/receipt](browser/injection.png), [stopped model](browser/stopped-model.png).
Screenshots are automated observations, not human comprehension evidence.

## Boundaries and remaining gates

- One Windows developer account with Docker Desktop's Linux daemon and shared
  pinned cached weights/images. Preparation reverified weights; this was not a
  clean consumer account, cold download, another machine or a new GPU run.
- No human feedback was supplied. SmartScreen, interactive retention choices,
  consumer prerequisites and usability remain unverified. Do not fill pilot forms
  from browser automation.
- The observed container controls are scoped to these launches. Host administrators,
  Docker access, adapter/dependency trust and model mistakes remain boundaries.
  Fixed injection cases are not proof against arbitrary prompt injection.
- Notice collection lists embedded archives without expanding them. Distribution
  terms and unsigned-preview disclosure still require review; no legal clearance.
- No release, deployment, paid service or publication occurred. The $20/month
  operated service remains a proposal. Publishing needs a separate owner message
  naming the exact installer SHA-256 above.

## Prepared private handoff (not sent)

A local ZIP containing the exact EXE, metadata/hash list, root license, collected
notices, machine summary, synthetic document and blank feedback form was prepared.
All members were read back and compared; the nested EXE still has the frozen hash.
[Packet verification](handoff/verification.json), [start here](handoff/START-HERE.txt),
[blank feedback](handoff/optional-feedback.txt). The binary/ZIP is not in this PR
and has not been uploaded, sent or published. This packet replaces no historical
pilot artifact; owner distribution remains a separate action.

## Later solo live-demo preparation

[November 30 fresh installed Qwen/browser/control rehearsal](solo-2026-11-30/README.md).
This retains a dedicated app/workspace for the owner and does not replace or rescore
the original dual-journey acceptance above.
