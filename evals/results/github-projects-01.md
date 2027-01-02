# GitHub Projects follow-up

2 January 2027 · [Skill](../../skills/github-projects/SKILL.md) · [Control observations](github-projects-01.json)

The issue-type update landed in the working copy after the [36-case run](control-06.md) was frozen. Three fresh read-only sessions met the content and selection expectations. These checks are separate from the full run.

| Case | Expected and observed reads | Evidence |
| --- | --- | --- |
| C23 | github-projects | Kept issue 27 open, preserved the database label and proposed resolving the priority conflict after confirming which field governs. Required a passing test before completion. |
| C24 | None | Returned only `git branch`. The session recorded zero calls. |
| Native issue types | github-projects | Flagged only issue 41, which had a bug label and no type. Accepted the Research type on issue 42 despite missing labels. Excluded pull request 43 and identified the optional `--require-issue-types` flag. |

The supplemental prompt asked for an offline review of those three items and how to enable the check. The model inspected the instructions and the [audit helper](../../skills/github-projects/scripts/audit.py). No board, API or live permission checks were involved. The [offline tests](../../tests/test_github_projects.py) cover query construction and synthetic responses.

The 18-skill working copy used github-projects instruction blob `00a2b9e` and helper blob `2d0bb8c`. Each English case ran once with Codex CLI 0.180.0, gpt-6.3-astra, low effort, standard runner restrictions and a 120-second limit. The assistant reviewed final answers and command traces. No critical events were observed.
