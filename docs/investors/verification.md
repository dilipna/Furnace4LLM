# Verification history

## December 5 integration review

Main after PR #24 was brought into this branch with a normal, conflict-free merge;
the child-only diff remains under `docs/investors/`. The published unsigned preview
is unchanged. Release-status wording now distinguishes its completed technical
acceptance from the independent-user and human-comprehension gates still open.

The first fresh online check failed because Modal's live T4 price no longer matched
the November excerpt. The cited input and dependent GPU arithmetic were corrected;
the proposed subscription price and assumptions were not changed. The old source
records, new compressed response bytes and retrieval hashes are retained separately.
The checker now verifies those captured response hashes and their actual excerpts.

After correction, offline and live URL/excerpt checks passed. All eleven verifier
tests passed, including new rejection tests for a wrong captured-response hash and
an invented captured excerpt. Ruff check/format, explicit Pyright and whitespace
checks passed. [Dated execution receipt](verification-2026-12-05.json) records commands,
outcomes and verifier/input hashes. This is current citation verification, not new
inference or proof of investor demand. The original bot-challenge failure below
and the mixed RWKV trial remain unchanged.

Hosted checks are reported on the PR and merge commit separately; the dedicated
investor checker is run explicitly and is not automatically discovered by pytest.
No product code, installer, website, infrastructure or evaluation threshold changed.
No outreach, submission, spending, release or deployment occurred in this review.

## November 27, 2026

## Actual local checks

- `python docs/investors/check_evidence.py`: passed offline byte hashes, raw JSON
  pointers, headline calculations, deck/memo numbers and investor-authored local links.
- `python docs/investors/test_check_evidence.py`: nine tests passed. Mutations include
  changed raw bytes/value, uncited number, false displayed value, wrong evidence target,
  broken file/anchor, wrong calculation, cyclic inputs and unsourced external value.
- Ruff check and format check on `docs/investors`: passed with the repository's Ruff.
- Explicit Pyright check of the new verifier and regression script: zero errors.
  The first explicit check found two optional-match typing gaps; explicit rejection
  branches resolved them before this result. Product type-check scope is unchanged.
- `git diff --check`: passed before commit.
- Offline checker and nine tests passed again from a fresh `git archive` of committed
  files, confirming copied byte hashes survive extraction without local workspace state.

## Live-source verification — incomplete, retained failure

`python docs/investors/check_evidence.py --online` exited 1. The NeurIPS program-chair
article returns HTTP 200 bot-challenge content to local urllib. The checker rejected
that response, then could not validate its live excerpt. All other attempted primary
source/provenance URLs and source excerpts completed without a reported failure.
The browser research tool separately displayed the NeurIPS article and its quoted
paper count. That manual read does not turn the automated failure into a pass.
The source registry records this retrieval-method distinction. Do not weaken or
skip this check to claim fully verified live citations. Recheck before external sharing.

## Original November 27 scope

No Furnace product code, dependency, CI threshold, release artifact or app interface
changed. No new model inference, outside-adapter proof, demand measurement or human
session was executed for this investor branch. Its new verifier/tests are run explicitly;
the repository's existing pytest testpaths do not automatically discover them.
There is no claim that adding this directory adds a hosted CI gate. The PR's ordinary
hosted checks will be reported separately after it is opened.

The initial costing draft failed arithmetic validation and was corrected: allocated
control plane approximately $5.03/month, hypothetical shared allocation approximately
$0.50/user/month before support. This is still an assumption-based estimate.

## November 30 — separate real adapter experiment

The earlier no-inference scope above describes November 27 only. The frozen main
installer is now machine-accepted; its bytes were not changed by this work. A separate
CPU-only RWKV adapter trial ran through the exact frozen source's real Studio API and
Docker. Raw cases, outputs, repeat/restart hashes, interrupted states, export and
cleanup are retained. A later explicit Studio load failed; its operation log and a
subsequent successful standalone dependency load are retained without assigning cause.
[Result, times and scope](adapter-proof.md). This is neither new GPU evidence nor
installed-binary acceptance nor an outside-user result. No Furnace code changed.

The offline checker passed after the update; all nine regression tests passed.
Ruff check/format and Git whitespace checks passed. Raw lifecycle output hashes,
interruption, recovery, cleanup and the retained later failed launch were checked
directly. Every new raw artifact is pinned to its first evidence commit in provenance.
Fresh hosted checks on the updated draft are separate from frozen-binary acceptance.
The earlier online-source bot-challenge failure remains unresolved; offline passes
and model execution do not establish current live-link verification.

### Draft synchronization after inspecting a hosted failure

The updated draft's [Windows run](https://github.com/dilipna/Furnace4LLM/actions/runs/46373792555)
failed before compilation: `scripts/install_compiler.ps1` was absent from the old
draft head, while the current workflow invoked it. The failed log was inspected.
Frozen main already contains the script. A normal merge of unchanged main d3d6836
into this draft (`31f0bf4d13b55d585e537aaf43620c2f301a65c9`) resolved that branch synchronization gap without
rewriting history, editing CI or changing main. The resulting child-only diff is
entirely under `docs/investors/`; fresh checks target the synchronized head.
The failed run remains evidence; it was not assigned to flaky infrastructure or
rerun unchanged until green. Any preview binary built by this draft's CI is not
the accepted frozen d3d6836 installer and is not selected for release.

### Later local host health — unresolved, not assigned as root cause

After the completed trial and separate load diagnostic, a read-only
`docker ps --filter ancestor=furnace-researcher-rwkv4:experiment` query returned
Docker Desktop Linux engine HTTP 500. Subsequent `subprocess.run(..., timeout=30)`
queries each timed out: all containers with `furnace.managed.workspace` labels,
containers using the experiment image, and networks with that workspace label.
No Docker Desktop restart, settings change or further model trial was performed.

The earlier lifecycle/control records reported empty scoped resources and the
standalone `docker run --rm` load exited successfully. These later host queries
do **not** freshly verify current cleanup. There is no evidence establishing that
the later daemon problem caused the earlier `server_load_failed`; keep both
uncertainties. Restore/observe host health before any further local qualification.
The frozen source and original EXE hash were rechecked unchanged; hosted CI is
independent of this local Docker state.
