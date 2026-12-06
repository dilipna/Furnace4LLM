# Published-build rehearsal — December 3, 2026

Actual local execution through the retained installed app from the published frozen
`d3d683684e6c48be435c507be70efface5274523` installer. Installer SHA-256:
`cef2bfa185d4b6888b5a3f66b9662e20e7195e2861622f609851586e690514d2`.
The existing installation/receipt was reused; no new installation is claimed.

## Before: stale recorder navigation, no model started

The original recorder selected a project, then searched for the exact link `/model`.
The actual Studio link includes `?project=...` to preserve identity. Its locator timed
out before preparation or inference. [Failed record](before/record.json),
[original driver](before/driver.py.txt), [uncut failed take](before/failed-take.webm).
The script quit its private Studio process and released the lease. The failure is a
recorder defect, not evidence that the correct project-bound Studio link is broken.

## After: full actual local journey

The corrected recorder follows `#model-workspace-link` and asserts the selected project.
It refuses existing output directories and can require the expected installed source.
It starts with synthetic metadata inspection and a real starter-kit ZIP download, then
uses the reviewed pinned Qwen2.5-0.5B CPU recipe for actual inference. Metadata inspection
is not loading a model; the explicit recipe uses separately verified cached weights.

- [Full record](after/record.json): passed; quit and lease release true.
- [Actual starter kit](after/starter-kit.zip): exported before model execution.
- [Evaluated kit](after/evaluated-kit.zip): exported after completed/interrupted/restarted runs.
- Baseline: 11/12 declared rules pass, one fails. No scores or thresholds were changed.
- An observed running evaluation was interrupted by killing only its workspace/project/model
  container. The interrupted result contains an actual error and remains in history.
- Explicit health refresh/restart and another unchanged batch compare 12/12 identical outputs
  across different launch IDs. Equality is not correctness.
- Actual health/metrics/logs shown; explicit model stop; Studio quit and lease release.
- [Uncut video](after/studio-journey.webm), actual screenshots beside it, and
  [corrected driver](after/driver.py.txt). Event timestamps are observations, not edited timing promises.
- [Owner demo readiness](readiness.json): accepted installer/build, unchanged saved configuration,
  verified cached weights, Docker/resources/pinned images and no leftover demo resources.
- [Original acceptance consistency recheck](consistency-2026-12-03.txt): preserved November 30
  dual-journey records still match the published bytes. This check performs no new inference
  and never grants publication permission; the owner gave that permission separately.

The updated script is reproducible from the repository root, with the development environment
and a retained installed app plus Docker/cached assets available:

```powershell
uv run python scripts/record_installed_demo.py --app PATH_TO_INSTALLED_APP --expected-commit d3d683684e6c48be435c507be70efface5274523 --out NEW_OUTPUT_DIRECTORY
```

Do not use an existing output directory. Never replace a failed take or point this at another
person's app/workspace. The driver creates its own temporary workspace and model resources.
It deliberately interrupts that one model; this is not an unsupervised customer-machine test.

## Supplemental embedded notices

The older notice inventory listed one ensurepip wheel without opening it. A read-only ZIP
inspection now inventories that wheel's 438 entries and retains one license file plus its
vendored-version manifest: [inventory](embedded-notices/inventory.json),
[original selected text bytes](embedded-notices/notice-texts.zip). No archive/package/model
code was executed and no files were extracted into the installed app. This fills a file
inventory gap; it does not interpret redistribution obligations or establish legal approval.

## Boundaries

One existing Windows developer account with Linux Docker and cached model assets. No fresh
installer run, independent account/user, cold download, new GPU result, Granite repeat or
human comprehension test. Studio/installer code and bytes are unchanged. Owner demo workspace
configuration is unchanged. Model quality failures and both recorder takes remain visible.

[Artifact index](artifact-index.json) hashes the captured files. The index and this explanatory
README are outside that captured-file list. Original November 30 acceptance is untouched.
