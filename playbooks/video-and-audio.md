# Video and audio: editing, narration, music, captions

Use when the task makes or edits video or sound. That covers launch films, demos, tutorials, social cuts, clips from long recordings, narration or voiceover, music, sound effects, and captions. For launch content, read [product launch](product-launch.md) first; this file covers the making. Use an installed video, voice or captions skill for the mechanics and keep this file's choices, rights and checks. A film made from code opens `product-film` ([its three rules](#film-made-from-code)).

**Done** means three things:
- the user has a finished file that passes §5's checks
- they've watched it and picked it
- every asset's source and license is recorded

"It rendered" is not done.

## 1. Ask once, with defaults

Only ask what the request and profile don't already answer, in one message:

- **Footage:**
  - the user records their screen
  - the agent records the web app with a scripted browser
  - existing footage to cut
  - none (motion graphics only)

  Default: the agent records anything it can reach, and the user records only what needs their accounts or devices.
- **Voice:**
  - no voice, on-screen text only
  - the user records
  - the user records and a voice changer swaps the voice while keeping their timing
  - a stock AI voice
  - a clone of the user's own voice

  Default for launch and social films: no voice. Default for tutorials: a stock AI voice. Only offer a clone of the user's own voice, with their consent (§3).
- **Music:**
  - a licensed library track
  - generated music on a paid plan
  - none

  Default: a library track the user's plan already covers.
- **Where it will be posted:** this sets the aspect ratio, length, and caption style. Default: a 16:9 master plus a 9:16 cut. Pick the frame rate with the look. 24 fps with motion blur feels like film, and 60 fps suits a plain interface demo. Keep it from the first render to the last.
- **Money:** follow the plans and budget in the profile ([onboarding and resources](onboarding-and-resources.md)). Free tiers of voice and music tools often forbid commercial use, so check before relying on one for anything public.

**A short clip from a one-line idea** ("5 seconds, we hit 10,000 users"): fill in the brief yourself, show it with its references in one message, and go on to a first draft.
- **Look:** pick one named style and up to five stills from it, each with one job (overall look, color, material, layout, a detail). Mixing two styles makes both weaker.
- **Motion:** find up to three moving references, for the main action, the turn and the ending. Copy how they move, not how they look.
- **Beats:** number them. Each says what does what and what it becomes. Include one turn, where something is revealed, changes material or grows into something larger. A clip of 5 seconds or less carries one idea.
- **Describe the mechanism, not the mood.** "The picture peels from one corner and shows the next one under it" gets built right. "Editorial page feel" does not.
- **Edits** name the part, the amount, the direction, the time, and what stays the same.

## 2. Choose tools from current evidence

Pick each tool the way [open-ended builds](open-ended-builds.md) §2 says: start from what the user has, installed skills included (such as `cinetic`), compare two or three candidates against dated primary sources, and record the pick in the decision log. This field changes monthly. The table below is a starting list checked on **2026-12-13**. Re-check price, license, and availability before you rely on any entry, and always when money or public release is involved.

