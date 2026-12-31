# Speed and cost sweeps

Load with [codebase sweeps](codebase-sweeps.md), whose [rules](codebase-sweeps.md#rules-for-every-sweep) and tags apply to each of these. The measuring rules are in [optimization](optimization.md).

## Lighter work

Tag `COMPUTE WINS`. Go through the agent history for moments when CPU, memory or machine space held work back, such as killed helpers, timeouts under load, swapping and queued builds. Find which commands caused them and what each costs in CPU time and peak memory. Then cut the cost in the codebase (narrower test and type check runs, shared caches, fewer watchers, leaner fixtures) and in the workflow (what runs in the cloud, what runs once instead of per helper). Run this sweep first, because it lets every later one use more helpers.

## Faster tools

Tag `TOOL CALL WINS`. Take each tool call's start and result times from the raw session logs, group them by command, and rank by total time, since many small waits can outweigh the slowest single call. Count approval waits and waits on other agents separately. Compare a slow command at low and high machine load, because one that is slow only under load belongs to [lighter work](#lighter-work). For each command at the top, ask what would make it 10 times faster. After swapping in a faster tool, try removing each workaround built for the slow one (split files, extra caches, precompiled parts) and measure again, since it may now cost more than it saves.

**While this sweep runs,** when a command took over 30 seconds and will run again, fix its default path. Give it three minutes, keep the fix only when it is faster with the same checks passing, and otherwise undo it and note where the time went. Outside this sweep, offer the sweep instead.

## Speed sprint

Tag `SPEED WIN`. Make the few things people do most feel fast, then keep them fast.
1. **Pick the journeys.** Use real usage data to find the few actions that make up most of the use, often opening the app, opening an item, starting something new and saving or sending. Without usage data, say so and choose from the code and the user's own words.
2. **Measure each one** from the user's action to the finished result on screen, with the app's time and the server's time apart. Use the slower end of real visits (the 75th percentile) when field data exists.
3. **Set targets from the work.** List the possible projects, estimate the milliseconds each would save, and add them up per journey. Aim past the total.
4. **Give each journey its own lane** with one benchmark that shows the problem. Make every counter earn its place by lowering it once and showing that real time falls too. Drop a counter that is flaky or fails this.
5. **Ship small PRs.** Put risky or visible changes behind a short-lived flag, with before and after pictures for the user to judge.
6. **Check after release.** When field numbers improve, lock the gain with a check that can only tighten. When they do not, turn the flag off and try another cause.
7. **Push on.** Go back to each lane that slows down with this: "The target is not the stopping point. What is next? What have we not measured yet? Wild ideas are welcome." Ask for the braver version when an estimate looks padded.
8. **Look where load numbers are blind:** hidden page reloads, work in idle tabs, redraws on every key press, one broad style rule that slows every change, and things that move after the page is usable.
9. **Close a lane** when the next gain is not worth the code it adds. Retire each flag once its change is safe.

## Hidden win hunt

Tag `10x WIN`. Agents stop at the first decent gain when they do not know whether more exists. So start one fresh helper and tell it the win is there:

> Someone who knows this app says a 10x or better speed win is hiding in it. Find it. Hunt with helpers through startup, rendering, network, database, memory and background work. Measure what happens today before you propose anything. When you are sure of a win, give it its own helper and worktree to build it and measure before and after, with huge accounts, slow networks, old devices and a dropped connection included. Keep a running list ranked by size of win and risk.

In solo, tell the user this hunt works by sending out helpers and what that costs from their plan, and ask to stack it for this task. If they say no, hunt yourself through the same areas. When you reach "it can't go faster", make the second push on yourself once: assume a large win is still there, start again from a fresh trace, and try an approach you have not used.

Check on it every hour or two. When it stalls, tell it these are strong wins but none is the one that person meant, that it should keep hunting, and that owners of PRs above low risk should make them safer.

The framing is a [push](delegation.md#push-going-in-proof-coming-out) for your own helper and stays there:
- Rerun every claimed win yourself on the original benchmark and correctness check, since a helper sure that a win exists may report noise as one.
- Tell the user only what was measured, and that the hidden win was a made-up push when they ask.
- Stop when two check-ins in a row bring nothing new that holds up. "No 10x found, and here is what was tried" is a valid result.

## Faster pages

Tag `PAGE WIN`. Aim for a performance score of 100 on phone and desktop in the browser's built-in page audit (Lighthouse), as the middle result of three runs. Measure a production build or the live address, since numbers from a development server mean nothing. The site must look and behave exactly as it does now. A faster site that looks different is a failure, and the audit's other scores must hold.

1. **Build the meter.** One command audits every key page at both sizes, prints the middle scores, and ranks the suggested fixes by time saved. List every image, font, video and script each page ships, with its size.
2. **Lock the look.** Capture every key page in full at 390 by 844 and 1440 by 900, after scrolling through it and waiting for fonts and images. Allow at most 0.1% of pixels to differ. List the interactions that must keep working. Run the captures again on the untouched site. When they differ, mask only the part that changes by itself and note it. Commit the lock before the first fix. From then on, a failing capture means the fix is wrong. Leave the captures, the limit and the masks as they are.
3. **Read the speed guide** for the exact framework version installed, and use its built-in options first.
4. **Loop.** Take the top item, make one fix, rebuild, run the lock and the listed interactions, then measure. Keep the fix only when the middle score or the number it aimed at clearly improves. Log every try, kept or not. After three misses in a row, record a performance trace and change approach.
5. **Look here first:**
   - images larger than they are shown, in old formats, or loaded before anyone scrolls to them
   - the biggest item on the first screen, which should start loading at once
   - fonts carrying characters, weights and features the site never uses. Keep the typeface, serve it from the site, cut it to what is used, load a small core file early, and match the fallback's size so text stays still
   - code the first screen does not need. Load it later, or when the pointer reaches the link
   - the heaviest packages, and scripts from other companies
6. **Keep the score honest.** Every visitor gets the page the audit gets, and content appears as soon as it is ready. Move another company's script later only when it still does its job. Ask before delaying analytics or a consent notice, and before a major upgrade.
7. **Finish** when both middle scores are 100 on the production build and the lock passes. After the user has merged and deployed, run PageSpeed Insights on the live address and explain any gap. Until then, report the live score as not checked yet. When 100 is out of reach, list each thing in the way, the points it costs and the choices. Keep the meter and the lock in CI, following [permissions](compatibility.md#permissions).

Group fixes in one PR per kind (images, fonts, code), stacked in the order you measured them, each with its before and after table measured on top of the one before. Fix visible jumps with the [load check](frontend.md#9-critique-the-rendered-work-then-verify-the-journey).

## Faster API

Tag `API WIN`. Make the busiest endpoints as fast as they can honestly go without changing what they return. A faster endpoint that answers differently, even for one user, is a failure. Judge by the slowest 1% and 5% of requests (p99 and p95), never by averages.

**Before touching code**
1. **Load test.** Send requests at a fixed rate to a production build with realistic data. Use many different paths per endpoint, so a cache cannot win by repetition. Report p50, p95, p99 and errors for each endpoint and for all of them running together. Run it on a copy, only on requests that write nothing, charge nothing and send nothing.
2. **Lock the answers.** Record the status, key headers and body of every path, then again as a second user, signed out, and with bad input. Record once. When the lock fails, the change is wrong.
3. **Find the noise.** Run the load test twice. The gap between the runs is the noise floor.
4. **Trace** each busy endpoint and write down where every millisecond of its p99 goes. Read the speed guide for the exact versions in use.
5. **List the big changes,** ranked by the p99 you expect from each: shared or edge caching, read copies of the database, tables worked out ahead of time, background jobs, code and database in one region, newer connection protocols, shedding load, sending a second request when the first is slow, a runtime upgrade, spare capacity. Show the list to the user once and ask which may go ahead. Carry on with the loop meanwhile. Ask before any migration, new timeout or new retry.

**Loop**
1. Take the endpoint with the worst p99 and the biggest item in its trace. A slow p50 means too much work. A fine p50 with a bad p99 means waiting on connections, locks or memory cleanup.
2. Write down the fix and the p99 you predict.
3. Make that one fix. Run the tests and the lock, also under load.
4. Keep it only when p99 improves by more than 5% and more than the noise floor, and nothing else gets worse. Otherwise undo it.
5. When the prediction was far off, go back to the trace.

**Order of attack**
1. **Skip it:** one query per row, columns nobody reads, repeated sign-in lookups, logging that blocks the request.
2. **Make it cheaper:** the right indexes, fresh table statistics, paging from the last row seen, plain queries where the data layer is the cost, faster serializing, prepared statements, reused connections, compression.
3. **Do it together:** independent calls side by side, several queries in one trip.
4. **Do it once:** caches kept per user and cleared on write.
5. **Stop waiting:** the right number of connections, and connections and caches warmed before a new version takes traffic.

**Finish** when the target is met or everything left needs the user. Offer to add the load test and the lock to CI, failing when p99 gets worse by more than the noise. Report before and after per endpoint, each kept fix with its predicted and real gain, what failed, the big changes still waiting, and the changes to the answers themselves you would suggest but did not make. Group fixes to one endpoint in one PR.

## Faster CI

Tag `CI WIN`. Aim for at least 2 times faster, and try for 4. Follow [diagnose slow CI](optimization.md#diagnose-slow-ci-by-phase) to split and run jobs side by side. Look at how a well-known open project of the same kind builds quickly. When the project runs on the host's stock runners, compare the time and price of faster ones. A new paid service waits for the user.

Pull the last 150 runs and split every job into waiting, setup and running. Work on the largest part first. Then check these, since agents often miss them:
- **Waiting:** count the tiny jobs too. A 5-second job that waits 10 minutes for a machine is a 10-minute job.
- **Caches:** see how many PR runs really hit the cache. When PRs cannot see each other's caches, fill one from the default branch.
- **Checkers:** swap in the free, faster linter, formatter and type checker first, and stop there unless the user wants to pay: bought speed can multiply the bill. Compare its time, and prove it catches what today's does by the planted violations in [green by fixing the cause](verification-methods.md#challenge-a-green-test-suite), since a repo with no problems makes both look equal.
- **The slowest job:** look for unrelated checks riding along in it, and move them out.
- **Skipping:** hide a real change from the skip logic on purpose. The run must fail, not pass with nothing tested.
- **Before the push:** offer a local hook that checks only changed files in under 10 seconds.

Give the monthly cost beside the time saved, since faster can cost many times more.

When the user wants CI as fast as it can go, aim for a result within 1 minute for a typical PR and 2 minutes for the slowest 5%. Give each part its own budget and work on whichever is furthest over: waiting 5 seconds, setup 15 seconds, the slowest job 35 seconds, lint and format 1 second each, type check 5 seconds. Adjust a budget only with a measured reason.

Three rules rank above speed:
- The full suite still runs on what reaches the main branch.
- Failures stay visible: no skipped tests and no longer time limits. A check that needs a retry or a longer limit has a bug to find.
- Checks only stay or grow. Tests for access, privacy, data changes and simultaneous work are never cut for time.

Do everything you can alone first. Then bring one list of what needs an account, a key or a bigger bill, with the monthly cost of each. At the end, with the user's OK, make a job fail when it goes over its budget, so the gain stays.

Near the top of each PR give:
- the change in time, such as `2m31s to 1m54s (25% less)`
- the time and cost saved over 30 days, worked out from the last 30 days of runs
- the risk of merging

## Cost and waiting

Tag `COST WIN`. Look for repeated database trips, queries that fetch more than they use, missing caches, huge payloads, noisy logs, and jobs that run when nobody needs them. Read the real usage and bills where you have access, and ask the user at once when you do not, carrying on with the rest meanwhile. Rank by money or waiting time saved each month. Split a hosting bill as [optimization](optimization.md#try-cheaper-mechanisms-first) describes.

## AI running costs

Tag `AI COST WIN`. The number is the price of one finished task, with task success held steady. A smaller request that takes more turns can cost more, so judge whole tasks.
1. **Log first.** Record tokens per request by billing type (output, fresh input, cached input), cache hits, turns per task and errors per tool. Add this before anything else when it is missing.
2. **Read real requests** as the model receives them, not the templates. Repeated text, dates that break the cache and blocks in the wrong order show only there. Split the cost by source (instructions, tool descriptions, files, tool output, history, summaries, helpers) and billing type.
3. **Rank** by share of cost times the part you can remove, divided by the risk to quality.
4. **Sort every instruction** into keep, rewrite, delete or move. Keep what the model cannot know and fixes for mistakes seen in real runs. Rewrite shouted commands as plain descriptions. Delete what the model does unasked. Move anything that changes per user or request after the cached part.
5. **Load rare tools on demand.** Leave a one-line pointer for a tool that few runs use (under about 20%). Keep a tool loaded when the first turn needs it or the model reaches for it anyway.
6. **Keep the start of each request identical,** byte for byte, with tools in a fixed order. The cache rules are under **Harnesses** in [agent instructions](writing.md#agent-instructions-make-the-next-action-unambiguous).
7. **Save large output to a file** and return its path, size and last lines. Where the model can write code that calls its tools, have it do many related reads in one script and return only what the task needs. One maker's own test of 113 coding tasks kept the same pass rate with about 15% fewer steps. When changing how a tool condenses results, test a batch with a known exception and a failed call. Verify the summary preserves the total, all exceptions and failed calls, and working source pointers both immediately and after resume.
8. **Fix the tool errors that repeat.** Each one costs a retry and leaves confusing text behind.
9. **Shorten summaries** and keep the full history in a file the agent can search. Pass back any reasoning items the provider returns.
10. **Test** on a fixed set of real tasks worded the way users write, before and after. Compare success, price per task, turns and errors. Where there are live users, confirm it on a small share of them.

Ship logging, request order, large output to files and tool fixes directly, each easy to undo. Put instruction, tool loading and summary changes behind a flag until the tests pass. For a simple sort or lookup, use a small classifier or a search index instead of a big model call. Propose a cheaper model for steps it passes, or changes to routing or effort level, and wait for the user.

Let the savings come from what you send. Telling the model to save tokens makes it avoid hard work, and cutting tool output short loses facts.

Finish with the cost split before and after, the ranked list, the reason for each instruction change, and what could not be measured.
