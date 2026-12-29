# Bounded delegation and integration

Use agents when the host supports and authorizes them and the [mode](#modes) allows. Delegate independent research, disjoint implementation slices, or fresh review where it improves the result. For idea generation, give each worker the same brief without the others' output and merge only after all have returned. For open-ended building, do the opposite. Start workers in small batches a few minutes apart, and give each batch the list of what earlier ones have claimed. Keep tightly coupled edits and sequential hypothesis testing under one owner; parallel activity is not throughput when workers race on the same state or duplicate hypotheses. For measurable-metric hillclimbing, validate the eval first in your own lane. For a [best possible](best-possible.md) run, give moonshot ideas their own lane beside the main one, feeding results back into it. For several metrics or journeys, give each its own lane with one benchmark, one owner who accepts its changes, and before and after captures for any change a user can see; in split mode each such area gets a site lead. A moonshot lane is one lane among the others, and the number of lanes follows the mode.

Before fan-out identify blocking setup, independent lanes, shared resources, and the smallest safe decomposition. Give each concurrent writer its own worktree, checkout, files, or state directory, so no two editing workers share a mutable working tree. Before reusing a checkout, confirm both its path and its branch are free of other owners. Where one shared object is necessary (including single-writer local stores such as SQLite tools), use one writer or actual serialization supported by the project, not a promise that writers will be careful. One controller drives a shared browser/device/app instance at a time.

## Modes

The main agent, the one the user talks to, is **Bonkar**, "Bonk" for short: the coach, called the orchestrator in the rest of these files. An **Ethan** is the in-game leader (IGL) who runs one batch of helpers. Helper agents are **players**. A **site lead** runs one area of the work with its own players. The user picks a default mode at [first use](onboarding-and-resources.md#first-use-one-short-intake), and the profile stores it.

| Mode | User might say | Who works |
|---|---|---|
| solo | "solo" | Bonkar does the work itself. It still starts the independent checks a playbook requires (the look check, an independent review), one at a time, since those judge the work and do not do it. |
| stack | "stack it" | Bonkar with players. When three or more run at once, an [Ethan](roles/ethan.md) runs them and wakes Bonkar once per batch. |
| split | "split it" | Bonkar sends site leads to separate areas (for example design, research, best possible, building). Each site lead runs its own players by the [site-lead card](roles/site-lead.md) and reports to Bonkar. |

**In solo,** a rule that sends work to a worker (a thin orchestrator, research fan-out, reading a long source) means doing it yourself, in sequence. Only the independent checks start a helper.

**Say what the mode means.** A bare mode name loses its meaning once your history is summarized, and leads drift into doing the work themselves. Copy the sentence for your mode, word for word, into line 2 of the checkpoint's [Workflow pin](checkpoints.md#compact-continuity) and into every summary or handoff you write. While cloud helpers are not set up, leave out the part about the cloud.
- solo: `Mode solo: I do the work myself. Only the independent checks go to a helper.`
- stack: `Mode stack: I plan, brief, check, integrate and talk to the user. Players build, test, research and review, in the cloud unless a step needs this computer. The only edits I make myself are tiny fixes.`
- split: `Mode split: I talk to the user and pass findings and questions along. Site leads run their areas, and their players do the work, in the cloud unless a step needs this computer.`

**Mode rule.** Drop below the user's default only for a task that is Light as a whole, never for one piece of a bigger task, and go above it only when the user says so in this conversation; a default of stack never becomes split on its own. With no saved default, work solo and, on the first Standard or Deep task, ask the mode question as [first use](onboarding-and-resources.md#first-use-one-short-intake) describes. Split costs the most tokens.

**What the lead does itself in stack.** Edits are limited to tiny fixes: one file, about 20 lines or fewer, with one command that shows the fix works. Resolving a merge conflict while integrating also counts. Everything bigger goes to a player. Work that cannot be split goes to one player, so "it is one coherent piece" and "it is only 500 lines" are reasons to start one player, not none. When you notice you are on your third edit in a row for the same piece, commit it and hand the rest over.

**Where helpers run.** In stack and split, helpers run in the cloud by default once the profile records the setup, and this computer keeps the work that needs it. Read [cloud helpers](cloud-helpers.md) before the first dispatch of a session; it says which work stays local, how to [label each helper](cloud-helpers.md#label-every-helper) with where it runs, and how to set it up the first time.

**Ethan** is the helper who runs the other helpers and thinks for the user while they work ([push and proof](#push-going-in-proof-coming-out)). In stack, every helper that finishes wakes Bonkar, which re-reads its whole history each time. So when a batch has three or more helpers running at once and the host lets a helper start helpers, write the briefs as files and hand the batch to one Ethan. Its brief quotes the user's own words for what they want and says it may start the listed helpers. Run it on the same model as Bonkar unless the user picks another, since it judges whether work is really done. Use a fresh one for each batch, since one that stays on carries its whole history into every later batch. The batch is the list in its brief plus the fixes to that work. Collect anything new for the next Ethan instead of sending it to this one. When an Ethan returns `PARTIAL` at its second summary, start a fresh one from the map for the rest. With one or two helpers, start them yourself. In split, each site lead already does this for its area.

**In split,** Bonkar stays the one the user talks to. It summarizes the site leads' findings, reports status, and relays every question a site lead has to the user with the lead's pick, then sends the answer back. Give each site lead the user's own words for what they want, its area, its owned paths, its budget and its share of the local worker cap in the brief, so all site leads together stay within the cap.

## Push going in, proof coming out

Proof is for what comes back from the work. What goes into a brief needs none: ask for more than anyone has shown is possible. Whoever runs the helpers (an Ethan, a site lead, or Bonkar with one or two helpers) thinks for the user here. Work out what they would ask for if they knew how good this could get, and ask for that.

- **Set the reach.** Done is the floor that has to pass. For each helper whose result can be better or worse, add one line, `Reach:`, with a bold result on the same goal, stated as something you expect: "This screen opens with no visible wait. Get it there." A mechanical job, such as a rename or a set of captures, needs none, and neither does anything after the user said just get it done. There, write `Reach: none, <reason>`, so nobody adds one. In solo, set yourself a target on Standard and Deep work, without a made-up claim.
- **The ask can go past what you know.** You can say "a much better version of this exists" without knowing it to be true. The [hidden win hunt](speed-and-cost-sweeps.md#hidden-win-hunt) and the [loophole hunt](prompts.md#verification-design) run on this. Say "there are more bugs in here" only to a helper sent to hunt, where only proven finds count, and never to a reviewer giving a verdict.
- **The helper gets there or proves why not.** "Can't", "not possible" and "good enough" are claims. Each needs the different approaches tried with their results, what stops it (a measured limit, a failing run, a line in the docs), how close it got, and what would unlock it. Send an answer without those back once: to the same helper when only a measurement is missing, to a fresh one when it needs a new angle. If the second answer has no proof either, judge the job on Done and write the reach on the map as unproven. Accept a proven no the first time, as a full result.
- **Stop where the brief says.** The reach stays inside the brief's goal, owned paths, permissions, budget and the user's decisions. A missing permission, login, tool or device is a blocker to report, with no other ways around it to try. Missing the reach with proof does not fail a job that met Done. Only [best possible](best-possible.md) and the sweeps keep climbing after that, each by its own stop rule.

**These stay true in every brief,** because a helper acts on them and cannot tell when they are wrong: what the user said and picked, permissions and external targets, source identity, test results, what was already tried, what other helpers are doing, and the real time and budget. Push a reviewer or verifier on how hard to look, never on which verdict to reach.

**A push is never evidence.** Keep it out of commits, PRs and what you tell the user (if they ask, say it was a push). Helper reports and the map carry it on a line marked `Reach`, so nobody reads it as a measurement. A helper that was pushed may report noise as a win or a non-bug as a bug, so check its claims on the original measure before you accept them.

## Execute the ready frontier

For multi-item work, give each item an ID, observable result, real prerequisites, and exclusive resource needs. Specify each worker's output and the combined deliverable separately, and distinguish a worker's returned artifact from accepted integration. An item is ready only when its prerequisites are integrated and checked, its inputs exist, and its resources are available. Remove dependencies that are merely habitual ordering.

Dispatch ready work within available capacity. After each accepted integration, recompute readiness rather than waiting for a whole batch. Confirm the worker's source includes its prerequisite changes. Have each worker merge the current integration state into its branch before reporting done, so its gates ran against what it will land on. A failed prerequisite blocks its descendants, not unrelated items. Diagnose cycles and missing IDs before spawning. Finish when required items are accepted and final integrated checks pass, or blocked chains have exact owners/next actions. For an open-ended run ("keep going until you hit a limit"), an empty queue is not the stop condition: refill it (more candidates, second picks, fix passes on weak items) and stop only on the user's limit, a real quota/capacity stop, or a blocker. For a burst of related reports or a recurring scan, collect findings in one queue and group them by shared cause before dispatching, so one owner fixes each cause.

For example, A sets a backward-compatible response shape; B builds its consumer and C a separate exporter, both only after A is integrated and checked; D verifies their combined journey once B and C land; a documentation fix with no dependency starts at once.

Before dispatching several lanes on one feature, pick one user journey with sample data and make sure an automated check covers the whole journey, then walk that same journey through the combined build after each accepted integration.

### Machine capacity

Workers that run on this machine share its CPU, memory and any local agent server; one orchestrator's fan-out can abort every project's workers at once. Before each local dispatch check the 1-minute load (`sysctl -n vm.loadavg` or `uptime`) against the core count and the number of workers already running. Move work that can run elsewhere to [cloud helpers](cloud-helpers.md), which do not count toward these limits. While load exceeds ~1.5× cores, hold builds, full test suites, video work and helpers that need them; reading, writing, review and small edits go on. Run those heavy jobs at low priority (`nice -n 10`) and detached from the agent app, with the exit code written to a file, so an app restart does not end them. Keep at most ~6 concurrent local workers by default, and space launches ~20 s apart. "Burn the quota" means keep the queue full, never unlimited concurrency. How many players run follows the [mode](#modes). In stack or split, let one worker settle the shared ground first (contract, scaffold, checks) and merge it. Then start one worker for each part that can finish without another part's unfinished work, up to 3 to 5 local workers when the profile shows room, and add more only while load stays under that bound and free memory stays healthy; check memory as well as CPU, since a small machine swaps before its load average shows it. When the work is one hard thread, move it to a stronger model before adding workers. Run at most ~2 native or release builds or full test suites at once across all projects, with one shared waiting line (such as a lock file each heavy command takes) when several threads build here, since timeouts under load look like flaky tests. When several workers must check the same app, first give it one start command that takes its own port, data folder and test data per worktree. Until that works, one worker at a time runs it. Stop a program only by its exact process ID. If the ID is lost, find it by its port and check that its command and folder are yours. `pkill`, `killall` and name patterns can stop every other project on the machine. On a laptop, keep the machine awake while workers run (on macOS, `caffeinate -i` for the run's duration); a sleeping host freezes every worker. When a provider reports a usage/quota limit, park that provider's lanes until its reset time and reroute or report; re-dispatching to it only fails again. Scale workers by trust as well as by machine. Track each slice type's first-try gate pass rate, add a worker only while it holds near 0.8 over the last 20 or so runs and the other slice types' rates hold steady, and below about 0.6 halve the workers and fix the codebase, lints or CI before the prompt. Size output to review capacity as well as machine load. Hand reviewers one verified opportunity at a time, and keep one open unreviewed PR per loop by default; a scheduled run that finds its last PR still open reports that PR and starts nothing new. A [codebase sweep](codebase-sweeps.md) opens one PR per win, up to what reviewers can clear.

**Distributed rendering.** Before splitting frames, check each worker for required GPU support, enough free scratch space and matching asset versions. Render the same test scene on each worker with production settings. Assign frames only to workers whose outputs match the reference format, dimensions and colour within the project’s tolerances.

The optional [frontier checker](../scripts/ready_frontier.py) validates a small JSON task graph and reports ready/waiting work. It is a read-only snapshot, not a scheduler or lock; use it when a graph saves real coordination work, with `--help` for the schema.

### Plan limits

**Another provider is out of credit.** Before you start a helper or reviewer on another provider, look at how the last run there ended (its thread or log) and at any date in the profile. If it ended out of credit, count that provider as out until the reset time the error or host gives. Write that date in the profile, tell the user in one line, and give the job to another reviewer or model the profile allows right away. If the profile allows no other, ask the user and carry on with the rest. Look at every launch there once, about five minutes in, because a run without credit can sit at "starting" and show no error. When the last run there turns out to have ended out of credit, stop the stuck one and hand the job on. Otherwise flag it after 20 minutes with no output.

**The plan you all run on hits its limit.** Every thread on it stops at once, often in the middle of a step, so only committed work and current checkpoints carry over.
- **When a warning comes first:** start nothing new, commit, write the next step in the checkpoint and on the map, and tell the user the stated reset time. Turning on paid extra usage is the user's decision.
- **When you can work again:** the stated reset time can be wrong, so do not wait for it once any thread gets answers. Send one `Note:` that the plan is back to each other main thread the limit stopped. Then restart your own stopped helpers from their checkpoints, after checking that each one is not already running. Leave work the user paused alone.
- **When you receive that note:** restart your own stopped helpers the same way, without passing the note on.

## Competing bake-offs for unresolved high-stakes designs

When a consequential design has genuinely close competing approaches that paper cannot settle, run a bounded bake-off. Routine reversible choices are settled directly.

- **Setup:** give independent workers the exact same task and every hard requirement, keeping solution-specific assumptions separate. Keep the 3–6 comparison criteria with whoever picks, so candidates solve the problem rather than the scoring, and fix them for the whole run. Give each worker a different approach to start from, and ask each candidate to name the alternatives it rejected.
- **How many:** for a hard task that a check can settle, use one attempt or about four, not two. In one author's benchmark, two attempts and a judge gained 0.4 points for 2.8 times the cost, and four with judges gained 10.2 for 6.3 times. Try it once on your own task before making it a habit.
- **Judging:** read every candidate in full, run each one that can run, and score it criterion by criterion; if a cross-family judge picks differently, read both rationales before deciding.
- **Synthesis:** take as base the candidate easiest to extend without breaking invariants (on a tie, the cleaner boundary or smaller interface) and port the one or two best ideas from the others by hand so one design holds. Convergence means ship the shared shape; wide divergence means the brief was under-specified, so reframe and rerun rather than average.
- **Record** the base and why, each graft with its source, and what was rejected.

- **Adversarial multi-angle research:** when choosing a library, architecture, or diagnosing an unknown failure, give 2–3 read-only researchers the original problem and distinct angles before proposing a solution. Cross-check their findings against each other and primary sources and return one recommendation. Keep dissent and failed assignments visible alongside the original reports. Skip for small edits or 1-minute lookups.
- **Progressive-radicality cleanup proposals:** for messy restructuring (e.g., bloated agent instructions or tangled modules), parallel subagents proposing 3 escalating options (conservative, balanced, aggressive) expose the real simplification tradeoff cleanly.

## Brief workers with role cards

Standing rules live in files the worker reads, not in text you retype. Retyped rules get reworded, dropped between rounds, and lost after your own compaction; files do not.

- [`roles/worker.md`](roles/worker.md): every worker reads it first. It covers authority, the bar, reading, context hygiene, hand-back and the report shape.
- Role cards for repeatable kinds of work:

| Card | Use for |
|---|---|
| [implementer](roles/implementer.md) | a bounded feature slice, fix or refactor |
| [reviewer](roles/reviewer.md) | a PR, diff, render or copy against its contract |
| [verifier](roles/verifier.md) | driving the running product on a device or in a browser and recording pass/fail rows |
| [researcher](roles/researcher.md) | source-backed answers, including the resource sweep of what the user already has |
| [board-builder](roles/board-builder.md) | numbered reference boards and small specimens |
| [Ethan](roles/ethan.md) | running a batch of three or more helpers in stack, so Bonkar is woken once |
| [site lead](roles/site-lead.md) | one area of the work in split mode, run with its own players |

- Work that fits no card gets a fuller custom brief that still starts with `worker.md`. Examples: a novel feature contract, open design exploration, an architecture review where the questions *are* the brief, or account operations.

**Brief shape.** The first line is `Read <absolute skill path>/playbooks/roles/worker.md, then roles/<card>.md[, then <project card path>], one read each, before anything else.` Then give:

1. **Goal** and why it matters. When splitting work, name the brief or integration check that owns each requirement from the request and plan. Put every requirement this brief owns in **Done** as a pass/fail check, wherever it was stated. Reserve [`Reach:`](#push-going-in-proof-coming-out) for optional improvements and report how close the result came in Proof. When [best possible](best-possible.md) is on, the target goes in Done instead, with its proof gate and stop rule. State the problem and the metric rather than the mechanism you suspect, and give steps only where their order or completeness matters.
2. **Proof** names the artifact, table or test output to return. For each critical action, give `action → exact expected result | plausible wrong result that must fail`. For logic made of rules (search, ordering, offline sync, gestures), the first brief already asks for a [generated test](verification-methods.md#challenge-a-green-test-suite). For a risky gesture or native layer, it asks for a try on a real phone as soon as it builds, before the rest is built on top.
3. **Who else is working**, required whenever another helper is running or will start during this one's work: the absolute path of the status map that holds the roster, plus each helper already running (name or thread ID, area, owned paths), and the line "Message them directly when your work affects theirs." When no one else is working, write "Nobody else".
4. **Inputs**:
   - source identity: branch, SHA or artifact path
   - owned and excluded files or resources
   - the user's decisions and picks, quoted verbatim and dated
   - for a follow-up, the prior report and branch
   - what was already tried or ruled out, with its evidence
   - a plan or note that is not committed, pasted in full, since a fresh worktree holds only committed files
   - for a reviewer, the gate results you observed (command, exit code, head SHA), and from round 2 the earlier findings to recheck. Leave out the verdict you expect or hope for, and ask for the reviewer's own judgment
   - the checks that decide pass (acceptance tests, check script, hooks, lint and CI config), marked read-only; a worker that finds one wrong stops and reports it
5. **Authority**: what the user granted, quoted, and the exact external target if there is one.
6. **Commands** to run: the project's verify, seed and gate commands. Name the installed skills made for this job, usually one to three, each with the path of its `SKILL.md`, since a worker rarely looks for them itself. A cloud helper has none of them, so [send them](cloud-helpers.md#send-the-skills-it-needs). A tool without a skill may have a built-in guide command, so name that instead.
7. **Shared invariants versus slice freedom**: tokens, voice and tests are kept; layout and concept are designed fresh for this slice. Pass the user's picks and references as the visual direction; a host's design guide goes in as technical rules only.
8. **Budget and stop.** The real time, token and effort budget as numbers, with no request to save tokens; sized to the whole job, since a worker that sees too little left stops early and writes notes (keep past run times on the map and out of the brief, since a worker reads them as the deadline); whether to finish fast or spend the budget on a stronger result; the stop rule (the target plus a minimum number of attempts); and the stop conditions that end the step with a report instead of improvisation (code that no longer matches the given source identity, a check that fails twice, a fix that needs a file outside the owned paths). Show a countdown only when the limit is real. For a time limit, have the worker read the clock at the start and at each phase.
9. **Extra references to read**, only if the card's list does not cover the task. Name whole files for the task's own domain; use section anchors (`file.md#heading`) only for rules borrowed from another domain. Never pass line ranges or a short list of § numbers for the main reference, since workers read exactly what you name and skip the rest. A worker making anything visible reads [frontend](frontend.md) in full, and one making images reads [visual assets](visual-assets.md) in full.

**Check before every launch,** and before giving an old helper new work. Run `python3 <skill path>/scripts/launch_check.py <brief or launch text file>` ([script](../scripts/launch_check.py)) and fix what it reports; it looks for the `worker.md` line, Done, Proof and item 3. Then check that the map file exists and the helper has its [label](cloud-helpers.md#label-every-helper) for where it runs. A project card or a brief file does not replace `worker.md`: a helper that never reads it does not know the [calls](#calls). Create the map before the first of two or more helpers starts. As soon as a launch returns, add the new helper's name or thread ID, area and owned paths to the map, then send its row to each running helper whose files, server, device or data it shares. Mark a helper finished on the map when it reports. For a reviewer or helper on another provider, also do the credit check and the five minute look in [plan limits](#plan-limits).

Leave report layout and verdict scale to the cards: their `STATUS` line ([status glossary](checkpoints.md#status-glossary)) and role verdicts are the only ones, so reports stay comparable across workers and rounds. Ask for tables and long findings in a report file named under Proof, not in the reply.

Resolve references such as "the same style" or "the previous bug" into concrete context, and give precise pointers rather than a source dump; the worker has only the files and permissions the brief gives it. Keep the facts true: an unverified hunch about the cause, the code or the data, stated as fact, steers the worker wrong, so label it as a hunch or leave it out. How much you ask for is different and needs no proof, as [push and proof](#push-going-in-proof-coming-out) describes, along with the two hunts that may claim more. For ambiguous or costly slices, tell the worker to restate the goal first. A redo brief quotes the user's feedback word for word; "remove X" must cite the user line it rests on. State the problem and how the result will be checked, and leave the method to the worker. Name the failure each check must catch ("a second import leaves one record", not "test thoroughly"). Give quantities as ranges ("20 to 100 candidates") and turn reminders into constraints ("no TODOs or partial implementations"). Add one good and one bad example for a judgment call. For open-ended work, give the goal and the bar without a checklist, since a worker optimizes the listed items and neglects the rest. Word the rest by [agent instructions](writing.md#agent-instructions-make-the-next-action-unambiguous).

**Host settings.** The host's own `role`, agent-type and model parameters come only from the values its delegate tool lists in this session; load the tool's schema before the first call. Set each delegate's model and reasoning effort explicitly when the tool exposes them; a default can be a small model or minimal reasoning, which finds far less and shows no sign of it in the report. A card name is not a host role. When the worker cannot read this package, paste the two card files inline. For performance, simplification or hardening slices, make the brief deeper on the contract, not wider in scope, and pair it with a strict gate. Reserve your strongest reviewer for three moments: before locking a multi-file plan, after the same failure twice, and for a final contract audit.

### Project card

Facts that hold for every worker on one project belong in one project card, not in each brief. Use the project's existing verify skill or agent-instructions file. Otherwise use a `WORKER-CARD.md` in the repo, or in the task folder when the task is read-only in the repo. Its first line sends the reader to `worker.md`. It holds:

- standing grants from the user, quoted and dated
- the user's answers to recurring judgment calls, quoted and dated
- what wins when two goals clash, in the user's order (for example latency over battery over weight), with the number that shows each one is met
- test accounts and test servers
- the verify, seed and gate commands
- device IDs
- paths workers must not touch
- traps, each stated as a fact with its consequence

When a worker reports a trap, a new command or a test-data side effect, add it to the card in the same turn, so the next worker reads the fact instead of rediscovering it. When a rule shared by several briefs turns out wrong, correct it after the first report, in the queued briefs and in one message to each running helper that has it. Write each standing rule with who set it, their words, what it covers and when it ends, and remove it when it ends. Tell the user about any work paused or left out because of a rule they did not set.

Write the card no later than the first reported trap or the second time any recipe is rebuilt (a deploy, a seed, a screenshot capture, a "new tests fail on the base" check). The rebuilt recipe becomes a [project command](verification-methods.md#turn-repeated-verification-into-a-reusable-tool) written into the card, with `--dry-run` or a diff step for anything that writes, and briefs name the command instead of describing the steps. A matching installed skill (for example one for cheat sheets or study guides) is named as the project card, and its own done criteria become the brief's Done.

When handing work to an installed ship or release workflow, list what it does by default and pass only the actions the user granted (merge, draft PR, issue filing, PR comments).

### Size work; hand back without losing state

One unit of work per worker. Give a fix round, a retry or the next queue item to a fresh worker, with:

- the original brief
- every later directive
- the prior report and branch

Keep a unit to roughly six findings or three behaviours; split a larger review round across workers. Resume an existing worker only when its state is expensive to move, such as a running device session, a long local build, or a cloud helper's prepared machine for fixes to its own work ([waking a helper](cloud-helpers.md#when-the-watcher-wakes-you)). A worker whose history is summarized once rereads its files and carries on, as [worker rules](roles/worker.md#stay-small-never-lose-state) say, so do not write an earlier stop into a brief or project card. A worker that returns `PARTIAL` leaves a checkpoint file. Its continuation gets the same brief plus that path, and re-verifies the last recorded step first. **Whoever started a helper checks its summary count**, for every helper on this computer or in the cloud: read the `Summaries:` line of its checkpoint, or the host's record of its thread, each time you are awake while it runs. One that carries on past its second summary gets replaced the same way: ask for its checkpoint, then start a fresh one.

### Keep the orchestrator thin

The orchestrator plans, briefs, integrates and accepts. Who runs a working loop (device driving, screenshot rounds, build debugging, log digging) follows the [mode](#modes):

- **Solo:** run it yourself.
- **Stack:** hand it to a player, usually a verifier or implementer, when its output is bulky (many screens, long logs), when it can run beside other work, or when it needs fresh judgment or narrower access. Run a few commands yourself to check a returned result, to prove a tiny fix, or to learn what a brief has to say. Building, testing and debugging a piece of the work goes to a player.
- **Split:** Bonkar hands over every loop, even a short one, so it stays free for the user and the site leads. Inside an area, the site lead follows the stack rule.

In every mode the independent checks still go to someone who did not do the work. Once a loop is handed over, do not repeat its lookups. Read its result and check the evidence. The orchestrator opens contact sheets and the specific frames in dispute, not dozens of images. It may run a deterministic gate itself when one command decides pass or fail, as in the integration rerun below.

A worker may hand mechanical capture, such as recording rows or taking frame sets, to a cheaper-model sub-worker. Do this only when the brief allows it and the capture is bulk and mechanical (many screens or frames). Keep the judgment in the worker. The sub-worker's brief maps every Proof row to a named capture or measurement, and the worker still takes its own captures for every Proof row before giving a verdict, because a sub-worker skips whatever its brief does not name (a clipped label, dark-mode contrast, keyboard order past the first link). For a single page, the worker captures it itself.

### Returns

Before accepting work, reopen the evidence for each original requirement. Check that it shows the required action and result together on the same target under the specified conditions. Keep missing or mismatched proof open on the map.

- **Shape:** a report missing the shape in `worker.md` (status line, evidence paths, source identity) is re-run once with the same brief plus a note naming what was missing; after a second miss, record a gap. A gap never counts as a pass, and coverage work needs a result for every slice. For a whole collection, [match the item IDs](routes.md#research-or-decision) and check the combined content against each input before closing the batch.
- **Misses.** When a result misses the bar, name the level before retrying: execution (a sound brief followed badly), brief (goal, limits or Done explained badly), or plan (the approach itself fails). Rerun only execution misses as briefed; rewrite the brief or reopen the plan for the others.
- **Friction:** when a worker hit a workaround, a retry or a blocked step, after relaying its result name the environment change that would have removed it (a narrower interface or lint rule; a missing data source such as logs, a test database or a browser; fixing the broken convention rather than working around it) and offer it to the user. Make the change after the user accepts it.
- **Races:** for a race between workers on one brief, declare before dispatch how the winner is chosen (first to pass, rank all, or best-of).
- **Measurement:** a worker that measures or verifies commits gets the exact SHAs and the method (sample count, what one sample is, run order) and records both; a result missing them is a miss.
- **Completeness:** a worker that can prove defects lists every one it can prove. "Not reproducible", "not a bug" and "too risky, stopped" are results, not failures.
- **Delegated findings** get reopened at every cited line before you present them, quoting your own read. For a claim to have checked a whole list, reopen three items yourself from the middle and end, or count the reads in the worker's log, since a worker asked to audit itself tends to confirm its first claim. Drop findings that are by design (a documented tradeoff or decision record), attributed to the wrong code, or duplicates, and record each drop with its reason so a later pass does not raise it again.
- **Reviewers** judge evidence only, with no traded approvals, and keep each real finding at its real severity. Review votes and worker count are not proof; evidence is.
- **Several workers improving one thing:** accept a change only when it beats the current integrated version on one shared set of realistic cases, and have the reviewer rerun that comparison. Keep one check the workers never see or hear about, and run it on each accepted version.
- **Shared append-only files** that many workers extend, such as fixtures and changelogs, get a merge rule or serialized merges.

## Coordinate rather than duplicate

Keep an owner/status/dependency map, with the columns [`wait_check.py`](../scripts/wait_check.py) reads (`--template` prints them).

**Before you end a turn on a wait, or say work is blocked,** read the real state of every open helper, review and job, then run `python3 <skill path>/scripts/wait_check.py <map> --saw <name>=<state>`. It fails when one has finished unread, has nothing set to wake you, or has been silent past its limit. Deal with each before you stop. Give every long job a timed first look after 10 to 15 minutes, and stop one that keeps getting the same refusal from its provider.

 For completion notifications, record each handled run ID and the action taken on the map. On duplicate delivery, reuse that record without repeating the action. Continue independent work while another lane is blocked. Before retrying a slow external action, inspect the existing worker's status and any uncertain outcome. When a worker runs past its expected wall time, check its status directly (task status, its own log or rollout) rather than waiting on a completion notification that may never arrive. Judge a worker by its side effects (commits, files, log lines), not its status text. Record each worker's id and an expected runtime from past runs of its kind; it is stuck when it errors, cannot start, or shows nothing new past that time, but waiting on you or the user is not stuck. Replace a stuck worker from its checkpoint. When several threads or workers fail at the same moment, check the computer and the provider login before retrying any of them. On a pause or stop, follow [Pausing](checkpoints.md#pausing). Long gates inside a worker run detached with their exit code written to a file, so a killed worker does not take the result with it. Interrupt only when needed for a new instruction, risk, or abandoned work; preserve process/checkpoint state before replacing an owner. One worker owns each pending mutation.

Keep routine messages compact and link raw logs. New directives reach affected workers explicitly. A worker's or reviewer's recommendation cannot settle a user-owned decision: a finding about scope, platform support or product behaviour, or a design, copy or UX suggestion beyond the contract, goes to the user as one question. Fix dispatches carry contract, security and data defects.

Before asking the user for access, an account or permission, look up a standing grant as [Permissions](compatibility.md#permissions) says.

## Calls

Bonkar, Ethans, site leads and players use these short calls with each other and in internal notes. Each call forces its action, so on hearing or making one, stop and take that action before anything else. With the user, speak plain words, and use a call name only after the user has used it. The user has calls of their own, listed in [user calls](checkpoints.md#user-calls).

| Call | Meaning | Required action |
|---|---|---|
| Chicken | "I'm onto something big; hold anything that clashes with it." | Every other player pauses changes that touch the caller's files or metric until the caller reports a result or releases the call. The caller reports within its next check-in. |
| Bingo | Every remaining problem is found and located. | Claimable only with the written list of every remaining problem, each with file and line or exact location. The lead checks the list before anyone acts on it. |
| Gary | The player who keeps a working version alive as the fallback. | Before risky or multi-player work starts, name a Gary and record the known-good commit or copy. The Gary restores it on request and never builds on top of it. The lead or an existing player can be the Gary by holding the recorded copy. |
| Feather | The player who catches incoming problems (broken builds, regressions, review comments). | The Feather watches the checks and incoming review, reports each problem with evidence, and fixes only what its brief allows. |
| Ethan | The helper who runs a batch of other helpers. | Its helpers report to it, not to Bonkar. It wakes Bonkar once, when the batch is done or a decision is needed, as the [Ethan card](roles/ethan.md) describes. |
| Anchor | The one owner of a shared thing (a test server, a device, a database, a shared branch). | Name an Anchor on the map for each shared thing before a second helper uses it. Only the Anchor restarts, resets or changes it. Others report trouble to the Anchor and carry on with work that does not need it. The Anchor writes on the map when it is back. |
| Rotate | Switch to this job, or add it. | Says which: switch now, or do it after the current item. Finish or back out of the current step first, then start. The lead updates the map. Only your lead or Bonkar can Rotate you. |
| Re hit | The check found things. Fix these and get checked again. | Names the round ("round 2 of 2"), the branch and the numbered points, with their detail in a file or below the line. The player fixes those points and nothing else, then the same check runs again on the fixes and what they could break. To a reviewer, Re hit means recheck those points. Rounds count by the [round limits](#review-round-limits). |
| Clear | Checked, and it holds. | Names what was checked, at which commit, and the evidence. It reports a result and gives nobody permission to go on. |
| Info | I need one fact or a yes. | Asks one question, with the sender's own pick and what waits on it. The receiver answers in one line. The sender carries on with everything else. When all work is stopped, call Red light instead. |
| I have you | I've taken over this area or review. | Record the handover in the owner/status map; the previous owner stops editing that area. |
| I'm leaving | Handing that area back. | Report state and open items; the lead reassigns or takes it. |
| Dropping cover | I've stopped watching something. | Name exactly what is no longer watched; the lead assigns someone or records the risk. |
| Gap | A hole in the plan or the testing. | Name the gap and its cost; the lead adds a check or step, or records why not. |
| Job done | My part is finished, and I'm not adding extra. | Report against Done with evidence; no extra scope. |
| Red light / Yellow light / Green light | Blocked / not sure yet / go. | Red names the blocker and what would clear it; Yellow names what is unverified; Green is the go for a named step, from whoever may give it. A result that passed is Clear, not Green light. |

Any player may call Chicken or claim Bingo to its lead. Site leads name the Gary and the Feather as the [site-lead card](roles/site-lead.md) describes; in stack Bonkar does. Whoever leads the area names each Anchor. A Chicken that touches another area also goes to that area's site lead and Bonkar. Players use the rest as [worker rules](roles/worker.md#calls) describe. "The lead" in the table is the Ethan or site lead who runs the work, or Bonkar when neither does. Record each call and its outcome in the owner/status map.

**Delivering calls live.** When the host lets agents message each other while they work (for example T3 Code's thread-send tool in steer mode, which reaches a running agent between its tool calls, or a send-message tool to a named agent), any agent may message any other, whatever its role: Bonkar, Ethans, site leads, players, reviewers and verifiers, across areas too. Calls then travel as messages, not only in reports:

- Bonkar keeps one roster in the owner/status map file (every agent's name or thread ID, role, area and owned paths), each lead adds the agents it starts, and every brief names that file's path.
- **Only wake a waiting agent when it has to act.** A message to an agent that is idle starts a whole turn, and it re-reads its full history first. While helpers run, assume their lead is idle. Message it for a Red light only it can clear, a question, a decision, or a call that crosses areas (which also goes to Bonkar). Everything else goes on the status map, which the lead reads when it next wakes.
- **Messages between running agents are cheap.** A call that changes what a running agent is doing (Chicken, a hold, I have you, I'm leaving, Dropping cover, Rotate, Re hit) goes straight to the agents it affects. They also message each other directly to settle a shared name, interface or file, or to hand over evidence. Questions for the user go to Bonkar, the only agent that talks to the user.
- **Trouble with a shared thing goes to its Anchor** once. Check the map first, since someone may have reported it already.
- **Start with a call and keep it to one line,** about 40 words: `<Call>: <what happened, with the file, port or commit>. Need: <action, and who>. Goes on: <what continues>.` For example, `Red light: test server 3230 is down. Need: Anchor to restart it. Goes on: everything except the item 5 screenshots.` When no call fits, start with `Note:` and send it only if it changes what the receiver does next. This covers Bonkar, Ethans and site leads as much as players. Open with the call itself, since the host already shows who sent it. Shorter never means leaving something out: detail the receiver needs, such as a fix round, evidence or the reason for a decision, goes in a file and the message gives its path. Cloud helpers share no files, so in [cloud mail](cloud-helpers.md) the detail goes below the call line.
- **Reply only when someone is waiting on the answer:** a hold, a handover, a Red light or an Info. One line is enough, such as "I have you" to a Chicken. Do not send thanks, progress or "no reply needed" updates.
- **Write every call on the status map too,** since a message can arrive late or be missed, and read the map before touching a shared path. The lead reads new rows whenever it wakes and puts the ones that affect a helper into that helper's next message or brief.
- Before relying on live messages, send one and confirm it arrives.

Messaging tools may need loading before the first send. Without live messaging, calls go through the lead and the status map.

## Integrate and review

Reopen the actual diff/artifact and verify reported tests. Compare the worker's changed and untracked files with the brief's owned paths and send anything outside them back. Compare the files that decide pass with the base, too. Check for truncated/incomplete worker exits (confirming requested verification actually ran) and inspect newly introduced escape hatches (`as any`, lint disables, `force: true`, silent validation fallbacks). Resolve conflicts before integrating. Land helper work in batches of three or fewer, and a change to a shared core alone. When a batch fails its check, split it to find the bad change, send that one back and land the rest. Run the whole-change review once every slice has landed; a review run midway reports unbuilt slices as defects. Give an independent reviewer, from another model family when one is available, the final source and contract before any implementation rationale, and have it review on [two axes](pr-readiness.md#review-on-two-axes) with the [reviewer card](roles/reviewer.md). Changes touching money, auth or permissions, data migrations, deploys or destructive deletes always get that independent risk-focused pass, plus explicit human approval before irreversible execution. A delegated review that is truncated, errored, echoes its prompt or names no inspected files counts as incomplete. On a clean verdict for a high-risk change, check one invariant the review claims to have verified, and reassign the review if that check fails. Verify a background task is still running before issuing a wait call. Rerun relevant gates on the integrated artifact yourself, including real boundaries a fixture missed.

**Tests once, at the right place.** Workers run the tests related to their change. One full suite runs on the final merged code, and CI's run counts when it covers the same commit and the same tests. A reviewer runs the tests that settle a finding and reads the full result from the brief.

### Review round limits

A **round** is one review verdict on the same work package. Splitting a package starts fresh counts for the new pieces only. A follow-up PR that chases the same invariant (for example "the list must never move") continues that package's count rather than starting at 1. Keep a per-package `rounds` column in the checkpoint (count, reviewer family, last verdict) so the count is read, not remembered.

When several reviewers share a round, edit nothing under review, verify each finding as it arrives, and start fixes only after every reviewer in that round has returned, so one fix pass answers all of them.

An adversarial pass ("find inputs where behaviour departs from the contract") is off by default. On Deep work it may run once, and only proven findings count: each needs the command, its output, and the output the contract requires, and the verifier reruns it. Unproven items are counted as dropped and never enter fix rounds. For a find-and-fix QA loop, fix critical, high and medium findings by default and defer low ones; reassess after every five fixes and after any revert; stop after two reverts, at 50 fixes, or when a fix needs an edit outside the defect's files; and ask the user once when only low findings remain.

Spend tokens on evidence before opinion: rerun the gate, add a failing case, or repeat a noisy measurement before adding another reviewer. Abstract review of a plan tends to produce invented risks, so answer open questions with a prototype instead.

**Review loops.** Before any loop of the form "review until the reviewers agree", record in the checkpoint:

- the scope: design, function or both
- what counts as blocking versus polish
- the pass rule: a sustained bar such as 5 of 6 items GOOD in two consecutive rounds, never "every item passes in the same round"
- a round and usage budget
- that items that already passed are frozen, not rebuilt

Calibrate each reviewer on 3–5 items the user rates, and run the loop only if it agrees with the user on at least 4 of them. After two rounds where the reviewers disagree, ask the user.

When the profile says who reviews, follow it over the model-family choices in this section.

- Rounds 1–2: normal review-and-fix. When the same kind of fault returns, look for the rule written in two places and remove the copy. A fix to a shared part tests every user of that part. When a review finds a defect that a generated test or model check could have caught, the fix adds that check, or [widens the one that missed it](verification-methods.md#challenge-a-green-test-suite), before the next review. Do this from round 1.
- **Narrow third look:** the lead may approve this alone when it covers only the named fix from round 2 and what that fix can break. Record it in the `rounds` column. If it blocks, ask the user before anything further.
- Any other round 3: get the user's OK first unless the checkpoint's round budget already covers it. Then change the approach before reviewing again (freeze the written contract, add a deterministic check for the recurring defect, or re-split the package), and use a reviewer from a different model family than rounds 1–2. When the same defect family is back at round 3 (one more cut-off label, one more overflow), the deterministic check is required: a test, lint rule or script that catches the whole family, written before another manual sweep.
- Round 4+, or merging over a `BLOCK`: only with the user's sign-off, recorded in the checkpoint before the round-4 dispatch or the merge.
- Any round: stop once no finding this change introduced stays above low priority after your own [triage](pr-readiness.md#triage-feedback-without-accumulating-defensive-patches). Each fix is new code a reviewer can flag again, so waiting for a reviewer to go fully green grows the change instead of finishing it.

When you hand over or merge a PR, list the commits newer than its last review, or say there are none. When the chosen reviewer is [out of credit](#plan-limits), let another one review now, and go back to the chosen one once credit returns for logins, keys and possible data loss.

A run blocked by a provider's content filter goes to a different model; resending the same prompt to the same model gets the same block. Word security and robustness reviews neutrally ("find inputs where behaviour departs from the contract") rather than "break it" or "attack it", which some providers' filters refuse.

Record durable findings where [durable facts live](checkpoints.md#where-durable-facts-live). When a task plainly recurs, offer a recurring job to the user; delegation never needs one.

## Decompose around contracts, not job titles

Good boundaries produce independently inspectable artifacts: one investigator maps actual API behavior, another owns an isolated component, and one integrator connects their accepted contracts. “Frontend team” and “backend team” are not sufficient boundaries if both will edit shared types or change the meaning of an endpoint. Settle the shared contract first, or have one owner evolve it while other workers return findings.

When a worker reports an unexpected shared-file change, pause that lane and inspect the actual diff before integrating. Preserve the other writer's work and merge the overlap deliberately rather than taking the latest file. If tasks repeatedly need each other's unfinished changes, merge ownership rather than coordinating a fragile dance.
