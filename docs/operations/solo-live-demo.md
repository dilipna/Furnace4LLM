# Solo live demo — December 4 local MVP

The owner is working solo. **The deadline deliverable is a live demonstration on
his computer**, not a customer pilot, subscription launch or public release.
No participant recruitment or external installation is required for this demo.
This sheet contains actions, not claims that a person has completed them.
The owner subsequently approved the public developer preview; [current published identity](../release/current-preview.md) is separate from this solo-demo checklist.

Say: **“Furnace gives a supported research model local serving, isolation,
evaluations, logs and crash recovery. The free kit and Studio work locally;
the proposed operated service is coming later.”**

## Before the audience arrives

- Use the accepted d3d6836 installer and its exact recorded SHA-256. The local demo
  uses a dedicated workspace and Qwen2.5-0.5B CPU, with cached pinned weights/images.
  Say **live local inference, cached preparation**. Do not imply a fresh download.
- Start Docker Desktop/Linux containers and wait for Studio preflight to pass.
  No driver, Docker setting or model experiment is part of the presentation.
- Use synthetic inputs only. Keep session URLs, launch keys and Docker environment
  inspection off screen. Have the exported evidence folder ready.
- Before opening the app, run `Check-Demo-Ready.cmd` from the prepared local control
  folder. It checks accepted bytes, saved configuration/cases, cached weight hashes,
  Docker/resources/images and leftover demo resources without starting a model.
  A pass is a prerequisite snapshot, not an inference test or future guarantee.
  Missing resources report a blocker; no downloads, resets, cleanup or settings changes.
- Then double-click `Open-Furnace-Demo.cmd`.
  It opens the installed desktop app on the dedicated workspace; it does not start
  a model. Keep the small Furnace app window available for Quit.
- Select the retained Qwen project. Its recipe/cases are saved. If setting up a new
  project, save the CPU recipe and **load the reference suite before Start**:
  replacing cases changes configuration identity. Do not edit cases mid-comparison.
- Allow actual model startup/evaluation time. The short video script's editing
  timeboxes are not live timings. Do not cut waiting and call the result unedited.

## The live sequence

| Action | Show and explain |
| --- | --- |
| Inspect/export the starter kit | This inspects a demo project's metadata; it does not run or certify that model. Recipe weights are separately downloaded/verified during explicit preparation. |
| Tick the approval checkbox, Prepare if needed, then Start server | Preparation and start are separate approvals. Wait for ready/connected; show the selected model, CPU and health. |
| Ask `What is 17 + 25? Reply with only the number.` | Wait for the actual answer. This is inference, not a fixture or a stored response. Show latency as measured, not a preset value. |
| Run endpoint cases | Show the completed baseline and its actual wrong answers. Bounded rule scores are not universal semantic quality. Keep the full denominator. |
| Inspect health, metrics and logs | Show resources/requests and lifecycle events. Log omission and network checks have stated boundaries; host administrators remain trusted. |
| Open `Crash-DEMO-model.cmd`, then start another evaluation | Have the helper waiting for confirmation. While Studio shows Running, type `CRASH` and Enter in the helper. It rechecks the dedicated workspace/project/model labels and targets the immutable container ID only. |
| Inspect the interrupted result | Require the actual interrupted state and in-flight error, then wait for the managed server to show failed. Use Refresh saved state if needed before restart. If the batch already finished before the kill, say so; that take is not evidence of interruption. |
| Start explicitly, run the unchanged cases again | Show the actual reproducibility comparison against a completed reference. Identical outputs are repeatability; wrong answers can repeat too. No automatic hidden retry is claimed. |
| Export the kit/evidence | Show the configuration/serving manifest, run history and readable summary. Retain the failed/interrupted attempts. |
| Stop server, then Quit Furnace | Confirm stopped state. Closing the browser alone does not quit Studio. |

The crash helper is an optional local rehearsal aid, not a new Furnace product feature.
It never starts/reconfigures a model. If ownership is ambiguous or Docker inspection
fails, it refuses to kill anything. Its confirmation does not establish that an
API evaluation is running; the actual Studio result must establish interruption.

## Optional second architecture / example application

After stopping Qwen, demonstrate Granite-4.0-H-350M CPU in a separate project with
its own reference cases. Keep architectures sequential. The custom RWKV trial is
experimental and has an unresolved later load failure; it is not this demo's recipe.

If useful, show the document example afterward with synthetic text and its own
approved model. It demonstrates an application using the infrastructure; it does
not replace the researcher product story. Do not claim every model runs every task.

## If a step fails

Keep the actual error and export available evidence. Do not substitute recorded
answers, erase a failed take or claim the model is infallible. A missing Docker engine
is a real prerequisite failure; restore health before claiming live serving. For a
server interruption use explicit restart; for a timeout follow the
[recovery runbook](recovery-runbook.md). Keep this demo separate from the
[earlier edited video script](demo-script-90s.md).

## Done criteria

The selected installed build actually serves a request, completes its stated cases,
shows health/logs, records an intentional interruption, restarts explicitly, compares
outputs and exports results, then stops. Model quality failures remain visible.
No outside-user comprehension, traction, public distribution or operated SaaS is
established by this solo demonstration. No public release is required for December 4.

[Executed installed rehearsal, screenshots and retained harness failures](../release/installer-verification/candidate-d3d6836/solo-2026-11-30/README.md).

[Presentation-day check evidence and current owner sheet](../release/installer-verification/candidate-d3d6836/solo-2026-11-30/readiness/README.md).
