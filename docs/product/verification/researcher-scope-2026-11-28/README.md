# Researcher journey: current site and manual verification

Executed November 28, 2026 (America/New_York). The website presents Furnace as
infrastructure for model researchers: connect a model, receive a free kit and operate
supported models locally. The $20/month service is proposed, not available. Documents
remains an example application. No new product scope or deployment was introduced.

## Two concrete corrections

The manual `verify_simple_interface.py` command still asserted the old homepage's
"What would you like to build?" heading and failed against the current product.
It now reuses the current `verify_download_site.py` check already exercised in hosted
Windows CI. The old setup-search assertions describe the earlier interface; they
are not retained as assertions about today's researcher site. Historical records stay.

The subsequent browser run found an actual broken Earlier work link: `/scans` has no
landing page. In a source preview it returned 404. On the static preview, the server
returned a directory listing with HTTP 200 ([actual response observation](directory-listing.json)),
which the previous status-only link check could accept. Scan now links to its preserved
evaluation records. Extensionless page destinations must return HTML containing a
main element; a directory listing is not a usable page. The Scan implementation is
preserved. Both failed browser attempts remain described in [checks.json](checks.json).

## Actual result and limits

After a fresh `NEXT_PUBLIC_RECORDED_ONLY=true pnpm --dir apps/web build:static`,
the corrected manual command passed against the static export and a disposable Studio
workspace. [Raw browser record](browser.json) and [source/artifact hashes](checks.json).

- The site check verified the researcher/free-kit/proposed-service message, the actual
  staged download/hash, 25 local links, images, recorded-demo disclosures, navigation,
  colour theme, mobile layout and unsupported-platform options.
- Studio actually exported a CLI kit, imported its cases through the browser, saved
  them through the API and downloaded/reopened its re-exported ZIP. It preserved the
  chosen project through navigation/reload and refused a missing project. Imported
  cases remained not run; model selection did not prepare or execute a model.
- Docker calls were forbidden. Hardware readiness was mocked unavailable. The connector
  used a scripted loopback HTTP server. No real model ran and no installed application
  was executed. These checks do not establish human comprehension or native file-picker
  usability.
- The locally staged installer belongs to **b5f6fe6**, identified in its unchanged
  [metadata](staged-installer.json). Only its download and bytes were checked. It is not
  the pilot installer, a new model validation or the final rebuilt release candidate.
- Ruff, formatting, explicit Pyright and web lint passed locally. The recorded-only
  build also passed its TypeScript check. Human and final-installer gates remain open.

## Reproduce locally — maintainer setup

Use an existing dependency-synchronised checkout with the matching installer staged
as described in [Windows operations](../../../operations/windows-download.md).
The commands below were executed locally; dependency installation on a clean machine
was not part of this run. Run the preview server in one terminal and verification in
another, then stop the preview with Ctrl+C:

```powershell
$env:NEXT_PUBLIC_RECORDED_ONLY='true'
pnpm --dir apps/web build:static
.venv/Scripts/python.exe scripts/preview_site.py --port 4108
```

```powershell
.venv/Scripts/python.exe scripts/verify_simple_interface.py --site-url http://127.0.0.1:4108 --output dist/new-interface-check.json --screenshots dist/new-interface-check
```

## Actual screenshots

![Current desktop researcher homepage](home-desktop.png)

![Current mobile researcher homepage](home-mobile.png)
