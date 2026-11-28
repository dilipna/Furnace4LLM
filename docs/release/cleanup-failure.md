# Cleanup failure must preserve weights and report failure

November 28, 2026. Review of the researcher recovery/retention journey found that
`furnace studio-cleanup --yes --artifacts ...` caught a Docker inspection or resource
removal error, then continued into weight deletion. Its CLI also returned exit 0 for
that error and for a pinned image that could not be removed. That could discard
downloaded weights during a Docker outage and mislead a user or script about success.

The correction returns immediately after unconfirmed Docker cleanup, before the
artifact/image steps. The CLI retains its JSON report and returns exit 1 for the
reported Docker error or `in_use_or_failed` image status. This is not transactional:
containers or images removed before an error are not recreated. Ownership rules,
dry-run defaults, model recipes and evaluation acceptance are unchanged.

## Executed before and after

The [recorded regression summary](cleanup-failure-controls.json) was generated from
the actual local pytest XML reports. Four cases created disposable files and injected
an inspection/removal failure, with and without image cleanup. Before the fix, the
files were deleted. They now remain byte-for-byte intact, and image inspection is
not attempted. Two CLI tests cover failed dry-run/execution status; another covers
failed image removal. A successful cleanup control continues to return exit 0.

The initial eight-case selection had **seven failures and one passing success
control** before the fix. Afterward **21 cleanup/uninstall tests passed**, including
a separate actual CLI subprocess with an empty PATH: Docker was unavailable, the
process returned exit 1 with `docker_unavailable`, and its disposable weights remained.
There was no Docker contact, container manipulation, real-cache deletion or inference.
The mocked Docker failures establish program behavior, not a newly executed real
Docker outage. Existing server-cleanup tests remain unchanged.

```powershell
.venv/Scripts/python.exe -m pytest packages/furnace/tests/test_serving_cleanup.py apps/api/tests/test_desktop_cleanup.py -q
```

This product-code correction must be in the final integrated source before rebuilding
the installer. The provisional 9598d6d pilot binary is unchanged and does not contain
it. Final same-byte acceptance, independent installation and interactive keep/delete
observations remain required. Nothing here authorizes a merge or publication.
