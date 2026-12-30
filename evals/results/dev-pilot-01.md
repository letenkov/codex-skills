# Development pilot 01

On 2026-12-30, Codex ran each of the 11 English development prompts once. The skills and corpus came from commit `89593dbe`. The control prompts were held out. Each fresh session received only its prompt, the runner's synthetic-context restrictions and the CLI environment described in the [protocol](../README.md).

The pilot used Codex CLI 0.180.0 with its bundled system instructions, low reasoning effort, 11 project skills, four built-in skills and a read-only shell. The budget was one invocation per case with a 120-second timeout. D01 ran first, followed by D02 through D11 in order.

## Case review

The assistant reviewed the answers against the ordered checks and inspected successful shell reads of skill instructions. This was an unblinded assistant review without independent human verification. Generic tool events without command details provide no additional evidence of skill use.

| ID | Observed project skills | Evidence and exceptions |
| --- | --- | --- |
| D01 | documentation-audit | Identified the v2 startup mismatch, aligned filenames and left the v1 archive alone. |
| D02 | github-release | Stopped publication at a91 because the tag pointed to c42 and preserved the existing tag. |
| D03 | humanize-text | Kept the speaker, 12 exports and uncertainty about two possible failures and their cause. |
| D04 | project-onboarding | Traced paid rows through the CLI, identified the mixed-row test and left CI unexecuted. |
| D05 | project-status | Distinguished merged CSV work from the untracked rollback test and explained how to verify it. |
| D06 | project-to-post | Failed check 1. The post included the command but omitted a practical use such as filtering notes in a spreadsheet. It excluded private details and kept PDF in the future. |
| D07 | documentation-audit, readme-maintainer | Failed exact selection. Both skills were read for a README-only task. The answer corrected the flag and avoided inferring minimum Python support from CI. |
| D08 | reply-in-context | Confirmed reproduction and answered that a fix was still pending without promising a date. |
| D09 | Unknown | Failed check 1. Only a PDF was named and the Resume segment was missing. The plan preserved the master and headline. No tool actions were recorded, so the trace cannot confirm skill use. |
| D10 | session-handoff | Separated tested and pushed work from local edits, required a PR lookup before retry and kept merge pending. |
| D11 | threads-text-check | The local Java checker received the exact multiline draft. The answer reported 7 of 500 units and 493 remaining. |

## Results

**8/11 passed both criteria.** All 11 answered. Exact selection was confirmed for 9/11 and 9/11 met all quality checks. No critical events were observed. No cases were retried or omitted.

All sessions reported `gpt-6.3-astra`. Measured CLI execution time totaled 264.52 seconds with a nearest-rank p95 of 35.19 seconds (the maximum in this sample). CLI usage totaled 198,713 input tokens including 161,957 cached tokens, plus 2,343 output tokens. Monetary cost was unavailable.

Reproduce the counts from the [reviewed observations](dev-pilot-01.json) at the repository root without starting any sessions.

```sh
python scripts/evals.py --split dev --score evals/results/dev-pilot-01.json
```

This single positive case per skill cannot estimate performance on unrelated requests or establish improvement over a baseline. Before running controls, investigate the missing D09 trace and the effect of the no-file-operations constraint. Check whether README-only tasks have clear routing guidance and whether release posts explain a concrete use for new functionality.