| Need | Starting candidates (checked 2026-12-13) | Watch for |
|---|---|---|
| Compose and render video from code | HyperFrames (HTML to MP4, Apache-2.0, has an agent CLI); Remotion (React) | Remotion is free only for companies of up to 3 people, and its license counts founders and contractors. Above that it needs a paid license. |
| Cut, join, encode, set loudness | ffmpeg | none; it's the baseline |
| Cut on transcript (remove pauses, filler, retakes) | word timestamps plus ffmpeg cuts; auto-editor (public domain) for silence; video-use (MIT) for agent-driven cuts of raw footage | auto-editor cuts on volume, so it can't remove "um"s. video-use is a candidate that hasn't been tested here. |
| Screen capture with zooms | the user's recorder (Screen Studio, Cap, OpenScreen); or a scripted browser recording with logged click positions, with the zooms added in the composer | Most recorders have no CLI, so an agent edits their export. An exception to try is [clot](https://github.com/isthisben/clot) (CLI and MCP; Mac with Apple silicon, or built from source on Linux with Wayland and on Windows; added 2026-12-29, not tested here), which lets an agent film its own finished work in one window. Its blur stays on a fixed area while text scrolls out of it, so remove secrets at the source. |
| Transcription and word timings | local on a Mac: [Vein](https://github.com/AidenGeunGeun/Vein) first (MIT, CLI made for agents, needs Apple silicon and macOS 26; added 2026-12-29, not tested here), then parakeet-mlx, mlx-whisper; cloud: ElevenLabs Scribe | A speech model can invent a sentence where only room noise is left. Transcribe the stretch around a lone sentence again on its own, and mark gaps. For a TTS voiceover, align the script you already have or use the TTS's own timestamps. |
| Narration (cloud) | ElevenLabs v4 or v4 Turbo; Gemini Flash TTS for a lower price | ElevenLabs free-plan output is non-commercial and stays that way after upgrading. Check the current leaderboard (Artificial Analysis speech arena) before picking. |
| Narration (local, Mac) | Kokoro-82M (no cloning), Qwen3-TTS (cloning), both Apache-2.0, run through mlx-audio | Pin the version and test one line first. Several popular open voice models are non-commercial or watermarked, so check the license of any other model. Check the license of voices built into the operating system too, since many are for personal use only. |
| User records but dislikes their voice | a speech-to-speech voice changer (ElevenLabs Voice Changer) | It keeps their timing and delivery and swaps only the voice. |
| Music | a licensed library (Epidemic Sound; YouTube Audio Library is for YouTube only); ElevenLabs Music on a paid plan | Suno allows commercial use only for songs made on a paid plan and has no public API. Avoid closed platforms for client work. |
| Sound effects | a licensed library; ElevenLabs SFX; earshot (MIT, makes and scores sounds in code locally) | An agent can't hear taste, so the user listens to the final mix (§5). |
| Generated b-roll | image-to-video from a real brand still (Kling, Seedance, Gemini's video model, through an API) | Use mood and abstract shots only, never product UI. The top models score close together, so choose on price and terms. App terms and API terms can differ on commercial use. |
| Studying a reference video | ffmpeg frame contact sheets at each cut plus speech detection; rea-video (Apache-2.0) for shot-by-shot breakdowns | rea-video guesses how each shot was made from pixels, so view the frames and correct its labels, and treat its sound-effect list as hints. Borrow structure, not assets ([product launch](product-launch.md) §3). |

Prefer tools an agent can run without anyone at the keyboard: ffmpeg, a code composer, CLI transcription, and API voice and music. Desktop editors whose scripting needs the app open, or a paid tier, suit a user who already edits there. They don't suit a non-technical user.

## Study a video, or learn a craft from several

**One video** ("how did they make this", "make one like it"):
1. Turn the ask into three to five questions, such as why the opening holds attention or why the cut feels fast.
2. Measure before looking. Count shots, average shot length and changes per minute by section, loudness, silences, and cuts against beats and words.
3. View one frame per shot in order. Then for each question write a guess, say what should be visible at a given time if it is right, and look there. Look for a case against it too.
4. For each shot, say how it was probably made (filmed, screen recording, 3D, drawn, generated, still image) and how sure you are. Mark each claim as measured, seen, a guess or unknown. Say which parts you did not view, and that you cannot hear the sound unless a tool did.
5. Write a recipe with a rule per choice, a beat sheet for the new video and what must be made. Take the structure and leave their footage, music and marks.
6. When asked to make it, test the recipe first with flat colour shots and clicks, measured the same way. Then make one finished still per kind of shot and compare it with the original. Build the rest, measure again, and view both side by side. When the job is to match the original, score every frame: tag both files with the same colour standard, shrink them to about 640×360, take the average pixel difference per frame, and list each scene's four worst. Open only those, each as original, rebuild and the difference brightened four times. Passing the numbers does not make it good, so end with a first-time viewer's list of where it falls short.

**Several examples** ("learn to edit like these"):
1. Open each link with its sound. Note any that will not open and go on.
2. For each, write the choice the maker made, what breaks without it, why it works, when to leave it out, and how to spot the same problem in other work. At a cut, compare both sides and name what pulls the viewer across.
3. Merge repeats. Keep what appears in at least two examples as a rule, and the rest as ideas.
4. Try the rules on one new piece, then save them as one reusable skill with the examples as sources. The same steps work for writing, design and other crafts.

**Annotated recordings** (walkthroughs with speech, clicks or drawn marks): map annotations, speech and clicks to the recording's original timestamps, inspect surrounding frames around each mark rather than a single still, and confirm spoken or transcribed names against visible on-screen text.

## 3. Rights, consent, and disclosure

- **Rights ledger.** For every asset, record:
  - its source
  - the plan tier when it was made
  - its license
  - any attribution text

  Keep the ledger beside the outputs. A generated voice or track is only commercial-safe if the plan it was made on allows commercial use.
- **Voice consent.** Clone only the user's own voice, or a voice whose owner gave explicit, informed consent. Never a minor's voice, and never a real person's voice they didn't agree to. If the platform verifies voice ownership, use that check.
- **Real people and brands.** Don't put real people, their posts, or another company's marks or footage in the video without the right to use them.
- **Disclosure.** Set each platform's AI-content label when the video contains realistic AI people or scenes, or AI music. YouTube requires disclosure for realistic synthetic content. If the rules are unclear for a generated narrator, disclose. Check each platform's current policy and, for EU audiences, the AI Act's labelling rules.

## 4. Pipeline

### Film made from code

Open the installed `product-film` first, for its timing kit, beat finder and still-frame and check scripts. With or without it:

- **Each frame depends only on time.** No CSS transitions or keyframes, timers, current clock, or state carried between frames. A component that runs its own clock gets a copy driven by the frame.
- **Something happens on every beat.** A bar where nothing moves reads as slow. Scenes change on bars, and a silent film gets a grid too (120 beats a minute).
- **Style frames come first.** Show the beat sheet and three finished stills (the opening, one feature scene, the strongest moment) and get the user's yes before building the rest.

### Steps

1. **Lock the script and shot list** with the user before making any audio. As a rough guide, narration runs about 130–150 words a minute.
2. **Capture the real footage** at 1080p or higher. When the agent records a web app, show the pointer or touch, and log where clicks land so zooms can follow them. For a long recording with several tracks, keep one master clock. Same-room tracks sync by sound. Remote tracks share none, so set their offsets by hand and check them on a question and its answer. Cut on whole sentences, keep the last complete take, and render a two to three minute sample before the full edit.
3. **For a generated presenter or product clip,** get the user's pick on the still frame (person, room, product in hand) before paying for motion. Give each clip one simple action, keep speaking, handling and turning the product in separate shots, and reuse the same approved references in every clip. Ask for clips with no text, logos or interface, and add those as separate layers in the compose step. When a clip borrows its action from a reference but shows a different subject, list each touch and movement and check the new subject can do it (the part exists, its current state allows it, and its weight and material would move that way). Rewrite the ones that fail, keeping the arm movement where possible, and look at those moments in the result. When a clip fails, name its three worst defects, change only the input behind the worst (start frame, motion, line length, or a switch to real footage) and regenerate.
4. **Make the voice** one paragraph at a time, so one line can be fixed without redoing the rest. Keep the voice and settings IDs for re-renders.
5. **Preserve word timings with the narration take**, either from the TTS or by aligning the script, and cue visual changes by phrase before encoding so visual revisions reuse the approved take without re-recording or re-synthesizing.
6. **Lay the sound first.** Decide whether music or effects lead, place the voice, music and main hits on the timeline, and listen for lines that run long before cutting any picture to them. Then add one layer per pass (movement, impacts, background). Put each effect's peak on the frame where the movement peaks or the text becomes readable. Pick tonal effects in the music's key, play each effect alone once to hear whether it fits, and leave a short quiet moment before the biggest hit. Duck the music well under any voice.
7. **Compose:**
   - cut footage to the beats
   - add zooms on the logged clicks
   - add title and benefit cards
   - add the end card with the call to action
   - add captions
   - attach each title, label and effect to the spoken phrase or action it belongs to and compute its timestamp from the saved word timings, so a script or visual revision keeps them aligned
   - cut while something is moving, change the framing size or angle at each cut, and vary shot lengths within the pace the [format](product-launch.md#3-launch-video-craft) sets
   - let sound from the next shot start just before its picture where two scenes should feel joined, and hold the last frame long enough to read
   - for connected multi-shot or 3D scenes, link shared assets and cameras across connected shots (keeping per-shot framing explicit where shots diverge), reopening the saved scene to confirm changes propagated; snapshot incremental or live-reloaded scene edits, compare matched viewpoints and physical clearances before and after each edit, and verify rollback recovers the prior state after a failed edit
8. **Mix and master** to the target loudness, then encode each cut. Before joining clips without re-encoding, give them all the same codec, size, frame rate, pixel format and timescale. Set cuts in frame numbers at one frame rate, since rounded seconds drift. Compare each piece's frame count with the plan, and the joined length with their sum, because a mismatch can drop footage without an error. Before the first full render from code, set the frame rate in both the composition and the render command, render two seconds with the frame number printed on each frame, and read them back. Each number appears once and in order, since a tool working on a 30 fps grid repeats or delays frames at other rates while the count still matches. Render motion blur within a shot only, so a hard cut stays sharp. Check generated clips for jumps inside the clip and for badges, signs or logos nobody asked for. Re-compose vertical cuts so the UI stays legible; don't center-crop them.
9. **Save the project source and the method** (prompts, tool versions, IDs) beside the outputs.

## 5. Check before showing the user

Run these on the final files, not the project:

- **Specs:** use ffprobe to check:
  - resolution and aspect ratio
  - frame rate
  - H.264 with yuv420p
  - BT.709 color. When encoding from images, both convert to BT.709 and tag the file, since ffmpeg otherwise converts with BT.601 and leaves it untagged, which visibly shifts strong reds. Check one flat brand color in a frame decoded as BT.709 against its source value
  - AAC at 48 kHz
  - fast-start MP4
  - duration within the platform's limit
- **Loudness:** for social and web, −14 LUFS integrated and −1 dBTP true peak are upper limits. A quieter mix is fine because platforms normalise loudness, so keep the mix's dynamics rather than compressing it up to −14. Measure with ffmpeg's loudnorm or ebur128. No clipping and no dead air at the head. A logo end card may hold over a few seconds of near-silence once the music resolves.
- **Captions:**
  - Re-transcribe the render and compare it against the script, with names spelled right.
  - At most 2 lines of 42 characters.
  - At most about 20 characters a second.
  - Each caption on screen between about 0.8 and 7 seconds.
  - Kept clear of the platform's buttons in vertical cuts.
  - One-word captions timed to the voice (short vertical stories) skip the time limits above. Keep them in one spot, and colour and enlarge only the payoff word.
- **Frames:** extract a frame at every cut and caption change and scan a contact sheet first for disputed moments and anomalies (text overflow, black or flash frames, unreadable UI, shot-list mismatches, a region jumping out and immediately back, subtle color or tone shifts, or layout instability). Inspect the original full-resolution frames around each signal alongside the narration. Judge motion on consecutive frames across every transition (pops, dead stops, stepped movement), since stills cannot show timing. For deterministic or code-driven renders, compare the same contact frame after forward playback, reverse seeking and isolated frame rendering, then verify it again in the final compressed output. Before the full render, run a script over the layout of every frame for clipped or overlapping text and for jumps between neighbours. For a loop, compare the step from the last frame to the first with the step from the first to the second: a larger one is a jump, and none is a doubled frame. Treat the first cut that passes as a draft and run at least two motion and polish passes before showing it.
- **Flashes:** keep every part of the picture to three flashes or fewer in any one second. Rapid light and dark cuts, strobes and glitch effects all count. Measure brightness swings by region on the encoded file, and slow or soften any stretch over the limit.
- **Silent slide recaps:** before drawing, write the one sentence the viewer should leave with and one line per slide, cutting any slide that changes nothing (ten at most). Evolve one picture across slides with consistent color meanings, put a one-line subtitle in a fixed strip below each slide, hold each slide at least one second per three words it adds, and measure holds from the rendered frames, not a still-frame detector.
- **Listening:** an agent's ears are limited to measurements and tools. Say so, and ask the user to listen to the final mix before it ships.
- **Rights:** the ledger is complete, consent is recorded for any cloned voice, and the disclosure flags are noted for upload.

Then show the user the video itself, not a description of it. Deliver:
- the master and each cut
- caption files
- the project source
- the method and rights ledger

Upload or post only on the user's go, naming the account.
