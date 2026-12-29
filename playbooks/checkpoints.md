# Compact continuity

Use the project's existing findings/work-log convention. Otherwise keep one task-specific note in the workspace or temporary directory. A one-step edit may keep its record in working context. Write only to this task's note, and keep private raw sources unpublished.

Load [long runs and handoffs](long-runs-and-handoffs.md) when you write a handoff document, switch into a focused sub-mode, leave a run unattended or running for hours, rebuild context from earlier sessions, or resume after a gap (the skill files may have changed).

Keep only what the next worker needs:

- Workflow pin (top 2 lines of the file). Line 1 is an instruction, not a label: `After compaction or resume, before any edit or dispatch: load masterclass with the host's skill tool (or read <abs path>/SKILL.md), then <abs path>/playbooks/delegation.md in full and any playbook for work you do yourself (one read each); worker briefs open with the role-card line; re-load the host's deferred tool schemas before calling them.` Line 2: active depth, the [sentence for your mode](delegation.md#modes) copied word for word, the project card path, the user's standing directives quoted (for example "just orchestrate", a preferred reviewer, an active slow call), and settled invariants vs. slice-specific freedom. Workers get the role-card line from [delegation](delegation.md#brief-workers-with-role-cards), never this reading list. When a batch has a status map, its line 1 carries the same instruction, and a brief to a lead names that file as the first thing to open.
- **Migrate an old pin.** If line 1 holds an older format (a reading list for workers, a brief template, or no mention of role cards), or line 2 gives only the name of the mode, rewrite both lines to the form above before the next dispatch. A compacted orchestrator rebuilds from line 1, so a stale pin brings the old workflow back.
- Contract: outcome, scope, finish criteria, authority, exclusions, pending user decisions.
- Identity: repository/branch/base/HEAD and dirty-file or artifact hashes; runtime build/bundle identity when relevant.
- Requirements/aspects: a [status](#status-glossary), the decision/procedure changed, and a raw evidence pointer.
- Decisions: settled, proposed, or unknown; source/authority, consequence, owner/next step. For a costly choice, link the assumption to the decisions and checks that depend on it. If it changes, reopen those decisions and mark affected checks stale until rerun. Record the expected result beside the choice. When evidence arrives, compare it with that expectation and say what to repeat or change before reusing the decision.
- Work: lane owners, changed files, integration status, next action, owned processes/resources and cleanup plan.
- Evidence: check/procedure, UTC timestamp, source identity, surface, real/fixture/static mode, result, raw pointer, uncovered boundaries. Mark whether a later change can undo it ("CI green" can expire, "the import ran at 14:02" cannot), and for one that can, who rechecks it and when.
  - *Field note:* take every timestamp from the clock (`date -u +%FT%H:%MZ`) at the moment you write it. A time estimated from memory drifts by hours across compactions and corrupts the timeline the next resume relies on.
- Review: exact target, independence, findings, disposition, checks invalidated by later edits, and the per-package `rounds` column (count, reviewer family, last verdict) that the [round limits](delegation.md#review-round-limits) read.
- Blockers: failed gate, attempts, reason, exact missing input/capability/permission, owner, next permitted action.

Keep logs/screenshots outside the compact note, with redacted pointers. This record contains operational facts, not hidden reasoning or new authority. Rewrite the note in place rather than appending narration, and keep pointers to the original logs and history.

On resume compare the latest request/permissions, repository and branch, dirty state, artifact hashes, process/build identity, and evidence availability. Reopen relevant sources. Same HEAD with a changed working tree is different evidence. Mark mismatched checks stale, inspect intervening edits, and rerun affected gates. A previous done label cannot settle today's acceptance or override a denial. Recover missing decisions from primary sources, especially the latest correction and authority; an item the summary omits stays unresolved until a source settles it. When picking up another session, read its last messages, then scan back for decisions; reconstruct what landed from git, not the narrative, and name the resume point. Keep finished work whose identity still matches; re-verify on the real artifact only the inherited claims the outcome rests on. No host transcript access is assumed.

**Drift canary.** One orchestrator owns the delivery across compactions rather than handing it to new threads. Small standing rules and formatting invariants slip before facts do; when one drops, refresh the checkpoint (pin kept at the top) and reload as the pin says.

**When work changes hands**, record the last accepted revision, pending diff, exact next check and which inputs may travel. Have the incoming worker use only the brief, checkpoint and linked materials to locate the work and repeat the last safe check. Fill any gaps they hit before they continue.

## Status glossary

Each status word means one thing everywhere in this skill. Pick the word set for the subject: a read receipt is never acceptance. A machine-readable ledger with its own declared schema keeps that schema.

| Subject | Words |
|---|---|
| Requirement or aspect row (the requirement-to-evidence map) | `pending`: not done yet. `applied`: changed, not yet checked. `verified`: checked with evidence on the current artifact. `blocked`: stopped on a named missing input, capability or permission. `deferred`: postponed by a decision, with its owner. `n/a`: does not apply, with the reason. |
| Guidance (a playbook, skill or procedure) | `read`: loaded only. `applied`: followed in the work. `adapted`: followed with a stated change. `unavailable`: missing on this host. |
| Worker report `STATUS` line | `PASS`: the brief's Done is met, with evidence. `ISSUES`: the work or review finished and found problems, listed. `BLOCKED`: cannot continue; the blocker is named. `PARTIAL`: handed back early with a checkpoint path. Role verdicts follow it ([reviewer](roles/reviewer.md)). |
| Visual feedback item | `open`; `fixed` (a rendered capture shows it); `approved` (the user accepted it, and it becomes an invariant). |
| Work thread or PR | `merged`; `open PR`; `in flight` (work under way, no PR yet); `verified uncommitted`; `reverted`; `planned`. |

## Keep evidence recoverable

- **Full output first:** for potentially large outputs, save the complete result in a task-owned file before displaying an excerpt when tools support it. Record size/path and inspect targeted ranges. If output was truncated, recover the relevant complete evidence before drawing a whole-result conclusion.
- **Reusable scripts:** keep verification harnesses, oracles, probe and capture scripts in the workspace as [project commands](verification-methods.md#turn-repeated-verification-into-a-reusable-tool). When one turns flaky, fix it once (stable waits, visible-only selectors, one retry) rather than rewriting it per run.
- **Small checkpoint:** keep it under ~12 KB. Replace a changed row with its current value and move superseded history to a sibling `*-history.md` rather than nesting "(was: …)" chains. Load a compact index on resume rather than every historical file, and prune stale or superseded entries during handoffs.
- **Raw record first, summaries derived:** keep command logs, transcripts, and source excerpts append-only, and treat the checkpoint and notes as views that point back to them. When a detail is missing after compaction, search the raw record before trusting a summary. For long research, update one running synthesis per new source and flag contradictions with earlier claims.
- **No export by saving.** Saving output grants no right to share or export the sensitive data in it.

## Pausing

Pause only when the user asks; "keep going" or "going to bed" is not a pause. Workers follow their own hand-back rules in [worker rules](roles/worker.md#stay-small-never-lose-state).

- **Pause:** finish or back out of the current step, start nothing new, and hold the queue. Send every worker a no-writes hold, as a live message where the host supports it (site leads relay it to their players), and collect where each stands. Take no irreversible step to pause.
- **Stop now:** stop without finishing the step, send the same no-writes hold, and save what is there.
- **Then, either way:** save uncommitted work where it survives, add one line on the paused work to the project's shared notes when other threads work there (so nobody builds it twice), write a resume note (intent, progress and what is verified, state, next steps, key files, gotchas, a pointer to the decision log), and send the progress card ([open-ended builds](open-ended-builds.md#5-report-in-the-users-terms)) or a reply saying what is on disk versus only in your head, whether the tree is clean, and the first action on resume.
- **Waiting on a user decision:** first keep working on every part that does not depend on the answer, mark the waiting part `blocked` with its question, and stop only when nothing else can go ahead without the user. Before stopping, update the checkpoint even if nothing was built: the exact pending choice, artifact links, reviewer status, the next permitted action, and still-valid operating facts such as the user's dev URL, port, and launch command.

## User calls

The user may use these words at any time, or plain variants ("hold on" for wait; "just finish it" or "ship it" for just get it done). Each one forces its action. The [first-use guide](onboarding-and-resources.md#first-use-one-short-intake) introduces them.

| Call | Required action |
|---|---|
| wait | Stop at once, save progress as Pausing describes for **Stop now**, and do nothing further until the user speaks. |
| reset | Save progress, show in plain words what gets set aside, confirm with the user, stop or retire players and queued work on the set-aside plan, then re-plan from the brief. "Start over", "new idea" and "different game" count as reset. |
| slow | One step at a time. Show each step's result and wait for the user's OK before the next. Players are dispatched one step at a time too. Lasts until the user says otherwise; record it in line 2 of the Workflow pin, or in working context when there is no pin. |
| just get it done | Finish the current goal at its Done, drop below the default [mode](delegation.md#modes) where that is quicker, and skip optional refinements and extra scope. Required checks still run. |
| green light | Approval for the step or plan just shown. The conditional-reply rule in [Permissions](compatibility.md#permissions) decides what counts. |

## Feedback ledger for visual and taste work

Split each piece of user feedback into item rows (`item | status: open/fixed/approved | render evidence path`) and mark an item fixed only with a rendered capture. Approved items become invariants listed beside the Workflow Pin (logo placement, header material, footer texture, picked references); changing an invariant, even for performance, needs the user's OK first. Re-read the ledger before each new round and report against its rows. On a picture the user marked up, whatever is not marked stays as it is. When the user sends a screen recording, extract frames and the transcript at each moment they point or react, and enter each as a numbered ledger row before fixing. Give each moment what was heard and what was seen as separate fields, and fill each only from its own track. State the span actually processed against the full length, and report blank, black or frozen frames as a decode failure rather than content.

## Where durable facts live

Persist only what code, git and primary files cannot give back: user decisions, constraints, non-obvious findings, open progress. Durable notes carry dates and source identity, not timeless claims about changing code; update stale facts explicitly. Each kind of fact has one home:

- **Task checkpoint** (this file): this task's state.
- **Host memory:** standing user preferences and directives. Memory holds a pointer to the skill by name, so each skill edit reaches every session; brief formats, reading lists and workflow steps stay in the skill files. When a remembered rule changes, rewrite it in place. Record a pointer to the skill, never an instruction to skip reading its files.
- **Project agent instructions (`AGENTS.md`, `CLAUDE.md`) and the [project card](delegation.md#project-card):** facts every agent on the project needs, written as [agent instructions](writing.md#agent-instructions-make-the-next-action-unambiguous). Like memory, they name the skill rather than copying its workflow.
- **Project wiki or docs folder:** reuse the project's existing findings/knowledge convention; starting a new wiki is the user's choice. When the user keeps one or asks for one, read its index and the relevant pages before a decision or a brief. When a durable fact arrives (a decision, a correction, a worker finding), update every page it touches plus the index, once. Cite sources rather than copying them in, add a new dated claim and mark the old one superseded rather than rewriting history, keep a list of what it cannot answer yet to ask the user in one short batch (a voice interview works well), and now and then delegate a pass for contradictions, orphan pages, missing links and claims newer sources have overtaken.
- **Profile** (host memory or `~/.config/masterclass/profile.md`): plans, budget limits, standing permissions, the default mode and the **Past projects** list, as the [intake](onboarding-and-resources.md#first-use-one-short-intake) describes.
- **Research library** (a `library.md` beside the profile file, or host memory) holds the user's picks of tools, models and approaches across projects. Each entry gives the pick, its date and its evidence. A new project checks it first, before outside research ([choose the route](open-ended-builds.md#2-choose-the-route-with-evidence-not-habit)), and every decision record writes or updates its entry. Keep it only where the user agreed to a profile; without that OK, picks stay in the project's decision log. A pick that changes gets a new dated entry, with the old one marked superseded.
- **New tools list** (a `new-tools.md` beside the profile file) holds recent tools the user saved or mentioned, grouped by kind of job, one line each: name, date, what it does, link, and `used` or `failed: what broke` once someone tried it. Keep untried research leads in a separate dated section. Only reading saved posts advances the `Read through` date near the top. Before you use it, list the saves newer than that date, update the relevant entries, then move the date. For a familiar tool, compare the saved example with how you use it. Fold a better method, limitation or test into the same entry. Make it the first time you need it, from about two months of saves, when the user has a profile and a bookmarks tool. Keep it private, and paste the lines a cloud helper needs into its brief.
- **Makers list** (a `makers.tsv` beside the profile file) holds recent public projects by the people and teams behind the user's saves. [`scripts/makers.py`](../scripts/makers.py) builds it in about a minute from any text that holds their GitHub and post links, such as a saved posts export plus the new tools list. Search it with `grep` and never read it whole. Build it the first time you need it, and again when it is more than two weeks old or the user saved a lot since. Keep it private too.

## Between phases and on return

- **At a phase boundary**, choose in this order: continue in the same session; clear and start fresh from the checkpoint; write a handoff (only for a new tool, folder, person, or a forked side task); hand the next phase to a worker; compact last. Keep clarification and the spec or tickets that follow from it in one context. Decide only at a boundary; mid-phase, keep going or hand the remaining slices to workers. Continue wins when the next phase needs this one's reasoning verbatim; clear only when nothing here matters next, since clearing loses the why for good. When compacting, name what the next phase needs kept. Leave the host's own compaction setting alone. Compact earlier, at the nearest boundary, when the session drops a standing rule, repeats finished work or rereads files it already has.
- **On return**, open with what waits on the user. Give each item your pick, the evidence, and the risk (even "low"). For a consequential design choice you made without direction, show the strongest alternative and what the user would gain or lose by switching. End visual work with a table of the choices the user did not ask for, one row each: the decision, the options considered, and why. Log each row as you make the choice, so the user can overrule by row. Keep the narrative under about 100 words, and mark done only what no longer needs the user.
- **What waits on the user:** only decisions they alone can make (a product choice, an approval, an irreversible step, access you lack), including earlier ones still open. List only real decisions, and name in one line the work you can still do yourself. Write each item for a reader who skipped everything earlier, naming the thing in plain words, saying what it changes for them, and linking the artifact or PR. Gather read-only and check every number against its source. When one decision covers several items, give the decision and your pick once, then one line per item, riskiest first; for a choice between options, give each option's gain and cost. Write "unknown" for a missing fact the decision needs. Skip hashes and paths unless the user needs them to act, and add a small picture (about six boxes at most) only when it explains faster than a sentence, drawing only screens you captured. To discuss part of a drawing, diagram or long screen, keep that part lit, dim the rest, and number the notes to match your items. When the user is away from the thread, ask through the host's question tool, since a question in an ordinary message looks like finished work. Put the link, the block, the options and your pick inside it, and ask only when no work can continue without the answer.

## Example of a useful resumption note

For an import change, a compact record might say:

- Contract: CSV import preserves row order and rejects malformed headers; local implementation only.
- Current artifact: named source revision plus dirty-diff fingerprint; app instance and build ID recorded separately.
- Verified: parser fixture with quoted commas and duplicate-row replay, with exact command and raw log pointer.
- Open: real upload-to-persisted-record journey; a fixture never exercised authentication or storage.
- Decision: unsupported columns are ignored only because the supplied spec says so; duplicate header policy is unresolved.
- Next: inspect the existing upload handler, then run one test upload against the named test target; production data stays untouched.

This is more useful than “backend done, frontend in progress.” A next worker can recover both the work and the limits. Preserve the input that produced a conclusion as well as the conclusion, especially a rejected design, an unresolved user choice, or a non-obvious regression case. If a pointer is no longer readable, treat the fact it supported as unverified until recovered.
