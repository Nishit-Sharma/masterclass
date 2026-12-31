# Motion and micro-interactions that support the task

Use this for changed interaction, gesture, transition, or state feedback, not a text-only correction. Make the static state and behavior correct first.

| The job | Read |
|---|---|
| **A button, menu, tooltip, dialog or toast** | [should it move](#should-it-move-at-all), then the values and recipes in §2 |
| **Several things moving together** | the same, with §3 |
| **Anything dragged, swiped or held** | the same, with §4 |
| **Motion that jumps, lags or drops frames** | the [symptom table](#7-diagnose-performance-instead-of-repeating-slogans), then §5 |
| **Reviewing or proving motion** | §5, §6 and §8 |

## Should it move at all?

Settle this before any timing. **"Add no motion" is a finished result:** say why in one line ("opened by a shortcut all day, so it appears at once") and write no animation code.

| How often one person sees it | Motion |
|---|---|
| 100 or more times a day, or started from the keyboard: typing, shortcuts, command palettes, filtering, core navigation | none |
| Tens of times a day: hover, list rows, frequent toggles | colour or opacity within 150 ms, or none |
| Occasionally: menus, dialogs, drawers, toasts | the values in §2 |
| Rarely or once: onboarding, a finished setup | room for one deliberate moment |

The rest needs one of these reasons: feedback, showing where something came from, making a state change clear, bridging a jump, explaining how something works, or delight in the last row only. With no reason, it does not move. Numbers, tables and charts people are reading never move for style.

**A working tool** moves only for one of those reasons. **A public page does move:** an entrance and one larger moment ([showcase motion](public-pages.md#showcase-motion)), unless the profile or project says otherwise.

Focus rings and the keyboard highlight in a list move instantly. Rows get no entrance on first render, on filtering or paging, or when a virtual list recycles them. A theme change is instant or one cross-fade of the whole page, with component transitions switched off while it is applied.

## Core interaction rules

- **Keep familiar conventions:** put novelty into content, craft and signature moments, and keep controls and standard gestures where and how users expect them. If a design must break a convention, teach it on first encounter and keep the standard path working.
- **Forgiving input, crisp output:** accept messy real input (`"15 jan 2026"` / `"1/15/26"`, phone and card numbers with spaces or dashes, emails with stray spaces or caps), and give small controls larger invisible hit areas (`>= 44×44` touch, `40×40` mouse). Tidy the display on blur and validate on blur or submit, never mid-keystroke.
- **Respond within `400ms`, press on the same frame:** show pressed feedback on the **same frame** as input, answer within `400ms`, update low-risk toggles/actions optimistically with clean rollback on failure, and prefer instant visual removal + an Undo toast for reversible deletes/archives that lasts at least `5s`, pauses while hovered or focused, and is not the only way to recover the item.

## 1. Define the state contract before timing

Map the reachable states: idle, hover where available, focus, pressed, disabled, pending, success, error, cancel/retry, exit, and re-entry. Identify the event, owner, legal transition, and recovery path. Do not invent unsupported states.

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

Example: a sheet goes closed → opening → open → closing → closed. Opening it while it closes retargets from where it is on screen. Escape, back and the close button share one dismissal policy. Closing it does not cancel a submitted server change. Once closed, focus returns only if the opener still exists and is the right place. Leaving the screen tears down the animation, so no late callback reopens or refocuses it. See [state diagnosis](state-and-boundaries.md) for fragile cases.

## 2. Make a firm motion choice

Make the call and write it; don't offer a menu of motions. Use the project's own tokens. With none, copy these and never make up a curve that looks familiar.

### Values

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);     /* entering and leaving */
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1); /* moving across the screen */
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);  /* sheets and drawers */
  --spring: linear(0, 0.116, 0.343, 0.568, 0.747, 0.871, 0.948, 0.99, 1.009, 1.015, 1.014, 1.011, 1.008, 1.005, 1); /* slight bounce, at 500ms */
}
```

| What | In | Out | Curve | Starts from |
|---|---|---|---|---|
| Press | 160 ms | 160 ms | `--ease-out` | goes to `scale(0.97)` |
| Hover colour | 150 ms | 100 ms | `ease` | |
| Tooltip | 125 ms | 100 ms | `--ease-out` | `scale(0.97)`, opacity 0 |
| Menu, select, popover | 200 ms | 150 ms | `--ease-out` | `scale(0.95)`, opacity 0 |
| Dialog and its backdrop | 250 ms | 200 ms | `--ease-out` | `scale(0.96)`, opacity 0, from the centre |
| Sheet on a screen edge | 500 ms | 400 ms | `--ease-drawer` | `translateY(100%)` |
| Small floating drawer | 200 ms | 150 ms | `--ease-out` | its own edge |
| Toast | 400 ms, or 200 ms if seen all day | 200 ms | `ease` | `translateY(100%)`, opacity 0 |
| Accordion | 200 ms | 200 ms | `--ease-out` | measured height |
| Tab pill, moved item | 250 ms | 250 ms | `--ease-in-out` | its last place |
| Public-page entrance | 500 to 600 ms | | `--ease-out` | 12 px lower, opacity 0 |
| After a throw | spring | | `duration: 0.5, bounce: 0.2` | release speed |
| Any other spring | spring | | `duration: 0.4, bounce: 0` | current speed |

- **Ceiling:** 300 ms, except sheets, toasts and public pages. Within a row, bigger things and longer trips take longer.
- **Never:** `ease-in` on interface motion, plain `ease-out` for a deliberate move (too weak), `transition: all` or a transition with no property named, or `scale(0)`. Linear is for progress, constant travel and live cursors between updates.
- **Origin:** a popup grows from its trigger, using the positioning primitive's computed `transform-origin` so it still does after a flip. Dialogs grow from the centre. For part of an SVG, put the transform on a `<g>` with `transform-box: fill-box; transform-origin: center`.
- **Leaving:** go back along the way in, shorter, all parts at once. A two-way move (tabs, accordion, page slide) takes the same time both ways.
- **Deciding is slow, answering is fast:** a hold to confirm fills over 2 s linear and drains in 200 ms.
- **Tokens:** name them for their use (menu open, menu close, toast in). Several hand-typed curves that almost match are one token that drifted; report them as one finding.
- **Native mobile:** keep animation off the JS thread, design for press rather than hover, and tie haptics to real state changes.

### Button, menu and tooltip recipes

Paste these with the curves above, and place `.menu` and `.tip` yourself with no gap between a button and its tooltip. With a headless primitive, keep its behaviour and move the closed styles to its start and end states (such as `[data-starting-style]` and `[data-ending-style]`).

```css
.btn { transition: transform 160ms var(--ease-out), opacity 160ms ease; }
.btn:active { transform: scale(0.97); }

