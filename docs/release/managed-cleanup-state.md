# Preserve uncertainty when failed-server cleanup fails

December 5, 2026. A focused review of the researcher demo journey found that
`ManagedService.start()` and `refresh()` suppressed cleanup errors after a failed
startup or detected server failure. They saved `failed` even when owned resources
could remain. Selection changes, preparation and retry are permitted in `failed`,
so this bypassed the existing `unknown` cleanup gate. Application shutdown also
retries `unknown` launches, rather than ordinary `failed` launches.

Both paths now preserve `unknown` if removal cannot be confirmed. The current
reason records the cleanup category; failure details and the operations log also
retain the original start/server category. Exports carry the same state. Existing
selection/Prepare/Start gates and Studio's cleanup warning apply without new UI,
dependencies or permissions. A successful Stop clears the gate; a failed Stop
does not. Confirmed cleanup still produces ordinary `failed` and explicit retry.

## Reproduction and acceptance

The regression runs the real Studio API and real loopback HTTP adapter host with
a supervisor double. It deliberately refuses resource removal, independently
confirms that the owned resource and HTTP listener survive, and checks:

- Startup timeout and detected-server-failure paths, each with Docker-unavailable
  and ownership-mismatch errors.
- `unknown`, both error categories in saved state/logs and exported kit, and no
  launch key in the export.
- Selection changes, Prepare, Start and evaluation refused; the project record is
  unchanged by refused actions and no additional server is launched.
- A second unsuccessful Stop preserves uncertainty. Confirmed Stop actually
  removes the double's resource and key, then permits configuration again.

Before the product fix, all four cases failed: Studio returned `failed` while the
owned listener still replied. After the fix all four passed. Existing successful
cleanup and restart controls remain in the managed-server tests.
[Recorded commands and outcomes](managed-cleanup-verification.json).

Local Ruff/format, explicit-interpreter Pyright, import contracts and the Studio
state tests passed. The full Windows suite is **incomplete**, not green: Docker's
Linux-engine named pipe disappeared during the run and pytest reported errors and
failures. The owned test process was stopped. The precise causes of individual
failures and the host interruption were not established. The disposable database
was removed when Docker became reachable; a subsequent read-only check found no
managed test resources and all original running container IDs present again.
No other project's resources or Docker settings were changed. Fresh hosted Ubuntu
checks are reported separately on the PR's exact head.

From a source checkout with the documented development prerequisites:

```sh
uv sync --frozen
uv run pytest apps/api/tests/test_studio_managed.py -q -k failed_launch_cleanup
uv run pytest apps/api/tests/test_studio_managed.py apps/api/tests/test_studio_model.py apps/api/tests/test_studio_shutdown.py packages/furnace/tests/test_serving_cleanup.py -q
```

The focused reproduction does not require Docker, model weights or inference.
The full repository suite additionally needs PostgreSQL and Docker; hosted Ubuntu
CI is the release's Linux gate. Local Windows results are separate from Linux CI.
The API failure injection is not a deliberately interrupted real Docker daemon,
new GPU inference or proof that the separate mixed RWKV load failure is resolved.
The accepted published installer remains frozen and does not contain this change.
No release, deployment or main merge is authorized by this verification record.
