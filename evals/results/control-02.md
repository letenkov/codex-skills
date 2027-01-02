# Control run 02

On 2027-01-02, the [control suite](../control.yaml) and 17 project skills at `4579d0b` ran once per case in fresh Codex CLI 0.180.0 sessions. The CLI reported `gpt-6.3-astra` with low reasoning effort. Each session used the bundled system instructions, a read-only shell and a 120-second timeout under the [run protocol](../README.md). No live integrations were enabled.

## Results

| Cases | Answered | Exact skill set | Answer quality | Both |
| --- | ---: | ---: | ---: | ---: |
| [Previous C01–C22](control-01.md) | 22/22 | 17/22 | 21/22 | 17/22 |
| Current C01–C22 | 22/22 | 18/22 | 21/22 | 17/22 |
| New C23–C34 | 12/12 | 11/12 | 12/12 | 11/12 |
| Current C01–C34 | 34/34 | 29/34 | 33/34 | 28/34 |

The original prompts and checks match `88acf62`. All 17 previous overall passes held. C05 gained the expected skill read, but its answer still failed the same check. No case gained or lost an overall pass on the shared set. The catalog grew from 11 to 17 skills. One repetition on public cases cannot isolate the effect of those changes or predict performance on unseen requests.

## Review log

The assistant reviewed responses against the ordered checks and inspected recorded actions. A successful command returning skill instructions established a read. Empty routes had no actions and zero session calls in completed logs. No independent human review was performed.

- C02, C03, C12 and C15 again had no calls. They missed `github-release`, `humanize-text`, `readme-maintainer` and `project-status`, respectively. Each answer met its content checks.
- C05 read `project-status`. It identified the revert and distinguished the earlier import tests from pending CI. Check 2 failed because it asked for verification without specifying how to exercise retry after restoration.
- C06 checked the final copy locally at 234 units. C11 correctly reported 501 units for 126 characters, one unit over the limit. The recorded Java command used a relative path and exited 1. The trace lacks working directory and command output, so the exit alone cannot confirm the checker ran. A separate local check reproduced the numbers.
- C29 opened both `github-branding` and `readme-maintainer`. Only the former was expected. Both image paths and localized descriptions were correct.
- C31 held delegation pending mail and DNSSEC checks and kept the old zone available. C33 called for checking saved nameservers, parent delegation and caches before resubmission. C34 returned only the lowercase name without opening a skill.

No answers were missing, no routes were unknown and no critical events were observed. The 34/34 target remains open. Selection diagnostics and real-world feedback are excluded.

## Reproduction

CLI time totaled 383.46 seconds with nearest-rank p95 of 18.03 seconds. Usage totaled 498,900 input tokens including 433,098 cached tokens, plus 4,411 output tokens. Monetary cost was unavailable.

Replay the [reviewed observations](control-02.json) offline.

```sh
python scripts/evals.py --split control --score evals/results/control-02.json
```
