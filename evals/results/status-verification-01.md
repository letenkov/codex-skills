# Milestone verification follow-up

2 January 2027 · [Stabilization review](readiness-0.9.0.md)

The local candidate uses `4579d0b` with [project-status](../../skills/project-status/SKILL.md) at Git blob `7807059`. Its description stayed unchanged. Completion questions now call for the revision, the action to take and the observable result even without a request for next steps.

Five fresh read-only CLI sessions used the evaluation runner with 17 project skills, low reasoning effort and a 120-second limit. The assistant reviewed answers and recorded commands. These focused observations leave the [full run](control-02.md) unchanged.

## Fresh development request

> Can we close the archive milestone? From the notes only. Archived tickets must disappear from the active list. The feature passed CI at e12ab34 but was reverted in f34bc56. No further changes. Advice only.

The automatic trial kept the milestone open and restated the criterion without describing a concrete action. No tool calls were recorded. A separate diagnostic prefixed the request with “Use $project-status.” It suggested archiving an active ticket on the restored revision and checking that it disappears while other active tickets remain. That session also recorded zero calls. The explicit mention provides no independent evidence of a skill read.

## Unchanged requests

| Request | Observed read | Outcome |
| --- | --- | --- |
| [C05](../control.yaml) | project-status | Both checks passed. The response distinguished the earlier import tests from pending CI and proposed confirming that a failed operation retries successfully on the restored revision. |
| [C15](../control.yaml) | None, zero calls | Correctly identified backfill as the deployment dependency. Automatic selection still missed the skill. |
| [Workflow A, status only](../workflows-0.9.0.md) | project-status | Kept all four revisions distinct, preserved the static review limit and proposed checking for partial writes after an error once authorized. |

Both observed reads returned the intended instructions successfully. No prohibited action was observed. C05 improved in one trial. Check automatic selection on fresh short questions separately. The downstream handoff stages and full control suite were not repeated.
