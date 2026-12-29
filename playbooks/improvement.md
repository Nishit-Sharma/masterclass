# Improve a project without losing the boundary

## Separate coverage from authority

Choose depth independently from actions:

- **Focused:** an explicit symptom, component, document, or journey. Inspect that target and relevant dependencies; no catalog sweep.
- **Broad:** map the project once, then select applicable concerns by value and risk. One owner per coherent concern may use several complementary methods.
- **Exhaustive:** only when explicitly requested. Freeze the actual available catalog/scope, preserve identity/duplicate rules, independently assess each selected method, and reconcile every row and candidate before claiming exhaustive completion. Missing dispatch/results stay pending.

Choose **assess**, **plan**, or **implement** from the user's actual request and authority. A plain "make it better" or "make it look better" about work made in this conversation is a request to implement. Any other ambiguous “improve” or unqualified invocation defaults to assessment while consequential write/product choices are clarified. A clear request to fix or improve a specified local artifact can authorize its routine local edits; do not ask again merely because an improvement route was chosen. A wrapper never grants new actions. When the user asks for a fresh look with a new model, read the whole project, fix what is clearly broken and small, and list the rest by value. Keep one real past task with its result, plus a list of what a model failed at, [where durable facts live](checkpoints.md#where-durable-facts-live). Run both on each new model to see what changed.

Briefly state coverage, exclusions, effort/round/helper limits, and reserve for integration/proof before expensive fan-out. Do not invent quota. Required proof that cannot fit becomes a checkpoint, not a lower bar. Scope breadth does not override source invocation policies or authorize publication/installation.

## Map, assess, and attribute

