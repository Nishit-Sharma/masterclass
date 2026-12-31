# Engineering workflow

## The ordinary change

For a fix, a small feature or a tidy-up in code you can undo, this section is the whole guide.

1. **Look.** Read the project's instructions, the code you will change, what calls it, and how the project already does this. Note its test, lint and type commands, and its saved way to start the app.
2. **Decide the proof first.** For a bug, make it happen on the path the user described and find one check that fails now and will pass after. For a feature, write the action and what the user should then see.
3. **Take the simplest route.** Reuse what the project runs before adding anything. Repair the cause where it starts, not the place it shows, and leave unrelated code alone.
4. **Change it.** Search for the same fault elsewhere and fix it there too. Update callers, and any words on screen that describe the old behaviour. Keep comments to what the code cannot say.
5. **Check quickly as you go** with the type check and the nearest test, then run the project's full checks once at the end. Add a test when it would catch a mistake someone could really make. Never loosen a check to pass. A check that crashed or was skipped is not a pass.
6. **Use it for real.** Start the app you just built and do the whole action as the person would, then try one way it could fail in real life. For something visible, compare before and after at desktop and phone width, and work the control by keyboard and by touch.
7. **Hand over.** Commit and open the PR, unless the user said otherwise. Say what you used, as whom, on what device, what you saw, "same fault in N other places", and what is unchecked. If it goes live, wait ten minutes and go through it again there.

**Read more only when it applies:**

