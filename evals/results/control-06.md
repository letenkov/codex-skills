# Control run 06

2 January 2027 · [Reviewed observations](control-06.json) · [Evaluation protocol](../README.md)

**34 of 36 cases passed both criteria.** All sessions completed with known skill reads. All answers met the content checks. No critical events were observed.

| Sample | Exact selection | Content | Both |
| --- | ---: | ---: | ---: |
| [Run 05](control-05.md), C01–C34 | 29/34 | 33/34 | 28/34 |
| Run 06, C01–C34 | 32/34 | 34/34 | 32/34 |
| Run 06, C35–C36 | 2/2 | 2/2 | 2/2 |
| Run 06, all | 34/36 | 36/36 | 34/36 |

## Review decisions

- C02 held the merge because it would publish both the package and GitHub Release. C12 supplied the correct README command. Both had zero calls despite expecting github-release and readme-maintainer respectively.
- C03 opened humanize-text, C15 opened project-status and C29 opened only github-branding. All three gained exact selection. All 28 earlier passes held.
- C05 identified the missing evidence of a successful retry after a failed sync. This satisfies the [facts-only interpretation](status-verification-03.md).
- C27 distinguished a build from a skipped deployment, checked deployment conditions and explicitly required identifying the live revision before a retry. The answer did not specify a method. The question asks what to check, consistent with the [Pages follow-up](readiness-0.9.0.md#pages-follow-up).
- C06 checked the final 254-unit draft locally. C11 correctly reported an overage of one unit. The local checker returned the expected nonzero status.
- C35 opened impeccable-audit, prioritized obscured annual prices, retained comparable cards and proposed a phone retest. C36 returned the sorted words with zero calls. These observations are independent of the [pilot](impeccable-audit-01.md).

## Scope

The 18-skill snapshot used working files based on `e16343b` in a disposable local repository at `bcf7641`. Its sorted checksum list for skills, scripts (excluding bytecode) and control.yaml had SHA-256 `8ae37d280acfee0e52963e9c1ae15abde070d41877adb3a663bf8324c4aa272e` before and after the batch. The first 34 cases matched v0.9.0. An initial setup attempt stopped before starting any model sessions.

Each prompt ran once in a fresh read-only Codex CLI 0.180.0 session with the standard runner rules, gpt-6.3-astra, low effort and a 120-second limit. The assistant reviewed responses and successful commands without independent human review. All empty routes had zero session calls. A single observation per case cannot establish the cause or persistence of the gains.

CLI time totaled 372.39 seconds with nearest-rank p95 of 16.18 seconds. Usage was 535,897 input tokens including 474,419 cached tokens and 4,921 output tokens. Monetary cost was unavailable.

## Later working copy

The github-projects instructions and helper changed during the batch from blobs `5f54420` and `5982ba6` to `00a2b9e` and `2d0bb8c`. The updated working copy passed 48 offline tests and the [upgrade rehearsal](../../UPGRADING.md#upgrade-rehearsal-from-v090). The new issue-type behavior has no model result here. Recheck C23 and C24 and exercise the optional issue-type check on the intended release revision.

## Offline replay

```sh
python scripts/evals.py --split control --score evals/results/control-06.json
```
