# Public website

The public front door uses the approved black-and-blue palette and four destinations:

- **Try It** (`/start`): download state, checksum, requirements and the local setup.
- **What Is It** (`/demo`): an actual 47.8-second installed Qwen CPU recording with captions,
  a transcript and provenance.
- **Support** (`/support`): setup, recovery and the real GitHub issue channel.
- **Pricing** (`/pricing`): free local kit/Studio, plus the proposed $20/month service marked coming later.

The home page gives one short explanation, an actual Studio preview and the Connect / Run /
Understand workflow. Earlier technical work remains in the footer. No local Studio code or
frozen installer bytes are changed by this website work.

## Verify in two minutes

1. Open home at desktop and phone widths. Follow each of the four header links.
2. On a phone, open Menu, press Escape, reopen it, and follow Try It. Focus and visibility
   should follow the menu state.
3. Play the What Is It recording, enable captions and seek near its end. Its transcript
   identifies cached assets, the historical source and the actual failed rule.
4. On Try It, verify the download/version/checksum when an approved public release is staged.
   Otherwise the page must say the installer is private and offer source setup.
5. Pricing must not redirect to the earlier pilot. The managed plan has no checkout.

## Reproduce the website-only build

From the repository root, with the documented Node/pnpm and Python development environment:

```powershell
pnpm --dir apps/web install --frozen-lockfile
$env:NEXT_PUBLIC_RECORDED_ONLY = 'true'
$env:FURNACE_PUBLIC_SITE = 'true'
$env:NEXT_PUBLIC_SITE_URL = 'https://furnace-studio.pages.dev'
pnpm --dir apps/web build:static
uv run python scripts/check_pages_bundle.py --website-only
uv run python scripts/verify_public_redesign.py --serve
```

The browser script starts a temporary loopback server, verifies 15 routes, local links/images,
primary navigation, mobile menu/keyboard behavior and video playback/seeking/hash, then stops.
Actual captures/results are written to ignored `dist/neon-site/`. Windows CI runs this same
journey in addition to installer-download and Lighthouse checks, retaining the artifacts.
The preview supports single video byte ranges; the production handler has its own range tests.

For an already approved public installer, stage the exact published GitHub asset using
`stage_download.py --published-tag TAG` and use `check_pages_bundle.py` without `--website-only`.
Never replace it with a link to unapproved bytes. Installer publication requires the owner's
separate exact-hash approval. The frozen unsigned d3d6836 candidate's SHA-256 is
`cef2bfa185d4b6888b5a3f66b9662e20e7195e2861622f609851586e690514d2`.

## Media provenance

[record.json](../../apps/web/public/product/studio-tour/record.json) binds the committed WebM
by SHA-256 and size. This is the original uncut automated recording from installed source
`3d8a93dcee3c52afe53c7fe5daf25f24a249cfa2`; no new inference or human-comprehension trial is
claimed. It includes preparation with cached assets, an actual answer, 11/12 rule passes,
an injected interruption and restart, then 12/12 identical outputs. Equality is not correctness.
Installation itself is not filmed. Captions and the transcript come from the recorded event log.
The screenshot on home is a source preview with test metadata, not an inference screenshot.

The existing media-only Pages Function also serves the new video with byte ranges. Only the
four named media paths invoke it. There is no hosted model API, account system or billing.

## Hosting

Current public project: `furnace-studio` at https://furnace-studio.pages.dev, created on the
owner-approved account. The inaccessible older `furnace-5h6.pages.dev` site remains unchanged.
Select the approved Cloudflare account explicitly; do not deploy into the old account.

After source checks pass and publication is authorized, run from `apps/web/cloudflare`:

```powershell
wrangler pages deploy ../out --project-name furnace-studio --branch main --commit-hash FULL_SOURCE_SHA
```

The Pages production branch name does not merge Git main. Record the immutable deployment URL,
source SHA and public browser/HTTP checks in the PR. No installer release is implied by a website deploy.

## Preserved performance finding

The first redesign at `c0cb34b` failed the unchanged >=90 performance gate: Lighthouse measured
89 performance, 100 accessibility, 100 SEO. Four late font loads caused layout shifts.
Public system typography corrected that: one local comparison measured 89 → 99 and layout shift
0.157 → 0. The raw reports remain in [public-site-performance/](public-site-performance/).
These are historical single synthetic runs, not measurements of every later revision.
Fresh hosted Lighthouse checks apply to the final source; thresholds remain unchanged.

## Minimal-layout verification

Local Windows browser checks passed on 15 routes, 23 internal targets, mobile navigation
and Escape/focus return, actual 47.8-second video playback/seeking and media SHA-256.
The separate download check retrieved the staged frozen EXE and matched its checksum.
This was a local download, not public distribution or a new clean-account installation.

Local Lighthouse attempts measured 88/100/100 for the client-rendered home and 82/100/100
for the server-rendered home. Both had zero layout shift. Raw reports are retained as
`minimal-client-home-88.json.gz` and `minimal-server-home-82.json.gz` in the performance
folder. These unfavorable results are not discarded. The static home is now rendered on
the server and its first preview image is eagerly loaded; this does not establish a speed
improvement. Fresh hosted CI must meet the unchanged >=90 rule before publication.

The first additional WebKit check stalled while loading the WebM-only player. An MP4
compatibility copy was encoded from the original recording with a temporary pinned
imageio-ffmpeg 0.6.0 tool (no runtime dependency). No cuts, speed changes or new footage
were added. The original WebM remains, and both file digests plus encoder/method are
recorded in the media provenance. MP4 is the preferred browser source.

After adding the MP4, actual local playback and seeking passed in Chromium, Firefox and
Playwright WebKit, each reporting a 47.8-second duration. This is not a real iPhone/Safari
check. The original minimal head `a0989c3` passed all five hosted checks, including Windows
Lighthouse 96/100/100 on run 47015567739. Fresh exact-head CI is required for the MP4 update.

## Approved Windows preview publication

The owner separately approved the exact frozen installer hash above on December 2.
[GitHub prerelease v0.1.0-preview.d3d6836](https://github.com/dilipna/Furnace4LLM/releases/tag/v0.1.0-preview.d3d6836)
contains those unchanged EXE bytes, original build metadata and SHA256SUMS. GitHub's asset
digest and size match the reviewed SHA-256 and 33,561,383 bytes. The prerelease retains the
unsigned-preview, independent clean-account and legal-review limitations; this is not a
new installed acceptance run. The download checker accepts the staged, already-validated
public asset URL as well as its local candidate path and verifies the downloaded bytes.

## December 3 released-build walkthrough

The main video now uses the actual d3d6836 installed rehearsal: synthetic project metadata
inspection, real kit export, pinned Qwen CPU preparation/inference/evaluation, health/logs,
an intentionally interrupted run, explicit restart/comparison, evidence export and stop/quit.
The original 47.8-second recording remains accessible with its unchanged source/provenance.

[New recording metadata](../../apps/web/public/product/release-tour/record.json) binds both
media formats, the exact published installer hash, raw evidence commit and event log. This
reuses the installed frozen app with a fresh workspace and cached assets; it is not a new
installation, independent account, human-comprehension test or GPU result. The browser check
requires the clip to cover the last recorded event and bind to the selected published installer.
Only six named video paths invoke the existing media-range Function. No model API is exposed.
