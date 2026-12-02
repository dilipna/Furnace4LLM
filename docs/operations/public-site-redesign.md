# Public website redesign — black and neon blue

This branch changes only the public presentation, not Studio or the frozen installer.
The public site explains the researcher starter kit and local infrastructure workflow.
The $20/month operated service remains a proposal. No installer is published by this deployment.
Actual Studio captures retain their original colors and provenance; the interactive workflow
is an explanation, not hosted inference. Earlier work stays accessible from the footer.

## How to verify in 2 minutes

1. Open the homepage on desktop and a narrow screen. Select Serve, Evaluate and Recover.
2. Follow Tour, Get started, Compatibility and Pricing. Check the recorded-only and proposed-service labels.
3. The installer action must say “Installer build status” when no approved public metadata is staged.

## Reproduce

From the repository root (Node/pnpm and the documented Python development environment required):

```powershell
pnpm --dir apps/web install --frozen-lockfile
$env:NEXT_PUBLIC_RECORDED_ONLY = 'true'
$env:FURNACE_PUBLIC_SITE = 'true'
pnpm --dir apps/web build:static
uv run python scripts/check_pages_bundle.py --website-only
```

Run `uv run python scripts/verify_public_redesign.py --serve` to start a temporary loopback preview on port 3127, verify it and shut it down automatically. Omit `--serve` if a compatible preview is already running there.
The script writes actual screenshots and a result record under ignored `dist/neon-site/`.

Local Windows verification: production static export; ESLint; TypeScript; 4 video-range
tests; 47 existing JS tests; the new website-only packaging regression; and browser checks
on 15 routes / 22 internal link targets, images, workflow controls, mobile overflow and
reduced motion. These are website checks, not fresh model inference or human usability trials.

Deploy only after authorization, from `apps/web/cloudflare`, using the existing
`furnace` Pages project and `wrangler pages deploy ../out --project-name furnace --branch main`.
This production branch name selects the existing public alias; it does not merge the Git branch.
Record the actual source commit with `--commit-hash`. Keep the installer out of this upload.

Publication was requested by the owner on December 1. Cloudflare reauthentication is
required because the saved login expired. No replacement hosting service or paid plan is needed.

## Performance correction

The first hosted Windows check on `c0cb34b` failed the unchanged >=90 performance
requirement: 89 performance, 100 accessibility, 100 SEO. Its browser journey passed.
The retained Lighthouse report identified layout shifts while four local font files
loaded. The public presentation now uses system sans/monospace fonts; the bundled
fonts and earlier-work pages remain available and Studio is unchanged.

A local Windows Lighthouse 13.0.1 comparison using the same existing command and
mobile configuration measured 89/100/100 before and 99/100/100 after. Layout shift
fell from 0.157 to 0 in these individual runs. These are single synthetic runs, not
user measurements or a guarantee across devices. No acceptance rule was changed.
Compressed raw reports are in [public-site-performance/](public-site-performance/).
Fresh hosted checks must pass on the corrected head before publication.
