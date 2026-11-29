# Installed researcher-kit verification

Executed November 29, 2026 on the developer's Windows machine. This closes a
verification gap in the original download → model project → free-kit journey. The
application itself did not change. It is not independent human or model acceptance.

## Exact installed bytes

- Source: `3a4a5d8139942b3929a109a42c9322ca8302c5ca`, clean CI build.
- Installer: `Furnace-0.1.0-3a4a5d813994-windows-x64.exe`.
- SHA-256: `6a8e303fa90716759a5fea8f790cbd39c0b91a3e6b12df5ee2af603e58b0acc4`.
- [Original metadata](installer.json), [actual installation](install.json),
  [installed smoke](installed-smoke.json), [actual uninstall](uninstall.json).
- [CI artifact source run](https://github.com/dilipna/Furnace4LLM/actions/runs/46237409186).
  The QA installation used a fresh directory outside all checkouts. It and its exact
  per-user registration were removed afterward. Existing user data/caches were retained.

## What was missing and what actually ran

The existing [CI smoke for this same build](ci-smoke-before.json) exercised the guided
example and ZIP export. It did not execute the four researcher checks below. The
enhanced `scripts/smoke_installed.py`, already invoked by Windows CI, now does so.

| New installed check | Executed evidence |
| --- | --- |
| Bundled CLI kit export | Installed `runtime/python.exe -I -m furnace.cli starter` inspected synthetic metadata and wrote its real kit |
| Browser case round trip | Uploaded the generated JSONL, previewed it, explicitly saved it, read the persisted API case, downloaded the UI ZIP and compared its exported case |
| Project identity | Selected the second project, navigated to Model infrastructure, reloaded and returned to the same researcher workspace |
| No implicit execution | Case remained `not_run`, evaluations stayed absent, managed state stayed `not_configured`, no execution POST occurred, no artifact store was created and the synthetic code/marker checks passed |

The app child and bundled CLI had Git/Python/uv removed from PATH and deliberately
invalid `PYTHONHOME`/`PYTHONPATH`; isolated mode and installed module ownership were
checked. Browser automation and the controlling harness used developer tools. This
is an installed-runtime isolation check, not a clean Windows account/machine test.
Docker was unavailable on the app child's PATH. No fixture execution, server, model inference,
weight download, GPU experiment or arbitrary-architecture acceptance occurred.
The arithmetic case is authored example data, not a measured answer-quality result.

The final acceptance checker now requires these four installed-smoke observations.
Four negative controls reproduced that they were not enforced before the update;
afterward all **52 acceptance-checker tests passed**, retaining unfavorable model
scores in the authored positive fixture. The fixture's new booleans are explicitly
authored, not retroactively added to historical execution records. Ruff/format and
explicit Pyright passed. [Controls, source hashes and original artifact hashes](checks.json).

## Reproduce

Use an intentionally installed QA app and a new output directory. The setup and
original command are in [Windows operations](../../../operations/windows-download.md).

```powershell
.venv/Scripts/python.exe scripts/smoke_installed.py --app PATH_TO_QA_APP --out dist/new-installed-check/installed-smoke.json --screenshots dist/new-installed-check/screenshots
.venv/Scripts/python.exe -m pytest packages/furnace/tests/test_installed_acceptance.py -q
```

This is developer automation with synthetic files. The owner clean-account report,
interactive retention, human comprehension, integration and final same-byte real-model
dual acceptance remain open. The final rebuild must execute these checks again;
this build's records cannot be transferred to a new installer. No main merge,
ready-state change, publication or deployment occurred.

![Actual installed researcher workspace after case import and navigation](researcher-kit-round-trip.png)