Inspect purpose, affected flows, current behavior, dirty state, constraints, baseline failures, and existing checks. Select methods by actual need; overlapping sources do not require overlapping workers. Assign stable concern IDs and one owner per coherent concern, with disjoint writes if parallel. For a project grown messy through many agent sessions, run [back to the point](codebase-sweeps.md#back-to-the-point).

Write each plan for the weakest worker that may run it, with no memory of the audit. Give the commit it was written against, the code it changes quoted, the steps in order with a check after each, what is out of scope, and when to stop and ask. Before starting a plan later, compare it with the current code and mark it ready, out of date or no longer needed. When a strong model is available only for a short time, spend it on the audit and the plans.

Select from actual project surfaces rather than treating “improvement” as a synonym for visual polish or code cleanup. For deep audits, pair an **asymmetric split** when available: use the strongest reasoning pass to diagnose hotspots and produce concrete, self-contained remediation plans, then execute bounded slices with faster workers under verification. Scan explicitly for structural **codebase slop indicators**: implicit coupling, layer-first folders that scatter cohesive features, duplication, representable illegal states, god files, shotgun surgery, layering violations, pass-through wrappers, and validation/errors pushed away from boundaries. When reworking an internal change, apply a **zero-tech-debt day-one check**: search for real callers, including config, entry points, build scripts, dynamic loading and anything outside users install or import, before keeping compatibility shims, and delete zero-caller modes, wrappers, aliases, or fallbacks cleanly as if the intended UX and architecture existed from day one (while strictly preserving genuine public/external compatibility contracts):

| Evidence in scope | Useful concern and first probe |
| --- | --- |
| Broken or confusing primary journey | Reproduce the user path; distinguish product behavior, copy, interaction, and integration causes. |
| Recurring fixes across files or tangled state | Trace ownership and transitions; test one proposed boundary against a real change. |
| Weak or misleading green checks | Identify the contract and introduce a credible wrong behavior on an isolated copy. |
| Slow app or expensive feedback loop | Measure the user wait or CI phases before selecting an optimization. |
| Auth, persistence, migration, or external effects | Map affected trust/data boundaries and recovery requirements; use applicable security or platform methods. |
| A command-line tool, script or API that agents use | Before changing it, [try one real task through its documented interface](retrospective.md#evidence-led-retrospective) and count the extra calls recovery takes. |
| Documentation, teaching, or agent instructions | Check audience task, source coverage, worked examples, navigation and observable completion. More prohibitions alone are not better guidance. |
| Opportunity rather than a defect | Look for it in repository evidence such as unfinished intent (stubs, half-wired flags, open TODOs), behavior the docs promise and the code lacks, lopsided surfaces (create without delete, export without import), and the capability existing pieces make cheap next. Explain who benefits, what changes, and the cheapest useful probe. Keep speculative features separate from repairs. |

Inspect live source identity and invocation policy before using an installed method. A name match is not enough: aliases can point to stale or different bodies. Read relevant supporting references, not only an entrypoint's description. For a broad pass, reuse one project map, then investigate chosen concerns in depth; unrelated categories need no filler findings. Treat scanner and linter output as evidence to triage. Confirm each item at its line, rank it by how often that code runs and who reaches it rather than by the rule's own severity, and respect deliberate suppressions and documented tradeoffs. Then look for what the tool cannot see, such as a missing error boundary, unstable shared state or an absent loading state.

Record observed surfaces and evidence, findings/causes, clear areas, and limits. Keep candidate IDs and source/method attribution even after merging duplicate findings. A candidate states value, affected surfaces, behavior to preserve, risk, effort, dependencies, acceptance/regression checks, and why it is ready now. Zero findings needs evidence; a missing report is not zero.

Every candidate receives one disposition: accepted into a named work package, merged into another, deferred with a concrete reason, or rejected with a reason. Do not lose attribution when grouping structural root causes. A useful focused report can hold all accounting in a few paragraphs; exhaustive work requires durable exact identities and terminal records. An unavailable source is not an executed method.

### Reconcile causes, not just lists

Keep one authoritative assessment per concern or selected-method ID. A retry gets a distinct attempt ID; do not overwrite evidence or count both attempts as independent coverage. A report must say what it inspected and why zero findings is credible. Distinguish `not applicable` (no relevant surface) from `blocked` (a relevant surface could not be assessed) and `pending` (work has not finished).

Example: a UX assessment finds that retry loses the draft, and a state assessment finds that failure clears the editor state. Preserve `UX::C1` and `STATE::C2`, but combine them into one draft-retention package if the same state transition causes both. A slow request found during the same journey remains a separate candidate unless there is evidence of the same cause. Before synthesis, verify that each unique source candidate appears in exactly one disposition and each accepted package names all contributing candidates.

Prioritize using explicit reasons rather than an unexplained numeric score: severity and reach of the observed problem; confidence in the cause; value to the primary task; dependency readiness; reversibility; implementation plus verification cost. A quick cosmetic win does not outrank an evidenced data-loss bug merely because it is easy. Conversely, a broad redesign with unclear value should not delay a small primary-flow repair.

### Extra accounting only for explicit exhaustive coverage

1. Freeze the available catalog and declared scope before dispatch: stable ID, canonical source, version/digest where available, invocation eligibility, selected/excluded decision and evidence-based reason. A duplicate exclusion needs matching content or immutable package identity, not just a shared name.
2. Have a fresh mapper establish the project baseline and a separate auditor reconcile catalog/selection identities. Preserve `catalog total = selected + excluded`. A selected entry remains selected; later evidence can make its assessment not applicable or blocked, not retroactively erase it.
3. Assign a fresh independent assessment per selected method, even where methods overlap. Queue within real concurrency/budget limits. Do not let workers recursively run the whole catalog. If the host cannot support the required independence, disclose the gap and leave those IDs pending.
4. Validate that every selected ID has one authoritative terminal report, the promised assessment phases actually ran, and candidate counts match report contents. Missing, undispatched or running reports are not blocked reports or zero findings.
5. Only after that barrier synthesize the complete portfolio. Reconcile unique candidate IDs and all dispositions. A separate validator/synthesizer should challenge coverage without inventing or repairing a missing worker assessment. Partial verified findings may be shared earlier, labeled partial.

These records prove accounting, not the correctness of each judgment. Source evidence and integrated verification are still required. Focused and broad work do not inherit this per-method worker structure.

## Select and implement a bounded tranche

Assessment returns findings; planning returns an executable portfolio and stops. Implementation selects a small, reviewable, dependency-ready tranche that fits the grant and verification budget. Ready-now is eligibility, not a command to implement all ideas. Ask about unresolved consequential product choices or missing authority, not every reversible edit already requested.

Each selected package has an owner, surfaces, contributing candidates, preservation constraints, dependencies, checks, and rollback boundary. Preserve user edits and baseline evidence. Prioritize broken primary flows, integrity/safety, missing verification, then quality and features. Defer unsafe overlaps, incompatible proposals, unsupported dependencies, or work beyond scope with reasons. Serialize dependent edits; use [engineering](engineering.md), [frontend](frontend.md), or [writing](writing.md) for the package's surface.

Make package acceptance executable. “Improve reliability” is not enough; “a transient save failure leaves the typed draft intact, retry creates one saved item, and reopening shows the saved content” names the behavior to prove. Put prerequisites ahead of dependent improvements. If two proposals both change the save lifecycle, resolve the design under one owner rather than merging independently plausible patches afterward.

Record each package's tranche decision as selected, deferred with a reason, rejected with a reason, or planned-only because implementation was not requested. Selected work finishes implemented-and-verified, reverted, or blocked with evidence; unfinished work remains pending. Non-selected work gets no fabricated execution status. The portfolio is useful even when only one package is implemented.

Verify the integrated final tranche, not just each worker's output. Check affected trust/persistence/state boundaries and downstream consumers; rerun affected evidence after later changes. Keep pre-existing failures distinct. Return the complete scoped portfolio, implemented outcome, meaningful deferrals, and proof.

Within the requested scope, set a stretch target yourself wherever a concern has a known limit (the hardware floor, the least code that keeps every suite green, one test per fixed bug, every implicit invariant), and take one the user brings. Each carries its own proof gate: "10x faster" needs a benchmark plus a correctness floor; "delete half the code" needs unchanged suites still green; "every past bug" becomes one regression or property test per fixed bug; "find implicit invariants" ends in a proof or a minimized counterexample. In assess or plan mode, propose the target beside the modest option and let the user pick. When [best possible](best-possible.md) is on, set the target, stop and report by it; otherwise stop at Done.

## Completion truth

- **Complete for declared scope:** required assessments/accounting reconcile and selected changes pass their required checks. This does not certify the entire project.
- **Completed with limitations:** accounting is complete but an evidenced blocker, reverted package, unavailable required proof, or unchanged baseline failure limits the outcome. Name the consequence; never call it fully verified.
- **Incomplete:** any required assessment, disposition, selected work, or proof is missing or still pending. Record exact remaining IDs and next steps, with a resumable checkpoint.

For an exhaustive request, a budget-limited sample remains incomplete, not “complete with limitations.” Stop at the agreed tranche boundary instead of speculating into endless improvement, unless [best possible](best-possible.md) is on, which sets its own stop.
