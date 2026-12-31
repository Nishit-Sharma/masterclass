# Start useful, learn preferences progressively

## First use: one short intake

A Light task (a typo, a one-line fact) gets done with no setup questions at all, the mode question included. They wait for the first Standard or Deep task. Without a profile, leave the small edit uncommitted and say so, unless the user asked for a commit.

Otherwise look for a saved profile at first launch. Check the host's memory, the project's agent instructions, and `~/.config/masterclass/profile.md` (or the older `~/.config/end-to-end/profile.md`, moving it to the new path). When nothing in the request or workspace shows the user works with code, skip this intake. Assume one paid chat plan, no paid extras, no installs and no version control, work solo, start the work, and ask about money only when a paid step comes up; the first reply asks only the mode question (question 5), with the guide below. A saved profile with no default mode also gets only that question and the guide. Otherwise, if none covers plans and budget, the first reply restates the brief and asks these once, in plain words, as one message with a recommended default for each:

1. **Plans and tools:** which AI subscriptions, API accounts, and apps they have (and the tier, if known), and whether any of them is running low right now. This decides which models to use, how much room there is for helpers, and where bulk work goes.
2. **Money for extras:** a limit for paid things outside those plans, such as API calls, generated assets, hosting, domains, and paid libraries. The answer can be an amount, "ask me first" (the default), or "no limit".
3. **Speed, quality and involvement:** "fastest usable version first, then improve" (the default) or "fewer, more finished steps", and whether every task should aim for the best finished result ([quality bar](#quality-bar-from-the-profile)). Ask whether they want to pick at milestones, only see the result, or only answer what the agents cannot work out.
4. **Standing permissions for this project:** installing free tools and packages it needs, committing on a work branch, pushing it, opening PRs and updating tracker issues, and running the project locally. The recommended default is yes to all of them. Merging and deploying are asked once per project when they first come up, and the answer is saved. Everything else (posting, publishing, paying, credentials, config changes, force-pushing and the rest of the list in [Permissions](compatibility.md#permissions)) is outside this question and waits for the user's OK.
5. **Mode:** solo, stack or split, as the guide below explains. When the answer is stack or split and the host can start cloud sessions, offer [cloud helpers](cloud-helpers.md#set-up-once) before the first helpers start. The recommended default is stack when question 1 shows room for helpers, and solo otherwise (and solo for a user asked only this question).

The same message ends with a short guide in plain words to what the user can say at any time. It covers these:

- **How many agents work.** "Solo" means one agent does everything, which uses the least of your plan's allowance and is slowest on big jobs. "Stack it" adds helper agents, which uses more and finishes big jobs faster. "Split it" sends separate leads, each with its own helpers, to areas such as design, research and building, which uses the most and suits large jobs with many parts. The answer to question 5 is the default, and saying another one changes it for the current conversation.
- **Wait** (or "hold on") stops everything and saves progress until the user speaks again.
- **Reset** saves progress, shows what would be set aside, asks to confirm, then plans again from the request.
- **Slow** goes one step at a time, showing each result and waiting for an OK before the next.
- **Try it** makes small changes fast with no long checks, while you feel it out. **Ship it** runs the full checks once and finishes.
- **All but live** does everything and stops before anything goes live, waiting for your yes.
- **Just get it done** finishes the current goal the quickest way, skipping optional extras, with the required checks still run.
- **Green light** approves the step or plan just shown.
- **Max it out** (or "as good as it can be", "as fast as possible") pushes one result as far as it can go, measuring each change and keeping only the ones that beat the last.
- The agents use short call words among themselves; the user never needs them.

What each word does is defined in [user calls](checkpoints.md#user-calls) and [modes](delegation.md#modes).

A reply like "just go" accepts the defaults. Ask once, then keep working: read-only grounding and research continue while the answer is pending. Nothing paid, installed, or committed happens before the answer.

With the user's OK, save the answers as a short non-secret profile in the host's memory, or at `~/.config/masterclass/profile.md`, with the mode answer stored as the default mode. Without a profile, ask the mode question once per conversation, on its first Standard or Deep task, or keep the answer in host memory if the user allows it. Never store keys or passwords there. Later tasks read the profile and do not ask again. When a task would cross a saved limit, ask about that one item. Update the profile when the user changes a plan or limit. After each build with a visible design, add one line to a **Past projects** list in the same profile (only when the user agreed to a profile; otherwise skip the list): date, project, brand name and place, ground hue, display face and hero layout. Keep the latest ten. A new build reads the list before it picks names, places and a direction.

Outside this intake, start the actual request before setup questions. Detect the current host, relevant tools, project commands, existing artifacts, and known preferences. Ask a short question only when the answer changes this task. This intake is the only onboarding round unless the user asks for more, and it runs in the current workspace.

When the user says "get to know me" or "set yourself up for me", first read what is already known: the profile, memory, recent sessions and connected sources they allow. Show it as a one-page draft. Then ask only what is missing, in up to three short rounds, and invite them to ramble by voice. Ask about current goals, people and projects that come up often, what wastes their time, how they like to be told things, and what must never happen without them. End with "What is wrong or missing?" and save after a yes. Leave out passwords, health and money details unless they ask to keep them.

Set explanation depth and the working style (tutoring, collaboration or finished delivery) from the user's attempts and corrections; read a rough prompt as haste, not inexperience.

## Quality bar from the profile

When the profile asks for the best result on every task, that is the default for all work, not only when a message asks. Build the strongest finished result the scope and permissions allow, by the simplest method that gets there: "simple" is about how it is built, "best" is about what the person gets. Offer no rougher or partial version unless the user asks for one in that task, and no "room for improvement" list in the handoff for work you could have done yourself. Do that work before handing back. The handoff names only what needs the user (a decision, access, money) or falls outside scope. In an open-ended build the first slice is still built, checked and finished to this bar before it is shown. The calls just get it done and slow override it for the current goal.

This bar, and the `Reach:` line in a helper's brief, are not the climb in [best possible](best-possible.md). That runs only when the user asks to push one result as far as it can go.

## Orient on a large codebase

Generate a targeted **slice explainer** for the exact area the task touches (how one subsystem works right now: entrypoints, data flow, invariants, and a diagram walkthrough when it helps) instead of loading the whole repository. When the codebase is too large to read whole, generate a signatures-only skeleton (types and signatures, bodies stripped) and a scripted import graph. Read the skeleton first, and rerun the graph after each move to confirm dependencies point the intended way. Record lasting architecture findings where [durable facts live](checkpoints.md#where-durable-facts-live). Mark which areas are stable, fragile or off limits, from how often they change and break, and ask the user for the one thing the code does not show.

## Effort and allowance

Distinguish reasoning effort, helper count, wall time, context size, and paid spending. They are not interchangeable. A configured small/medium/large budget is a strategy preference, not a meter of remaining quota or a spending cap. Report only usage you can see and capabilities the host exposes; fixed subscription-hour estimates are guesses.

For ordinary work prefer one capable owner and existing deterministic tools (push recurring checks into zero-token static analysis, types, and linters rather than burning model tokens on prose reminders; reserve top reasoning capacity for diagnosis, architecture, and plans while delegating bounded mechanical execution where available). Before paying for a stronger or faster model, fix the process: fewer trips, and sending only what changed. For large work choose useful independent lanes and a total helper/round budget as well as concurrency. Reserve effort for integration, final checks, and a resumable handoff. Delegate to close a concrete evidence or implementation gap, not to fulfill a panel quota. Reuse valid source inventories, project scripts, and same-state evidence without duplicating passes.

If preferences are unknown, use a balanced approach and get a usable slice early. When time, allowance, or paid cost would materially increase, explain the tradeoff and ask whether to deepen, narrow, or pause. Honor explicit “conserve” or “go deep” requests while keeping every safety gate and reporting skipped checks as skipped. If necessary verification cannot fit, deliver a labeled checkpoint and the remaining check, not a false completion.

Use model/capability choices the host actually exposes, respecting user/project requirements and the plans in the profile; extra capacity is a paid extra under the profile's money limit, and you say when you buy it. Onboarding writes only the profile the intake allows, with no tracking, reminders or data collection. Keep task-specific feedback scoped unless a lasting preference is explicit or well supported.

## Spend effort where it can alter the result

Choose a strategy from the task's bottleneck. Missing facts call for targeted retrieval; uncertain visual direction calls for one representative specimen; risky state logic calls for discriminating transition checks; a long mechanical transformation calls for a script. More reviewers do not cure missing raw evidence, and more prose does not cure an unresolved product decision.

Use a bounded first pass that can inform the next one. Reserve real time for integration and final checking rather than spending the whole allowance on investigation. For “conserve,” prioritize the requested outcome, reuse sound existing patterns, and name deferred optional refinements. For “go deep,” broaden actual failure/context coverage rather than repeating the same review with different labels.

Stop an avenue when it is duplicating evidence, no longer changes a decision, or needs a new permission. A useful checkpoint says what is complete, what remains, and the smallest next investment that would change confidence. A missing preferred tool or workflow narrows the method, not the task.
