# Resolve design with concrete specimens

Use an experiment to answer a named uncertainty, not to decorate the process. [Frontend work](frontend.md) chooses and delivers the whole experience; experiments make one choice tangible or expose a component's limits. They end with an answer and evidence, not automatically with production code.

## Choose the artifact by the question

| Question | Artifact | What it proves |
| --- | --- | --- |
| Can real callers use this interface cleanly? | Minimal caller examples and competing signatures | Where complexity and ownership fall |
| Is this state/logic model coherent? | Small controllable simulation with state and scenarios | Which transitions are possible and where the idea fails |
| Which composition or treatment serves this task? | Full-size variants in the real surrounding screen | Concrete tradeoffs at equivalent content and dimensions |
| Does the existing component survive reachable inputs? | Labeled specimens importing the real component | Observed failures under the chosen scenarios |
| What visual pattern should inform the direction? | Focused viewed reference board | A reference-to-decision rationale, not proof of usability |

- Match the artifact to the question in the table above: a lookalike cannot stress the production component, an isolated card cannot resolve dashboard hierarchy, and an endpoint screenshot cannot validate a state machine or gesture.
- If the direction is already settled and implementation is straightforward, skip the experiment.

## Design the caller before the implementation

- Before writing internals for a new shared API or consequential interface change, write a minimal realistic usage example covering inputs, normal outcome, error/cancellation, and required caller knowledge.
- Sketch only the types/signatures needed by the example, and test it against real consumers, including the awkward one, not an imaginary perfect caller.
- **Example:** before creating a `search()` abstraction, show a consumer starting a query, receiving results, superseding the query, and deciding who ignores stale responses. A neat one-line call that forces every consumer to recreate request ownership is not a simple API. Compare return shapes and ownership boundaries using the same examples. When the interface shape itself is open and consequential, draft three or more deliberately different interfaces, each under one constraint (fewest entry points; most flexibility; trivial common case; ports and adapters for cross-seam dependencies). Each gives the signature with invariants and error modes, a usage example, what it hides, its dependency strategy and its tradeoffs. Compare them on leverage, locality and seam placement, then recommend one or a hybrid.
- If implementation produces repeated flags, forced casts, invalid parameter combinations, or per-call-site adapters, reopen the sketch instead of piling up workarounds.
- Public-contract changes still require their own scope and compatibility decision. A plan-only request stops at the examples and recommendation.
- **Exit:** normal and difficult consumers can use the interface cleanly, ownership is explicit, and the final implementation verifies those examples.

## Build a focused reference board

A numbered board shown for the user's pick also follows the [visual acceptance gate](frontend.md#visual-acceptance-gate); this section covers how to build the board.

- Before searching, state the surface, platform, intended outcome, and constraints. Start with supplied examples, and saved references the user points at; use short concept/synonym families only for concrete gaps. Inspect every selected image or page directly, never just its title or thumbnail.
- Keep a small task-local board grouped by decisions (density, navigation, editorial rhythm, image treatment, form structure). Every entry records:
  - Source link and the exact view/state inspected.
  - The specific property worth borrowing (e.g., "the editable heading remains visible while properties collapse").
  - Why it helps this task and what must change for this product.
  - Status: `shipped product`, `concept`, or `unknown` (a concept is not evidence of working behavior).
- Say how each one works in a line, and end with what to skip for now. Compare mechanisms, not brands. Five unrelated homepages do not answer a dense approval queue; an unexpected reference is valuable if it solves the named problem.
- When asked for more examples, preserve the selected characteristics and exclude previously supplied URLs. No fixed quota, new integration, external upload, or persistent public gallery is implied.

**For "how do the best apps do this?"** end with one recommendation, not a list.
- Rewrite the ask as the decision it settles, such as "what should our search show before anyone types?"
- Use four to six references: two or three products known for this, one from another field with the same problem, one open source version, and the accessibility pattern or platform guide.
- Memory only says where to look. Open each one, go through the same list (before and after, every state, keys and focus, motion, words, what they left out), and mark each finding as measured, read in source, documented or seen in a picture.
- What everyone does is a habit to follow. Where they split, find the reason and side with the one that shares your situation. What only one does is a great idea or a mistake, so say which.
- Give behavior, values and wording ready to build, what to skip, and what you could not check.

## Compare UI alternatives in context