.menu, .tip {
  transform-origin: var(--transform-origin, top left);
  transition: opacity 200ms var(--ease-out), transform 200ms var(--ease-out), visibility 0s;
}
.menu:not([data-open]), .tip:not([data-open]) {
  opacity: 0; transform: scale(0.95);
  visibility: hidden; pointer-events: none; /* closed: no clicks, no tab stop */
  transition-duration: 150ms;
}
.tip { transform-origin: var(--transform-origin, bottom); transition-duration: 125ms; }
.tip:not([data-open]) { transform: scale(0.97); transition-duration: 100ms; }
.tip[data-instant] { transition-duration: 0s; }

@media (prefers-reduced-motion: reduce) { /* same selectors, so these win */
  .btn:active { transform: none; opacity: 0.8; }
  .menu:not([data-open]), .tip:not([data-open]) { transform: none; }
}
```

```html
<button class="btn" id="trigger" aria-expanded="false" aria-controls="menu">Options</button>
<div class="menu" id="menu"><button class="btn">Rename</button></div>

<span class="has-tip"><button class="btn" aria-describedby="t1">Copy</button>
  <span class="tip" role="tooltip" id="t1">Copy link</span></span>
```

```js
const trigger = document.querySelector('#trigger'), menu = document.querySelector('#menu');
const setMenu = (open) => {
  menu.toggleAttribute('data-open', open);
  trigger.setAttribute('aria-expanded', open);
};
trigger.onclick = () => setMenu(!menu.hasAttribute('data-open')); // no isAnimating guard
document.addEventListener('pointerdown', (e) => {
  if (!menu.contains(e.target) && !trigger.contains(e.target)) setMenu(false);
});

