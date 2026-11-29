# Independent review: linked weights cleanup

November 29, 2026. The owner requested Codex/Claude collaboration. Claude Code used
the existing signed-in subscription to review supplied cleanup source with all tools
disabled. Codex independently reproduced the behavior and implemented/tested the fix.
Claude did not execute tests or an installer. Two broader review attempts timed out;
they are not counted as completed reviews. Local prompts/responses remain under the
task workspace's `outputs/claude-review-2026-11-29` directory.

## A finding that required correction, not blind acceptance

[Claude's original source review](claude-review.txt) claimed a junction on `blobs`
would cause deletion of the target. Actual Python 3.12/Windows execution **refuted
that exact claim**: the external target survived. But a junction on the parent
`artifacts` store redirected cleanup into its target and deleted a disposable nested
weight file. That is a real mismatch with optional uninstall's promise to retain
external stores. [Actual before-fix probe](before-probe.json); only the absolute
task-directory prefix was replaced with `DISPOSABLE_TASK_FIXTURE` for portability.

| Actual disposable Windows probe before the fix | Target file retained |
| --- | --- |
| Junction on `artifacts/blobs` | Yes |
| Junction on `artifacts` | No |

All targets were inside a dedicated task fixture. Docker operations were scripted;
no real containers, model caches, user workspaces or inference were involved.

## Correction and verification

Cleanup now refuses symlinks/junctions on the selected artifact store and its three
known subdirectories before Docker actions. The CLI reports refusal with exit 1;
optional uninstall propagates the failure instead of deleting external weights.
An ordinary explicitly selected real directory can still be cleaned. This is a
preflight guard, not protection against a hostile host changing paths concurrently.

Four actual-junction regressions failed before the fix. Afterward **26 cleanup and
uninstall tests passed**, including the four linked locations, retained file bytes,
CLI refusal and an unlinked-store control that still removes only selected parts.
The first sandbox test run could not create junctions; it was not a product failure.
The subsequent permitted OS runs created actual junctions. Ruff/format and explicit
Pyright passed. [Executed controls and source hashes](checks.json).

[Claude's source-only recheck](claude-recheck.txt) is retained separately from Codex's
execution. Automated agreement is not independent user acceptance.

```powershell
.venv/Scripts/python.exe -m pytest packages/furnace/tests/test_serving_cleanup.py apps/api/tests/test_desktop_cleanup.py -q
```

The change must be included in the final source rebuild. No installer was replaced,
no main merge occurred and no publication was authorized. Clean-account/pilot and
final same-byte dual acceptance remain open.
