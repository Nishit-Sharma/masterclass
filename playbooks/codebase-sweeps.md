# Codebase sweeps

A sweep takes one kind of waste or doubt and hunts it through a whole project, then ships the wins as small PRs. The user only has to say what bothers them ("CI is slow", "this repo is full of junk"). Pick the sweep, fill in the numbers yourself, and run it to its finish. They never need to know the sweep's name or paste a prompt.

The rules here apply to every sweep. The sweeps live in three files: this one for the code and the agents, [speed and cost](speed-and-cost-sweeps.md), and [the product on screen](product-sweeps.md). Read the file that holds the one you picked.

## Pick the sweep

| The user says, or the work shows | Run |
| --- | --- |
| "this project is a mess", "I lost track of what this is", "make a proper v2" | [Back to the point](#back-to-the-point) |
| every change breaks something else, the same fix is needed in many places, the same kind of bug keeps coming back | [Untangle](#untangle) |
| messy or AI-written junk code | [Slop audit](#slop-audit) |
| slow, flaky or pointless tests | [Test purge](#test-purge) |
| "find bugs in this", something was charged, sent or saved twice, money, orders or data went wrong once and nobody knows why | [Bug hunt](#bug-hunt) |
| too many open issues or PRs | [Backlog clear-out](#backlog-clear-out) |
| agents struggle in this repo, AGENTS.md or CLAUDE.md is a mess or ignored, tokens or plan limits run out fast | [Agent-ready repo](#agent-ready-repo) |
| agents keep making the same mistake, "I keep telling them the same thing" | [Mistakes into evals](#mistakes-into-evals) |
| the computer is slow or full, old agent leftovers, "clean up my machine" | [Computer cleanup](#computer-cleanup) |
| helpers crash, the computer struggles while agents run, "run more at once" | [Lighter work](speed-and-cost-sweeps.md#lighter-work) |
| agents are slow, commands take ages | [Faster tools](speed-and-cost-sweeps.md#faster-tools) |
| the app is slow | [Speed sprint](speed-and-cost-sweeps.md#speed-sprint) |
| "make it 10x faster", or a speed sprint has stalled | [Hidden win hunt](speed-and-cost-sweeps.md#hidden-win-hunt) |
| the site loads slowly, "get me 100 on page speed", heavy images or fonts | [Faster pages](speed-and-cost-sweeps.md#faster-pages) |
| the API or server is slow | [Faster API](speed-and-cost-sweeps.md#faster-api) |
| slow or costly CI | [Faster CI](speed-and-cost-sweeps.md#faster-ci) |
| the hosting or database bill is high, too many database calls | [Cost and waiting](speed-and-cost-sweeps.md#cost-and-waiting) |
| the AI feature, agent or AI provider bill costs too much, "it burns tokens" | [AI running costs](speed-and-cost-sweeps.md#ai-running-costs) |
| the page jumps, buttons move, it feels unfinished, "polish the app" | [Screen shake-out](product-sweeps.md#screen-shake-out) |
| the app looks AI-made, is cluttered, has too many words or boxes | [Interface clear-out](product-sweeps.md#interface-clear-out) |
| the app's chatbot or AI feature gives bad answers | [AI feature tune-up](product-sweeps.md#ai-feature-tune-up) |

- **Asked for:** start it. The ask covers the audit and one PR per win. State the target and what will wait for the user in one short message, then begin. A sweep that shows a list first says so in its own steps.
- **Noticed:** when other work shows one of these signs with a number behind it (CI took 14 minutes, a third of the test failures were false), finish the work, then offer the sweep in one line. Offer each sweep once per project.
- **No sweep fits, or the user asks what else to improve:** read the two or three nearest sweeps for their shape (real history, a number first, someone who tries to kill each idea, one PR per win, a stop rule). Write up to five new ones in that shape for this project's weakest areas, each backed by evidence from the project. Show them in one line each and run the one the user picks.
- **"Clean up everything" or "use up my spare limits":** go in this order, since the early ones make the later ones cheaper: lighter work, faster tools, faster CI, test purge, slop audit, untangle, bug hunt, speed sprint, screen shake-out, cost and waiting, backlog clear-out, agent-ready repo, mistakes into evals. Finish one before starting the next. When one waits for the user, save its question and go on to the next. End by the plan's reset time when the user is using up spare limits.

## Rules for every sweep

1. **Number first.** Measure today's state before proposing anything, and measure the same way after. An idea with no number stays an idea. A bug hunt counts real bugs instead, so it has nothing to measure first.
2. **Set a bold target** in the brief, such as half the CI time, and aim past it. Use the user's target when they give one.
3. **Read the real history.** Several sweeps need the raw session logs of every coding agent the user runs on this project. Say how far back they go. Agent apps can delete logs after about 30 days, so when the setting is lower, offer once to keep at least 6 months, with the disk space it takes. Private logs stay on this computer.
4. **Split the hunt** across helpers by area, as the [mode](delegation.md#modes) and [machine capacity](delegation.md#machine-capacity) allow, with the whole area read and no sampling.
5. **Try to kill each idea.** Before anyone builds, a helper who did not suggest it tries to prove it wrong, unneeded or unsafe. Build only what survives.
6. **One small PR per win,** each built by its own helper in its own worktree. Quote the push and PR grant in its brief. The helper hands back with CI pending. You then follow the PR until CI is green, and send failures and valid review comments back as a new brief. Replies on review threads wait for the user. Put the sweep's tag at the top of the description, then the before and after numbers, the size of the win and the risk (high, medium, low). The tag lets the user find, close or undo the whole set. Fixes that move each other's numbers, such as several image fixes on one page or changes to one endpoint, share one PR with one table. Keep no more PRs open than reviewers can clear.
7. **Lower the risk before ranking.** Send each PR that is not low risk back to its owner once to make it safer where that keeps the win.
8. **Merging** follows [permissions](compatibility.md#permissions). Once several low-risk wins are ready, ask once whether low-risk PRs in this sweep may merge when green. Anything on billing, sign-in, migrations or deleted data always waits.
9. **Go again.** When ideas run out, ask a fresh helper how else the number could drop. Stop after two rounds in a row with nothing worth shipping, or at the target when the user named it as the finish.
10. **Report** what failed, was skipped or stays unverified first. Then give one list, biggest and safest wins first, with the total change, what was rejected and why, and what waits for the user.

## Back to the point

Projects built with agents grow by adding. Each patch made sense that day and nobody zoomed out. Assume the main ideas and data shapes no longer fit until you have checked. This works for code, research, a document or a plan. Change nothing until step 9.

1. **Read every request the user ever made here,** raw and newest first. Summaries lose what matters. A newer request beats an older one unless it was clearly a one-off. Most of it was passing detail, so look for the small part that sets the goal.
2. **Write the real goal** in a few sentences, in the user's own words. Where a request works against that goal, say so. Where the goal itself looks wrong, say that too.
3. **Question the big decisions.** Look up how the best teams solve this and what already exists. Rank the five decisions most worth reopening, each with what it costs today.
4. **List the gaps** in four groups: missing, believed to exist but does not, should be good but is not, and never discussed.
5. **Write ten ways forward,** from the safe one to the wild one. Include the one that makes most of the work disappear. Recommend one, built from the best parts.
6. **Plan the cut.** Aim for a half to a quarter of today's size, with the same results. Count the parts, special cases and lines now. For each cache, retry, fallback, setting, second way of doing one thing, and copy of the same fact, ask what breaks without it. When unsure, delete it in a throwaway copy and measure. Keep whatever protects data, money or access. A smaller size that moves the mess into more files does not count.
7. **Run the obvious checks.** Totals add up. A perfect input passes and a garbage input fails. Anything that should be 0% or 100% is. A miss here comes before everything else.
8. **Report once,** short and numbered so the user can answer "1 yes, 2 drop". Give the goal, the five decisions, the gaps, the options with your pick, the plan with before and after numbers, what is proven and what is a guess, and every question in one batch. End with "Or should I just go ahead and fix everything?" A yes means use your best judgment on every open question. Deleting data, spending and anything sent outside still wait.
9. **Perfect one small slice first,** such as one screen, one section or one week of data. Record how it behaves and looks today, and keep both the same apart from bugs and changes the user picked. Fix what produces each problem, then widen. For code, go on with [untangle](#untangle) and [slop audit](#slop-audit).
10. **Finish** when a fresh helper with no history can explain the project and use it from start to end, and the counts from step 6 are shown before and after.

## Untangle

Tag `UNTANGLE`. The slop audit removes code nobody needs. Untangling changes how the needed code fits together, so a typical change lands in one place.

1. **Pin today's behavior** with tests or recordings of the main journeys, as [refactor](engineering.md#refactor-hold-behavior-constant) describes. Count the special cases, and count how many files the last 20 real changes each touched.
2. **Ask one question of all the code: should these pieces change together?** Read every source file against it, with the import graph and the history of files that change together as leads. List each wrong answer with its file and line:
   - **Hidden links:** copies of one rule, shared globals, a call order people just have to know, one feature spread over many folders.
   - **Needless links:** callers that depend on internals, stable code that imports code that changes often, a general function with an option only one caller uses.
   - **Surplus:** layers that only pass things along, settings nobody changes, dead code.
   - **Special cases:** a check for one value, a swallowed error, a wait or retry that hides a timing problem, a switched-off test. Each one is a need the design missed.
   - **Hidden state machines:** groups of flags that describe one thing and can disagree. Map each as [state and boundaries](state-and-boundaries.md#extract-implicit-state-machines) describes.
3. **Read the last month of bug fixes** and ask which design choice would have made each bug impossible if the project started again today.
4. **Redesign as if today's needs were known from the start.** Look for the one fix behind several problems and write it above the problems it solves. Prefer few modules that do a lot behind a small interface. Judge each fix by what it does for the people using the app, the people changing the code, and the agents working in it.
5. **Show the list once,** as fixes with the problems under each, the biggest first, and the few choices that change what users see. Get the user's OK, since this reshapes the code. Then carry on without asking again for any fix that keeps behavior the same.
6. **Ship one fix per PR,** starting with the one that removes the most special cases. Remove the old path in the same PR.
7. **Go again** with fresh helpers who hunt for the same five kinds. Finish when two rounds find nothing worth fixing, the pinned behavior still holds, and the two counts from step 1 are reported before and after.

## Slop audit

Tag `SLOP`. When the user asked for a clean-up, build the changes that are certain and safe, and hold the rest for their pick. When you noticed the mess yourself, stop at the report.
1. **Build the catalog.** Search for current real examples of junk that models add to code, and add what this repo shows: tests that cannot fail, wrappers that do nothing, comments that repeat the code, support for old versions nobody uses, handling for cases that cannot happen, the same logic written three times.
2. **Read every source and test file in full** against it.
3. **Defend the code.** A second helper tries to prove each finding is needed. Imports are not the only callers, so it checks config, entry points, build scripts, dynamic loading, and anything outside users install, import or fork.
4. **Merge duplicates** so each line counts once. Count product, test and generated or formatting lines separately.
5. **Report** the kinds of junk, where they are, how many lines can go, the risk of each group, and the real bugs found on the way. Then delete in small PRs, one group at a time, the certain ones first.

**Lanes.** Give each lane one helper that reads the whole codebase, writes a blunt assessment of what is there now, and lists each finding with how sure it is. Read in parallel, then edit in this order, so later lanes work on less code:
1. **Unused code:** run a detector for unused files, exports and packages (`knip` for JavaScript and TypeScript), then prove each hit has no caller.
2. **Old paths:** remove deprecated, legacy and fallback code, so each task has one way through.
3. **Pointless error handling:** keep a catch, default or guard where outside input or a real failure needs it. Remove the ones that hide errors.
4. **Repeated logic:** merge copies where the result is simpler. Leave two that only look alike.
5. **Shared types:** move a type defined in several places to one owner.
6. **Import cycles:** find them with a detector and break each at the right owner.
7. **Weak types:** replace each "anything goes" type with the real one, found in the code and the package's own types.
8. **Junk text:** remove stubs, fake features, and comments that repeat the code or tell the story of an edit. Keep the short ones that help a newcomer.

Count each detector's hits before and after. A finding is certain when a second helper failed to defend it and the full checks pass without it. Public interfaces and saved data always wait for the user.

## Test purge

Tag `TEST PURGE`, in one PR.
1. **Baseline:** total test time, CI time from push to result, and how often CI fails for no good reason. Run the full suite 10 times to find the flaky tests. Record test count, lines of test code and coverage. Treat a test that already fails as a possible product bug and look into it before judging it. Split the time into setup and actual testing. When most of it is setup, run [faster CI](speed-and-cost-sweeps.md#faster-ci) first, because deleting tests will save little.
2. **Keep the tests that earned it.** Go through the last 30 days of CI failures and local agent runs, and mark every test that caught a real mistake.
3. **Judge the rest** as keep, trim or delete, with small, cheap helpers taking a few files each. Delete tests that cannot fail, repeat what the types prove, test the framework, or check that a removed feature is still gone. Unless the user gives a number, aim to remove the least useful 20% of tests with coverage within 2 points. The number keeps the search going, and the ledger still decides each test. Delete tests that only confirm a feature or command exists, or that fake the shape of an outside service. Keep one strong test for each promise the product makes: saved data, order, repeats, bad input, damaged files, separation between users, simultaneous work, clean-up and access. Then read the list a second time for the same promise tested at several layers, and keep the layer closest to real use. Keep the ledger and the review of the cuts from [verification methods](verification-methods.md#challenge-a-green-test-suite).
4. **Prove the keepers.** For each promise whose tests were merged or cut, break the code once on purpose and confirm that a remaining test fails.
5. **Stop the regrowth.** Add three lines to the project's agent instructions. Write down how the change could fail before coding. Prefer a test through the real product that leaves proof. Add a unit test only when it catches one of those failures. Say there that existing tests are pruned only when the user asks, so agents do not trim the suite during other work.
6. **Finish** when the PR shows before and after numbers. When CI time did not drop, find what holds it up and fix that too.

## Bug hunt

Tag `BUG HUNT`. Finds bugs that normal tests miss: two things at the same time, a retry after a lost answer, a crash halfway, a clock that moves, a number at its limit. The user's own code comes first, their packages second. A question ("any bugs in the payments?") ends at the report with the fixes offered. An ask to find and fix goes through every step.

**Fire every write twice.** Do this first when the app has write endpoints, webhooks or jobs. It is mechanical, so it covers all of them and the 5-place limit below does not apply.
- Build the list from the code, and make the test fail when a write on it has no case.
- For each one, take from the product what a repeat should do, since two identical notes can be right and two identical charges are not.
- On test data, with outside services faked or in test mode, hold two identical calls at one barrier and release them together, then send one again after the first finishes. Compare saved records and outside effects (emails, charges), not only the replies.
- Anything that duplicates or breaks goes through steps 6 and 7. Report what the test caught.

**Then hunt in depth:**

1. **Pick at most 5 places** by harm times doubt. Harm: money, sign-in, lost or mixed-up data, messages sent twice. Doubt: two writers, retries, queues, sync, uploads, dates, many conditions, or a past bug fix in the same file. Tell the user each place in one line, with what they would lose if it breaks.
2. **Take each rule from a source**, and note it: the docs, a test, a code comment, the provider's own guide, or the owner. Write it as one plain sentence, such as "one paid checkout makes one order". Never make a rule up. When nothing settles it, ask the user one plain question and work on another place meanwhile.
3. **Model the real code.** Follow [model checking](state-and-boundaries.md#model-check-risky-state-logic-by-default). Import the project's own functions, since a copy only tests the copy. Make each stretch of work between two waits its own step. Let the model repeat a message, lose an answer, crash between steps, run on two devices and move the clock, wherever that can really happen. Include every limit in the code with the values on both sides. For a function with no waiting, try many generated inputs. With no checker available, write tests that force each order of steps, and say so in the report.
4. **Prove the check can fail.** Break the rule on purpose once and see it caught, then check that the good ending can be reached. Read what the checker skipped. A pass covers only the values and steps that were tried.
5. **Replay every failure in the real program**, through its real entry point and with the shipped versions, on test data. Never replay against live payments or live customer data. When it will not replay, the model is wrong, so fix the model. Never loosen a rule to get a pass.
6. **Try to kill it.** A helper who did not find it checks whether it is intended, already fixed on the main branch, already reported, or impossible for a real user to reach. Drop it if so.
7. **Fix it.** First a test that fails on the old code, then the smallest fix. Run the model, that test and the project's tests again, and check that inputs that worked still do. One PR per bug. Write the fix and open the PR for money, sign-in, migrations and deletes too, but merging or running those waits for the user, as in [permissions](compatibility.md#permissions). Tell the user about a security hole privately, and keep the exploit detail out of public issues, commits and PR text until the fix ships ([public disclosure](security.md#2-diff-and-code-security-review)). When a bug may already have damaged data, count the affected records read only, and ask before repairing them.
8. **Then the packages.** For JavaScript and TypeScript, run the [known bug check](../scripts/known_bugs.py) with the project folder. It matches installed package names against the public TLA-ts index of bugs found by model checking and shows the installed version beside the reported one. It does not decide whether the installed version has the bug. For other languages use their public bug lists. For each match settle three things: is it in this version, does the project reach it, what would the user see. Expect most to be harmless. Report a bug to a package's authors only with the user's yes.
9. **Stop** when every picked place has an answer, or after two places in a row with nothing real. "No bug found, and here is what was checked" is a valid end.
10. **Report** the numbers: places, rules, sizes tried, failures, how many replayed as real, false alarms, already known, fixed, and waiting for the user. For each real bug say what the user or their customers would see. End with what stays unchecked.

## Backlog clear-out

The aim is to close as much as possible and lose nothing that matters. Code is cheap to write again and a closed item can be reopened, so lean toward closing.
1. **Read every open issue and PR in full,** one reviewer per item, against the current code, recent commits and past closed items. Close what is fixed, a duplicate, stale, out of scope or too small to matter. Leave alone anything a maintainer touched in the last 7 days.
2. **Show before closing:** the totals by reason, 20 examples that include the least certain ones, and three sample comments. Wait for the user's OK, and use their answers as the bar for the rest.
3. **Recheck each item for new activity right before closing it.** Leave a short reason, say it was an automated pass, and say it will be reopened if that was wrong. Log every closed number so the pass can be undone.
4. **Go easy on the tracker's limits:** fetch in batches, keep a local copy, and write one at a time.
5. **Finish** with the open items to look at first.

## Agent-ready repo

Tag `AGENT READY`. For agents that keep struggling in a project, rules they ignore, or tokens and plan limits that run out fast. Do the parts the complaint calls for, in this order, because each layer makes the next one smaller: the shape of the code, then types, lint and CI, then agent instructions, then review comments.

1. **Find what agents copy.** Collect recent mistakes, reverts, workarounds and silenced checks. Trace each to the example the agent read, and list that example as the first thing to fix ([repeated mistakes](retrospective.md#stop-mistakes-agents-keep-repeating-in-one-repository)).
2. **Find where agents are blind.** Have a fresh helper start the app, reach a feature and prove a change works using only what the repo says. Each place it stalls is a finding, usually fixed by one small command and a [feature map](verification-methods.md#turn-repeated-verification-into-a-reusable-tool).
3. **Pick one or two risky pieces of logic** for a [stronger check](state-and-boundaries.md#model-check-risky-state-logic-by-default). Leave plain create, read and update code alone.
4. **Show the user, before changing anything,** the top three to five changes, each with the evidence that prompted it and its gain, and ask which to start with. When a new check goes in, clear the old violations or list them as exceptions in the same PR.
5. **Make the picked changes.** For instructions and context, follow the two lists below.

**Clean up the instructions**, in one PR:

1. **Measure:** list every instruction file and skill that agents load here, with its size and whether it loads every time or on demand. Collect the mistakes agents still make although a rule covers them.
2. **Sort every line:** delete it when the agent would do it anyway or the code already shows it. Turn it into a type, lint or test when a machine can check it. Move it to a file that loads when needed, with a pointer that says when. Keep it when every task needs it. Point out rules that contradict each other.
3. **Move code standards** to their own file, where the reviewer reads them.
4. **Write three versions** with three helpers, each more radical than the last: tidy, restructure, and the least that could work. All three keep the safety, security and permission rules.
5. **Test and pick:** run the current file and the three versions on one or two real tasks as [trim and test](retrospective.md#trim-and-test-agent-instructions) describes, including a case for each rule you want to drop. Choose the smallest version that does no worse. When the tests cannot run, say so and recommend the middle one.
6. **Show** the size before and after, what moved where, and each deleted rule with its reason. Global instruction files wait for the user's yes.

**Find where the tokens go**, read only until the user picks:

1. **Measure the start.** For each kind of session (main, helper, scheduled), list everything loaded before the first message: instruction files, memory, skill and tool lists, hook output. Give the size of each and its share of the window. Use the host's own count where it shows one, and mark estimates.
2. **Measure the growth.** From the raw logs of the last 30 days, rank what fills sessions and what gets sent again: long tool output, whole-file reads, repeated reads, pictures, helper reports, histories woken for small news. Count a repeated prefix at the price the plan charges for it.
3. **Ask of each large item** which kind of session uses it, how often, and what breaks without it. Then choose: keep, load on demand, shorten the output, move to a script, or remove.
4. **Show the list,** biggest saving first, with the risk of each. Keep every piece of text until the user agrees, with a copy to undo from.
5. **Prove it.** Run the same two or three real tasks before and after. Report tokens per finished task and whether the result held. A smaller start with worse work is a loss.

## Mistakes into evals

Start with the fix that makes the mistake impossible. Gather the user's corrections from chat messages, review comments and agent sessions, and group them. For mistakes tied to one codebase, follow [stop mistakes agents keep repeating](retrospective.md#stop-mistakes-agents-keep-repeating-in-one-repository), and settle open design questions with a quick prototype instead of asking. Build cases, as below, for what is left: mistakes in judgment, or ones that follow the agent from project to project.

1. **Collect** the failures that keep coming back across the agent history, with the exact setup each one ran in: instruction files, skills, tools and prompts.
2. **Rebuild** each as a small case in a test setup that is easy to edit and loads those files from their real place, using the same agent app the user runs. Confirm that each case fails the way it did in real use.
3. **Improve** the instructions, skills and tools until the score is as high as it goes, with some cases held back. Once it holds, trim the text while the score stays up. Follow [evaluate a skill](retrospective.md#evaluate-a-skill).
4. **Ask first** before changing global instructions or spending outside the user's plans.

## Computer cleanup

Look first and change nothing until the user picks. No PRs here.

1. **Record** free disk space, memory in use and the busiest processes. List processes by name, not with their full commands, because commands can hold keys.
2. **The biggest things on disk:** when space is short, list the largest files and folders first, with what made them and when they were last used. Name caches and downloads that can be fetched again.
3. **Agent leftovers:** old sessions, worktrees, helper branches, test servers and browsers still running. Check who started each one. A session or server that belongs to running work stays. Worktrees follow [reclaim disk](strategy-and-ops.md#reclaim-disk-from-worktrees).
4. **Forgotten software:** background processes, login items and scheduled jobs. Trace each to the app or package that installed it and when that app was last opened. Call one suspicious only with a reason, such as an unknown maker, a missing parent app or an odd location. Rank the ones that always run by memory and wake-ups while idle, and offer to remove, or run on demand, the worst before suggesting a lighter replacement or a rewrite. Judge a replacement by the wait the user feels as well, since a smaller program can still open more slowly.
5. **Agent setup:** every skill, connected tool, hook and instruction file, for each agent app.
   - Search for keys and passwords in plain text. Report the file and the kind of key, never the value. An exposed key gets replaced, since deleting the line does not make it safe.
   - List instructions older than 4 months, and check each against how things work today. Age is a reason to look, not a reason to delete.
   - List what has not been used in the last 60 days, and what two tools both do.
6. **Show one list** in four groups: safe to remove, worth a look, replace this key, leave alone. Give each item its size, last use and reason. Wait for the user's picks.
7. **Remove only the picks.** Move files to the trash where possible, and stop processes by their ID. Save a copy of any setting before editing it. Then check that every agent app still starts and still loads its skills.
8. **Report** space and memory before and after, and what was held back and why.
