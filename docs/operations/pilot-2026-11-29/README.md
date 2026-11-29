# Sunday pilot packet — November 29, 2026

**November 29 authorization update:** the owner approved automated installed QA plus
exact-head CI and correctness review as the integration gate. His personal install
report is no longer required before merging. Human/consumer-machine feedback remains
blank and unverified. The original pinned ZIP is unchanged; its earlier merge-condition
wording is superseded by [this authorization](../../release/integration-2026-11-29.md),
not by an invented participant result.

Owner-approved deadline: **Friday, December 4, 2026, end of day, America/New_York**.
Scope: local MVP and private demonstration. The product remains a researcher
infrastructure platform with the free kit and Studio. Documents is an example
application; both journeys require acceptance. The theme stays.
The proposed $20/month service is **Coming later**; no public service, billing,
accounts or internet-facing hosting is included. The hosted-service proposal remains
in [hosted-service-design.md](../../release/hosted-service-design.md).

## Send these to the tester

- [Clean-account install checklist](clean-account-install.md).
- [Participant sheet](participant-sheet.md).
- [Synthetic document](sample-document.txt). It contains no personal/customer data.

Keep [facilitator notes](facilitator-notes.md) separate until tasks are finished.
All actual observations are blank. Estimates exclude account creation, Docker setup
and downloads. Browser automation does not establish human comprehension.

## Which installer?

Today's available preview is **9598d6d**, not the final release candidate:

`Furnace-0.1.0-9598d6d83beb-windows-x64.exe`

SHA-256: `8fdb61c18526a811952edfe3f8aefb90735df22f6a69d2251aa4a7600fc9a02d`

It has developer-installed Studio Qwen/Granite acceptance and separate
[November 28 CPU document acceptance](../../release/installer-verification/candidate-9598d6d/document-2026-11-28/README.md).
It still lacks independent user/human acceptance and the later embedded-notice correction. Its home currently opens researcher Studio; the
document interface is reached through **Example application: documents**. Record
that discoverability honestly. Developer execution is not the final rebuilt installer
or human acceptance.

On Dilip's machine: http://127.0.0.1:4011 while the preview server runs. A different
computer cannot use Dilip's localhost URL. Dilip must privately provide the exact
installer and matching checksum to that tester. Nothing is publicly published.

If a newer build is supplied, record its own full hash and source; this packet's
9598d6d hash cannot validate it. Never copy observations between builds.

## Before the December 4 handoff

1. Today: provide this packet and confirm the private transfer of the test installer.
2. Sunday: perform the pilot and clean-account exercise; retain errors and assistance.
3. After the approved automated technical gate passes: review and integrate
   **#18 → #19 → #20, then #15/#16**, each on its exact green head. Preserve ancestry
   and keep main green. Approval is conditional on exact-head checks and correctness
   review; the packet itself is not acceptance evidence.
4. Finalize researcher Studio and the example-document navigation,
   rebuild **one frozen installer**, then accept both journeys on its exact bytes.
   Record real documents/answers/receipt behavior and real Studio Qwen/Granite
   inference, evaluation, recovery and export. Preserve quality failures. Any code
   fix requiring a rebuild creates a new candidate/hash and repeats both acceptances.
5. Deliver the final private package and evidence by December 4 end of day. Hosted
   Ubuntu CI is the accepted Linux gate; do not change Docker Desktop settings.
   Publication requires a **separate owner message naming the exact installer
   SHA-256**, after acceptance. The deadline does not authorize publication.

## Assemble the private participant ZIP

Maintainer command; no download, installation, messages or publication:

```powershell
.venv/Scripts/python.exe scripts/package_pilot.py --metadata PATH_TO_9598_INSTALLER_JSON --out dist/pilot/Furnace-private-pilot-2026-11-29.zip
```

The packager checks the pinned identity against actual installer bytes, includes
Furnace's MIT notice externally with this unchanged provisional file, and adds the
Notepad-readable `.txt` copies of participant/install sheets, synthetic document
and blank results form. The corrected
final installer still needs its embedded notice and new acceptance. Facilitator answers,
source code, workspaces, recordings and credentials are excluded by an explicit file list.
It refuses a different installer or overwriting a packet/checksum. Extract the entire
ZIP and open START-HERE.txt. This package has not been sent to anyone.

[Actual local packet verification](packet-verification.json) records the generated ZIP
and extracted-file hashes. It records no participant result or installer execution.