### 1. State the decision and hold the controls steady
- Write one question a rendered comparison can settle and pick one primary axis (composition, density, emphasis, type hierarchy, or voice). Secondary choices can follow for coherence, but do not randomize every axis and credit one.
- **Sketch structure before prompting polish:** when spatial layout is unresolved, start from a quick wireframe or structural block layout rather than prose alone, since visual structure transfers far more faithfully than adjectives. In chat, type the screen so both sides can edit it: `[ Save ]` a button, `[_Email____]` a text field, `[_Country v]` a dropdown, `(-o) Alerts` a switch, `---` a divider. For dragging and scrolling, name the parts: handle (what you grab), preview (what follows the pointer), drop line (where it will land), sticky, snap.
- **Protect deliberate structural bets:** explicitly mark non-negotiable product invariants (e.g., a primary navigation pattern or persistent workspace rail) before iterating so simplification passes do not silently strip them away.
- For a major composition decision, test 2–3 structurally distinct answers (not three recolored card grids). If two drafts come out alike, redo one with an explicit exclusion (for example, no card grid). For local emphasis, a color treatment can be the axis without forcing layout churn. Add >3 candidates only if the first round exposes a new question or the user asks for a wider search. When a round comes back dull or generic, write two candidate directions for each slot and look at real references before adding another ban, since stacked bans push every draft toward the same safe layout. At most one option turns the whole page into a prop or metaphor. Borrow how a reference works, take its colours and shapes from your own subject, and compare side by side to confirm it does not read as a copy. When the user asks for a wider search, apply the baseline exclusion from [diverge](ideation-and-naming.md#diverge-along-meaningful-dimensions), build several rough throwaway variants far from it and from each other in the switcher harness, then refine the ones worth keeping.
- **Example:** for an approval queue, compare a dense sortable table, a split list/detail view, and an exception-first list with identical objects, field completeness, primary action, permissions, and failure case. No candidate may win by omitting difficult data.

### 2. Keep the experiment close to production without touching real outcomes
- Prefer a dev-only branch inside the real host screen, preserving real header, navigation, providers, typography, neighbors, and available width. Swap only the affected subtree unless the shell is the question. Use a scratch route only when no natural host exists, and keep production code from importing experiment fixtures/logic outside that one hosting seam.
- Use identical deterministic, realistic fixtures across variants (real content volume + at least one consequential edge). Authorized read-only data is fine, but stub all mutations or point them at an explicitly authorized test target and label simulated behavior. A prototype picker must never trigger a live send, delete, purchase, or DB write.
- Build only enough interaction to answer the question, and leave losing variants unpolished. Reuse sound primitives, but do not share the disputed container itself or variants become accidentally identical.

### 3. Make comparison easy and fair
- Render one candidate at a time at full size with a named selector and URL parameter (when the router supports it) preserving other query params, selection, and scroll where meaningful. Keep selector controls visually distinct, hideable for captures, and outside the measured content width.
- Make selector controls keyboard accessible. Scope optional shortcuts to the harness, ignore modifier/default-prevented events, and never steal arrow keys from inputs, textareas, selects, editable content, or product widgets. Use neutral candidate names ("Split detail", "Compact rows"), never flattering labels.
- Inspect every candidate with the same task, viewport, state, and input method; verify rendering and console errors. Run the [page check](frontend.md#run-the-page-check) on each. Hold every candidate to the same accessibility floor (named operable controls, focus, readable contrast, narrow/zoom behavior, non-color meaning, reachable recovery) so none "wins on beauty" by dropping keyboard support or hiding key data.
- Give board and switcher options ids unique to the round (R2-3, not 3), and reject a pick that names an earlier round's id or one not built this round.
- When the user picks a size or placement, make it the new default at once and centre the next options on it.

### 4. Conclude with tradeoffs, not pseudo-research
- For each candidate, state what it helps, what it costs, and the task/width where observed. Recommend when asked for judgment or delegated routine design; when the user reserves taste, present tradeoffs without silently pushing a favorite. Agent critique is not user acceptance, measured preference, or an A/B test; the user's pick is the acceptance test ([frontend §4](frontend.md#visual-acceptance-gate)).
- If combining pieces of two candidates, render the hybrid once before calling it resolved (strong parts can clash in hierarchy, spacing, or interaction). Stop adding variants once evidence answers the question.

## Prototype a logic or state question

- Build the smallest controllable simulation that exposes the disputed model: a self-contained HTML demo for nontechnical review, or a project-local harness when framework/state primitives matter. State the question it answers visibly at the top. If it is unclear whether the question is about logic or looks and nobody can be asked, pick by the surrounding code (a backend module means logic, a page means UI) and state that assumption there too.
- Separate model from presentation (pure reducer, explicit transition function, or small module with clear ownership). Show current state in domain language, last event, and outcome.
- Provide free-play actions, reset, and short deterministic guided scenarios covering the ordinary path, awkward ordering, an illegal action, and recovery.
- **Example:** in an invitation flow, let the reviewer start a send, cancel the dialog, complete the old request, reopen, and retry, exposing whether cancel means "close UI," "stop request," or "undo invitation." Use controlled pending/resolution events, never a timer that succeeds before inspection.
- Keep state in memory (or a clearly bounded local/scratch store only if persistence is the question). Never wire the demo to production. Light sanity assertions can guard fixtures; full validation and tests happen upon production promotion.

## Stress the real component, not a lookalike

### 1. Infer reachable scenarios from code and consumers
- Pick a bounded component or tightly coupled group. Read props, slots, data branches, query/provider dependencies, and real call sites; keep only reachable axes (no Cartesian product of fictional states).

| Axis | Use when | Valuable cases |
| --- | --- | --- |
| Text length | External/user/localized text is rendered | Empty, typical, long sentence, unbroken URL/name |
| Text shape | Supported content can contain it | Diacritics, emoji/graphemes, RTL and mixed direction |
| Quantity | The component repeats items | Zero, one, typical count, realistic upper bound, overflow threshold |
| Container | Its parent can constrain it | Narrow width, squeezed flex/grid sibling, wide layout |
| State | The branch exists | Pending, error, disabled, partial data, permissions, retry |
| Environment | The product supports the mode | Actual theme, zoom/text scale, reduced motion, supported input mode |

- Take each rendered field's upper bound from its schema, validation rule or API contract; a field with no limit, or client and server limits that disagree, is a finding. Decide per field whether it wraps, truncates or clamps, keep numbers and amounts whole, and carry the worst-case data into a test fixture before the harness is cleaned up.
- Include realistic multi-axis combinations (e.g., "long localized label + narrow container + error message") and explain consequential omitted axes. Adopt an **adversarial real-user posture**: stress components with real-world edge data (`Aleksandra Wisniewska-Kowalczyk`, long compound corporate emails, `Jo`, `1,284` members) rather than polite `"Jane Doe / 12 items"` placeholders. Add the values that break logic rather than layout. These include a status the client does not know, a missing optional field, an id beyond JavaScript's safe integers, a date with no time that shifts a day by timezone, two rows with the same name, exactly one full page of rows, and text holding `&amp;` or a script tag. For images, use one that fails to load, one very wide, one very tall, and a dark transparent logo on the dark theme. For figures, use a negative, a zero total behind a percentage, and a value past 100%. Open a saved record, save it unchanged and confirm nothing altered. Drive slow, never-ending, 401 and 500 responses through request interception with the clock pinned. A fixed icon with a code-owned label does not need prose-length stress tests.

### 2. Build a truthful specimen harness
- Import the real component into an authorized scratch route or existing story harness, keeping real app fonts, tokens, styles, and providers; add only labels, fixture controls, and scenario container widths. For data stress tests, wire a neutral dev-only **Demo data / Worst case** segmented switch (plus `Empty / One / 1,000 rows` where relevant) persisted in a URL parameter (`?data=worst`) with instant switching and no content animation. Never rebuild or secretly restyle the component. Inject fixtures via existing props/query/provider seams without production data or live mutations.
- Hold loading, error, and partial states deterministically, and confirm fixtures actually reach the rendered branch across server/client boundaries, caches, and providers (an empty specimen from broken injection is a harness bug, not a component defect). Do not blanket-convert components to client code.
- Fixed container widths test container behavior, not viewport media queries; check actual viewport changes separately when breakpoints matter (real container width, `320px`, widest layout, `200%` browser zoom, dark mode, and `dir="rtl"` where supported). Toggle real supported themes/preferences rather than redeclaring approximate tokens. Test real focus, hover, touch, and keyboard interaction, not painted imitations.
- **Common stress-test failure signatures:** squished avatar/icon → missing `flex-shrink: 0`; overflowing flex/grid text → missing `min-width: 0` / `minmax(0, 1fr)`; unbreakable email/URL overflow → `overflow-wrap: anywhere` (avoid `word-break: break-all` on headings); wrapped badge → `white-space: nowrap; flex-shrink: 0`; adrift avatar on wrapped rows → `align-items: flex-start`; broken emoji/suffix initials → grapheme clusters (`Intl.Segmenter`) instead of `.split(' ')[0][0]`.

### 3. Observe, label, and repair within scope
- Inspect every scenario and report concrete observed breaks ("The 60-character identifier pushes the trailing action outside the 320px container", not "spacing feels tight"). Separate predicted risks, observed failures, and taste preferences, recording scenario, state/width, source/build, evidence location, and repair owner/next action. Fix each break in the component you are working on and rerun it. On a clean run, state which scenarios survived; never invent flaws.
- Stop at findings if inspection-only. If fixes are authorized, repair the actual component, re-render failed and neighboring scenarios, and verify the real host journey (the harness does not replace integration or accessibility tests). Without a usable runtime, deliver the artifact and scenario list as unverified, and never present source predictions as observed results.

## Preserve the decision and leave the product clean

- Before promotion, record the question, candidates/scenarios, finding, selected direction, rejected tradeoffs worth remembering, and verification limits. Keep requested evidence available; never silently delete the only review artifact or auto-commit/publish/post to an issue just because a source workflow suggests it. Keep the prototype itself out of the main line (a throwaway branch or scratch folder) and point to it from the decision record, so the evidence stays re-runnable while main keeps only the chosen idea. For a logic prototype, lift the validated pure module into the real code and leave the demo shell behind.
- Promote only the selected idea, adding production error handling, ownership, tests, accessibility, and integration checks.
- Clean up owned temporary code afterward: search for selector parameters, fixture imports, scratch routes, and experiment names so a dev-only picker never ships in a bundle. When the user says to clean up, variants they rejected and lab copies already integrated elsewhere are cleanup targets; ask only about unique work nobody has rejected. If the user has not chosen yet, report the decision needed and keep the prototype cleanly separated.
