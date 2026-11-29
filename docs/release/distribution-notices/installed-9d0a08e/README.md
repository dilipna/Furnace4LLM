# Installed notice inventory — owner review material

Actual inspection on November 28, 2026 of CI source
`9d0a08e04a8066fdc205be0a7e9c778d2dc8c5d9`. Installer SHA-256:
`d3ceba8a80b5ca26c14ebc30fb40ceac94167ba41e45d2743bc510d3b9d6df44`.
Unsigned, unpublished; this is a notice review, not final installer acceptance.

The CI artifact was downloaded, hash checked and installed into a new QA directory
after refusing an existing Furnace registration. Its installed Python `-I` ran the
collector. Installed source/build time/version/wheel identities matched the original
installer metadata. No application server, model, Docker resource or customer workspace
was started. The QA app and its registration were then removed. This was the existing
developer account, not a clean-account or human-retention test.

## Actual inventory

- 53 installed Python distributions; all supplied distribution file inventories.
- 80 loose notice files copied byte for byte, with paths, sizes and SHA-256 hashes.
- Furnace's root MIT notice, Python runtime notice and Tcl/Tk notice files present.
- All 50 third-party distributions have detected package-local notice files.
- The three Furnace workspace packages have no package-local notice files; the
  unchanged root Furnace MIT notice is present in the installed app. That absence
  alone is not another claimed legal defect.
- One embedded archive is listed, not expanded: ensurepip's bundled pip wheel.

[Raw inventory](inventory.json), [original notice texts ZIP](notice-texts.zip),
[installer metadata](installer.json), [actual install](install.json),
[uninstall](uninstall.json), [file hashes and collector identity](checks.json).
Every copied notice was re-read from the ZIP and matched its raw hash. These counts
are file observations, not an approval of redistribution terms.

## Declared package information

This table reports the package's own metadata. It is not an interpretation of its
licence obligations. Notice-file count is not a completeness/legal verdict.

| Package | Version | Declared expression or metadata field | Detected notice files |
| --- | --- | --- | --- |
| aiohappyeyeballs | 2.7.1 | PSF-2.0 | 1 |
| aiohttp | 3.14.3 | Apache-2.0 AND MIT | 2 |
| aiosignal | 1.4.0 | Apache 2.0 | 1 |
| alembic | 1.20.0 | MIT | 1 |
| annotated-doc | 0.0.5 | MIT | 1 |
| annotated-types | 0.8.0 | MIT | 1 |
| anyio | 4.15.1 | MIT | 1 |
| asyncpg | 0.31.0 | Apache-2.0 | 1 |
| attrs | 26.1.0 | MIT | 1 |
| certifi | 2026.7.22 | MPL-2.0 | 1 |
| cffi | 2.1.1 | MIT-0 | 1 |
| click | 8.5.0 | BSD-3-Clause | 1 |
| cryptography | 50.0.2 | Apache-2.0 OR BSD-3-Clause | 3 |
| defusedxml | 0.7.1 | PSFL | 1 |
| fastapi | 0.142.2 | MIT | 1 |
| frozenlist | 1.8.0 | Apache-2.0 | 1 |
| furnace | 0.1.0 | Not declared in metadata | 0 |
| furnace-api | 0.1.0 | Not declared in metadata | 0 |
| furnace-bench | 0.1.0 | MIT | 0 |
| greenlet | 3.5.6 | MIT AND PSF-2.0 | 2 |
| h11 | 0.16.0 | MIT | 1 |
| httpcore | 1.0.9 | BSD-3-Clause | 1 |
| httptools | 0.8.0 | MIT | 3 |
| httpx | 0.28.1 | BSD-3-Clause | 1 |
| idna | 3.20 | BSD-3-Clause | 1 |
| jsonschema | 4.26.0 | MIT | 1 |
| jsonschema-specifications | 2025.9.1 | MIT | 1 |
| Mako | 1.4.3 | MIT | 1 |
| MarkupSafe | 3.0.4 | BSD-3-Clause | 1 |
| multidict | 6.9.1 | Apache License 2.0 | 1 |
| networkx | 3.7 | BSD-3-Clause | 1 |
| numpy | 2.5.3 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | 19 |
| opentelemetry-api | 1.45.0 | Apache-2.0 | 1 |
| propcache | 0.5.4 | Apache-2.0 | 2 |
| pycparser | 3.0 | BSD-3-Clause | 1 |
| pydantic | 2.13.5 | MIT | 1 |
| pydantic-settings | 2.15.0 | MIT | 1 |
| pydantic_core | 2.46.5 | MIT | 1 |
| pypdf | 7.1.1 | BSD-3-Clause | 1 |
| python-dotenv | 1.2.4 | BSD-3-Clause | 1 |
| python-multipart | 0.0.32 | Apache-2.0 | 1 |
| PyYAML | 6.0.3 | MIT | 1 |
| referencing | 0.37.0 | MIT | 1 |
| rpds-py | 2026.6.3 | MIT | 1 |
| SQLAlchemy | 2.1.3 | MIT | 1 |
| sse-starlette | 3.5.0 | BSD-3-Clause | 1 |
| starlette | 1.7.0 | BSD-3-Clause | 1 |
| typing-inspection | 0.4.4 | MIT | 1 |
| typing_extensions | 4.16.0 | PSF-2.0 | 1 |
| uvicorn | 0.54.0 | BSD-3-Clause | 1 |
| watchfiles | 1.3.0 | MIT | 1 |
| websockets | 17.2 | BSD-3-Clause | 1 |
| yarl | 1.25.1 | Apache-2.0 | 2 |

## Remaining owner review

Read the retained terms and decide the distribution scope before publication. This
inventory does not determine whether every native library/component, vendored copy,
embedded wheel or generated executable has all required notices. Embedded archives
are not expanded. Model weights and Docker engine images are downloaded separately
and are not part of this installer inventory; pinned model-card/notice evidence is
kept in the product model-licence directory. The website/font notices are a separate
artifact and also need their own review. No compatibility, compliance certification,
legal approval, signing or managed-service readiness is claimed.

The final integrated-source installer must be inventoried again. It cannot inherit
this build's hashes or completed status. Its model and document journeys also need
fresh acceptance on its exact bytes. Nothing was published or sent to third parties.

## Reproduce without importing individual packages or running a model

Use a deliberately installed QA app and the matching installer.json beside its EXE:

```powershell
& 'PATH_TO_QA_APP/runtime/python.exe' -I scripts/inventory_installed_notices.py --app PATH_TO_QA_APP --metadata PATH_TO_INSTALLER_JSON --out dist/new-notice-inventory
```

The collector reads distribution metadata and notice files; it does not explicitly
import the individual third-party packages. It requires the installed interpreter,
checks the installer hash and embedded build identity, refuses overwriting its output,
and refuses notice references outside the app. Two fixture regressions exercise exact
notice-byte capture, retaining packages with no local notices and refusing escaped
references. Those unit tests do not count as a new installation or legal review.
