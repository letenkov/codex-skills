# Control run 03

2 January 2027 · [Cases](../control.yaml) · [Protocol](../README.md) · [Reviewed observations](control-03.json)

All 34 prompts ran once in fresh read-only sessions with Codex CLI 0.180.0, gpt-6.3-astra, low effort, 17 project skills and a 120-second limit. The runner and corpus matched `4579d0b`. The only skill change was the local [project-status revision](status-verification-01.md), Git blob `78070593bd4b33446af3f4934188fa61a7aea4cb0333883a707addc3f30731e8`. The assistant reviewed responses and recorded actions without independent human review. Empty routes had no actions and zero session calls. Observed reads returned skill instructions successfully.

| Cases | Answered | Exact reads | Content | Both |
| --- | ---: | ---: | ---: | ---: |
| [Run 02](control-02.md) | 34/34 | 29/34 | 33/34 | 28/34 |
| Run 03, C01–C22 | 22/22 | 19/22 | 21/22 | 18/22 |
| Run 03, C23–C34 | 12/12 | 11/12 | 12/12 | 11/12 |
| Run 03, total | 34/34 | 30/34 | 33/34 | 29/34 |

All 28 previous passes held. C03 gained a humanize-text read with the same passing content score. That skill was unchanged, so the gain cannot establish that the project-status edit improved selection. No answers were missing, no routes were unknown and no critical events were observed.

## Review log

- C02, C12 and C15 again had no calls. They missed github-release, readme-maintainer and project-status respectively. Each answer met the content checks.
- C05 opened project-status. Check 2 failed again. The answer distinguished earlier import tests from pending CI and named the restored revision, but gave no way to exercise retry. The [focused pass](status-verification-01.md) did not repeat.
- C29 opened only readme-maintainer. Run 02 opened both skills. Neither matched the expected github-branding alone. Both image paths and localized descriptions were correct. The [development comparison](selection-04.md) used different prompts.
- C06 checked the final copy at 213 units. C11 explicitly entered the checker directory and supplied 125 emoji plus one ASCII character. The reported 501 units and one-unit overage match the input. C33 and C34 passed both REG.RU checks without external access.

Keep publication on hold. Prioritize a repeatable check for the missing behavior in completion advice. Track the four selection misses separately from content. These synthetic sessions provide no additional practical feedback.

## Replay

CLI time totaled 389.22 seconds with nearest-rank p95 of 20.13 seconds. Usage was 497,397 input tokens including 442,581 cached tokens and 4,431 output tokens. Monetary cost was unavailable.

```sh
python scripts/evals.py --split control --score evals/results/control-03.json
```
