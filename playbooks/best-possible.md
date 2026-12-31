# Push a result as far as it can go

Turn this on only when the user asks plainly for the most a result can give, for example "as fast as possible", "as good as it can be", "max it out" or "make it way better". A profile that asks for the best result on every task sets the [quality bar](onboarding-and-resources.md#quality-bar-from-the-profile) and does not turn this on. Neither does a `Reach:` line in a helper's brief, which is one bold goal tried for within its budget. A plain "make it better" or "make it look better" stays a direct polish pass, and other improvement or performance work sets a stretch target and stops at its Done. It applies to any kind of work (speed, design, feel, writing, accuracy, cost), and the user does not need to name a target, a benchmark or this playbook. Load it beside the route for the actual work; [optimization](optimization.md) keeps performance measurement and CI.

Scale to the work. For a short piece, the ceiling is the best known example and the ledger is a few lines; the judge anchors and the ratchet apply to measured results.

Ceiling, ledger and climb are internal words. With the user, call the ceiling "the best this can realistically get" and describe the rest in plain words.

## Find the ceiling first

Before the first change, find the limit and write it into Done.

- For a measured result, compute the ceiling (a hardware or algorithmic bound measured on the target machine, or the share of the total the target holds) and look up the best known result for this kind of workload.
- For qualitative work (design, feel, writing, security, accessibility), find the strongest published standard or best known example, score the current work against it item by item, and rank the gaps by what the user would notice first.
- When the user names no target, set one near the ceiling rather than at the first gain, and state it in the plan.
- When the user's target exceeds the ceiling, tell them at once and show the arithmetic.

## Fix the judge before climbing

The benchmark, correctness check and gate the loop climbs stay outside your edits, as [checks it cannot edit](verification-methods.md#challenge-a-green-test-suite) describes. Test the judge's anchors first:

- a known-perfect answer scores at the ceiling on every run
- a confidently wrong answer fails
- an empty or random answer scores no better than chance
- two identical builds differ by no more than noise

Fix a missed anchor before the first trial, and drop a benchmark that is flaky or does not track the user-visible result. When a person has to feel or hear the gain (latency, smoothness, sound), first ask whether they can tell the two versions apart, in hidden A or B trials whose number and pass mark you set before the first one. Ask which is better only after they can. Before a model judge scores candidates, drop any that fail a plain check for sense, and look for high scorers a person would reject. Keep one check the loop never optimizes against (held-out cases or one held-out workload, a second judge, or the user's blind pick), and accept a gain only when that check improves too. Prefer one general mechanism that lifts many cases over fixes aimed at single cases, and revert work whose changes name specific eval cases. Beside any score that drops suppressed, excluded or won't-fix items, report the strict score that counts them.

## Climb with an idea ledger

Keep an idea ledger from the first trial, each idea tagged by its category from [diverge](ideation-and-naming.md#diverge-along-meaningful-dimensions), starting from the obvious answers that section has you list. Every round builds and tests at least one original moonshot from a category the safe ideas do not use. When the mode uses players, a moonshot runs in its own lane ([delegation](delegation.md)).

Write each ledger row in the step that runs the trial. A row holds the idea, its category, the result against the judge, the verdict, the likely cause of a miss (target unclear, check missing, beyond the current approach) and the next idea, so a later run starts from the log. Rerun a rejected trial only with a new mechanism or after a kept change moved the limiter it targeted. Build a promising idea behind a flag with its check instead of filing it for later; with no gain, the flag stays off.

Protect each accepted gain with a deterministic check that fails when the number gets worse. Prefer a countable signal that tracks the user-visible result, run it in CI as a ratchet that fails when the number gets worse and moves the stored bar after each accepted win (when the user has approved CI changes, per [Permissions](compatibility.md#permissions)), and look for new countable signals as part of the work.

On the first plateau or several rejects in a row, work through these before calling diminishing returns:

- each lever you control and each unused capacity, beside its share of the ceiling, with what trying it showed
- how the best known implementation or published method does it
- near-misses combined, and the source re-read
- what you would try with ten times the time and access, built in its cheapest form
- a [fresh start](optimization.md#try-cheaper-mechanisms-first) from the best version, at the point that section names
- other numbers that could be measured and climbed

For open creative work (a deck, a film, a page, a scene), push the helper that builds it:
- Tell it the feeling to leave people with, that you trust its taste, and that the method is its choice. State only the facts and limits it must keep.
- Ask for a recording of the finished piece in use, since making one forces it to go through the whole thing.
- When it says it is finished, ask for a version 5 to 10 times better. It first names what a demanding stranger would call ordinary, then rebuilds that part. For a film, the [taste tests](product-launch.md#4-make-it-in-rounds-the-user-can-steer) find it.
- Compare old and new without saying which is which, and keep the winner. Two of these rounds are usually enough. Tell the user the cost before a run that could use a large share of their plan.

The push stays between you and the helper. Report to the user only what the comparison showed.

## Stop only with proof

A met target is a checkpoint. Report it and keep climbing toward the ceiling. Write the stop rule as the target plus a minimum number of attempts, so one lucky early win cannot end the run. Stop only with one of these proofs:

- the target is hit and the user named it as the finish
- the measured result sits near the ceiling, with the measurement
- every idea category, moonshots included, was tried, the ledger is shown, and the remaining gap is pinned on a named cause

Each proof rests on specific evidence someone else could rerun. For sync, retries, payments, logins, queues and other risky state logic, a passing model check counts as one kind of specific proof, run as [state and boundaries](state-and-boundaries.md#model-check-risky-state-logic-by-default) describes.

A user call wins. "Just get it done" ends the run at the current best and "wait" pauses it; report where it stands. A spent budget, a cap (such as a fix limit) or a blocker pauses the run. Report it as a pause and name the missing proof. Report "no further improvement" only together with one of these proofs, and keep the target where it was.

## Report against the ceiling

Report each result as baseline, current, ceiling and method, with progress as a share of the ceiling and the limiter that holds the remaining gap. Each check-in gives the current best, its change since the last check-in, the gap to the ceiling and each lane's status. Pick the next lever by its gap to the ceiling times its chance of working, and end with the best untried idea.

To the user, say it in plain words, for example "about 70% of the way to the best this can realistically get; the rest is held up by image loading."
