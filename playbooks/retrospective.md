# Evidence-led retrospective

Use when the user asks for reflection or for workflow improvement. When the user has asked for ongoing improvement of delegated work, retro about one worker run in five, failed or friction-heavy runs first, and decide yourself which findings to pursue rather than handing back the whole list. Bound the source set: sessions, dates, project, query, and included/excluded artifacts. Inspect relevant original user turns and tool/result pairs rather than treating an assistant summary as proof. Distinguish a confirmed failure, a user report, an untested claim, and a plausible cause. Report coverage and unavailable sources; a sample is not an exhaustive audit.

Before changing a tool or workflow, use its documented interface for one real task through completion or the first blocker. Count extra recovery calls and record the first step where recovery requires undocumented or private knowledge. Separate defects, friction and behavior to preserve.

For each candidate record: event and source pointer, observed impact, mechanism, existing safeguard, proposed prevention, and a regression scenario. Read existing checks and CI before inventing another check. Determine whether the check was absent, not run, or running against the wrong artifact.

When revisiting advice, compare the action it recommends with an actual run. Call it covered only when a run or a focused probe shows the current process catches the same failure. Mark missing evidence unverified. If the process misses, [trace why](#trace-failure-to-the-missing-mechanism).

## Choose the strongest fix

- **Fix order:** prefer a better structure/API/type constraint, then deterministic validation, a fast local hook, or a behavioral test (prose rules are polite suggestions; deterministic checks enforce), then concise guidance where judgment is unavoidable. Make a rule a lint only when code can detect the problem reliably, with few false positives, and the error can name the fix; otherwise keep it as guidance. Record each accepted rule with the evidence behind it and who approved it. Write the guidance itself by [agent instructions](writing.md#agent-instructions-make-the-next-action-unambiguous).
- **Route by failure:** navigation failures go to precise pointers, context failures to bounded artifacts/handoffs, and recurring judgment mistakes to review criteria. Also look for expensive tool calls a cheaper command or tool would replace, and for facts the agent needed but could not see (dev-server logs, read-only access to a third-party service) that a small access change would expose. To find where agents lose time, measure it from the raw logs as [faster tools](speed-and-cost-sweeps.md#faster-tools) describes.
- **A correction from the user counts the first time.** Save it in their words and act on it. A rule you infer yourself needs two incidents.
- **Every new rule earns its place:** it answers a real failure, replaces or merges with an older rule where it can, and gets a date to be tested again. Delete a rule that fails that test, or one whose mistake can no longer happen.
- **Housekeeping:** periodically audit stale worktrees, orphan processes, and obsolete instruction bloat.

## Distill visual and taste corrections

After repeated visual or taste corrections, distill concrete anti-patterns and chosen preferences into compact project-local rules:

- Inspect **all five correction signals**: explicit pushback, silent user edits in files you wrote, repeated nudges (record the final landing value, not the intermediate steps), reverts/rejections, and confirmed non-obvious choices. Filter out one-offs you inferred.
- **For a team or a long history,** start with one screen or component type where the same comments keep coming back. One helper only collects comments and before and after examples. A second groups them and marks each as a proposed rule, example, lint check, test case, open gap or no change. A person decides.
- **Record each accepted rule** with where it applies, the decision, the reason, the evidence, the exceptions, and one good and one bad example. Keep a list of areas with no rule yet, so an agent asks there instead of guessing.
- Generalize to the **component class level**: not one instance, and not an over-broad universal ban.
- **Mark every inferred why** as inferred, for the user to confirm.
- Prefer a lint rule or token restriction over prose when the pattern is matchable in code.
- **Write down what the user said, propose what you inferred.** A correction they gave goes straight into the project's `DESIGN.md` or agent instructions (which must point to `DESIGN.md`). A lint rule or test that enforces it goes in with the fix. A rule you inferred, or a new project skill, waits for their yes.

## Stop mistakes agents keep repeating in one repository

Assume each contributor sees only the files it opened and copies the nearest example. For each correction, find the file or doc the agent copied and fix that first, because a new rule loses to an example that contradicts it. Keep prototype code out of reach of the production build. Group past mistakes (commits, reverts, review comments, workaround comments) into classes, counting a class once the user corrected it, or once it happened twice without a word from them, and fix each at the highest level that works: one owner per state and one supported way per task, deleting old paths an agent would copy; then types; then a lint or CI check whose error names what to use instead, failing only on new instances when the pattern is already common; then a behavior test; docs last. Show each new check failing on a real past mistake, run the same command locally and in CI, and allow an exception only as an entry in the lint config's exception list ([ratchet](engineering.md#refactor-hold-behavior-constant)), with a reason, an expiry date and a human's approval. Roll out a new gate in observe mode first, logging what it would block and reviewing the false positives, then enforce it with a reasoned escape once it has caught real cases. Keep a table in the agent instructions pairing each rule with its enforcer; a correction whose rule exists unenforced is a repeat, so enforce it higher, and drop a rule once its mistake can no longer happen.

## Trim and test agent instructions

When trimming or tuning agent instructions, list each file with its size and sort every claim: restates code or types (delete), mechanically enforceable (move to a type, lint, or test, then delete the prose), or judgment code cannot hold (keep, short). Before testing whether a rule can go, add a case that reproduces the failure it was written to prevent. To test what remains, compare full, reduced, and minimal instruction sets on one or two real tasks with a rubric and a prune rule fixed before running, at least three isolated runs per set, a check of which files were actually opened, and blinded grading. Report an unrun comparison as unrun.

For a blinded comparison of instruction variants:

- Hide the test from candidates: no eval, test, judge, rubric or benchmark in any path or prompt they see, an organic user request, no mention of other candidates, and no request to list what they applied. Judge rule-following from the files they opened and the output, not self-report.
- Fix the variants, tasks, checks, exclusion rule and promotion threshold before running, against an unmodified control on the same task and model. Pilot the baseline once for ceiling or floor effects. Use a 3–6 item rubric only where checks cannot decide.
- Before scoring, decide which checks judge an event even if later corrected and which judge the final state. Test the grader against hand-labeled valid alternatives, near misses, abstentions, early exits and corrected errors. Give it the true and the false version of the same claim and credit it only when it gets both right, since a grader that rejects everything looks strict. Keep each step's score. A failed or missing required step fails the run regardless of the average.
- Count every assigned run, dropouts included, before slicing to the runs that complied. Gaps inside the spread are inconclusive.
- To tell a real difference from noise, fix crashes and setup failures first and report them apart from scores. Run both sides at each size before growing: a few tasks, one full run, then repeats. List the tasks only A passes and only B passes. A lopsided list that repeats points to a real difference; one that changes between runs points to noise. Rerun each flipped task before crediting the change, and spend further repeats only on the unstable ones.
- The judge sees sanitized labels and scores both sets in one pass; for pairwise judging, swap the order across two passes, count flips as ties, and check whether winners are just longer.
- Read every output yourself; disagreement with the judge means bias or an ambiguous rubric. For prose or judgment, give the user blinded baseline-versus-variant pairs.
- Keep operational, security and policy guardrails until enforcing code exists and passes, and delete the prose once the check that replaced it passes.

**Optional experiment on evaluation wording.** If you suspect the test setting changes behavior, you may run a separate paired trial within budget. Give fresh sessions the same held-out task, once as ordinary work and once explicitly labeled as an evaluation. Keep the model, tools, limits and hidden checks identical. Repeat any difference before reporting it. Keep these trials out of promotion scores and draw no conclusion about motive.

## Evaluate a skill

- **Cases:** build them from shipped before-and-after examples, hold some back with their expected results hidden from whoever edits the skill, and run every case without the skill as a baseline. Test each rule as a pair from the same starting files: one request that must trigger it, and a twin with one line changed that must not. When a new strong default might overreach, the twin is a neighboring legitimate task. For a claim that practice improved a skill, test an unfamiliar related task, then repeat the original to check retention. Score the two separately.
- **Runs:** give a fresh evaluator the skill, a realistic request and raw inputs, withholding the expected response and the author's diagnosis. Ask for the actual requested artifact, not a recitation of the skill, and review outcome and side effects afterward. Run the baseline from an empty folder with no inherited instruction files, memory or installed skills, and label any run that could not avoid them as possibly contaminated.
- **Scoring:** score separately whether the agent loaded the right reference and whether it followed it, and whether the result is correct apart from whether it matches what shipped, since shipped work can be flawed.
- **Paid runs:** before a paid eval, write the decision each outcome triggers, planted decoys and a spend cap; dry-run it free, then run a priced pilot the user approves. Trust a judge only after it agrees with hand labels, comes from another model family, and catches a planted broken case. Keep briefs, outputs and reviews in a durable project folder so a later retrospective can audit them.
- **Reviewers.** Evaluate a code reviewer on past incident or revert PRs with one-line answer keys, use clean merged PRs as an over-flag control, keep tuning and test splits separate, and report recall at each stage.

## Mine a session for skill edits

Look for user corrections, commands and quirks discovered the hard way, context the user supplied that could have been fetched, checks skipped or run on the wrong artifact, and skills that should have triggered. Keep a finding only if it will hold in six months, changes what a future agent does, and routes to an existing skill that does not already say it; drop drifting details (hashes, versions, counts), tune the trigger of a skill that should have fired, and send anything a check could enforce to a backlog. Keep rejected suggestions with the reason and the evidence that would warrant reopening them. Present accepted, rejected and backlog items, wait for approval, and fix a misbehaving skill in its own change, not inside feature work.

## Discipline gates for skill or instruction changes

- **Durable-learning counterfactual:** write a persistent learning or rule only if removing it would cause a future engineer reading the final code, tests, types, and existing docs to repeat the mistake or redo substantial investigation. Effort or diff size alone does not earn a new doc. Store it where [durable facts live](checkpoints.md#where-durable-facts-live).
- **Incidents as recurring evals:** convert every confirmed incident or revert into an expert-checked regression or eval case. Promote a missed review finding to a standing review rule only when it recurred in at least two changes and can be recognized from a diff, and give each rule that diff trigger so a reviewer checks only the rules whose trigger matches. When changing review prompts, tools, or workflows, keep the change only if it improves performance on the eval suite without regressing neighboring legitimate work.
- **Measurement-first retuning:** make the smallest change supported by observed failure evidence, test it against a realistic new scenario plus a nearby legitimate request it must not obstruct, and remove obsolete rules once deterministic checks cover them. When tuning for a new model, measure baseline failures first and rewrite only what they show. Keep private transcripts and account details out of any distributable package.
- **Config-change gate:** after any change to agent settings, skill catalogs, plugin sync or symlinks, load-check every skill the user keeps on each affected agent (it resolves, its folder is not empty, it is listed) in the same turn. A trim that breaks loading can go unnoticed for many hours because nothing errors. After editing agent instructions or permission settings, check that no instruction requires a command the permission rules deny and that no rule pre-approves a command another rule denies.
- **Lost sentences:** before publishing an edit to a skill or agent instructions, compare it with the last published version and give each removed or reworded sentence a reason: kept in other words, moved to a named place, or dropped on purpose. `sync_check.py` in this package's scripts folder lists them and fails until each has one. Point it at the git checkout or a clean export, since leftover copies in any other folder can make a lost sentence look kept.
- **Locked pieces:** when a rule change affects work the user already approved (designs, copy, kept components), re-check those [invariants](checkpoints.md#feedback-ledger-for-visual-and-taste-work) against the new rule and report which would change, leaving them as they are until the user decides.

**Personal working-style skill:** mine only this workspace's recent sessions, in two or three slices, and keep a pattern only when it appears in at least two; then confirm with one or two multiple-choice questions and one open question. Write a section only for a rule that differs from defaults ("short paragraphs; tables when comparing options", not "communicate clearly"), and on an update read only the history since the skill last changed, keeping rules nothing contradicts. Ask the user whether it reads like them.

Exit with ranked findings, concrete changes within the requested scope, their checks, and unresolved limits. Global instructions, hooks, schedules and tracker issues are proposals for the user to approve, and one retrospective ends the round (no retrospective of the retrospective).

## Trace failure to the missing mechanism

Build the causal chain from the actual record: what the user wanted, what information was available at the decision, what the agent chose, what happened, and which safeguard could have intercepted it. After a correction, ask what the agent would have needed to see to get this right the first time, and supply that file, fact or access. A disappointing outcome is not enough to infer that the agent ignored a rule. Check whether the rule was discoverable, specific enough, actually followed, and capable of preventing this failure.

Useful diagnoses and fixes differ:

- The right file existed but was never reached: sharpen the trigger and pointer, then test discovery on a fresh request.
- A known check existed but was omitted or ran against stale output: repair the execution path or identity gate before adding a duplicate test.
- The check ran and missed a real failure: add a discriminating case or improve the observable contract, then demonstrate failure before repair and success after.
- Review repeatedly disagreed about taste: encode concrete decision criteria and contrastive examples, retaining space for the brief's exceptions.
- Agents raced on shared state: change ownership or isolation; a warning to “coordinate carefully” is weaker than removing the collision.

A rule that fixes a redesign but burdens a typo edit is not yet well scoped. Replace the weak instruction rather than stacking a second contradictory one. Keep a clear limit: this is evidence from the inspected runs, not a model-wide reliability estimate.