let tip = null, timer, closedAt = -Infinity;
const hideTip = () => {
  clearTimeout(timer);
  if (!tip) return;
  tip.removeAttribute('data-instant');
  tip.removeAttribute('data-open');
  tip = null; closedAt = performance.now();
};
const showTip = (next, wait) => {
  hideTip();
  const warm = performance.now() - closedAt < 300; // a neighbour was just open
  const show = () => { next.toggleAttribute('data-instant', warm); next.setAttribute('data-open', ''); tip = next; };
  if (warm) show(); else timer = setTimeout(show, wait);
};
document.querySelectorAll('.has-tip').forEach((el) => {
  const own = el.querySelector('.tip');
  el.onpointerenter = (e) => { if (e.pointerType === 'mouse') showTip(own, 150); };
  el.onpointerleave = hideTip;
  el.addEventListener('focusin', (e) => { if (e.target.matches(':focus-visible')) showTip(own, 0); });
  el.addEventListener('focusout', hideTip);
});

document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  if (tip) return hideTip();
  if (menu.hasAttribute('data-open')) { setMenu(false); trigger.focus(); }
});
```

For another component, open the installed `transitions-dev` or `emil-design-eng` for its recipe, and keep the values above.

### Scroll-driven pages

Preserve native scrolling without wheel or touch capture, and keep keys, history and find-in-page working. Prefer CSS scroll-driven animations (`view-timeline`, `animation-timeline`), sticky positioning or an observer over scroll polling. Keep scroll-linked progress linear and tied to the scrollbar; if smoothing is useful, keep it light (a factor of `1 - Math.exp(-k * dt)` with `dt` in seconds and `k` near 7 or 8, the same at any refresh rate) and disable it for touch and reduced motion. Pin a stage only for three or four states, steps or items, ending within about four screens. Each step changes the stage in more than one way (the view moves, a state swaps, parts arrive); a moving highlight alone is not a change. Make each change large enough to see (about 80 px of travel or 0.15 of scale). Give each element one source of movement, so reveals do not nest. Clip with `overflow: clip`.

**Interface sound:** play a sound for something the user did on purpose or its result (a payment, an error), and keep silent for what happens by itself or constantly (loading, scrolling, hover). To check a made sound without hearing it, render it to a file and measure it against the intent: pitch within 5%, attack within 2 ms, decay within 10%.

### Implementing with Motion (motion.dev)

This file decides whether and how much something moves. When the project uses Motion (`motion`, `motion/react`, `motion-v`, or legacy `framer-motion`), its docs decide how to write it.

- **A skill for the job is installed** (`emil-design-eng` or `animate` for deciding and building, `motion` for the library): load it before writing, reviewing or fixing Motion code.
- **No skill:** read the docs page for the API you are about to use (https://motion.dev/llms.txt lists every page and marks the paid ones; add `.md` to a docs URL for Markdown). Motion's own skill is free (https://motion.dev/docs/ai-kit); install it only with the user's OK.
- **Imports:** use `motion` or `motion/react`, migrate `framer-motion` imports in code you touch, and check the installed version before using a newer API.
- **Motion+** (paid `motion-plus`): when a licence is set up or the project depends on it, use its components instead of hand-rolling them. Install it only when that is in scope, keep the token out of source, and never ask the user to paste it. Without a licence, use the free packages or CSS.
- **Library choice:** CSS transitions or WAAPI for simple motion and anything that plays while the page is busy loading; Motion for springs that carry speed, exits, layout and shared-element transitions, and gestures. `--spring` gives a small bounce with no library but restarts its curve when interrupted. For an element that enters from or leaves to `display: none`, use `@starting-style` for the entry and `transition-behavior: allow-discrete` on `display` (and `overlay` for top-layer elements) for the exit before adding a presence library.
- **Exits in Motion:** `AnimatePresence mode="popLayout"` lets siblings close the gap while an item leaves. Pass direction through `custom` on both it and the child. Nested exits need `propagate`. Give each child a stable `key`.

## 3. Choreograph one event, not a queue of effects

Name the lead, supporting changes, decoration, and static elements. If everything wants to lead, fix the visual hierarchy. Four rules hold every time:

- **One entrance per container.** If the panel slides in, its content is already there. Never animate a parent's entrance and stagger its children too.
- **No stagger on anything opened many times a day** or from the keyboard: menu rows, command palettes, tab content, lists.
- **No uniform stagger.** The lead travels furthest (12 px), support less (6 px), decoration only fades, and the gaps shrink: 0, 50, 90, 120 ms. In product UI keep steps within 30 to 80 ms and the whole group near 300 ms, and give every later item the fourth one's delay. A public hero can use 100 to 150 ms steps.
- **Nothing waits for the show.** Whatever is visible can be used.

Choose a relationship:

- **Together**, the default: one object or one event. A drawer and its backdrop, or a removed chip and the closing gap, share a start, a duration and a curve family.
- **Overlap:** order helps reading, but both parts can coexist.
- **Sequence:** only when both at once would collide or confuse. Start the second just before the first ends.
- **Carry:** move the containing object rather than every child.

Tie secondary feedback to the event that causes it: confirmation comes with success, not a timer, and a click accent belongs to the click, not an earlier hover. In explanatory motion each step settles before the next begins. On repeat, skip the buildup.

Implementation recipes:

- **List removal:** preserve stable item keys. If the item fades while siblings close the gap, measure it once and take the visual exit out of normal flow, or use an existing layout/presence primitive. Keep focus/selection coherent when the removed row held focus. Do not leave a blank row until a decorative fade finishes.
- **View swap:** overlap with an out-of-flow outgoing view for a small crossfade; sequence two visually dense views when simultaneous text would become unreadable. Only the active view is interactive or exposed as current to assistive technology. When a crossfade still shows two overlapping states after easing and duration are tuned, add a brief `filter: blur(2px)` during the swap. Morph a swapped icon (Send to Stop, dots to a check) instead of popping it, stacking both glyphs in one slot and scaling the incoming one up from about 0.25. Keep animated blur under 20 px.
- **Text that changes in place** (a streamed answer, a status line, a regenerated version, a live caption, a counter, a chat title). Move only what changed and keep settled words still. Roll only the changed digits of a number set in `tabular-nums`, count up only plain quantities while years and prices stay still, and write the final value in the HTML. Keep the shared leading letters of a swapped label still and blur the rest across. Under reduced motion, crossfade.
- **Container resize:** measure once, after fonts have loaded (`document.fonts.ready`) and images have decoded, since a late font or image moves every measured box. Keep content and container in the same timing family. A tiny change gets a shorter fade. Protect focus from clipping during the transition.
- **Card to detail view:** give the detail its own address as it opens, so Back, Escape, reload and a shared link all work.
- **Forward/back:** forward enters from the right, back from the left, mirrored for right-to-left. The outgoing view uses the current direction, not the one it mounted with.

When several things move, write a timeline first: element, start, duration, property, reason.

## 4. Build direct manipulation in two phases

Prefer a sound existing sheet/drag primitive that already handles focus, scrolling, pointer capture, and dismissal.

**While held, track the input.** Position follows pointer displacement directly, with no easing or spring lag. Start from the current presentation value so a re-grab does not jump, and use soft rubber-banding past the edges rather than hard stops. Use the framework's non-rendering motion values or targeted style writes instead of a full component re-render on every pointer move.

**After release, resolve the outcome and settle.** Use direction-aware distance and velocity, bounds, and snap targets. Check the units, element size and axis before using any threshold below. Start the settle at the release speed. Decide the resulting state (open, closed, current page) from the animation's target, not its completion callback, so input right after it looks settled acts at once. Lock the axis after about 10px before capturing the pointer, and let directions with no action move under resistance and spring back.

Derive linked visuals from the same source of progress. For a sheet, backdrop opacity can follow `1 - clamp(distance / travel, 0, 1)` rather than running a separate timed fade.

Handle pointer cancel, lost capture, multitouch, re-grab, and navigation/unmount. Do not start dragging when the user operates a child button or input. Content inside a sheet must still scroll. Choose `touch-action` on the actual gesture surface to preserve allowed native pan and pinch behavior. For drag to reorder, specify each part: the handle, the drag preview, the drop indicator, the placeholder left behind, the drop zones and autoscroll near a scrolling edge.

Starting values, to tune on the device:
- **Speed at release:** use the last move that changed the position (over at least 8 ms), and count it as zero when it came more than 50 ms before the release. Dismiss past about 40% of the travel or at 500 px/s toward the exit; a flick back above 200 px/s always cancels. Don't decide from a 100 ms average such as Motion's `info.velocity`: it misses a quick flick back, and a rest too, since a still finger sends no moves. A wobble on lifting can leave the sheet open, which is the harmless mistake.
- **Landing point:** position plus velocity (px per second) times 0.5 s for free movement, or times 0.1 s for paging. Settle on the snap point nearest to that. When snap points are close together, multiply the velocity by 0.75 first.
- **Past the edge:** show `(1 - 1/(0.55 * pull / size + 1)) * size`, where size is the container's length. On a re-grab, convert the shown offset back to the raw pull first, or the resistance is applied twice.
- **Settle spring:** 0.3 to 0.35 s response for small items, 0.35 to 0.45 s for most, up to 0.5 s for large sheets. Damping ratio 1 for navigation, paging, full screens, text and any return from past an edge; 0.85 to 0.9 for sheets, cards and small items that were thrown. When unsure, use 1. A sheet closed by a button gets no bounce, since nothing threw it. A dismissed item travels past the edge of the screen. With mass 1, `stiffness = (2 * PI / response)^2` and `damping = 4 * PI * ratio / response`.
- **Release:** only `pointerup` counts as a throw. Pointer cancel and lost capture settle with zero velocity. Ignore a `lostpointercapture` that bubbled up from a child. If a new pointer arrives while the old one is recorded but no longer captured, reset and accept it, or every later drag is refused.
- **Free placement:** an item dropped inside its bounds stays there. In Motion, set `dragMomentum={false}` for this and for your own snap points.
- **Pinch:** keep the point under the middle of the two fingers fixed, and take a new baseline whenever a finger is added or lifted.

Give an accessible button or keyboard route for gesture actions. Under reduced motion, preserve necessary direct tracking, reduce momentum/overshoot, and retain a clear final state. Hold to confirm fires from a timer started on press, never from `transitionend`, fills from empty each time, and cancels when `pointermove` leaves the button; it does not replace a required confirmation.

## 5. Make lifecycle correctness independent of animation

The product state owns the outcome; an animation illustrates it. Avoid “save after the success animation” or “enable the button after the entrance.” Accept input while something moves. Drop any lock on the control being animated and retarget to the newest input. A closing overlay is the reverse case, so give it and its backdrop `pointer-events: none` the moment closing starts and the next click reaches the page. A presence mode that waits for the old view to leave is a hidden lock too; use an overlapping one. Keep separate concepts for requested state, current visual progress, and whether an exiting subtree is still mounted.

A useful cancellation pattern is a generation token: each new intent invalidates prior completion callbacks; only the current generation may apply completion effects. Cancel handles/timers on unmount and catch cancellation according to the animation API. It does not cancel real network work.

Do not depend on a transition-end event that may never occur because the property did not change, the element unmounted, the motion preference changed, or duration became zero. Route both immediate and animated paths to the same idempotent completion logic. Use the framework's own presence mechanism where possible. Headless primitives such as Radix wait for a CSS keyframe animation before unmounting, but not for a CSS transition or a JavaScript exit, which needs their force-mount option and a presence wrapper.

For a view transition, load the data first, since the page is frozen until its callback resolves. Use each transition name once per page, and move focus to the new content when it finishes.

For touch and mobile web, apply frontend's [mobile-native web polish](frontend.md#7-responsive-behavior-and-accessibility) (hover guards, `touch-action`, input size, overscroll containment) and keep focusable controls out of invisible inactive trees.

### Subtraction gate and motion review verdict

Put existing animations on trial with [should it move](#should-it-move-at-all): each one has to earn its place. Keep motion that prevents real disorientation. Before deleting an animation, check removal hazards (unmount timing, `opacity: 0` initial states, `transitionend` listeners) so removal never leaves an element invisible or stuck. Idle attention loops go on trial too (float, bob, pulse and shimmer on resting content, pulsing status dots, blinking headline cursors, rotating or typed-out headline words).

When reviewing a motion diff, default to flagging and prefer fixes in order: **delete** → **reduce** → **fix easing** (`ease-in` or plain `ease-out` → `--ease-out`) → **fix origin/physicality** (`scale(0)` → `scale(0.95)`+opacity, trigger `transform-origin`) → **make interruptible** (keyframes → transitions/springs) → **move to GPU** → **asymmetric timing** → **a11y/cohesion**. Report each finding as `Before | After | Why` and close with an explicit **Block** (any feel-breaking regression, keyboard/100+-per-day animation, `scale(0)`, `ease-in` on entering or exiting UI, or a layout animation that measurably drops frames where a transform would do) or **Approve** verdict.

## 6. Treat reduced motion as a designed alternative

Honor the user's platform preference and any app setting. Remove travel, parallax, zoom, attention loops and stagger delays. Keep the information through a stable end state, text, or a short fade.

Keep essential content available if a reveal script fails, motion is disabled, or an observer never fires. Content the first paint already showed stays shown; set any pre-entrance hiding class in the document head with a short timeout that reveals the content if the script stalls. Pause unnecessary loops when offscreen or the page is hidden. Anything that moves by itself for more than five seconds gets a pause control inside its own frame, and a carousel advances only when the person asks.

A CSS reduced-motion reset does not reach JavaScript animation libraries; set the library's own option as well (in Motion, `reducedMotion="user"` or `useReducedMotion`).

## 7. Diagnose performance instead of repeating slogans

Match the symptom, name the cause, then change code:

| What you see | Usual cause | Fix |
|---|---|---|
| Stutters everywhere | animating `width`, `height`, `top` or `margin` | `transform` and `opacity` |
| Choppy shadow | `box-shadow` repaints every frame | fade a second layer that holds the shadow, or `filter: drop-shadow()`; measure outside Chrome |
| Laggy blur | large animated blur, worst in Safari | under 20 px; 2 to 5 px hides a crossfade |
| Shifts 1 px at the start or end | the layer moves to the GPU midway | `will-change: transform` on that element only, once seen; everywhere, it burns memory |
| Janky only while a page loads | the animation shares the main thread | CSS or WAAPI. Motion's `layout`, `layoutId` and drag always share it; `x`, `y` and `scale` do before 14.2 |
| Janky in React only | state set on every frame | write `ref.current.style.transform` or a motion value |
| Drag slows as the list grows | an inherited CSS variable changes each frame | set `transform` on the element |
| Jumps to the end, then reverses | `@keyframes` restart | a transition between two states |
| Restarts on every click | the `key` changes | keep it mounted and change its state |
| Clicks ignored until it ends | an `isAnimating` guard | delete the guard |
| Page dead just after closing | the leaving overlay takes the clicks | `pointer-events: none` as closing starts |
| Costly shimmering text | animated `background-position` repaints | move a mask with `transform`; plain text where `mask-clip: text` is missing |
| Blank frames in a Chromium sheet | possibly graphics memory | try rounding all four corners instead of two |

Property names alone do not guarantee compositor execution: driver, browser, layer size, effects and concurrent work matter.

A scale transform is not equivalent to changing layout height: it can distort text, leave the document-flow gap unchanged, and move hit geometry differently. Check transform order (translate, rotate, scale) at intermediate frames, and keep positioning and animation on separate layers whenever combining or flattening them shifts geometry or pivot points. A small layout transition can be fine; measure it.

When the table does not settle it:

1. List what moves, its properties, its driver and what else is loading.
2. Record the actual problem. Separate slow response, dropped frames, wrong timing, and a discontinuity at interruption; they need different fixes. To reproduce jank or blank frames that only some users see, shrink the resource they lack on your machine (GPU memory, in Chrome with `--force-gpu-mem-available-mb`; CPU or network throttling), rerun the same input, and count bad frames in recordings of the old and fixed builds. For a scroll-driven page, script a steady scroll (about 1500 px/s) through the whole page, count frames over 50 ms, and name the section that holds most of them.
3. Check layout and paint cost, repeated renders, DOM reads after writes, and too many animated nodes. A custom property that script or a library writes on every frame or scroll event can restyle every descendant in Safari and every iOS browser while Chrome stays fast. Register it with `@property` and `inherits: false`, and time a long list in Safari. First find each child, `::before` and `::after` that reads it, since those stop receiving the value, and move that style onto the element that sets it. Batch geometry reads before writes.
4. In requestAnimationFrame callbacks, canvas loops and shaders, drive animation phase from elapsed clock time rather than frame counts so dropped or skipped frames preserve the intended speed.
5. Shrink or pre-render large filters and backdrop effects. For grain on a large or moving surface, tile a pre-rendered noise image instead of a live `feTurbulence` filter, and isolate the container so the blend stays on its own surface.

At 60Hz the entire frame is about 16.7ms; at 120Hz about 8.3ms, shared with other work. CPU throttling on a laptop does not reproduce a phone's GPU, input, or memory constraints. Never claim a smooth-device result from code inspection alone. For native apps, judge feel on a release build on the slowest supported device, since debug builds run slower and mislead.

## 8. Observe the real transition

Check rapid repeat/reversal, open-close-open, a third tab chosen before the second has settled, a click on the page while an overlay is closing, interrupted drag and re-grab, Escape/back, click-away if supported, focus restoration, mid-flight navigation/unmount, slow/failing responses, retry, stale results, real cancellation, keyboard/touch, reduced motion, long/localized content, viewport changes, and re-entry. Hold the pointer still while content scrolls or reorders beneath it. Verify that hover moves to the new target and the next click at those coordinates activates it. For nested menus, check that a submenu stays open while the pointer moves diagonally toward it.

For scroll-driven pages, step through every scene at desktop and phone widths, including each pin boundary and the final release, in small steps (about 20 px) at both ends of each pin, and keep the first and last few percent of a pin still so the hand-over does not jump; check keyboard scrolling, readable content without script, and the reduced-motion composition.

Observe recordings or actual motion. End-state screenshots prove appearance only. Inspect each changed transition slowed down (`playbackRate = 0.1` for CSS and Web Animations, duration times 10 or a frame scrub for JS libraries) and by retriggering it five times fast; look for popping content, a jump at either end, a popup growing from the centre, and a height snap. Interrupt it at about 30% and 70% of its duration while logging the computed transform and opacity every frame; a value that changes far more in the frame after the input than in the frames around it is a jump to fix. When recorded motion looks jittery, rule out dropped and repeated frames, then track a point and score each frame by how far its speed sits from the average of its neighbours, `abs(v[i] - (v[i-1] + v[i+1]) / 2)`. Score something still in the same clip as the control. Jitter that grows with distance from the pivot is an error in rotation, not position. When iterating on a rendered or exported animation, sample multiple diagnostic frames from one low-cost preview (key moments, mid-transitions, settle) and batch corrections before triggering another full render. Report the interaction and build tested, what you saw, and what you could not check.

To copy motion from a reference, state the fidelity (motion only or pixel), read declared keyframes and timings before estimating from pixels, and write one row per element and property (trigger, start, duration, easing, from, to). Capture reference and build as [recreating by measurement](frontend.md#record-the-direction) describes, with the same trigger and frame rate, the page's clock stepped frame by frame and its random numbers seeded so the two recordings match, compare frame sheets including the middle frames, and report each remaining deviation with its number. For motion-only fidelity, pass each row when start, end and duration are within 80 ms, gaps in a stagger within 40 ms, travel within 10%, and the easing has the same shape. Anything still in the reference stays still in the copy. For pixel fidelity, first compare two recordings of the reference with each other, and treat that difference as the noise floor. Compare scroll-driven motion by scroll position, not by time. For canvas or WebGL, read the page's shader source and uniform values instead of guessing from the picture. Stop on a row after five rounds without progress and report it with its last numbers; do not loosen a limit to pass.
