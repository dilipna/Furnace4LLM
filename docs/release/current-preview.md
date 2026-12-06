# Furnace preview and release evidence

## December 6, 2026 — qualified replacement

Use the [download website](https://furnace-studio.pages.dev/start) and
[GitHub releases](https://github.com/dilipna/Furnace4LLM/releases) for current
publication status. Qualification is not itself publication approval. The dated
December 3 publication snapshot below remains historical evidence.

| Candidate identity | Value |
| --- | --- |
| Installer source | `74c2e961777da412c609c0ad6ea34a815d944120` |
| File | `Furnace-0.1.0-74c2e961777d-windows-x64.exe` |
| Size | 33,568,511 bytes |
| SHA-256 | `fc3554cd20a3b72f8f4d1cce0033af9089c2261663ed9a071ef15d6979902ee7` |
| Intended release tag | `v0.1.0-preview.74c2e96` |

The [cleanup correction](managed-cleanup-state.md) keeps uncertain removal in
`unknown`, blocking reconfiguration and retry until cleanup is confirmed.
[PR #25](https://github.com/dilipna/Furnace4LLM/pull/25) passed all five exact-head
hosted checks and was integrated without changing its source tree.

The exact CI-built installer was actually used to update the idle, existing demo
installation with its workspaces preserved. Fresh test workspaces on Windows 11
and Docker Desktop 29.6.1 used cached, reverified model assets and CPU execution:

| Installed journey | Observed result |
| --- | --- |
| Researcher kit / Studio browser | CLI export, import, save, round trip, model handoff and quit passed |
| Qwen2.5 0.5B CPU | Operational checks passed; 11/12 rules; 12/12 outputs identical across restart |
| Granite 4.0 H 350M CPU | Operational checks passed; 7/12 rules; 12/12 outputs identical across restart |
| Qwen2.5 1.5B document suite | All 42 cases executed; 37 rule passes and five failures retained |
| Document browser | Four task rules, extraction, receipts, protection, clear/reload, stopped-model refusal and quit passed |

The final checker returned `machine_evidence_consistent` for this full hash,
without claiming human acceptance or granting publication authority. A notice
inventory recorded 53 distributions and 80 notice files, not legal approval. Its
first harness attempt used metadata from a directory without the sibling installer;
the resulting path error is retained alongside the successful corrected invocation.
Model scores were not adjusted to make the release pass.

Local release checks passed 127 targeted Python tests, 24 JavaScript tests, Ruff,
Pyright and both import-boundary contracts. The website-only historical-recording
clarification passed lint, static build and headless verification of 15 routes,
25 internal links, navigation, mobile layout, playback, seeking and original media
hashes. It does not change or requalify installer bytes. The acceptance packet is
prepared as a separate release asset; source identity and build-time metadata stay
unchanged.

This remains an unsigned Windows developer preview, with no new GPU qualification,
independent consumer-account installation, human-comprehension result, signing,
automatic updates, billing or operated cloud service. The proposed paid service
remains Coming later. Genuine earlier recordings keep their original version and
do not establish acceptance of a newer installer.

## December 3, 2026 — historical publication snapshot

Status checked December 3, 2026. The product is the free researcher infrastructure kit
and local Studio. The document assistant is an example application. The proposed
$20/month Furnace-operated service is coming later; there are no accounts, billing
or internet-facing model servers in this release.

## Download and try

- [Public website](https://furnace-studio.pages.dev) — black-and-blue, recorded-only introduction.
- [Windows developer prerelease](https://github.com/dilipna/Furnace4LLM/releases/tag/v0.1.0-preview.d3d6836) — unsigned, no developer tools required for the installed app.
- [Setup and requirements](../operations/windows-download.md) — Docker with Linux containers is required for managed model execution, not project inspection or kit export.
- [Live demonstration sheet](../operations/solo-live-demo.md).

The owner separately approved public distribution of these exact bytes on December 2:

| Identity | Value |
| --- | --- |
| Installer source | `d3d683684e6c48be435c507be70efface5274523` |
| File | `Furnace-0.1.0-d3d683684e6c-windows-x64.exe` |
| Size | 33,561,383 bytes |
| SHA-256 | `cef2bfa185d4b6888b5a3f66b9662e20e7195e2861622f609851586e690514d2` |
| Verified website source snapshot | `a2af31283a056e7f69346d5abd5258ebbe3344a1` |
| Snapshot deployment | [50dc8c67](https://50dc8c67.furnace-studio.pages.dev) |

The website identity above is a dated verification snapshot; later website revisions
are tracked in [PR #23](https://github.com/dilipna/Furnace4LLM/pull/23) independently of
the frozen installer. [Machine-readable publication identity](published-preview.json). The installer and
website have different source commits. Website/documentation changes do not replace
or revalidate the frozen installer. Its build metadata's original `published: false`
records build-time state; the GitHub prerelease records subsequent publication.

## What was executed

One actual installation of the exact frozen bytes completed both technical journeys
on November 30, on one Windows 11/Docker Desktop developer account with cached assets:

| Journey | Rule outcome | Boundary |
| --- | --- | --- |
| Starter kit | CLI/UI import, save and re-export checks passed | Metadata inspection, not architecture certification |
| Studio Qwen2.5-0.5B CPU | 11/12; 12/12 outputs equal across relaunch | One wrong answer retained |
| Studio Granite-4.0-H-350M CPU | 7/12; 12/12 outputs equal across relaunch | Five wrong answers retained |
| Document example Qwen2.5-1.5B CPU | 38/42; four failures retained | Declared rules, not general semantic quality |

[Raw frozen acceptance and limits](installer-verification/candidate-d3d6836/README.md).
The website's original 47.8-second recording is retained historical execution from source `3d8a93d`,
with cached assets. It does not film installation and is not footage of every later
checkout. GPU trials retain their own historical source and hardware identities.

Website source a2af312 passed all five hosted checks: [Python/web/image](https://github.com/dilipna/Furnace4LLM/actions/runs/47017314419),
[Windows](https://github.com/dilipna/Furnace4LLM/actions/runs/47017314393),
[saved evidence](https://github.com/dilipna/Furnace4LLM/actions/runs/47017314418).
Hosted Windows Lighthouse measured 96 performance / 100 accessibility / 100 SEO.
An actual live website click downloaded the installer and matched its SHA-256;
that check did not execute another installation or establish independent-user success.
[Website review and public verification](https://github.com/dilipna/Furnace4LLM/pull/23).

## Remaining confidence and review work

Independent clean-account installation, human comprehension, interactive retention,
actual iPhone/Safari behavior and legal review remain unverified. These are not
invented failures or results that automation can fill in. The owner's revised gate
accepts automated installed QA for technical integration; independent participation
is not a newly added prerequisite for the solo December 4 demonstration.

Evidence PR #22 and website PR #23 remain drafts for review. Main merges require owner
approval. Keep the current installer frozen; a replacement binary repeats both installed
journeys. Retain historical 9598d6d results and unfavorable model/website measurements.

A [December 3 rehearsal](installer-verification/candidate-d3d6836/rehearsal-2026-12-03/README.md)
reused the exact installed frozen build with a fresh workspace: actual kit export, Qwen CPU
inference/evaluation, monitoring, deliberate interruption, restart comparison, evidence export
and stop/quit. The older recorder first failed before inference because it ignored the
project query parameter; that failure and corrected driver are retained. The successful run
still has 11/12 rules passing and 12/12 restart output equality. This is not independent
installation evidence. A supplemental inventory reads the one embedded pip wheel without
executing it; it does not grant legal approval.
