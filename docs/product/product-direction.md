# Furnace product direction

## December 4 local MVP — latest owner decision

Furnace remains the researcher infrastructure platform with the free kit and Studio;
documents stays an example application. Studio keeps its cream-and-green theme; the
public website uses the separately approved black-and-blue theme. Scope is local MVP plus a
private demonstration; the $20/month hosted plan is **Coming later** and remains the
proposal in `docs/release/hosted-service-design.md`. No billing, accounts or internet-facing model service is included. The frozen installer
passed both technical journeys on the same exact bytes. Hosted Ubuntu is the accepted Linux gate.

Current Windows preview: frozen source `d3d6836`, published with separate owner approval
on December 2. Both installed technical journeys completed on November 30; independent
consumer-account installation and human comprehension remain unverified.
See [current release identity](../release/current-preview.md), the
[release ledger](../release/researcher-delivery.md) and the
[historical November 29 pilot packet](../operations/pilot-2026-11-29/README.md).

## Researcher platform direction

Owner-confirmed direction: infrastructure for model researchers, with the current
cream-and-green visual theme. The document assistant is an example application.

1. Download Furnace, inspect/connect a model project and receive a free infrastructure
   starter kit.
2. Use the existing local serving, security controls, evaluations, monitoring, logs
   and recovery tools for supported models.
3. A proposed $20/month service would have Furnace operate that infrastructure.
   Initial demonstrations cover one or two models; expansion follows funding.

The free local application and kit export exist. Hosted provisioning, billing and
service commitments do not. Inspection reads bounded metadata without loading a
model; it does not prove that the model or every architecture works. Inference needs
Docker and a compatible recipe/server/adapter with explicit execution approvals.

## Application entry points

- `/`: researcher Studio; project inspection, assessment, preferences and kit export.
- `/model`: operate a pinned local model or connect a compatible server/adapter.
- `/advanced`: compatible alias for Studio.
- `/examples/documents`: document example over the same local model infrastructure.

The document features and all historical evaluation records are retained. Their
recordings identify their original source and are not footage of this updated
front door. The original November 24 walkthrough and independent branches are unchanged.

## Verification

The free kit and same-project model handoff have an executed
[round-trip verification](researcher-kit-handoff.md), separate from real-model trials.
The [fresh CPU lifecycle](researcher-lifecycle-validation.md) separately records actual
inference, evaluations, crash recovery, export and the relative-cache launch fix.

Exercise project inspection and kit download through the real UI/API, without Docker.
Check that model operations still require explicit consent and suitable prerequisites.
Check that the document example remains reachable, preserves its route after session
bootstrap, and retains its existing safety and privacy tests.

The original repositioning did not authorize publication. The owner subsequently
approved the recorded-only public website and exact frozen Windows prerelease. Further
main merges still require approval. Billing and operated model hosting remain proposals.

Current artifact acceptance and remaining gates:
[researcher delivery checklist](../release/researcher-delivery.md).
