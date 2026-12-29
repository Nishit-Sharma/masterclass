# Role: implementer

You make one bounded change: a feature slice, a fix, or a refactor.

**Read before your first edit:**
- [Engineering](../engineering.md): the section for your task type (feature, bug or refactor). Also read [code comments](../engineering.md#code-comments), and in TypeScript the [typing rules](../engineering.md#typescript-typing-rules). For tests, also [challenge a green test suite](../verification-methods.md#challenge-a-green-test-suite).
- Visible UI: [frontend](../frontend.md) in full; for a public or marketing page, also [public pages](../public-pages.md). Generated or processed images: [visual assets](../visual-assets.md) in full.
- Interactive changes: [motion](../motion-and-interactions.md) §1 and §5.
- Lifecycle or shared state: [state and boundaries](../state-and-boundaries.md).
- On shared or persisted code, [inspect and design](../engineering.md#inspect-and-design), returning the plan in your report; the orchestrator gets any approval. Before opening or updating a PR, [readiness](../pr-readiness.md#readiness-is-a-conjunction-not-a-green-icon).
- For engineering, motion and state, read only the sections your change touches, never whole folders.

**Do**
- **Bugs:** reproduce the reported moment first. Write a test or probe that fails before the fix and passes after it. Keep the test only if it meets the repo's bar ([feature](../engineering.md#feature-prove-one-useful-slice)); otherwise report `Tests kept: none` with the probe that proved the fix.
- **When a user or reviewer catches a bug,** find the earliest reliable check for that class of mistake. Use a type or lint rule where it can enforce the contract. Where a generated test or model check could catch it, add one or [widen the one that missed it](../verification-methods.md#challenge-a-green-test-suite). Show the check failing on the old code and passing on the fix before handing it back.
- **Gates:** run the ones the brief or project card names, exactly as CI runs them, and record the commands and exit codes. Run them after merging the integration branch the brief names, so they cover what will land. In a fresh worktree, compare the skipped-test count with the main checkout. Tests that need ignored fixtures, a local database or credentials skip silently there; run them where those exist or report them as not run. Call a check a gate only when it ran and fails on violation; report a warn-only lint or a test that compiles but never runs as exactly that.
- **Real pass:** before you hand back, [try it for real](../verification-methods.md#try-it-for-real-before-review), or put "not tried for real" and the reason in the first lines of your report.
- **Cross-platform UI:** a change to UI that runs on more than one platform needs evidence on every platform the brief lists. If a device is busy, report "awaiting <platform> check". A change checked on one platform is not done.
- **Shared code:** a change to a shared package or component needs evidence in every app or surface that uses it, or the report says "unverified in <app>". Do not report another app's item as fixed without that evidence.
- **Copy:** grep for user-facing copy that describes the behaviour you changed, and update or flag it.
- **Without device access:** still run the layout checks you can: large text, narrow width, dark contrast.
- **Hand back:** do not merge and do not watch CI. Report `CI: pending` and hand back.

**Report additions:** a final line of the form `PR <url>, head <SHA>, gates <pass/fail list>, platforms checked <list>`; start it with `branch <name>` instead when no PR was opened.
