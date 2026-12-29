# Product launch: the package, the video, the day

Use when the user wants to launch, announce, or ship something publicly: a new product, a feature drop, a model or version release, an open-source repo. Pair with [video and audio](video-and-audio.md) for making the film, [writing](writing.md) for post and page copy, [frontend](frontend.md) for the landing page, and [product readiness](product-readiness.md) for proving the thing works before anything claims it does.

**Done** is a launch package the user has seen and approved as drafts: the video and its cuts, the post copy, the page people land on, and a short launch-day plan. Nothing goes public until the user says go, and every external write names its exact account first (the external-write invariant in [SKILL.md](../SKILL.md)).

## 1. Pin the facts before making anything

Collect these in one message, filling in what the repo, site, or earlier conversation already answers and asking only for the rest:

- **What it is:** one sentence on what it does and who it's for, plus the one thing that's new if this is an update.
- **The defining moment:** the single interaction or result that makes someone get it. Every asset is built around it.
- **Availability:** where and when people can get it (platforms, regions, waitlist or open), the price, and the plan limits.
- **Limits:** what doesn't work yet ("Windows soon", "beta", "invite only"). These get stated, not hidden.
- **The one action:** what a viewer should do next (download, sign up, join the waitlist, star the repo), and the exact link that does it.
- **Audience and channel:** who it's for and where those people already are. Check the channel from evidence (where similar launches got traction, what the user's existing audience uses), not from habit.

Then check the product. Run the defining moment end to end on the real build ([product readiness](product-readiness.md)). A launch asset never shows a flow that doesn't work. If it's only partly working, the assets show only the working part, or the launch waits.

## 2. The launch package

Build these as drafts, in this order, so later pieces reuse earlier ones:

1. **The post.** It opens with a clear "Introducing X" (or "X now does Y") line, then gives the specifics: what's new, price, availability, platforms, and the link. The post carries the facts; the video carries the feeling. On social platforms the post is the video's real home, so it has to stand on its own.
2. **The landing or feature page.** One link that takes people straight to the new thing (an install link, an "open in app" link, a pre-filled demo). State availability, pricing, and the limits from §1, and add a waitlist if access is gated. For a desktop download, sign it, notarize the Mac build, and state the size, chip, system version and anything setup fetches later. Install it from the public link on a machine that has never run it. If it ships unsigned, show the exact warning and the steps past it, and say that some Windows settings block it with no way to allow one app.
3. **The longer write-up**, when there's more to say: a blog post, changelog, docs, or release notes with the plan limits, pricing table, and any benchmarks. Benchmarks go here, and in the video only when [speed is the product](#3-launch-video-craft). For a rewrite, lead with up to four large before-and-after figures, then the full table with the version, the machine and a footnote on anything that flatters a number. Publish the runs that failed or lost too. Keep the old version downloadable, and say what happens to its settings and data.
4. **The video**, a 16:9 master plus the cuts the channels need (§3). A vertical cut is extra work: re-compose it, don't just crop the master.
5. **Stills:** a first frame that works as the thumbnail, and two or three stills or short loops for replies and the page, all with one look. Finish the sentence "this post announces that..." before making any, and give each still one subject. For a detail, crop in until the interface runs off two or three edges, and keep the feature's own words sharp and readable. Keep the subject near the middle, since feeds crop images shown in a group. Check every still at feed size, and the thumbnail at 300 px wide with one idea and at most three subjects. For an app store, give each screenshot one message and a real screen, and make the first three work alone, since search results show only those. Look up the current sizes, and show no invented award or rating.
6. **The day plan** (§5).

## 3. Launch video craft

These patterns come from strong recent software launch films. They are defaults; the user's references win.

**Pick the format first.**

| Format | Typical length | Editing |
|---|---|---|
| Logo film | about 7 s | the logo keeps one spot and size while hard cuts change the world around it; the name by the fifth shot, a full second of rest at the end. Words that must be read still get their reading time |
| Feature drop | about 20–25 s | one idea, a few beats |
| Brand or model film | 20–60 s | about one cut a second, faster at peaks |
| New-product walkthrough | 85–100 s | few cuts; one continuous demo with camera moves |
| Founder demo | 30 to 60 s | one take with clear sound; who it is for and why in the first 10 s, then the product |

Shorter gets watched to the end, so go past 90 s only when the walkthrough needs it.

**Explainer for a new concept.** When the audience doesn't yet know the problem exists (a pitch, a class or competition demo, a crowdfunding page), lead with the problem, not the product. Show the pain in the first 10 to 20 seconds, then who has it and why, the prototype solving it, the value, and a clear ask (try it, back it, vote, sign up). Under a minute keeps the most viewers; past one minute, more than half leave before the end. Use only music, footage and logos you have the rights to.

**Write for muted autoplay.** Social feeds autoplay without sound, so on-screen text and the visible product carry the story. Strong launch films often have no narrator at all. Default to on-screen text with music; add a voice only when the user wants one, and then still caption it.

**Show the defining moment in the first second or two.** Open on the name, the new icon landing, or the one interaction. The first frame doubles as the thumbnail, so it should already be worth stopping on. Don't open with a slow logo build.

**One specific task per scene, then its result.** Type a real, concrete prompt or action on screen ("Is NVIDIA undervalued?", a pencil sketch), then show what the product makes of it. Generic demo input ("Hello world") reads as filler.

**Real UI, made readable.** Capture the actual product, then enlarge or rebuild the relevant part on a clean background and move the camera between pieces. A full-screen raw recording is unreadable on a phone. After the zoom, text the viewer must read is at least 30 px tall on a 1920 px wide frame and 40 px on a 1080 px wide one. Use a wide view of the whole app only to place the viewer, for under two seconds. Hold each line fully visible for one second per three words, plus half a second. Watch the cut once at phone size. Never generate or fake product UI, and never show a feature that doesn't ship.

