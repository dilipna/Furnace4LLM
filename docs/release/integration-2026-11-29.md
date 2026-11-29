# December 4 integration authorization

On November 29 the owner explicitly approved **"Approve revised integration gate"**.
This replaces the earlier requirement for his personal successful clean-account
installation report before integrating #18 → #19 → #20, then #15/#16.

Integration requires documented automated installed QA, passing checks on each exact
head and review for correctness blockers. Use normal merge commits, preserve shared
history and verify main after each stage. Do not publish, deploy or create a release.

Independent consumer-machine testing and human comprehension remain unverified;
automation must not be described as a participant result. Final-source rebuilding
and both real installed journeys on the same installer bytes remain required.
Publication still needs a separate owner message naming the exact installer SHA-256.
The product remains researcher infrastructure with the free kit and local Studio;
documents is an example workload and the $20/month operated service is a proposal.

## Before the first merge

The reviewed #18 head was 48aced8. Its green checks predate two cleanup corrections
and the missing project-notice correction already present in child #19. To avoid
introducing known defects into main, backport only those existing safety corrections:

- Original e2f6c51: stop before weight/image deletion when Docker cleanup fails and
  return a failing CLI exit status.
- Original 3a4a5d8: refuse linked weight-store roots/parts, retaining external data.
- Code/tests from original ebdd5f2: include Furnace's unchanged MIT notice in both
  packages and check its installed bytes; keep dependency/runtime notices.

These backports preserve original evidence and source identifiers; they do not imply
that an old installer contains the fixes. The child product work stays on #19.
Fresh exact-head checks are required before merging the updated #18.

## Executed integration

All merges below used normal merge commits. Every resulting tree matched its checked
PR head. Before proceeding to the next merge, wait for the actual main push checks;
PR-head success alone is not recorded as a main-run result. No shared history was
rewritten, and the original branches/evidence were retained.

| PR | Checked head | Main merge commit | Actual main verification |
| --- | --- | --- | --- |
| [#18](https://github.com/dilipna/Furnace4LLM/pull/18) | `1e5284ec6f4174299a63b8300e580bd03138d0f3` | `dd9e52f31d13f0c1d6a14ad8630ac361dad78d7c` | [Python/web/API image](https://github.com/dilipna/Furnace4LLM/actions/runs/46308148621), [saved evidence](https://github.com/dilipna/Furnace4LLM/actions/runs/46308148585) |
| [#19](https://github.com/dilipna/Furnace4LLM/pull/19) | `023f4cba53fcb82c8a11db54c7f37558c23c5578` | `96a8698f050f73c40d8ae870e440391de2d62601` | [Python/web/API image](https://github.com/dilipna/Furnace4LLM/actions/runs/46308596936), [saved evidence](https://github.com/dilipna/Furnace4LLM/actions/runs/46308596930) |
| [#20](https://github.com/dilipna/Furnace4LLM/pull/20) | `fed749a2395c04ee2874d0875960afc6cddc533f` | `b29f6be3b41b734d3446311dfad32ec8a699fa41` | [Python/web/API image](https://github.com/dilipna/Furnace4LLM/actions/runs/46309086031), [saved evidence](https://github.com/dilipna/Furnace4LLM/actions/runs/46309086034) |
| [#15](https://github.com/dilipna/Furnace4LLM/pull/15) | `d35dab00d65c6b646bf257436e88d2118f6900d8` | `3455cbd834cabf832c040b3ce966effd0cdd85fa` | [Python/web/API image](https://github.com/dilipna/Furnace4LLM/actions/runs/46309575711), [saved evidence](https://github.com/dilipna/Furnace4LLM/actions/runs/46309575683) |

The linked runs are the status authority, including the last stage while it is
running. #16's own final checked head/merge and the subsequent main verification
are recorded in [its canonical PR](https://github.com/dilipna/Furnace4LLM/pull/16);
a document cannot contain its own future merge SHA. No next merge is authorized by
a pending or failed check.

## Final documentation review

#15's six-file child diff preserves failed/unscored/missing evidence and the
project/configuration binding; 66 relevant tests passed locally and all five
hosted checks passed on its listed head. #16 was prepared on that same ancestry.
Its sole merge conflict was `.gitattributes`: retain every raw-evidence rule and
the existing font-byte rule. No font bytes, archived measurements or original
walkthrough observations were rewritten.

Corrected stale document-assistant-first resume/LinkedIn wording to the researcher
platform, kept documents as an example, and made README setup follow inspection →
free kit → model infrastructure. Historical README rows were checked against the
linked records (33 true operational checks each); no new model trial is implied.
The final documentation head must pass fresh checks before its authorized merge.

## Still required after integration

Rebuild one private installer from the final main source, record its exact bytes
and SHA-256, and execute both installed real-model journeys on that file. Do not
transfer provisional acceptance, declare human comprehension, or activate the
proposed operated service. A successful merge is not a release or publication.
