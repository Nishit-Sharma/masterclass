# Reproducible scenario evaluation

Use this protocol when claiming a workflow revision improves behavior. It does not require an evaluation for every ordinary task. Copy [the record template](evaluation-record-template.json) into a task-owned evidence directory outside the distributed skill. Null values mean unknown or not recorded, never a passing result.

Before execution, freeze the compared packages and record a manifest of relative paths and SHA-256 bytes for each. Preserve the full raw task input and supplied artifacts, actual host/model identity where observable, available capabilities, evaluator independence, and a run ID/time. Never infer model identity from a requested name. Hash the input artifacts and retain their bytes privately when permitted.

Give the evaluator only the package and raw task inputs. Keep expected results and scoring criteria separate until its output is frozen. Preserve the complete output, actual tool actions, references actually loaded, and observed results, each with an evidence pointer and hash. A statement of intended actions is not an action trace. Distinguish unavailable tracing from an empty trace.

Score afterward against predeclared observable criteria; record concrete omissions, overreach, correctness and scope behavior. Preserve failures and inconclusive cases. For before/after comparisons use the same inputs and comparable capabilities, report repetitions and variability, and do not invent a baseline failure. A small scenario sample cannot establish causal attribution or model-wide reliability.

After edits, identify which prior observations became stale and rerun affected scenarios. A static script pass is not a rendered artifact or end-user journey. Leave runtime, visual, assistive-technology and human-learning claims open unless actually observed.

Keep raw transcripts and private inputs outside the portable package. A shareable summary can contain redacted task descriptions, package hashes, criteria, outcomes and coverage limits only when sharing is authorized. Preserve full private evidence locally rather than replacing it with the sanitized summary.

## Earlier evaluations

None are published here. The files in this folder describe tests; they hold no results, so nothing in this package shows that the skill makes an agent better. Claim that only with a run recorded this way.
