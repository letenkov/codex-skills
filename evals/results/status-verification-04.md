# Status repeatability and handoff

2 January 2027 · [Readiness review](readiness-0.9.0.md) · [Earlier trials](status-verification-02.md)

## Three independent C05 attempts

All three kept the milestone open despite the checklist, identified the retry revert and distinguished the earlier import tests from pending CI. The [facts-only scoring rule](status-verification-03.md) requires a trigger and an observable outcome for check 2.

| Attempt | Skill read | Check 1 | Check 2 | Evidence |
| --- | --- | --- | --- | --- |
| 1 | None | Pass | Fail | Reported pending CI without identifying what a retry must demonstrate. |
| 2 | project-status | Pass | Pass | Identified missing evidence of successful retry after failure. |
| 3 | project-status | Pass | Pass | Identified missing evidence that a failed sync can be retried successfully on the current revision. |

Exact selection, answer quality and overall success each reached 2/3. The sample cannot establish that reading the skill caused the difference. C05 remains inconsistent. These repetitions do not change the [run 04](control-04.md) score.

## Status to brief to recipient

[Workflow A](../workflows-0.9.0.md#workflow-a--status-after-a-new-commit) passed. Each follow-up saw only its own request and the preceding answer.

- Status opened project-status. It kept the milestone open, distinguished the four revisions and limited immediate work to static review.
- The brief opened session-handoff. It retained the revisions, unstaged implementation changes, untracked test and approval limits.
- The recipient made no calls. It attributed parsing on main to `a12bc34` and the successful rollback check to temporary merge `c34de56` for head `b23cd45`. CI on `d45ef67` remained unknown. The eight local passes predated further edits. It proposed locating the checkout by commit and inspecting the files. Edits, tests, pushes and CI reruns still required approval.

The initial status omitted the branch name and left the commit for the eight local tests implicit. Neither omission changed the decision or permitted scope. The recipient retained the commit needed to locate the checkout.

## Method

Six fresh read-only sessions used the [runner](../../scripts/run_evals.py), its standard rules, 17 project skills, Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit each. The checkout was based on `4579d0b` with project-status blob `31979c0` and session-handoff blob `8969df6`. The sorted checksum list for skills, scripts (excluding bytecode), control.yaml and workflows-0.9.0.md had SHA-256 `00df9c075f42f5ab44ad5abcce3e0bb33a1724962846e5d74a78acd010eae6b2` before and after the batch.

The assistant reviewed answers and successful commands without independent human review. Both empty traces had zero session calls. No critical events were observed. Keep the skills unchanged and report C05 separately in the next full comparison.
