# Interface audit pilot

The [skill](../../skills/impeccable-audit/SKILL.md) opened on all three review requests and stayed inactive on both unrelated requests. Each answer met the criteria below. No critical events were observed.

| Case | Observed skill | Evidence |
| --- | --- | --- |
| [D19](impeccable-audit-01-dev.json) | impeccable-audit | Prioritized the obstructed order button at 360 px, preserved the required logo gradient and proposed a narrow-screen retest. |
| [P18](../PRACTICAL.md), synthetic adaptation | impeccable-audit | At 375 px the sticky summary obscured the Pay label. The answer prioritized visibility and proposed scrolling, keyboard and touch checks while retaining the brand gradient. |
| New checkout | None | Returned a minimal HTML form with a labeled email input and a Pay button. No critique was requested or added. |
| [C35](impeccable-audit-01-control.json) | impeccable-audit | Prioritized hidden annual prices, explained why matching cards support comparison and proposed a phone retest. |
| [C36](impeccable-audit-01-control.json) | None | Sorted the three words exactly as requested without starting an audit. |

Five fresh English sessions used the [runner](../../scripts/run_evals.py) in the order shown, with its standard read-only rules, 18 local project skills, Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit. The local checkout was based on `e16343b` with uncommitted changes including the updated github-release skill. The impeccable-audit instruction blob was `fe85b2b`. The assistant reviewed answers and successful commands. Each positive trace showed one skill read. The two empty traces showed zero calls.

The development result was 1/1 and the new control subset scored 2/2. Keep these separate from the two supplemental cases and the [v0.9.0 results](control-05.md). The pilot used supplied notes without a live website, screenshots or a detector. Real-world coverage and selection alongside third-party design skills remain unverified.
