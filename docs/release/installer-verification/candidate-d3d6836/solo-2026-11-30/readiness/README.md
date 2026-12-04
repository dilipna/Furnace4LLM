# Presentation-day prerequisite check

Run the local `Check-Demo-Ready.cmd` **before** opening the demo. The helper uses
the retained app's bundled interpreter. It does not start, stop, download, quarantine,
reset or delete models/images; it reads the project database in SQLite read-only mode
and briefly acquires the existing workspace lock. It never restarts Docker or changes
its settings. If the demo is already open, use that existing app; do not interrupt a
live session just to repeat this before-launch check.

The check verifies the selected installer size/hash, installed source identity,
exact saved CPU recipe/cases, full cached weight size/hash, Linux Docker resource
prerequisites, inspectable pinned images and no leftover resources for this demo.
It reports actionable blockers. This is **prerequisite readiness**, not new inference,
human comprehension, post-install tamper attestation or future availability.

## Actual evidence

- [Final helper run](presentation-readiness-current.json): ready; timestamp and actual
  Docker information retained. Earlier bootstrap/review reports remain alongside it.
- [Actual Windows CMD invocation](readiness-launcher.json): exit 0 and prerequisite
  checks pass. Its pause was answered through stdin by the test; no human click is claimed.
  The wrapper preserves the helper exit code.
- [Actual already-owned workspace refusal](presentation-readiness-busy.json): expected
  not-ready result, tested under an OS workspace lock; database bytes were checked unchanged.
  No model was started.
- Nine local unit tests pass: valid prerequisite fixtures, timeout, daemon error,
  Windows engine, insufficient memory, empty image inspection, leftover resources,
  changed cases and corrupted-file preservation. Fixture Docker replies are not actual
  Docker/inference evidence; the final helper/launcher runs above are actual.
- [Existing native GUI execution review](native-gui-evidence-review.json): read the
  exact frozen d3d6836 Windows workflow and confirmed its executed native launch,
  WM_CLOSE and lease-release result. This was log verification, **not a new local
  native-window execution**. The earlier installed browser/live-model rehearsal remains
  in the parent directory and was not repeated for this prerequisite-only change.

[Helper snapshot](check_ready.py.txt), [test snapshot](test_check_ready.py.txt),
[CMD snapshot](Check-Demo-Ready.cmd.txt), [local configuration](readiness-config.json),
[current owner sheet](START-HERE.txt), [captured file hashes](artifact-index.json).
Snapshots contain this machine's paths and are forensic text, not portable executable
instructions. The working launchers are in the owner's `Furnace-solo-demo-control`
folder. App/installer bytes, saved model configuration and thresholds did not change.
No main merge, external distribution, deployment, new model inference or spending.
