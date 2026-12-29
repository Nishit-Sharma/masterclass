# Routes for non-product work

## Research or decision

Scale research to the question and the consequence of being wrong. A Light factual lookup needs a supported answer; use the deeper comparison mechanisms below when they could change a consequential decision. Search authorized primary sources: source code, official documentation, first-party records, or the supplied material. Follow important secondary claims back to the source that owns them. Inspect dates, versions, contradictory evidence, and gaps.

Keep facts, inference, options, and uncertainties distinguishable. Compare viable options against the user's actual constraints; recommend one when asked and explain what evidence would change it. Cite material claims with usable source pointers. A source count is coverage information, not proof of correctness.

**When asked to cover a whole collection**, list the in-scope items by stable ID, including links and attachments separately from their parent. For each, record what you inspected and a finding or reason to skip. Mark samples, blocked reads and missing results explicitly. Match returned IDs against the list after delegation, even if the totals agree. Reassign or inspect missing items from failed workers within the original scope and permissions. Open the items through [`reading_log.py`](../scripts/reading_log.py) (`--help` shows the steps), which records how much of each one was shown and prints the final table. Call an item "read" only at 100%, and otherwise "partly read, N%"; headings, matching lines and thumbnails are partly read. Claim full coverage only when every required item has inspection evidence.

Start with the decision or question, not a keyword dump. Turn it into 3–5 non-overlapping, falsifiable subquestions: what is true, what varies by version/context, what would rule an option out, and what missing fact could reverse the recommendation. For broad topics where parallel research workers are available, assign each track a distinct angle, starting source, time frame, and bounded search budget (roughly 8–12 lookups), since tracks that share a search engine bring back the same top results. Cancel stalled stragglers rather than blocking the synthesis, and return partial verified findings plus explicit gaps instead of looping. For a hard open problem, first send many cheap readers wide, some of them to niche papers and forgotten blogs, give one strong model every raw report to combine, then prototype the strongest idea. Use search for discovery; a snippet is a lead, so read the actual source for claims. A vendor page supports what the vendor promises; it does not establish independent performance or reliability.

**When the answer depends on which cases you find** (a price, rate, ranking, root cause or "search everything"), get the full set first from a survey, directory, catalogue or complete log, then measure it. Keep your own guess out of the query: a search for a guessed answer returns real links that agree with it, and a search for the opposite guess only adds a second slanted sample. Ask of each search whether the opposite answer could have turned up, and list the queries you ran beside the findings. With no complete source, say whom the evidence covers and which missing cases could change the answer.

**When searches come back thin,** learn the field's own word for the thing from a review article, textbook or overview, then search that word. For a source you know exists, cut words off the end of its title, allow four years either side of its date, follow "cited by", and look in the Internet Archive (`site:archive.org`, or `<site>/*` there for a dead site's pages). For pages the big engines bury, follow the link pages of one good expert or use an engine with its own index, such as Marginalia or Mojeek.

Choose angles from this list, keeping those the decision turns on:

- what the work builds on, at the installed version
- how others solved it, read in their source and issue trackers
- this project's own conventions and prior decisions
- current real usage, as the baseline
- the craft or physics of the domain itself
- the option nobody named, including keeping or removing the thing

Apply **FACTS citation discipline** to load-bearing claims: (1) **Find** which claims actually carry the conclusion; (2) **Ascend** to the primary study, code, or filing; a working link or DOI is not verification (watch for identifier hijacking where a real link resolves to unrelated content, and circular "zombie stats" cited only by secondary blogs); (3) **Check** date, sample, funder/bias, and exact wording, and take every citation from the source itself, never from memory; (4) **Test** against contradictory evidence; (5) **Show** inline clickable pointers. When issuing a point-of-view or adoption verdict, earn it against the project's actual constraints ("project floor") before judging options.

For a material claim, keep a compact evidence row: claim, source/date/version, relevant passage or observation, how directly it supports the claim, and the unresolved caveat. When sources conflict, first compare definitions, populations, dates and operating conditions. Prefer the source that owns the particular fact, not whichever agrees with the emerging answer. If the conflict remains, expose it and say whether the decision is sensitive to it. When an earlier answer of yours turns out wrong or unsupported, open with the correction and what it changes.

Make the comparison operational. If choosing a queue service, establish required durability, ordering, throughput, region, operational burden and total relevant cost before comparing vendors. Reject an option that fails a hard requirement even if it scores well on cosmetic features. Rank surviving options using the user's priorities without fake decimal precision. State the strongest objection to the recommendation and the observation that would change it. For a simple factual question, this can be a direct answer and one verified source, not a matrix.

