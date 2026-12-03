# Local MVP delivery — deadline December 4, 2026

Owner-confirmed scope: **local MVP and private demonstration by Friday, December 4,
2026, end of day (America/New_York)**. Furnace remains a researcher infrastructure
platform with the free kit and Studio; documents is an example application. Both
journeys require installed acceptance. Keep the theme. The $20/month
plan is **Coming later**, with [hosted-service-design.md](hosted-service-design.md)
as its proposal. No public subscription, billing, accounts or internet-facing model service
is included in this deadline.

On November 29 Dilip approved the revised integration gate: documented automated
installed QA, passing exact-head checks and review for correctness blockers replace
his personal clean-account report as a condition for merging. Independent consumer-machine
testing and human comprehension remain unverified. [Authorization and integration record](integration-2026-11-29.md).
That separate exact-hash publication approval was supplied on December 2. The frozen
Windows prerelease and recorded-only website are now public; see [current preview](current-preview.md).

## Owner clarification — solo live demonstration

On November 30 the owner clarified that he is working solo and the deadline's only
deliverable is a live demonstration. Use the [solo live-demo sheet](../operations/solo-live-demo.md).
Independent participant installation, comprehension interviews and customer traction
remain unverified later validation; they are not prerequisites for this private demo.
No public distribution, subscription or operated service is added by this decision.

## Frozen final-source candidate — machine acceptance complete

All five approved integration PRs are merged. Main is
`d3d683684e6c48be435c507be70efface5274523`; Ubuntu, saved evidence and Windows
checks passed on that exact source. The unsigned installer SHA-256 is
`cef2bfa185d4b6888b5a3f66b9662e20e7195e2861622f609851586e690514d2`.

One actual installation of those bytes passed both technical journeys on November 30:
starter-kit round trip, Studio Qwen/Granite CPU lifecycle/crash recovery and the real
CPU document suite/browser journey. Quality failures remain: Qwen 11/12, Granite 7/12,
documents 38/42. Both Studio models repeated 12/12 outputs after relaunch.
[Raw records, screenshots, exact workflow links, reproduction and limitations](installer-verification/candidate-d3d6836/README.md).
The result is `machine_evidence_consistent`, **not human acceptance or publication approval**.
No new GPU, cold download or independent-account result is claimed.

### Historical provisional preview

The earlier unsigned 9598d6d preview and its 37/42 document trial remain unchanged:
[Studio evidence](installer-verification/candidate-9598d6d/README.md),
[document evidence](installer-verification/candidate-9598d6d/document-2026-11-28/README.md).
They do not substitute for the final-source evidence above. The original pilot ZIP
also remains historical; never relabel its bytes as this frozen candidate.

## Current publication and remaining confidence work

[Published installer, public website, exact identities and current limits](current-preview.md).
The later website approval changes its visual theme, not the frozen local Studio theme.

## Remaining delivery gates

| Gate | Done criterion | Who |
| --- | --- | --- |
| Independent install | Later field validation; not a solo-demo gate. Remains unverified | Owner when available |
| Comprehension | Later unfamiliar-user validation; no feedback invented. Owner rehearses the live narrative now | Owner |
| Interactive retention | Later consumer/distribution review; not required to show local serving. Never delete live data to rehearse | Owner |
| Linux gate | Hosted Ubuntu CI on each exact head is accepted for this release; retain the local diagnostic separately | Maintainer; do not change Docker Desktop settings |
| Distribution review | Still unverified for broader distribution; the owner approved this exact developer prerelease with disclosed limits. Root-notice packaging omission corrected with regression/installed smoke checks; [final installed notice inventory available](installer-verification/candidate-d3d6836/notices/inventory.json); review terms, draft policies and unsigned-preview disclosure | Owner; [packaging evidence](distribution-notices/README.md) |
| Integration | Complete: #18 → #19 → #20 → #15 → #16, normal merges and exact-head/main checks | [Integration record](integration-2026-11-29.md) |
| Final frozen installer | Complete: d3d6836 exact-byte installed CPU journeys and consistency check; replacements repeat both | [Final machine evidence](installer-verification/candidate-d3d6836/README.md); human checks separate |
| Publication | Complete: owner-approved exact d3d6836 bytes published as a prerelease; recorded-only site live | [Current identity and limits](current-preview.md) |
| Future operated service | Proposal only; not a December 4 release gate or implemented offering | Coming later |

[Today's clean-account checklist and Sunday's participant packet](../operations/pilot-2026-11-29/README.md).
No actual pilot feedback has been supplied. Automation cannot fill these fields.
The original November 24 walkthrough is unchanged.

## Engineering checks

- **Hosted Ubuntu CI is the Linux gate for this release**, as explicitly accepted
  by the owner. Tests/thresholds remain unchanged. The local Docker-contained Python
  runner's loopback limitation remains a [retained diagnostic](local-linux-verification/README.md),
  not a pass and not a blocker requiring Docker Desktop changes for this release.
- Final frozen-candidate [Python/web/image](https://github.com/dilipna/Furnace4LLM/actions/runs/46310203019),
  [Windows](https://github.com/dilipna/Furnace4LLM/actions/runs/46310279776) and
  [saved evidence](https://github.com/dilipna/Furnace4LLM/actions/runs/46310203048)
  checks are separate from checks on later documentation/verification heads.
- If the compiled candidate changes, repeat the installed-interpreter procedure in
  [Windows operations](../operations/windows-download.md#real-installed-model-validation).
  Use new record filenames and retain failures. Include installed real-document
  acceptance as well as both Studio recipes. Keep bytes, checksums, metadata,
  receipts and website identity together; never relabel an older acceptance run.

The earlier Linux Node-bootstrap `0-alpha` error is historical. A fresh Pyright
1.1.414 probe succeeded on 2026-11-27 but automatically installed Node 26.13.1,
unlike hosted Node 24. The local runner now supplies Node 24 from its existing Node
image. This fixes toolchain/test parity, not a reproduced current bootstrap failure.

## Freeze rule

Finish review, onboarding, final-source rebuild and same-byte dual acceptance before
optional features. Preserve the frozen local Studio. Do not add billing, accounts, internet-facing
model infrastructure, new adapters, GPU experiments or automatic updates for this deadline.
The current exact-hash publication was approved and completed on December 2. New
installer bytes require new approval and both installed journeys; no silent replacement.

## December 3 finishing check

[Fresh published-build rehearsal, retained recorder failure and supplementary notice inventory](installer-verification/candidate-d3d6836/rehearsal-2026-12-03/README.md).
The same installed d3d6836 app completed the kit-to-service/recovery/export/stop journey in
a fresh workspace on the existing developer account. This is live CPU evidence with cached
assets, not a new installation, independent account, cold download, Granite repeat or GPU trial.
