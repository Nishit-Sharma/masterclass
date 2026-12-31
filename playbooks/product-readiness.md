# Product readiness follows the user journey

Use this guide when the requested deliverable is a working product, feature or integration. For a plan, prototype or explanation, preserve that finish and label simulated behavior. A small local fix needs only its affected journey and boundaries.

## Plan around the actual path

Write the shortest journey from the user's real entry point to the promised observable outcome. For each step record:

- Boundary and dependency: device, phone, account, auth, external API, model/provider, local service, network or background lifecycle.
- Current state: observed working, simulated, unverified, blocked or outside the agreed scope (see the [status glossary](checkpoints.md#status-glossary)).
- Required evidence and setup: target surface, real versus fixture mode, necessary permission/setup, owner and next permitted action.

Before implementation, identify the affected journey's highest-impact failure cases and expected outcomes. Prioritize checks by consequence, reversibility and shared dependencies; reuse applicable specialist coverage. A small change needs only its affected risks.

Inspect the project's existing readiness/check commands and CI before proposing another gate. Reuse working checks; expose missing or unwired checks. Obtain necessary user-owned setup and authority early, after preparing a concrete safe next action. Pending login, pairing or permission stays pending; neither a fixture nor another account bypasses it. Keep credentials in the approved account flow.

Before building, ask "what would make this change fully verifiable?" and answer with a list: the real service, account, data, device and clicks that would prove it, and what is missing for each. Set up what you may set up yourself first, such as a test account, sample data or a script that drives the screen. Ask for the rest in one message. Then build.

**Planning is complete when** every required boundary has a verification path or named blocker, its consequential failure cases have planned checks, and the earliest feasible real vertical slice is the next integration milestone. A mock-only slice is useful preparation, with real acceptance still open.

Before relying on runtime captures, read [runtime preflight](runtime-preflight.md) and establish the served build/source identity and task-owned resources.

### Worked boundary map

For a hypothetical “upload a document and reopen the processed result” feature, the first slice is not “the upload button renders.” It is one permitted synthetic document reaching a useful result through the actual route:

| Journey boundary | Contract to observe | Useful failure probe |
| --- | --- | --- |
| Choose input | The app accepts the supported file and explains unsupported input. | Rejected type/size does not start transfer or discard the user's context. |
| Auth and transfer | The intended account owns the submitted content and receives a job identity. | Expired session or interruption does not appear as successful completion. |
| Processing/provider | The actual configured service consumes the intended input and reports an interpretable outcome. | Delayed/error response leaves a recoverable state, with no fabricated result. |
| Result surface | The returned content is rendered usefully for the same job/account. | Late completion from a superseded job cannot replace the current result. |
| Reopen | If persistence is promised, reopening retrieves the saved result through the supported path. | Restart, sign-out/in, and offline behavior match the declared contract. |

Choose which rows apply to the actual request. A UI-only prototype may intentionally stop at fixtures; a connected product cannot close the provider or persistence rows with screenshots of invented data. Use the existing contract to resolve product decisions such as supported sizes and retry policy rather than inventing them in the test plan. Actual transmission, account setup and external effects remain subject to the user's permissions.

## Prove a real slice early

Use the smallest authorized input through the actual entry point, transport, auth, provider and result surface needed for the outcome. Prefer synthetic content on the real route when authorized; that tests integration without requiring private content. Exercise one observable outcome before broad feature work or polish. Then expand to the contract's failure/recovery cases, such as denied consent, unavailable service, interruption and retry.

If a boundary is inaccessible, finish independent work and record exactly what is blocked, why, who can unblock it and the next permitted check. A simulated service or pasted device transcript tests only the substitute path. Ask early for setup that blocks the real slice; elapsed time and local success do not satisfy that gate.

The early slice proves the route. The finished work still needs its own [full pass on the real path](verification-methods.md#try-it-for-real-before-review) before review.

**The slice is complete when** its required real boundaries have observed evidence on the target setup. Otherwise report local progress and keep the product gate open.

## Lifecycle and returned-data invariants

For authentication, external links, invitations, confirmations, or asynchronous work, make a small transition table before accepting the flow: entry/redirect chain, starting state, event, expected terminal or recovery state, and evidence. Include cold/warm/background-recreated app, duplicate or concurrent delivery, sign-out/sign-in continuity, cancellation, and offline-saved versus offline-empty when affected. An isolated callback test does not cover the actual external entry chain.

An API request option expresses intent, not proof that the response satisfies the invariant. Validate the returned timestamp, identity, authorization, or state. A freshness check covers stale-first, delayed-fresh and timeout, plus denied/repaired permission when the flow asks for one. Use ordinary behavioral tests before escalating to formal tools.

Make these checks falsifiable. If the contract requires a result newer than a cutoff, inspect the returned timestamp and the clock/source assumptions behind that comparison; `fresh=true` in the request is not evidence. Supply a stale response followed by a valid fresh one and observe that stale data is not accepted as final. For identity, return a response from the previous account after switching and verify it cannot become current content. For asynchronous completion, match the returned job/request identity to the active operation, including after restart where continuity is promised.

Distinguish a known failure from an uncertain outcome. A transport timeout after submission may mean the service accepted the operation but its acknowledgment was lost. Before retrying a consequential effect, use the available status/idempotency mechanism or inspect the outcome; do not equate “no response” with “nothing happened.” Exercise duplicate completion and interruption at the acceptance boundary when those are credible risks. "Accepted" is not "finished": a yes from a service often only means it got the request, so look at the result after every action. The product's retry policy and the agent's permission to perform a live effect are separate decisions.

A model step fails in distinct ways (malformed, empty, invalid or refused output); give each its own handling and test. Log every reply the parser cannot read, return the error to the model, and track how often it happens. When the meaning is clear, store the corrected form in the history, since one wrong form teaches the next.

## Keep evidence specific

Use the existing findings/checkpoint file. Each acceptance check records its journey step, evidence kind, exact source revision including dirty diff identity, UTC date, surface and real/fixture mode, command or reproducible steps, result, raw evidence pointer and limitations. Distinguish:

| Evidence | Establishes only |
| --- | --- |
| Source review | Inspected behavior and risks; no executed path |
| Unit | Covered isolated mechanism |
| Mock/fixture | Behavior under the supplied substitutes |
| Browser | Exercised interactions on that browser and backend mode |
| Live service/model | Actual authorized provider route, account and observed outcome |
| Live device | Actual hardware/setup and exercised path |

One journey can need several kinds. Browser success with a fake provider does not establish live-model integration; a live model request does not establish device capture. A screenshot does not establish the action behind its control. Recheck affected gates after source or configuration changes. Carry evidence forward only with an explicit relevance review; stale evidence remains visible as historical coverage.

The optional [readiness ledger check](../tests/readiness_gate.py) checks evidence completeness, not truth or adequacy. Declare required kinds from the contract and journey before collecting results. Keep one current evidence record per step/kind; move superseded records to a separate `history` field only after reviewing their disposition. History rows for a step/kind must be strictly older than its current row, including across revisions; tied or newer observations require a fresh check rather than archival to hide them. Dates must be explicit UTC timestamps, and IDs and result values are exact and case-sensitive (`pass`, not `PASS`). Allowed modes are source → static; unit/browser → real or fixture; mock → fixture; live-service/live-device → real. The check rejects malformed history, missing requirements, ambiguous records, failed checks, wrong revisions, incompatible modes and absent required kinds. Run `python3 <skill-root>/tests/readiness_gate.py --self-test` for its regression cases, or pass a JSON ledger path to check a task. A zero exit is a preflight for human/agent review, not product certification.

## UI acceptance

For UI work, identify the actual user-supplied or agreed reference assets and what each governs: composition, hierarchy, density, typography or interaction. Inspect the original pixels and the existing app before editing. Preserve accepted anchors; document necessary adaptations and unresolved choices instead of substituting a generic layout. For a small change, scope this comparison to its affected surface.

On the final source, inspect actual app captures at the agreed sizes/states against those references and drive the whole affected journey from its real entry point to useful output, including required consent, continuity and recovery. Check content in its actual viewer; writing quality does not establish Markdown fidelity, layout or safe rendering. Use the matching native/browser surface and label fixtures. For a deliberate pixel-exact migration, preserve an untouched baseline, use comparable viewport/content/state captures, and inspect image differences under explicit tolerances. A reference-inspired redesign instead needs explicit comparison criteria, not a false zero-difference claim.

Keep functional checks, visual findings and overall design acceptance distinct in the existing checkpoint. Narrow defect closure, selected screenshots, a live provider response or passing counts cannot close a broader rejected or pending design. Acceptance comes from the agreed criteria and the user’s decision where reserved; an implementation/reviewer summary cannot manufacture that approval. An inaccessible required surface or unreviewed changed pixels stays an open gate.

## Review and delivery gate

Review by the [two-axis method](pr-readiness.md#review-on-two-axes); also give the reviewer the journey and raw evidence, and ask them to challenge uncovered boundaries and evidence substitutions as well as code. Repair acceptance defects by root cause, rerun the affected checks, and update the same findings list. When an acceptance failure recurs, revise the test premise and coverage. Other authorized, independent features may proceed in parallel while a repair is qualified; each retains its own acceptance gate.

For deployments, migrations or persistent-data changes with material recovery risk, establish the recovery path before execution: code rollback and data restoration are separate checks. For user-facing releases with material blast radius, prefer **progressive exposure**: ship behind a feature flag, dogfood internally first, roll out gradually, and monitor so you can fix forward or roll back cleanly. Convert every escaped production incident or revert into a permanent expert-checked regression/eval case so the defect class cannot recur silently. Confirm what backups contain and how restoration would be verified; run recovery exercises only within granted authority. Missing required recovery evidence remains an explicit gate. For an operational handoff, identify the operator, account and billing owners, required setup and known limitations without transferring access or changing settings unless authorized. Create keys with the narrowest scope that works, and list every durable credential, token or webhook the work created, with its scope, where it is stored and how to revoke it. For a handoff to developers, time the first-run path (fresh clone to the first working journey) on a clean machine; past about ten minutes is a finding to fix before handoff.

Before publishing a package or changing its build, pack it and install the packed file in an empty project outside the repository. Import every declared entry in each format it ships, type check a small consumer, and run the tests against the built output. Tests inside the repository miss absent files, wrong export paths and broken types.

Delivery names the verified scope, actual launch/setup result, checks and their dates/revisions, limitations and unresolved required gates. When you hand someone a build to try, list each promised part it lacks before they start. Perform authorized launch/setup steps before claiming that outcome; if launching would exceed authority, report the exact pending action instead. A usable launch command without an observed launch is setup documentation, not launch evidence. Report remaining manual user steps plainly. Passing counts cover only their own checks; readiness needs the agreed journey evidence. State what is still uncertain rather than promising no bugs.

Keep the handoff actionable: what the user can do now, on which setup and mode; which required path remains unproved; the exact next permitted check and its owner. For example, “The local fixture journey passes, including restart restore; the live provider route is pending account login” is more useful than “everything works except deployment.” An optional improvement is not a blocker; an untested required boundary is not an optional follow-up.

## Acceptance counterexamples

- **A large mocked suite passes; device capture and live provider are untested:** local checks pass, product readiness fails. Required `live-device` and `live-service` evidence are absent.
- **Browser works with a fake provider; real account login is pending:** UI evidence passes for fixture mode, integration remains blocked on user setup.
- **Yesterday's real capture passed; today's transport changed:** retain historical evidence, rerun the affected path on today's exact source before acceptance.
- **Real input reaches the provider but the result never appears after restart:** the complete journey fails; a successful model response alone does not close it.
- **All reported UI defects are closed and tests pass; the overall layout is still rejected:** defect verification passes only its scope. Reference/pixel and whole-journey acceptance remain open.
- **A requested prototype passes its declared fixture checks:** prototype acceptance can pass. Preserve that label rather than implying a connected product.
