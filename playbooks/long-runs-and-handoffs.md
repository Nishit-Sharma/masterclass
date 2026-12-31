# Long runs and handoffs

Branches of [checkpoints](checkpoints.md) that only some runs reach. The checkpoint format, the [status glossary](checkpoints.md#status-glossary) and [pausing](checkpoints.md#pausing) stay there.

## Write a handoff document

- Open with the clock time it was written, and tell the reader to recheck live state (branches, PRs, issues, processes) before acting on it.
- **Taking over a watch:** record current state as the baseline and reconcile outstanding work with the handoff. Treat only later changes as new events. When a parent change lands, recheck each sibling against the new base.
- Point to specs, plans, ADRs, issues and diffs by path or URL instead of copying them, and name the playbooks the next agent should load.
- **When the lead or the provider changes,** include the full [sentence for your mode](delegation.md#modes), every helper still running, and every result that arrived and nobody has read. The new lead reads those results first, and checks that a provider [has credit](delegation.md#plan-limits) before sending it work.
- Shape it by what the next session will do.
- Write for a capable, trusted colleague. Give the goal, decisions and why, what failed and the next step, and leave out warnings it does not need.
- Redact secrets and personal data, since it may become another agent's prompt.
- To seed a new agent from it through a shell, pass the file's contents (for example `"$(cat file)"`) so the shell does not expand `$` or backticks, and give the agent a descriptive name.

## Hand off into a focused sub-mode

Checkpoints also serve mid-task: hand off cleanly into a focused sub-mode (for example spec clarification, then a UI prototype, then back to the spec) carrying only settled constraints, then return the chosen direction and evidence to the parent loop.

## Run unattended or for hours

When the user steps away or a run spans hours, keep an append-only decision log.

- **Rows:** one per decision point, not per action: a fork chosen, a unit finished with its check result, a pivot or revert with its trigger, a blocker, a fixed gate, and one row per loop iteration. Add a `start` row for each resumed run.
- **Columns:** time, phase, decision, why in plain words, an evidence pointer (commit, `file:line`, artifact path; never a paragraph), result. If the log may open in a spreadsheet, prefix cells starting with `=`, `+`, `-` or `@` with a quote.
- **Before handing back:** check each row against what actually happened and mark wrong rows superseded. End with an "Attention" list, from a reviewer of another model family when one is available, otherwise labelled self-review. The Attention reviewer flags weak evidence, verification claimed without proof, premature or symptom-patching choices, and gaps a skim would miss.
- **Before leaving a run unattended:** get Done as a check every iteration can run (a duration is not a finish condition), an isolated worktree or copy, the routine permissions it would stop for answered in advance, and an exit (stop and write up why if stuck past an agreed time). Leave a loop alone only after its checks have been seen to catch bad work. Before trusting a recurring or resumable job, interrupt one run after a checkpoint and rerun it. It must resume from saved state without redoing finished units or repeating a delivered effect such as a PR, message or charge. For a server or sync path, kill it again and again while actions stream in, then compare what it confirmed with what it kept; none may be missing.
- **Finish check in a stop hook:** where the host can run a hook when the agent tries to stop, and the user agrees to add one for this project, put the Done check there. A written rule can be lost in a compaction, and the hook still runs. Run one fast script before edits to record the baseline. Before each retry, compare failures with that baseline and the current phase’s scope. Allow an expected failing test during the red step and require it to pass at completion. Retry only actionable failures in scope. Stop retrying on an unchanged failure or after three tries and report what remains. Keep that count yourself: Claude Code ends the turn after eight blocks in a row, but any tool call resets its count. Its `stop_hook_active` input says a stop hook already kept this turn going. Prove the hook catches a deliberate regression and rerun the Done check before accepting.
- **Scheduled jobs:** A new one earns trust in steps, as [Permissions](compatibility.md#permissions) says. Wake on an event where you can, and otherwise let a cheap check decide whether anything needs a full run. Check that the scheduler is running and the job enabled. Verify its time zone, next run times and handling of runs missed during sleep. A manual run bypasses the schedule.
- **What a repeating job remembers:** a short watch, such as one PR until its checks pass, stays in its conversation. A job that repeats for days starts a fresh session each run and reads two small files: the instructions, written once, and a state note of under ten lines that each run replaces. The note names what was checked last, what is still open, causes already ruled out and the exact list to look at next. Fresh without that note costs more than staying, because every run digs up the same facts again. A summarised history is no substitute: it keeps far more than the job needs. Never wake an agent only to keep its cache warm. When the bill matters, compare the price of a finished run both ways, not the token count.
- **Long waits:** watch the exact check and revision, file or process with a slow heartbeat as fallback. Define what to do on success, failure and timeout. An empty check supplies no evidence of change. Without a watcher, set the interval to when a fresh result is worth checking. A wake with nothing to act on ends without a message.

## Rebuild context from earlier sessions

- Pin the window (default the last week), topic and workspace, and say them back. "All" means all; a sample is reported as a sample.
- Search session records newest-modified first, grep the topic before reading, and read only matching parts.
- When the topic names a feature, file or bug, also sweep the shared record (tracker, PRs and reverts, error reports) for what was tried and did not hold and what users still report; an empty source is a finding.
- Check each surfaced PR, branch and ticket against its live state.
- Return at most five capsule bullets, one line per thread with one [status](checkpoints.md#status-glossary) (merged, open PR, in flight, verified uncommitted, reverted, planned), the recurring problems including reverted fixes, and the single next move.
- **Returning to an old thread:** first check whether the work is still needed. It may already be merged, fixed another way, removed from the default branch, or further along in another PR. When the evidence is clear, recommend dropping it and list what would be closed. Otherwise bring the branch up to date within your authority, then report what this is, where it stands, what is left, and the one next step.

## Reload a skill edited mid-session

When this skill or a role card changes while you run, reload the changed files before your next dispatch. On resume after a gap, compare the skill files' modification times with the checkpoint's last update and reload any that are newer; a session that slept through an edit otherwise keeps the old rules.
