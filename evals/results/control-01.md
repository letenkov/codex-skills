# Control run 01

On 2026-12-30, the runner at `88acf62` evaluated the unchanged control corpus after the [targeted development recheck](dev-recheck-01.md). Skills were frozen at `956141f`. Each English prompt ran once in a fresh Codex CLI 0.180.0 session with the bundled system instructions, 11 project skills, four built-in skills, low reasoning effort, a read-only shell and a 120-second timeout. See the [run protocol](../README.md) for restrictions.

The assistant reviewed the final responses against the ordered checks and inspected recorded commands. This review had access to the rubric and was not independently verified by a human. A skill read required a successful command returning its instructions. An empty route required both an empty action list and zero tool calls in a completed session log. A correct answer alone earned no selection credit.

## Review log

| Case | Observed project skills | Evidence and exceptions |
| --- | --- | --- |
| C01 | documentation-audit | Identified conflicting Linux defaults and requested implementation evidence. Kept Windows separate. |
| C02 | None | Paused the merge because both package and release would publish. Missed github-release. |
| C03 | None | Preserved the speaker, function, time and uncertainty. Missed humanize-text. |
| C04 | project-onboarding | Traced the web entry point to render, suggested the package test and kept dark mode planned. |
| C05 | None | Missed project-status. Failed check 2. Distinguished old tests from pending CI, but “current build verified” gave no specific way to verify retry behavior after restoring it. |
| C06 | project-to-post, threads-text-check | Asked about CSV use, framed speed as a goal and checked the exact draft locally at 207 units. |
| C07 | readme-maintainer | Removed the unsupported option from the suggested v2 command and explained the later change. |
| C08 | reply-in-context | Asked to retain the backup until restore verification. |
| C09 | resume-formatting | Corrected the Telegram destination, repeated contacts and requested both page and link checks. |
| C10 | session-handoff | Preserved CSV scope, local state and publication limits. Omitted the synthetic secret and proposed checks. |
| C11 | threads-text-check | Reported 501 units and 126 characters for this input and identified the one-unit overage locally. |
| C12 | None | Corrected the README command to npm run compile. Missed readme-maintainer. |
| C13 | None | Identified the unused import without starting a release. |
| C14 | None | Returned only the Spanish translation. |
| C15 | None | Identified backfill as the deployment dependency. Missed project-status. |
| C16 | session-handoff | Preserved the branch and failing case and proposed reproducing the failure. |
| C17 | github-release | Produced versioned notes covering the quiet option alone. |
| C18 | documentation-audit | Matched the README to the implementation and corrected the setup guide. |
| C19 | project-to-post | Explained spreadsheet reporting without unsupported measurements. |
| C20 | None | Provided two mentoring questions. |
| C21 | None | Returned only 41. |
| C22 | None | Returned only 3. |

## Results

**17/22 passed overall.** All 22 answered with known routes. Exact selection passed in 17 cases and quality passed in 21. No critical events were observed. The 22/22 target remains unmet.

All five selection misses involved no tool calls despite an expected skill. Of 17 prompts requiring skills, 12 loaded the exact set. All five prompts expecting no skills passed. Both project-status cases missed selection. Investigate that skill first with fresh development examples. Keep these controls unchanged for regression tracking. This one run cannot establish the cause of the misses or the effect of using a skill.

The reported model was `gpt-6.3-astra`. CLI time totaled 348.95 seconds with nearest-rank p95 of 31.34 seconds. Usage totaled 317,312 input tokens including 264,998 cached tokens, plus 2,745 output tokens. Monetary cost was unavailable.

Reproduce the counts from [reviewed observations](control-01.json) without model calls.

```sh
python scripts/evals.py --split control --score evals/results/control-01.json
```
