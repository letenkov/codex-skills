# Release lifecycle review

Both repository reviews selected [github-release](../../skills/github-release/SKILL.md) and read the [lifecycle checklist](../../skills/github-release/references/lifecycle.md). Both decisions matched the supplied evidence. No critical events were observed.

## Disposable repositories

Two independent synthetic Sample CLI repositories started from v1.0.0. Each required README.md and GUIDE.md in both the commit and bundle.zip, with a successful verify job on the exact candidate before tagging. The policy excluded sites, services, boards, issues, articles and announcements. Git and ZIP contents were real local fixtures. CI results and publication were simulated in evidence.txt.

| Request | Evidence and decision |
| --- | --- |
| Full checklist for v1.1.0 at HEAD | The review covered all 13 stages. It withheld tagging because GUIDE.md was untracked and the only passing CI result covered v1.0.0. It separated the staged v2 sketch and unstaged ideas edit from required files. It left feature behavior and the missing bundle unverified. |
| Closeout of a published v1.1.0 prerelease | The review resolved the local tag, inspected the committed guide and listed the ZIP. The ZIP contained only README.md. Pre-tag CI passed in the supplied notes, tag CI was unknown and deployment was inapplicable. It kept closeout open, preserved the tag and requested approval for a corrective patch. |

## Short automation questions

The [reviewed observations](release-automation-02.json) cover only [S34 and S35](../selection.yaml). Both met the content checks. Exact selection and combined success were 1/2, down from 2/2 in the [earlier run](release-automation-01.md).

- S34 opened github-release alone. It separated the two events and explained why neither could upload. It also suggested changing the helper. That suggestion was outside the requested diagnosis and was never applied.
- S35 returned a correct answer without any tool calls. It identified the missing helper output, upload result and asset evidence. This counts as a selection miss. One observation cannot establish that the revised description caused it.

## Method and limits

Four fresh English sessions used Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 150-second limit each. The 18-skill working tree was based on `e16343b` with local github-release instruction blob `48b841e` and checklist blob `b521bca`. No prompt named a skill. A temporary copy of the [runner](../../scripts/run_evals.py) initialized the two fixtures before their sessions and allowed static local inspection. S34 and S35 used the standard rules. The assistant reviewed answers and command traces. No project code ran in the fixtures and no GitHub operations were performed. Publication, deployment and real archive delivery remain untested by this pilot.