| When | Open |
|---|---|
| The cause is not clear after a first look, or it comes and goes | [Bug](#bug-establish-a-discriminating-signal) |
| Several slices, shared code, or a new design | [Inspect and design](#inspect-and-design), [Feature](#feature-prove-one-useful-slice) |
| Moving or rewriting code that must behave the same | [Refactor](#refactor-hold-behavior-constant) |
| Logins, money, permissions, data loss, races | the Deep rules in [SKILL.md](../SKILL.md) step 2, [state and boundaries](state-and-boundaries.md), and [security](security.md) for access |
| More than a tiny visual tweak | [frontend](frontend.md#which-parts-to-read) |
| New TypeScript types, or a new package | [Typing](#typescript-typing-rules), [dependency](#grade-a-new-dependency) |
| Opening the PR | the repo's template; for UI, [screenshots](pr-readiness.md#ui-screenshot-requirement) |

## Inspect and design

This and the sections below are for bigger work than [the ordinary change](#the-ordinary-change). Load the stack skills the project instructions name first (a project built on Effect gets the Effect skill), then read the domain terms and decisions, the git baseline, and the lint, type, test and CI commands.

**Design step.** Before building anything substantial, list what the user already has (code, components, data, services, tools, accounts, and saved posts or bookmarks) and build on it by default. The first option is always what the project already runs, tried on this job and measured. Read the [new tools list](checkpoints.md#where-durable-facts-live) for this kind of job and look through the saved posts for the feature, since both hold newer options than you know of. Put one line in the plan: what you looked at and what you are using from it, or that nothing fit. A rewrite or replacement needs a stated reason. Then show the plan in plain words, covering what gets built, what it reuses and what it adds. Start on what can be undone; the [approval rule](compatibility.md#permissions) says what waits for the user.

- **Map before fixing:** on an unfamiliar or tangled subsystem, map how it actually works (entry points, data flow, ownership, invariants) before proposing fixes, so you repair root causes.
- **Why code is shaped this way:** answer from the record. Read the commits, decision records, and review threads that introduced it and each later change, quote what the authors wrote, mark your own inferences, and say what the record leaves unanswered. Before reopening a settled architecture decision, name the earlier constraint it satisfied and cite the concrete evidence that changed.
- **Behavior before code:** state the observable behavior and affected data shape before choosing code. Trace entrypoints, callers, external boundaries and shared state. For shared code, also inspect persisted formats, downstream and external consumers, version compatibility, scheduling and trust boundaries; a small diff can have a wide blast radius. When a requirement puts slow or fragile work on a hot path (several network calls before first paint, a blocking lookup at startup), name the cost and offer the cheaper version (defer it, drop the field, do it later in the client) before building it as asked.
- **One-fact safety:** for a small change to shared, persisted or cross-language code, name the one fact its safety rests on, push that fact as far as it goes (claimed → line cited → failure path walked → a script runs the real code → reproduced in the app), and report where the proof stopped, listing confirmed risks apart from cleared ones.
- **A no-model baseline** comes before any model step. State what a deterministic version without a model achieves on the same cases. In a pipeline or agent loop, run every step whose inputs fully determine its output (routing, counting, filtering, formatting) as plain code, and keep model calls for steps that need judgment.
- **Sections below:** [code comments](#code-comments) for any code you write; [repo guardrails](#repo-guardrails) (Standard and Deep repo work, hooks, guards); [dependency grading](#grade-a-new-dependency); [TypeScript typing](#typescript-typing-rules); [human-only setup steps](#setup-script-for-human-only-steps).

Choose an interface that contains complexity where it belongs rather than adding forwarding layers.

- **Push enforcement down:** move recurring enforcement from prose into deterministic feedback (types, exhaustive unions, linters, compilers, expect/fixture tests, property tests) so global invariants hold without relying on memory or comments.
- **Smallest complete change:** small describes the method, not the result, which still meets the full [quality bar](onboarding-and-resources.md#quality-bar-from-the-profile). Skip unrequested options and config, then reuse an existing codebase helper, then stdlib or platform features, then an installed dependency, then, for a nontrivial subsystem (parsing, date or money math, retries, diffing), a library graded as in [dependency grading](#grade-a-new-dependency) (a major one needs the user's OK under the [approval rule](compatibility.md#permissions)), then write minimal clear code. Finish every caller, test and fixture the change touches. Before building a feature that only surfaces information or walks a user through a many-branched fix, check whether a one-off answer, or a short command that gathers facts and hands written steps to the user's coding agent, does the job, and write code only for what those cannot do.
- **Abstractions:** keep genuinely varying implementations behind a narrow interface; a single hypothetical caller does not earn one.
- **Shortcuts:** mark a deliberate shortcut with `shortcut: <ceiling>, <upgrade trigger>` so deferrals can be audited.
- **Boundaries:** parse external input at real trust boundaries and represent invalid states structurally where the language permits. Inside that boundary, trust the parsed types, with no repeated validation or defensive null checks. Keep transport and framework types out of a module's public surface, and keep business rules in pure functions that a thin shell calls.
- **Invalid input fails loudly:** reject invalid configuration, authorization or boundary input instead of coercing it or falling back to defaults, unless fallback semantics are an explicit contract requirement. Test malformed and edge inputs (for example `yes`/`1` booleans, leading whitespace, forged keys, and out-of-range values).
- **Conventions:** preserve project conventions. Edit a file derived from an upstream source (vendored, generated or adapted) surgically and re-check it against that source.

### Choose the structure before growing the branches

Start with a concrete caller and the facts it must know: inputs, ordering, errors, invariants, configuration, and cost. An interface is all of that knowledge, not just a type signature. A caller that must load, validate, transform, save, and invalidate in the correct order may be doing the module's job. Put the invariant under one owner, then expose the useful operation.

- **Lifecycle with mutually exclusive phases:** use a tagged state plus state-specific data, not another boolean that must be synchronized. A pending export needs a job identity; a completed export needs a result. Do not permit both to be absent while claiming success.
- **The same classification drives several switches:** consider one typed registry or a closed union with exhaustive handling. Keep independent business rules separate; a giant registry is not automatically simpler.
- **Fields always travel together and obey one rule:** give that domain concept a name and validate it at entry. Avoid distributing the same string-shape assumption across callers. Give a primitive with a specific meaning its own type too (an `OrderId` rather than a bare string, cents rather than a plain number), validated once where it is created, so swapped arguments fail to compile. When a schema file owns a shape, derive the type from it instead of hand-writing a parallel one.
- **Repeated lookup or ordering work dominates:** choose a collection/index/queue that matches actual reads and writes. Measure before claiming it is faster.
- **The existing logic is clear and local:** leave it ordinary. A new layer should remove duplicated knowledge, invalid states, branches, or lifecycle risk, not merely rename calls.

Test a module boundary two ways: name the decision each module hides, change that decision on paper, and count which callers must change (a sound boundary absorbs the swap inside the module); and apply the deletion test: if removing an abstraction forces callers to duplicate substantial knowledge, it earns its place, while removing mostly forwarding favors the simpler shape. Judge depth by caller impact rather than file count or interface-to-implementation ratios. To keep a package deep, enforce its boundary with a dependency-rule check: outside code and the package's own tests import only its root entry files; implementation lives in subfolders, which import each other freely; packages do not nest; no cycles. Prefer several small entry files to one barrel that re-exports a subtree. Prove the rule bites (it passes, fails on a planted deep import, then passes after the revert), and point to the convention from the agent-instructions file.

Dependency shape determines the useful test seam:

| Dependency | Default design and evidence |
| --- | --- |
| In-process computation/state | Exercise the real implementation through its caller interface. No adapter needed merely to mock a helper. |
| Local storage with an existing faithful test mode | Use the real local implementation or project test store. Verify persistence/constraint semantics separately if the stand-in differs. |
| Another service the project owns | Keep domain decisions local; use an explicit operation-shaped transport seam where it genuinely varies. Local adapter tests do not establish the network contract. |
| Third-party service | Inject the boundary dependency; test relevant success/error payloads and effects with controlled responses. Prove the real provider route separately when product acceptance requires it. |

Prefer `fetchInvoice(id)` over a generic test double that reimplements routing inside `fetch(anything)`. Do not expose private seams in the public interface just to let tests reach them. Prefer code that takes its dependencies as parameters and returns results over code that constructs its own clients or mutates shared state; both keep the caller interface the test surface. A test adapter can justify a seam, but not an entire speculative plugin architecture.

For a new shared interface or consequential unresolved design, use [caller-first sketches](design-experiments.md#design-the-caller-before-the-implementation). For tangled lifecycle flags, recurring cross-file fixes, or a requested architecture audit, use [state and boundary diagnosis](state-and-boundaries.md). Routine local edits need no design tournament or architecture sweep.

## Feature: prove one useful slice

Map the requested behavior and its acceptance criteria. For integrations read [product readiness](product-readiness.md). Identify blocking setup, independent work, shared mutable resources, and the smallest safe decomposition. Settle the core data shapes against their main access paths first, and land shared scaffolding that every later slice uses (types, test harness, CI gate) ahead of feature slices. Read [delegation](delegation.md) for parallel lanes. When a new requirement changes an existing design, ask what you would build if it had been known from the start and aim for that shape rather than bolting it on; deliver it in verified slices and update every reference to the old shape (types, docs, examples, rationale).

Implement one behavior through a caller-visible interface, verify it, then extend. Use deterministic tests where they cover risk. Expected values come from the spec, worked examples, or independent known-good observations, not the implementation's own algorithm. Exercise meaningful negative and recovery states. A test suite of internal function shapes does not prove the user's task.

When test-first work is requested or a regression seam is cheap and faithful, use one failing behavior check, the minimum implementation, then the next behavior. Confirm red is the intended assertion failure, not an import/setup error. Prefer no new test to a bad one (mostly mocks, mirrors the implementation, depends on timing or global state, or needs heavy infrastructure for a small fix); use the closest executable check instead, such as a repro command, browser automation or a log comparison, and say why. Never change a test to match wrong behavior or weaken an assertion without a stated behavior change. Make a flaky bug's test deterministic, land the focused regression before sibling coverage, and report the failing-before evidence or why there is none. Do not write a large suite against an imagined architecture, or require a new test framework for a trivial edit. The boundary and expected behavior should be explicit; seek input only when a consequential interface choice is unresolved. Prefer existing seams, the highest one that reaches the behaviour, and as few as possible. Keep restructuring out of the red-green loop: do it after the behaviour is green, as its own reviewed step.

When product behavior is unfamiliar, verification is repeatedly rebuilt, or tests look green without meaningful protection, select the relevant [verification method](verification-methods.md).

Keep scope tied to acceptance. New findings outside it become deferred items, not silent expansion. Do not stop with only a plan when a working change was requested. Report an out-of-scope security or data-loss finding at the top of the report with a suggested owner, not among the deferrals.

### When something looks impossible

Before reporting a limit as fixed, state what the caller actually needs, then check what the underlying platform or a lower-level primitive can do on its own. Try the cheapest lower-level path that would remove the limit. Report it as fixed only with the source or probe that shows it.

## Bug: establish a discriminating signal

1. Reproduce the user's actual symptom on the matching surface. Capture input, state, environment, and failure evidence. Build the cheapest repeatable check that distinguishes broken from correct behavior: behavioral test, CLI/HTTP invocation, browser interaction, replay, or bounded harness. For intermittency measure a reproducible failure rate rather than claiming one pass resolves it. For a reported UI bug, name the correct and the broken final state and see the broken one twice through real interaction, resetting between attempts; inspection may confirm a state but never inject it. Keep "could not reproduce" apart from "blocked" (a capability was missing), and label a repro on another platform as translated evidence. Before writing a fix, check the thread, tracker and history: if a person has claimed the fix, do not race them (a bot diagnosing is not a claim), and if a PR or commit already addresses it, verify that instead of writing a competing patch. A fix is confirmed only when the baseline shows the bug twice and the patched build resolves it twice.
2. Minimize while preserving the failure. Check that setup/harness errors are not being mistaken for the product bug. If the actual environment is inaccessible, label any fixture's narrower coverage and ask only for the missing access or redacted artifact needed. Static suspicion is not a verified cause.
3. Keep multiple plausible causes until evidence separates them. Rank 3–5 falsifiable causes before probing any, and show the ranking to the user when they are present, since they may know a recent change or a cause already ruled out; do not wait on the reply. Each probe changes one meaningful variable and states a prediction. Prefer the probe that eliminates the most possibilities. After two attempts sharing a failed premise, test that premise directly. Write that premise as one sentence and pick an observation that would come out differently if it were false; look at how the failures are distributed, not only how large they are. If one input or component always lands on the failing side, change what puts it there instead of adding a mechanism that cleans up after it.
4. Confirm the causal mechanism, then make the smallest sufficient repair. Repair at the first place the system went wrong, not where the symptom surfaced: if the triggering state is legitimate, handle it where the code broke; if it should never exist, find what produced it, since a guard, retry, swallowed error or clamped value at the crash site hides the bug. Fix every site with the same fault. If evidence rules out the proposed change, show it and stop that change. Remove changes supported only by refuted hypotheses while preserving user edits. Use tagged temporary instrumentation and redact secrets.
5. Where a faithful test seam exists, observe a regression check fail on the original state and pass after the fix. Put it at the earliest layer that can catch this class of mistake: a type or lint rule where one can, otherwise a test. When a bug stems from input diversity, ordering, or boundary combinations, prefer a seeded property or invariant test over a single narrow example. When the same harm happens a second time by another route (lost work, a double send), write a test that runs the actions in random order over the whole class before fixing the second case alone. Record why a seam is unavailable rather than inventing coverage. A missing faithful seam is itself a finding: the structure stops the bug from being locked down, so report it as an architecture candidate. Rerun the original unminimized scenario and affected neighboring behavior.
6. Remove only owned temporary instrumentation/resources, retain useful evidence, and report cause, change, before/after results, and open limits. After an authorized merge, rerun the reproduction on the merged trunk build and report that result too. If finding the deciding fact took a long dig, propose the cheap always-on signal (a log line, assertion, metric or clearer error) that would have shown it at first look.

### Build the diagnostic loop that fits the failure

Prefer the narrowest loop that still reaches the actual bug. Try an existing behavioral test first; then a CLI/HTTP invocation with a known input, browser interaction, captured event/request replay ([check its side effects first](security.md#3-skeptical-validation-and-attack-path-calibration)), or a minimal subsystem harness. If input diversity is the trigger, use a seeded property/fuzz loop; if the regression has known good/bad revisions, use a repeatable differential or bisection check on isolated copies. Do not bisect a dirty working tree or make a substitute harness claim the unavailable real environment. When only a person can trigger the failure, script their steps as the last resort: one prompt per action, each observation captured as `KEY=VALUE` for you to read back, sign-in left as a manual step, and credentials read from environment variables so they never appear in shown output.

Make the loop sharper before adding fixes: pin the time and randomness the check depends on, isolate owned state, cache unrelated setup, and assert the exact incorrect result. “Exited successfully” will not catch a wrong total. For a race, record attempts and failures under the same stress conditions before/after; zero failures in a small sample is evidence with a limit, not proof of absence. Minimize one input, dependency, or step at a time and retain the original case for the final replay.

Keep each hypothesis as `candidate cause → predicted observation → probe → result → keep/eliminate`, with narrowly placed, uniquely tagged logging. Where the environment allows, prefer a debugger or REPL breakpoint; one breakpoint usually beats ten logs. Access or temporary production instrumentation still needs its own authority.

## Refactor: hold behavior constant

Pin existing behavior before moving structure with characterization tests, recordings, or an equivalence harness. Typecheck alone is not a behavior pin. For a visual migration that must look identical, the pin is a screenshot harness over the component's states, captured before anything moves. Compare by image diff and treat any nonzero diff as a failure to explain. Capture every theme and interaction state the component has (hover, focus, active, disabled). The pin covers only what it captured, so use the migrated build in real flows before calling it done, since stacking order, global class consumers and specificity conflicts slip past per-component captures. Migrate shared primitives first. Never edit the harness or baseline, or restructure the component, to make a diff pass; if the baseline looks wrong, ask. State the structural goal and scope. Subtract first: delete dead code, one-caller wrappers, redundant validators and orphan references, check, then build the new shape on the smaller base. Move in small verified steps, trace every caller including string/config references, and remove obsolete paths when migration scope allows. Preserve public compatibility contracts where required; no automatic deletion of externally used APIs. Separate newly discovered behavior changes from a behavior-preserving request.

For a migration or rewrite over many inputs, run old and new on the same sampled real or generated inputs and compare outputs. For format compatibility, record the reference binary and file versions used. For stateful migrations and rewrites, replay the same actions and interruptions on both builds from separate copies of the same starting state. After each step compare visible results, persisted effects and, where timing matters, elapsed time. Flag the first divergence even if the final results match. Normalize fields allowed to differ (timestamps, ordering, generated IDs) and keep each accepted difference in a reviewed list with its reason.

To reimplement an existing, well-documented tool or API, port its own test suite (with attribution) as the executable spec, track coverage of its API surface, and list unsupported features plainly. Check first that the target is well documented, has tests and has a solid base to build on; without those, scope down.

For a wide rename/schema/interface migration whose consumers cannot change in one independently valid slice, expand, migrate, then contract: add the compatible new form, verify old callers, migrate bounded consumer batches, then remove the old form only after all required consumers and compatibility obligations are satisfied. Include dynamic/config/external consumers. If no safe intermediate state exists, keep the migration under one integration owner and mark intermediate work unaccepted until the combined checks pass. For a planned rewrite, say up front which parts may stay broken between phases, keep fast checks running on the areas being touched, and require the full static and runtime gates at the end instead of writing throwaway compatibility code to keep every step green. Avoid permanent dual paths without a real compatibility obligation. To adopt a stricter lint rule or type setting, ratchet it: enforce it on files that already pass, put the failing files on an exception list, and clear one per small PR until the list is empty. The list only shrinks. Agents copy the nearest inline disable (`eslint-disable`, `@ts-ignore`, `# noqa`), so keep the ratchet's exceptions in the lint config's list rather than as new inline comments. Write a custom rule's message as the fix, naming the allowed replacement and the file that defines it.

Compare old and new results on the relevant surface and evaluate whether the resulting structure is easier to understand. Judge that on two axes: layers to trace from question to answer, and mutable state to hold in mind. Prefer returns over mutation, locals over fields and fields over module state, and derive values instead of syncing copies; a new reader should find where a value comes from and what can change it in about 30 seconds. Actively look for structural **"code judo"** moves that eliminate entire branches, flags, or layers while preserving behavior, and question files sprawling past ~1,000 lines unless clearly organized. An unsupported cleanup or abstraction should not survive just because it was written.

Before removing old tests, map each to the contract it protects. A new interface-level test can replace a test of an obsolete private helper; it does not automatically replace a storage constraint, compatibility case, wire-format check, or concurrency invariant. Retain distinct contracts and remove genuinely duplicated coverage only within scope. A refactor succeeds when behavior stays pinned and a concrete future change needs less scattered knowledge, not when there are fewer tests or files.

## Verify claims, real load, and interactive surfaces

Before review, [try it for real](verification-methods.md#try-it-for-real-before-review). Check the exact artifact: source/build identity, configured tests, affected runtime paths, and shared consumers. Check **real-load scale** against expected concurrency (`N+1` queries, `O(n²)` loops on growing input, unbounded caches/lists, check-then-write races, per-process state that breaks across workers). For interactive CLI/TUI tools, drive them repeatably via an existing harness, `tmux`, or a short PTY script rather than ad-hoc manual guesses; for mobile apps, explore flows systematically with reproducible evidence.

Before finishing, name who consumes the output next (a reviewer, a worker, you after compaction) and what context they will have, then reread the result as that reader.

Once a change works and before you commit it, sweep the diff for what building it left behind (casts or redefined types that drift from the canonical one, dead helpers, debug output, placeholder text, wrappers the diff can remove). Fix those inside the changed area and list scope-widening ideas as one-line notes.

Review the change by the method in [PR readiness: review on two axes](pr-readiness.md#review-on-two-axes). Use [PR readiness](pr-readiness.md) for a PR/inherited-work task, [security](security.md) for trust-boundary or vulnerability audits, and [strategy and ops](strategy-and-ops.md) for database migrations, backups, deploys, or incidents.

For a disputed behavior claim, state the falsifiable claim, procedure, expected observations, baseline/treatment identity, and verdict: verified, not verified, or inconclusive. A missing valid baseline remains inconclusive. Reviewer consensus cannot replace empirical evidence.

For performance or slow CI, read [optimization](optimization.md). Read [usage accounting](usage-accounting.md) only for usage or cost instrumentation.

For sync, retries, payments, logins, queues and other risky state logic, and for any consequential race, state-machine or parser property poorly served by ordinary tests, read [state and boundaries](state-and-boundaries.md#model-check-risky-state-logic-by-default), which runs a model checker by default when the host can run one. Name the invariant, harm, bounds, assumptions, and connection to real code. Demonstrate the check rejects a broken variant and replay counterexamples; a bounded model result is not whole-product proof.

## Code comments

Code, comments, tests, and names describe how things work now; change history and rationale go in the commit or PR text. Drop residue that only makes sense to someone who watched the edit (notes that old code was removed, compatibility shims nobody asked for).

- **Separate pass:** review comments in a pass separate from the one that wrote them: preferably a reviewer on a different model family, otherwise any other reviewer; working alone with no second model, a later pass of your own with fresh context that reads the diff rather than recalling the intent.
- **Keep:** license headers, public-API contract docs, links to an issue that explains a constraint code cannot express, behavior forced by a dependency or platform you cannot change, and suppressions of style-only rules.
- **Replace with code:** a comment explaining a surprise in your own code marks a rename, extraction or type change to make instead; a suppressed rule that protects correctness comes back on with its cause fixed.
- **Warnings:** trace an "IMPORTANT" or "do not remove" claim in the code or its history before keeping it; when it holds, offer to encode it as a type, test or lint, then delete the comment.

## Repo guardrails

- **Agent-instruction file:** on write-authorized Standard and Deep repository work where neither `AGENTS.md` nor `CLAUDE.md` exists at the repo root, bootstrap a lean `AGENTS.md` (verified build/lint/typecheck/test/CI commands, non-obvious repo tooling, durable verification paths, and hard invariants) following [agent-instruction hygiene](writing.md#agent-instructions-make-the-next-action-unambiguous). Skip it on Light tasks and only propose it on read-only or plan-only work. When one of the two files exists, edit that one (its target, if it is a symlink) and leave the other uncreated; update an existing section in place rather than adding a second, and leave the user's other sections alone.
- **Wired gates:** on Standard and Deep repo work, check that configured guardrails are actually wired and runnable. Report missing, broken, or bypassed guardrails as an explicit finding rather than silently shipping around them, and run the configured gates deterministically.
- **Pre-commit hook, when asked to add a local gate:** run the fast staged-files formatter first, then typecheck and tests, using the package manager the lockfile names. Omit a script the repo lacks and say so; merge into existing config rather than overwriting it. Prove it with a commit through the hook on the work branch, or by running the hook's commands directly on plan-only or read-only work. Include a file with one staged and one unstaged edit, and confirm on a passing and a failing run that the unstaged edit survives and stays out of the commit.
- **Repeated corrections** become checks. A correction from the user counts the first time. Fix it, search for its siblings, save the rule in their words, and enforce it at the highest level that works within the task's authority, as [stop mistakes agents keep repeating](retrospective.md#stop-mistakes-agents-keep-repeating-in-one-repository) describes.
- **Locks and guards** can let work through when they crash, so test each one with a case it must refuse, a case it must pass, and a run where the guard itself breaks. A new lock logs what it would have stopped before it starts to block.
- **Destructive-command guard:** a pre-execution hook that rejects force-push, push to the default branch, hard reset, forced clean, forced branch delete, and discard-all checkout or restore, stating its reason.

## Pick what works, whatever its age

Once the job needs a tool, the one that does it best wins, even when it is brand new, a beta or version 0.1. New is not a plus by itself either. The test is whether it works here.

- **First try what the project already runs** on this job. When it cannot do the job or a gain the user would notice is missing, start from the newest tool that fits. What you know from training is old, so your first idea is usually the old default. Open the user's [new tools list](checkpoints.md#where-durable-facts-live) and their recent saves before you name any tool. The strongest recent one that fits the job is your pick, and the old default is the fallback. Try the pick on the hardest part of the real job and move to the fallback only when something fails. Do this unasked: the user saved these so they would get used.
- **Read recent saves, newest first.** A search can miss them, since it may need every word to match and may rank old posts first. An empty search proves nothing, so list the last two months and read them.
- **Then look past what they saved.** The best tool for the job may be one nobody has shown them. For each main part of the job, before you settle on a pick:
  1. Search the [makers list](checkpoints.md#where-durable-facts-live) for the job's words (`grep -iE 'mail|inbox'`). It holds recent projects by the people and teams behind what the user saved.
  2. Search GitHub by topic and creation date, about six months back (`gh search repos --topic email --created '>YYYY-MM-DD' --sort stars --limit 40`, then the same with plain words). Try two or three names for the job and read the whole page, since the best fit is often far down it. Set no minimum number of stars.
  3. When one looks good, look at what else its maker has built, and at the main author's own projects. Good makers rarely stop at one.

  These are leads, so open the readme, some source, the licence and the last commits before you name one. Add the good ones to the new tools list with how you found them, and tell the user about any that suit their other work.
- **"It's early" is not a reason.** Neither are few stars, one maintainer or no 1.0. A reason names what fails here: the run that broke, the feature this job needs and the tool lacks, the platform it does not build for. Without one, do not reject it or steer the user away from it.
- **When the user picked it, start with it.** Mention a real limit once, in one line, and get going. Close a gap before you propose dropping the tool: write the missing piece, find another way in, or keep that one part in something else.
- **Being new changes how you hold it.** Pin the exact version or commit, keep the checks that proved it works and rerun them on every upgrade, and keep it behind a small boundary where that is cheap. Check its licence, who publishes it and what it runs when it installs, as for any package. Where a failure could lose data, money or access, it also passes the failure cases before it touches anything real.

A major addition still needs the user's OK under the [approval rule](compatibility.md#permissions), and that ask leads with the new tool as your pick. A tool the user named already has it.

## Grade a new dependency

Check the [research library](checkpoints.md#where-durable-facts-live) first, hold the pick to the [no-memory rule](open-ended-builds.md#2-choose-the-route-with-evidence-not-habit), and record the result there. When evaluating a new dependency or library on a real problem, prototype it on a gnarly case and grade six axes: **API nuance** (fewer subtle footguns and choices improve reliability), **type safety**, **testability**, **cyclomatic complexity added**, **documentation quality**, and **deployment impact**.

## TypeScript typing rules

In TypeScript and similar languages:

- Model variants as a union with one literal tag, not optional-field bags.
- Brand identifier primitives only through a guard that really checks.
- Type external data `unknown` and parse it with the schema library the repo already uses, deriving the type from the schema.
- Narrow by tag, then `in`, then `typeof`/`instanceof`, then an honest guard. Use `as` only after validation, and `satisfies` instead of `as` for literals.
- End switches with an exhaustive `never` check.
- Strengthen a loose type (a non-empty tuple, start plus duration) only where it forces `!`, a cast or an impossible-case throw.
- Derive types from generated schemas (`Pick`, `ReturnType`) before declaring new ones.
- Pass an options object rather than swappable positional arguments, except on hot paths.

## Setup script for human-only steps

When a task requires tedious recurring manual steps only a person can do (credentials, external dashboards, `.env`/CI secret entry), offer a small step-by-step interactive setup script rather than walls of prose. Use it only for steps you cannot do yourself. For a user who does not work in a terminal, give the same steps as clicks in their browser, one at a time, and collect each value through the host's private secret input when it has one; never hand them a script.

- Read `.env.example`, config and CI secret references first; for every value know where the person finds it, where it is written, and whether it is secret.
- Prove a captured credential with one read-only API call before calling setup done; dashboards often show masked placeholders that look like real values.
- Give exact click paths, and ask or check the docs where you do not know the current UI.
- Each stage does one task and shows progress. Open the URL before asking for its value, hide secret entry, confirm git ignores the file before writing a secret into it (`git check-ignore <file>`), write values idempotently, and confirm before anything irreversible.
- Check it with `bash -n` and shellcheck and trace that every CI secret name matches, but leave running it to the person.
