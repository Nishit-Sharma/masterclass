# Product sweeps

Load with [codebase sweeps](codebase-sweeps.md), whose [rules](codebase-sweeps.md#rules-for-every-sweep) and tags apply to each of these. Read the [matching parts of frontend](frontend.md#which-parts-to-read) before changing anything a user sees.

## Screen shake-out

Tag `POLISH`. Agents test on a fast computer with everything already loaded, so they never see what users see. Here you are a user on a slow phone.

1. **List every screen and main flow,** including the ones behind sign-in. When sign-in is needed, the user signs in once in a window you open, and you keep only the session, out of git.
2. **Write one script and keep it unchanged to the end.** It opens every screen at 390 and 1440 px with an empty cache, a slow 4G connection and a slowed processor for the phone size, waits 3 seconds after loading settles, runs the flows, records video and lists every element that moved. Run it once before any fix. Watch the videos too, since the score misses some movement.
3. **Check what happens after loading.** Look for an error that pushes the button down, a label that changes width ("Save" to "Saving"), a number that grows a digit, a late banner, text that turns bold on hover, and a page that shifts when a dialog hides the scrollbar.
4. **Measure the loaded screens in several states** (one item, many, long text), then size each loading placeholder to match.
5. **Interrupt everything that moves.** Close it at 30% and 70% of opening, toggle it five times in a second, press Escape halfway, and click the page behind it while it closes. Follow [observe the real transition](motion-and-interactions.md#8-observe-the-real-transition).
6. **Put the mouse away.** Tab through every screen, open every menu and dialog, and submit every form. Note where focus vanishes, gets stuck or skips a control. Fix it with real buttons, labels and a visible focus ring.
7. **Group by cause.** Twelve jumps are often one image with no size. Rank first what makes people press the wrong thing, then what visibly jumps, then small jitter.
8. **Fix the cause in the shared part.** Make the final size known before the content arrives. Hiding, fading or delaying content only covers the jump.
9. **Run the same script again** and put before and after videos side by side for each fix. Finish when no fixed jump is left and no new one appeared. List what needs a real phone or sits in someone else's embed.

## Interface clear-out

Tag `UI CLEAR-OUT`. Work as though 75% of what is on screen is filler, then prove what earns its place. The number is a push to cut deeper. Report what was really removed.

1. **Capture every screen** at 1440 and 390 px wide with real data, including empty, loading and error states.
2. **Name the five biggest problems** of order and crowding across the whole app before changing anything. Show them numbered with the captures, ask which pieces to keep, and wait for the picks. Removing filler and tidying to the app's own values needs no board. A new look follows the [visual acceptance gate](frontend.md#visual-acceptance-gate).
3. **Cut.** For each heading, label, tagline, helper line, badge, icon, box and divider, name the action it allows or the question it answers. Remove what has neither. Where a screen stops making sense without a helper line, fix the layout or the control's name. Keep errors, warnings, prices, consent text, and names that screen readers use.
4. **Rebuild on a small set.** Set one spacing scale, one type scale and at most five interface colours, starting from the values the app uses most. Use only those, with no gradients unless the brand has them. Status and chart colours are extra.
5. **Polish by using it.** Go through the main journeys at several widths, with touch, on a slow network and by keyboard alone. Fix what is broken or feels off, with a before and after capture for each.
6. **Finish** with the [look check](frontend.md#visual-acceptance-gate) by someone who did not build it, the count of elements and words per screen before and after, and the captures side by side for the user's pick. One PR per screen or per shared component.

Every feature stays reachable. Ask before removing one. Kept and approved pieces stay as they are.

## AI feature tune-up

Tag `AI WIN`. A run that finished is not a run that helped.

1. **Collect real runs:** what the person asked, each step and tool result, the answer, and what the person did next. Agree with the user which private data may be read and where it stays. With no records, add them first and start from 20 realistic questions.
2. **Judge by what happened next.** Asking again, correcting it, undoing it or leaving counts against the run. Moving on to the next thing counts for it. Read at least 50 runs yourself before trusting a model to sort the rest.
3. **Group the failures by cause:** misunderstood the request, missing facts, wrong tool or wrong input, tool broke or timed out, claimed success without checking, right answer badly said. Count each group. Treat an unknown error as a bug in the app until shown otherwise.
4. **Turn the biggest groups into cases** scored on the finished task across varied real tasks, with some held back. Add one case for each rule it must never break and each chain of steps that must happen together, and record snapshot or output size, latency, token consumption, and round-trip calls for each run. Run each case at least 3 times, since some breaks show up only now and then, and replay the captured suite after every fix to expose site-specific or overly narrow patches.
5. **Change one thing at a time,** cheapest first: remove instructions and context it does not need, fix tool names and errors, fix the facts it can look up, then the prompt, then the model. Look at which cases flipped, not only the score.
6. **Question every helper agent and router.** Fold one at a time into the main agent as a written procedure plus tools. Keep a helper only where the folded version scores worse, or where it does separate work side by side, checks another agent's work, or needs its own permissions.
7. **Report** quality, time and cost per finished task, before and after. Release to a small share of people first, with the user's OK, and watch the same signals.
