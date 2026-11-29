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