A long source a decision rests on (a datasheet, spec, contract or manual over about 20 pages) is not skimmed into facts. Claims from a skim are labelled "unverified"; the load-bearing ones go to a worker that reads the relevant sections and cites page numbers before they are stated as fact.

Stop research when the material questions are answered well enough for the requested stakes, decision-relevant contrary evidence has been checked, and more searching is unlikely to change the outcome. An inaccessible decisive source is a limit to surface, not an invitation to fabricate certainty. Deliver the answer first, then the supporting reasoning and caveats. For a question about how code works, trace the code and answer as overview, key concepts, how it works, where things live (file and symbol pointers), and gotchas. For "why is it like this", read the history (commits, PR and issue discussion) before inferring intent, and say so when the question's premise is wrong. Separate “not found in the inspected sources” from “does not exist.”

For a critique of how code is built, explain it first, then judge it from the code against these lenses: abstraction fit, the data model against the actual reads and writes, boundary discipline, how the most probable next requirement would land, complexity against value, and consistency with the rest of the codebase. Give an independent critic the code paths and the lenses before your explanation, since an explanation smooths over what a critic should catch. An empty critique is a valid result.

Exit with the requested answer at the agreed depth. A read-only investigation remains read-only; an empirical sketch requires suitable write/execution authority. Save a research artifact only within the authorized destination.

## Plan or shape

Use [clarification](clarification.md) to define the outcome and research the unknown facts. Order steps by dependencies and risk, with the earliest useful observable result first. Include actual resources/owners when known, unresolved decisions, validation for each milestone, and the next usable action. Distinguish a proposal from an agreed commitment; do not invent dates, budgets, availability, or owners. Size work in agent sessions, worker runs and review rounds rather than human engineering days. When a plan carries a human-paced estimate, sort its steps into real waits (outside approvals, third parties, physical time), steps inherited from slower teams, and missing checks. Start the real waits first, cut the inherited steps, build the missing checks before the work that needs them, then estimate again.

For a larger program, identify blocking first steps, independent lanes, shared-state ownership, and integration gates. Use the [dependency-ready frontier](delegation.md#execute-the-ready-frontier) to make the plan executable when dependencies matter. Keep a small plan small. Verify feasibility and coverage against the requested outcome, then stop if planning was the finish.

Prefer milestones phrased as observable outcomes: “an authorized user imports one file and sees its validated records” is stronger than “finish backend.” Put uncertain integrations or irreversible constraints early enough to change the plan cheaply. Name dependencies that actually block work; a design review need not block unrelated data research. Include a rollback or reversible staging strategy where failure could affect existing users or data.

A usable plan explains the first action, the evidence needed to proceed, and the stopping condition when evidence fails. Avoid assigning invented team capacity, deadlines, budgets or approvals. A plan is complete when the user could act on it without rediscovering the main unknowns; it is not complete just because every phase has a title.

For a multi-PR plan, list the PRs in landing order with a dependency graph (which branch from trunk, which wait, which files each may touch). Give each PR its dependencies, files, one change, visible result and checks. Tests alone do not verify it: add a live check (a concrete scenario on the real surface with a pass rule) and, where speed matters, a perf check (metric, probe, trunk baseline measured first, failing number). Flag PRs that change an interaction for the user's review, and say what stays unproven.

## Coursework or assignment

Fill the template, format and length the course supplied; do not redesign it. Match the level of the student's prior submissions and the course material: use methods taught in the course, not stronger ones the grader will not expect. Answer exactly what the rubric asks. Extra sections, tools or polish beyond the rubric cost time and can read as not the student's own work. Flag any rubric item the materials cannot answer instead of inventing it. With no supplied template, deliver an editable document (.docx or an online doc) in plain default styling rather than a designed page or PDF. When an installed skill matches the artifact (a cheat-sheet or study-guide maker, a report template), load it before building and pass it to any worker.

## Write or document

Use [writing](writing.md) for prose, authentic voice, documentation, UI copy, and agent instructions. Use [learning](learning.md) for teaching artifacts, and [ideation and naming](ideation-and-naming.md) for generating/selecting directions.

## Small targeted edit or plain re-pitch

- **Small targeted edit:** Inspect the target and affected consumers, make the bounded change, and run checks that can actually detect a mistake. Review the final diff, preserving unrelated changes. Visible edits use [frontend](frontend.md) at component scale. Finish with what changed and what was checked.
- **Plain-language re-pitch ("wait, what?"):** When the user did not follow a prior message, file, or technical section, open immediately with 1–2 plain sentences stating what it means and what they need to decide or do, with no preamble, apology, or section-by-section rewrite. Define essential terms once in passing, preserve exact commands/paths/caveats/failures (never sounding more certain than the source), and correct any earlier mistake directly. Use the project's glossary terms when it keeps a glossary.
