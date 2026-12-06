# Solo live-demo rehearsal — November 30, 2026

The owner clarified the deadline deliverable is a solo live demonstration, not
participant recruitment or public release. The accepted d3d6836 EXE was hash-checked
and installed into a dedicated local demo path. Its app and Qwen workspace are retained
for owner use; no model is left running. The original frozen acceptance stays unchanged.

- [Install receipt](install.json): same EXE SHA-256 as the accepted candidate.
- [Full Qwen installed lifecycle](qwen-cpu.json): all operational checks pass;
  11/12 quality rules pass, one fails; repeat and relaunch each match 12/12 outputs.
  The existing validator differs only in paths and retaining the demo workspace.
- [Actual scoped crash-control rehearsal](crash-control-02.json): killed only the
  owned model during an observed running evaluation; actual interrupted/error state;
  failed-server observation, explicit restart and 12/12 output comparison. Export/stop.
- [Actual installed browser rehearsal](browser-final/browser.json): all nine checks
  pass — UI start, real prediction, 12-case evaluation, health/logs, export download,
  stop, reload without implicit start, no browser errors, quit/lease release.
- [Fresh host/cleanup check](final-readiness.json): Docker queries exit 0; no managed
  containers/networks remain. Docker settings were not changed. Source is still clean
  d3d6836 and installer SHA-256 remains cef2bfa185d4b6888b5a3f66b9662e20e7195e2861622f609851586e690514d2.
- Crash helper: six local safety tests passed (owned model, no target, multiple targets,
  wrong ownership, stopped container and daemon error). Its real kill path is exercised
  by the control rehearsal above; it is a local aid, not shipped Furnace product code.

[Live model screenshot](browser-final/live-model-browser.png),
[stopped/reloaded screenshot](browser-final/stopped-model-browser.png),
[historical owner start sheet](control-snapshots/START-HERE.txt),
[portable narrative](../../../../operations/solo-live-demo.md).
Snapshots retain the machine's paths; `.py.txt`/`.cmd.txt` files are forensic text,
not portable commands to execute blindly. The actual launchers are in the owner's
local `Furnace-solo-demo-control` folder. Hashes are in [artifact-index.json](artifact-index.json).
No installer or model weights are copied into this record directory.

## Retained harness failures

[First crash-control record](crash-control.json) attempted restart before observing
managed server failure and received `managed_server_already_running`; its driver
then incorrectly assumed a successful response. The model interruption itself was
recorded correctly. The corrected external driver observes failed state before
restart, as the live sheet now specifies. No Furnace code change.

[First browser record](browser.json) has all nine measured checks true but summary
`completed: false`: its external harness incorrectly expected eight keys. The
corrected driver checks the exact nine required keys and wrote a new successful
run in `browser-final/`. Original records, scripts, logs and screenshots remain.
These were concrete harness corrections, not changes to model scores or thresholds.

## Scope

Real CPU inference through the installed app on the same developer account with
cached assets. Automated browser actions do not establish human comprehension.
This rehearsal repeats Qwen, not Granite or the 42-case document trial; their
original same-byte acceptance is separate. RWKV remains experimental with its
previous mixed result and is not the selected demo model. Later Docker recovery
and this successful rehearsal do not establish the cause of its earlier load failure.
Nothing was published, deployed, merged to main or billed.

## Presentation-day readiness finish

[Current one-click prerequisite check, owner sheet and actual verification](readiness/README.md).
The earlier snapshots and model results above stay unchanged.