**Keep it moving.** In a fast film something changes about every second. In a walkthrough, motion comes from the camera and the UI responding, not from cuts.

**Write for someone who has never heard of it.** Make one promise, in the words that person would use, and cut every line that does not serve it. Read the script aloud. Name the product within the first quarter, and carry one example through every feature so the scenes add up to a story.

**Structure that works:**
- short benefit cards as chapter titles ("Works in any app", "Picks up where you left off")
- one deep demo, then a quick montage of breadth
- a bridge from what people already know ("already writes your notes; now it types for you")
- real user posts or press as footage, only if they're real and the user has the right to use them
- an optional physical anchor shot (the device on a desk, a hand sketching)
- one device that runs through the film and proves the claim: the real job as the progress bar, or one brand shape that is the logo, the meter and the wipe between scenes
- for hardware, parts dropping into place by group beside a running count
- for sync, two screens side by side changing together

**When speed is the product,** a race or a bar chart can lead. Show on screen what was tested, against what, how many runs and any slow motion ("100× slow motion"), with a link to the full method.

**End** on the tagline and logo, with a short line saying what the product is, and the URL or availability when it is new.

**Avoid:**
- a presenter or voiceover describing what the screen could show
- bullet-list feature slides
- benchmark charts, unless speed is the product
- several products in one film
- availability you can't back up
- in rendered shots, movement with the wrong weight or timing, gloss on everything, and surfaces that are too clean or have grit laid on top

**"Make it like X's launch."** Borrow the structure, pacing, type treatment, and camera language. Don't copy their marks, music, footage, voice, or anything that could pass as that company's own release. Study the reference first: pull frames at each cut into a contact sheet, note the runtime, count the cuts, and check whether there's any speech, then write down what to borrow as rules rather than shots, each with how to make it, how to check it, and what stays free to change. Cuts alone give the reference's edit on a slide deck, so record its finish too. Sort its shots into two to four kinds of picture, and for each note the light, depth, surface, colour grade, and what moves inside the shot. Note which of voice, music and effects carry each part. Name anything your tools cannot reach, and choose its replacement before building. Take composition from designed frames such as film stills and posters. A brand's site supplies colours, type and real components, and copying its page layout makes the film look like a web page. Check the finished cut against every rule. [Video and audio](video-and-audio.md) covers the tools.

## 4. Make it in rounds the user can steer

1. **Concepts.** Write two or three one-paragraph concepts (format, hook, the task shown, the ending). Let the user pick one, or blend. Once a short ad works, write its structure as beats, then offer five new situations that keep the beats and change only the scene. End on a wide, calm shot with room for the tagline.
2. **Shot list.** Lay out a table of time, on-screen text, footage source (real capture, rebuilt UI, generated mood shot), and audio. Get one yes.
3. **Look frames.** Finish one still for each kind of picture at final size, and open it beside a reference frame of the same kind. Ask whether both could sit in one film, comparing light, depth, surface and type. View it at phone width too. Fix the look here, before paying for generated motion or a full render.
4. **Rough cut.** Render a low-resolution full-length version with placeholder music. Look at frames from every cut yourself before showing it, and compare them side by side with the references. Then test a sheet of its shots:
   - **Stamp size:** at 100 px wide, each shot still differs from its neighbours.
   - **Logo covered:** about a third of the shots could belong only to this brand.
   - **Rival's logo dropped in:** if the film still works, go back to the brand's own things and places.
   - **Three words per shot:** replace a shot you cannot name, or one of two that share a name.
5. **Final**, plus the cuts each channel needs, run through the checks in [video and audio](video-and-audio.md) §5. Passing the checks shows the film has no known faults, not that it is good. Put the final beside the earlier cut and the closest reference with the labels hidden, and ask someone who did not make it which they would rather watch and why. Fix the craft reasons, and take the taste reasons to the user.

**Turn a vague note into one exact change,** and leave everything the user did not name as it was:

| They say | Try first |
|---|---|
| too busy | swap one or two early shots for emptier ones |
| boring | one of the brand's own things, very large, and one strange scene |
| too fast | hold the shot they could not read for longer |
| generic | more of the brand's own things; new colours will not fix it |
| not us | the display face, then the colours |
| more energy | more contrast between shots (scale, full then empty) before more speed |

When the same note comes back, the change hit a symptom. Ask what they pictured, or show two versions of that one shot.

Save the method beside the outputs (concept, shot list, prompts, tool versions, voice and music sources) so a later fix re-renders the same film instead of a new one.

## 5. Launch day

- **When:** pick the time from where the audience is. Coordinate the post, page, and write-up so every link already works when the post goes live. Click every link in the drafts first.
- **Who posts:** by default the user posts from their own account. An agent posts only with an explicit go, naming the account.
- **Replies:** a few ready answers for the likely questions (price, platforms, "when Windows?"), plus the stills and loops from §2.
- **What to watch:** give each channel its own tracked link, then follow it through to the one action (sign-ups, installs, waitlist joins) and to people still using the product a week later. Check the action the next day and retention after the week. Put the next effort into the channel that brings people who stay, even when another gets more views. Report the numbers plainly, and make no promise about views.
- **Built-in credit:** when users publish or share what they make, offer a small credit that opens a working copy, with a clear way to turn it off.

If the user wants ongoing reach rather than a single moment, follow [steady posting](growth.md#steady-posting), or [get found in search](growth.md#get-found-in-search) for a site.

To check whether AI assistants recommend the product, run [show up in AI answers](growth.md#show-up-in-ai-answers).
