# Motion and micro-interactions that support the task

Use this for changed interaction, gesture, transition, or state feedback, not a text-only correction. Motion should reveal cause and effect, continuity, or a rare deliberate expressive moment. Make the static state and behavior correct first. Every page moves: a public page gets a hero entrance, reveals and one larger moment ([showcase motion](public-pages.md#showcase-motion)), and a work screen animates its state changes. A frequent or urgent task must never wait through decoration.

## Core interaction rules

- **Keep familiar conventions:** users expect your product to behave like the others they use. Put novelty into content, craft, and signature moments, and keep controls where users expect them and standard gestures doing what they usually do. If a design must break a convention, teach it on first encounter and keep the standard path working.
- **Forgiving input, crisp output:** be liberal in what you accept and conservative in what you emit. Accept messy real-world human input: lenient parsing for typed values (`"15 jan 2026"` / `"2026-01-15"` / `"1/15/26"`, phone/card numbers with spaces/dashes/brackets, emails with stray spaces/caps, pasted trailing whitespace), enlarged invisible hit targets around small controls (`>= 44×44` touch / `40×40` mouse), forgiving drag/flick thresholds, and clean mid-flight interruption, while normalizing display/state cleanly on blur and validating on blur or submit rather than scolding mid-keystroke.
- **Respond within `400ms`, press on the same frame:** show pressed feedback on the **same frame** as input (never after a network round-trip), answer interactions within `400ms` to preserve flow, update low-risk toggles/actions optimistically with clean rollback on failure, and prefer instant visual removal + an Undo toast for reversible deletes/archives that lasts at least `5s`, pauses while hovered or focused, and is not the only way to recover the item.

## 1. Define the state contract before timing

Map the affected control/journey's reachable states: idle, hover where available, focus, pressed, disabled, pending, success, error, cancel/retry, exit, and re-entry. Identify the event, owner, legal transition, and recovery path. Do not invent unsupported states.

For each changed transition record:

| Decision | What to specify |
| --- | --- |
| Start and outcome | Which state changes; pointer, keyboard, touch, or async trigger |
| Purpose and geometry | What the user should understand; origin, direction, destination; what stays still |
| Timing | Duration/easing or spring; reuse the system unless the use case warrants a change |
| Interruption | Retarget/reverse/re-grab behavior and which latest intent wins |
| Ownership | Async result, persistent state, timers, animation handle, and focus owner |
| Cancellation | Escape/back, pointer cancellation, navigation, unmount, and actual request-cancel semantics |
| Accessibility | Reduced-motion equivalent, non-gesture path, names, focus, announcements |
| Evidence | Actual target and checks; performance trace if claiming a performance improvement |

Example: a sheet goes closed → opening → open → closing → closed. Open during closing retargets from its current visible position, not from an offscreen initial keyframe. Escape, back, and the close button converge on one dismissal policy. Closing a sheet does not magically cancel a submitted server mutation. On final closure, return focus only if the opener still exists and is the right destination. Navigation tears down animation work and prevents a late callback reopening or refocusing the old screen. Use [state diagnosis](state-and-boundaries.md) for fragile lifecycle ownership.

## 2. Make a firm motion choice

Choose by frequency, distance, object size, and meaning. Existing platform conventions win over an arbitrary imported preset. Keep UI transitions fast and responsive: fast, snappy `ease-out` motion and brisk progress feedback improve perceived performance; hesitate less rather than lengthening curves.

- **Frequency principle:** `100+ times/day` (typing, keyboard nav, repeated filtering, command palettes) → no animation; **occasional use** → standard compact animation; **rare / first-time** → deliberate delight is earned.
- **Interface sound.** Play a sound for something the user did on purpose or its result (a sent form, a payment, an error, an arriving message), and keep silent for what happens by itself or constantly (loading, scrolling, hover).
- **Starting duration budgets** (keep everyday UI animations `< 300ms`; ranges, not accessibility hard caps):
  - **Micro-interactions (press, hover, toggle):** `100–150ms` (a small tonal change or `~0.98` press scale without blurring text or shifting layout).
  - **Standard UI (tooltips, menus, popovers, dropdowns):** `150–250ms`, originating near the trigger (never shrink from zero or fly across the page). Delay the first hover-triggered tooltip or menu by about 150 ms; once one is open, its neighbours open instantly with no animation. A click or key opens a menu at once.
  - **Modals & drawers:** `200–300ms`; large edge-attached sheets and drawers up to `~500ms` with a fast initial response.
  - **Public-page transitions & rare storytelling:** `300–400ms` (route changes inside a work tool stay instant; longer sequences only when content/actions stay immediately available; never replay reveals on every section or add fake preloaders).
- **Scroll-driven pages:** preserve native scrolling without wheel or touch capture, and keep keys, history and find-in-page working with every word in the document flow. Prefer CSS scroll-driven animations (`view-timeline`, `animation-timeline`) as progressive enhancement, sticky positioning, or an observer rather than main-thread scroll polling. Keep scroll-linked progress linear and tied to the scrollbar; if smoothing is useful, keep it light (a lerp factor around 0.1–0.14 is a starting point, not a frame-rate-independent guarantee; for the same feel at any refresh rate, use a factor of `1 - Math.exp(-k * dt)` with `dt` in seconds and `k` near 7 or 8) and disable it for touch and reduced motion. Pin a stage only when the content has three or four states, steps or items and something meaningfully changes on each screen of travel, with a definite end within about four screens. Each step changes the stage in more than one way (the view moves, a state swaps, parts arrive); a moving highlight alone is not a change. A scroll-linked change is large enough to see (about 80 px of travel, 0.15 of scale, or a third of the screen changing). Give each element one source of movement, so reveals do not nest and an element already driven by scroll gets no reveal of its own, since the movements add up. Prefer `overflow: clip` for visual clipping so it does not create an accidental scroll container; preserve any genuinely scrollable region.

Prefer `ease-out` or a strong custom cubic-bezier for entering/exiting UI (`ease-in` on UI delays the moment the user watches most and feels sluggish); an in-out curve may suit visible travel between two positions. Linear suits measured progress or continuous travel, not a physical stop. Use **asymmetric timing** where appropriate: deliberate user actions (press-and-hold, destructive confirm) move slower while system responses snap. **Origin & physicality:** anchor popovers, dropdowns, and tooltips to their trigger (`transform-origin`, taken from the positioning primitive's computed origin so a popup that flips or shifts still grows from its trigger), never center (modals exempt), and never animate from `scale(0)`; start from `scale(0.95–0.97)` + opacity (a modal nearer `0.97`) so elements never pop out of nothing. To animate part of an SVG, put the transform on a `<g>` with `transform-box: fill-box; transform-origin: center`. Exits leave along the entry axis and run about 20 to 25% shorter than the entrance, and hover-out is faster than hover-in. Use a spring when preserving velocity and interruption matters. Low/no overshoot is a sound default for work tools; small release bounce can fit direct manipulation or a playful product. On native mobile (e.g., React Native / Expo), keep animations off the JS thread, design for press rather than hover, and pair purposeful haptics with real state transitions.

Tune the few transitions you actually have. For a finite state set, explicit values are often more understandable than a clever duration formula. Large and small objects with the same spring can feel very different. Increasing damping can remove wobble; blindly increasing duration usually just makes hesitation longer. Keep durations, easings, springs and distances as a few motion tokens named for their use (menu open, menu close, toast in), and give a page's entrances one curve and one direction. Several hand-typed curves that almost match are one token that drifted, so consolidate them and report it as one finding. A reversible single motion (tabs, accordion, a page slide, an icon swap) runs the same duration both ways; the shorter-exit rule applies to overlays that leave (popovers, menus, toasts, modals).

Expressive public pages may add one signature hero or showcase effect; the effects and their guardrails live in [public pages](public-pages.md#showcase-motion).

### Implementing with Motion (motion.dev)

This file decides whether something moves and how much; when the project uses Motion (`motion`, `motion/react`, `motion-v`, or legacy `framer-motion`), Motion decides how to write it. On whether or how much to animate, the approved design direction and this file win; on API usage, Motion wins.

- **A `motion` skill is installed:** load it before writing, reviewing or fixing Motion code, and follow it rather than writing the API from memory.
- **No skill:** read the docs page for the API you are about to use (https://motion.dev/docs; https://motion.dev/llms.txt lists every page and marks the paid Motion+ ones; add `.md` to a docs URL for Markdown). Say once that Motion's skill and MCP server are free and need no account (https://motion.dev/docs/ai-kit); install them only with the user's OK.
- **Imports:** use `motion` or `motion/react`, migrate `framer-motion` imports in code you touch, and check the installed version before using a newer API.
- **Motion+** (paid `motion-plus`): when a licence is set up or the project already depends on it, use its components (AnimateNumber, Ticker, Carousel, Typewriter, split text and others) instead of hand-rolling them. Install it only when installing is in scope, keep the token out of source (a deployed project needs it in its build environment), and never ask the user to paste it. Without a licence, use the free packages or CSS.
- **Library choice:** CSS transitions or WAAPI for simple motion and anything that plays while the page is busy loading; Motion for springs, exit animations, layout and shared-element transitions, and gesture-driven values. For an element that enters from or leaves to `display: none`, use CSS `@starting-style` for the entry and `transition-behavior: allow-discrete` on `display` (and `overlay` for top-layer elements) for the exit before adding a presence library.

## 3. Choreograph one event, not a queue of effects

Name the lead, supporting changes, decoration, and static elements. If everything wants to lead, fix the visual hierarchy. Prefer a single container entrance with its content already present. High-frequency menus, command palettes, and keyboard-driven lists should not trickle in row by row.

Choose a relationship:

- **Together:** changes belong to one object or one event. A drawer and its backdrop, or a removed chip and closing sibling gap, should read as one response.
- **Overlap:** order helps reading, but both parts can coexist. For a rare product-UI stagger, start around 30–80ms per item and settle the whole group within about 300ms, including the last item’s animation. Stagger only the first handful rather than delaying a long list. Longer steps belong to deliberate first-run or marketing moments, not repeated product use.
- **Sequence:** overlap would confuse meaning or make two dense views collide. Keep the handoff short and never delay an already visible usable control for ceremony.
- **Carry:** move the containing object rather than choreographing every child independently.

Tie secondary feedback to the actual event: confirmation accompanies success, not an optimistic timer; a click accent belongs to the click, not an earlier hover. On repeat, avoid replaying an irrelevant buildup. Do not reverse-stagger a whole menu on exit.

Implementation recipes:

- **List removal:** preserve stable item keys. If the item fades while siblings close the gap, measure it once and take the visual exit out of normal flow, or use an existing layout/presence primitive. Keep focus/selection coherent when the removed row held focus. Do not leave a blank row until a decorative fade finishes.
- **View swap:** overlap with an out-of-flow outgoing view for a small crossfade; sequence two visually dense views when simultaneous text would become unreadable. Only the active view is interactive or exposed as current to assistive technology. Stable keys, mount ownership, and cleanup matter more than a particular library mode. When a crossfade still shows two overlapping states after easing and duration are tuned, add a brief `filter: blur(2px)` during the swap. Morph a swapped icon (Send to Stop, dots to a check) instead of popping it, stacking both glyphs in one slot and scaling the incoming one up from about 0.25. Keep transition blur small, since large blur drops frames.
- **Text that changes in place** (a streamed answer, a status line, a regenerated version, a live caption, a counter, a chat title). Move only what changed and keep settled words still. Roll only the changed digits of a number set in `tabular-nums`, count up only plain quantities while years and prices stay still, and write the final value in the HTML. Keep the shared leading letters of a swapped label still and blur the rest across. Under reduced motion, crossfade.
- **Container resize:** measure meaningful size changes once or through the framework's established measurement mechanism, and only after fonts have loaded (`document.fonts.ready`) and images have decoded, since a late font or image moves every measured box. Keep content and container in the same timing family. A tiny size delta should not cause a conspicuous full-length fade. Protect focus from clipping during the transition.
- **Forward/back:** direction reflects the user's spatial model and locale where relevant. Pass the current navigation intent to the outgoing view rather than letting it use a stale direction from when it mounted.

Write a tiny timeline when several things move: element, start, duration, property, and reason for overlap. It should expose needless serial waiting before implementation.

## 4. Build direct manipulation in two phases

Prefer a sound existing sheet/drag primitive that already handles focus, scrolling, pointer capture, and dismissal. Do not install a new dependency merely because a source recipe names one; inspect the project's implementation and versions first.

**While held, track the input.** Position follows pointer displacement directly, with no easing or spring lag. Start from the current presentation value so a re-grab does not jump, hint subtly in the gesture direction where affordance helps, and use soft rubber-banding at overscroll/overdrag boundaries rather than hard dead stops. Use the framework's non-rendering motion values or targeted style writes instead of a full component re-render on every pointer move. If boundaries need resistance, make that mapping explicit; ordinary in-bounds motion remains direct.

**After release, resolve the outcome and settle.** Use direction-aware distance and velocity, bounds, and snap targets. A fast short flick and a slow long drag may deserve different outcomes. One possible heuristic is a projected landing position (`position + velocity × a short horizon`) compared with snap points; tune it on the target device and clamp the projection. Do not apply an example threshold such as “500” without checking units, element size, axis, and intended behavior. Seed settling from the release state/velocity when the chosen primitive supports it. Decide the resulting state (open, closed, current page) from the animation's target, not its completion callback, so input right after it looks settled acts at once. Lock the axis after about 10px before capturing the pointer, and let directions with no action move under resistance and spring back.

Derive linked visuals from the same source of progress. For a sheet, backdrop opacity can follow `1 - clamp(distance / travel, 0, 1)` rather than running a separate timed fade. It must agree when the user reverses. Avoid putting a rapidly changing inherited CSS variable on a large subtree merely to move one element.

Handle pointer cancel, lost capture, multitouch, re-grab, and navigation/unmount. Do not start dragging when the user operates a child button or input. Coordinate nested scroll and sheet dragging: content scrolling must keep working, and gesture capture should follow the product's boundary rule. Choose `touch-action` on the actual gesture surface to preserve allowed native pan and pinch behavior. Do not disable page scrolling or zoom globally to make a demo easier. For drag to reorder, specify each part: the handle, the drag preview, the drop indicator, the placeholder left behind, the drop zones and autoscroll near a scrolling edge.

Give an accessible button or keyboard route for gesture actions. Under reduced motion, preserve necessary direct tracking, reduce momentum/overshoot, and retain a clear final state. Hold-to-confirm progress should reflect elapsed hold time honestly, with fast cancellation on early release; it is not a substitute for a required confirmation policy.

## 5. Make lifecycle correctness independent of animation

The product state owns the outcome; an animation illustrates it. Avoid “save after the success animation” or “enable the button after the entrance.” Accept input while something moves. Drop any `isAnimating` guard or `pointer-events` lock held during an animation, and retarget to the newest input instead. Keep separate concepts for requested state, current visual progress, and whether an exiting subtree is still mounted.

A useful cancellation pattern is a generation token: each new intent invalidates prior completion callbacks; only the current generation may apply completion effects. Cancel handles/timers on unmount and catch cancellation according to the animation API. This prevents old exits hiding a newly reopened panel. It does not cancel real network work unless that API supports cancellation.

Do not depend on a transition-end event that may never occur because the property did not change, the element unmounted, the motion preference changed, or duration became zero. Route both immediate and animated paths to the same idempotent completion logic. Use the framework's tested presence mechanism where possible, and verify its installed-version behavior. Portals, forced mounting, focus traps, and exit animations must cooperate; copying a package-specific recipe blindly is not verification.

For touch and mobile web, apply frontend's [mobile-native web polish](frontend.md#7-responsive-behavior-and-accessibility) (hover guards, `touch-action`, input size, overscroll containment) and keep focusable controls out of invisible inactive trees.

### Subtraction gate and motion review verdict

Put existing animations on trial: the burden of proof is on *keeping* motion, not removing it. Delete or reduce animations on keyboard-triggered actions, high-frequency controls (command palettes, menus, tabs), functional data updates, and purely decorative scroll/hover flourishes while preserving motion that genuinely prevents spatial disorientation. Before deleting an animation, check removal hazards (unmount timing, `opacity: 0` initial states, `transitionend` listeners) so removal never leaves an element invisible or stuck. Idle attention loops go on trial too (float, bob, pulse and shimmer on resting content, pulsing status dots, blinking headline cursors, rotating or typed-out headline words).

When reviewing a motion diff, default to flagging and prefer fixes in order: **delete** → **reduce** → **fix easing** (`ease-in` → `ease-out`/custom) → **fix origin/physicality** (`scale(0)` → `scale(0.95)`+opacity, trigger `transform-origin`) → **make interruptible** (keyframes → transitions/springs) → **move to GPU** → **asymmetric timing** → **a11y/cohesion**. Report each finding as `Before | After | Why` and close with an explicit **Block** (any feel-breaking regression, keyboard/100+-per-day animation, `scale(0)`, `ease-in` on entering or exiting UI, or a layout animation that measurably drops frames where a transform would do) or **Approve** verdict.

## 6. Treat reduced motion as a designed alternative

Honor the user's platform preference and any app setting. Remove nonessential travel, parallax, zoom, repeated attention loops, and stagger delays. Preserve the information through a stable end state, text/status updates, or a brief non-spatial transition where appropriate. Do not assume every user finds a fade comfortable or that zeroing every duration is safe.

Keep essential content available if a reveal script fails, motion is disabled, or an observer never fires. Content the first paint already showed stays shown; set any pre-entrance hiding class in the document head with a short timeout that reveals the content if the script stalls. A static fallback should be the completed readable composition. Pause unnecessary loops when offscreen or the page is hidden. Anything that moves by itself for more than five seconds gets a pause control inside its own frame, and a carousel advances only when the person asks; reduced motion alone does not establish accessibility compliance. Never describe decorative motion as an accessibility improvement without evidence.

A CSS reduced-motion reset does not reach JavaScript animation libraries; set the library's own option as well (in Motion, `reducedMotion="user"` or `useReducedMotion`).

## 7. Diagnose performance instead of repeating slogans

Know the pipeline: style calculation → layout → paint → composition. Prefer transform and opacity when they express the right result, but property names alone do not guarantee compositor execution. Driver, browser, layer size, effects, and concurrent work matter.

A scale transform is not equivalent to changing layout height: it can distort text, leave the document-flow gap unchanged, and move hit geometry differently. Opacity alone does not replace hiding an element. A small bounded layout transition may be justified; measure it rather than banning all layout animation. FLIP-style transitions measure before/after once and animate the inverse transform, but still need testing for text distortion and interrupted layouts.

When jank appears:

1. Inventory the moving elements, properties, drivers, and concurrent loading/navigation work.
2. Record the actual problem. Separate slow response, dropped frames, wrong timing, and a discontinuity at interruption; they need different fixes. To reproduce jank or blank frames that only some users see, shrink the resource they lack on your machine (GPU memory, in Chrome with `--force-gpu-mem-available-mb`; CPU or network throttling), rerun the same input, and count bad frames in recordings of the old and fixed builds. For a scroll-driven page, script a steady scroll (about 1500 px/s) through the whole page, count frames over 50 ms, and name the section that holds most of them.
3. Check layout/paint cost, repeated component renders, per-frame DOM reads after writes, broad inherited variable updates, and excessive animated nodes. Batch geometry reads before writes; avoid measurement ping-pong across components.
4. Compare driver choices. CSS or Web Animations can offload suitable work; a requestAnimationFrame callback still depends on the main thread. Motion-library paths vary by version and feature, so inspect actual behavior before promising acceleration.
5. Inspect large filters, backdrop effects, shadows, and layers. A blur or drop-shadow is not automatically cheap because a browser may composite it. Consider a pre-rendered effect crossfade or a smaller surface when visually equivalent. For grain on a large or moving surface, tile a pre-rendered noise image instead of a live `feTurbulence` filter, and isolate the container so the blend stays on its own surface.
6. Use `will-change` only for a measured need, on the relevant element, removing it when practical. Blanket promotion burns memory and cannot fix layout thrashing.

At 60Hz the entire frame is about 16.7ms; at 120Hz about 8.3ms, shared with other browser work. Verify on representative hardware/browser conditions when accessible. CPU throttling on a laptop does not reproduce a phone's GPU, input, or memory constraints. Never claim a smooth-device result from code inspection alone. For native apps, judge feel on a release build on the slowest supported device, since debug builds run slower and mislead.

## 8. Observe the real transition

Drive the representative case, then relevant neighboring flows. Check rapid repeat/reversal, open-close-open, interrupted drag and re-grab, Escape/back, click-away if supported, focus restoration, mid-flight navigation/unmount, slow/failing responses, retry, stale results, real cancellation, keyboard/touch, reduced motion, long/localized content, viewport changes, and re-entry. For nested menus, check that a submenu stays open while the pointer moves diagonally toward it.

For scroll-driven pages, step through every scene at desktop and phone widths, including each pin boundary and the final release, in small steps (about 20 px) at both ends of each pin, and keep the first and last few percent of a pin still so the hand-over does not jump; check keyboard scrolling, readable content without script, and the reduced-motion composition.

Observe recordings or actual motion. End-state screenshots prove appearance, not timing, interruptibility, screen-reader behavior, or device performance. Verify no duplicate request, stuck pending state, ghost overlay, stale result, focus theft, or dead control remains. Inspect each changed transition slowed down (`playbackRate = 0.1` for CSS and Web Animations, duration times 10 or a frame scrub for JS libraries) and by retriggering it five times fast; look for popping content, a jump on the first or last frame, a popup growing from the centre, and a height snap. Interrupt it at about 30% and 70% of its duration while logging the computed transform and opacity every frame; a value that changes far more in the frame after the input than in the frames around it is a jump to fix. Report the precise interaction and source/build tested, what was observed, and unavailable device/assistive checks. Recheck after integration; keep a reusable test when repetition justifies it.

To copy motion from a reference, state the fidelity (motion only or pixel), read declared keyframes and timings before estimating from pixels, and write one row per element and property (trigger, start, duration, easing, from, to). Capture reference and build as [recreating by measurement](frontend.md#record-the-direction) describes, with the same trigger and frame rate, the page's clock stepped frame by frame and its random numbers seeded so the two recordings match, compare frame sheets including the middle frames, and report each remaining deviation with its number.
