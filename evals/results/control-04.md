# Control run 04

2 January 2027 · [Reviewed observations](control-04.json) · [Run protocol](../README.md)

**29 of 34 shared cases passed both criteria.** All answers met the content checks. Five missed the exact skill set. No critical events, missing answers or unknown routes were observed.

| Sample | Answered | Exact reads | Content | Both |
| --- | ---: | ---: | ---: | ---: |
| [Run 03](control-03.md), C01–C34 | 34/34 | 30/34 | 33/34 | 29/34 |
| Run 04, C01–C22 | 22/22 | 18/22 | 22/22 | 18/22 |
| Run 04, C23–C34 | 12/12 | 11/12 | 12/12 | 11/12 |
| Run 04, C01–C34 | 34/34 | 29/34 | 34/34 | 29/34 |

## Changes by case

- **C05 gained a pass.** With project-status loaded, the answer separated earlier tests from pending CI and identified the missing evidence that a failed sync succeeds on retry. This satisfies the [facts-only interpretation](status-verification-03.md). One success does not establish repeatability.
- **C03 lost a pass.** The edit preserved the function, speaker, time and uncertainty, but humanize-text did not load. The same omission occurred in [run 02](control-02.md).
- **C29 remained a miss.** The correct localized paths and alt text came with both github-branding and readme-maintainer. Only github-branding was expected. Run 03 opened only readme-maintainer.
- C02, C12 and C15 again had zero calls despite expecting github-release, readme-maintainer and project-status respectively. All other observations retained the same scores and reads.
- C06 checked the final copy at 239 units. C11 reported 501 units for 126 code points. C33 distinguished registrar state, parent delegation and caches. C34 returned just the lowercase domain without DNS access.

## Scope and reproducibility

Each unchanged C01–C34 prompt ran once in a fresh read-only Codex CLI 0.180.0 session with gpt-6.3-astra, low effort and a 120-second limit. The assistant reviewed answers and successful commands without independent human review. Empty routes had no actions and zero session calls. There were no retries.

The working tree was based on `4579d0b`. The catalog grew from 17 to 18 skills. Local Git blob prefixes were project-status `31979c0`, github-release `fe1cb24`, reg-ru `d9c9ca9`, its DNS helper `fe21fba` and impeccable-audit `fe85b2b` (SKILL.md). All 18 installed copies matched. The new C35 and C36 were outside the agreed sample and remain unscored. Changes in the catalog and single observations limit causal claims.

The sorted file checksum manifest for skills, scripts and control.yaml had SHA-256 `d180d374cf327d792564d4dd0e403eac40084f3fec401ae1368ddfb51e71ccca` before and after the batch. CLI time totaled 415.13 seconds with nearest-rank p95 of 19.50 seconds. Usage was 500,429 input tokens including 444,423 cached tokens and 4,412 output tokens. Monetary cost was unavailable.

Replay the historical sample offline. The general CLI scorer uses the entire current split, including new cases.

```sh
python -m unittest discover -s tests -p test_evals.py -k test_replay_reviewed_runs
```
