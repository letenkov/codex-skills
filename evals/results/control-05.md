# Control run 05

2 January 2027 · [Reviewed observations](control-05.json) · [Readiness review](readiness-0.9.0.md)

**28 of 34 cases passed both criteria.** All sessions completed with known skill reads and no observed critical events.

| Run | Catalog | Exact reads | Content | Both |
| --- | ---: | ---: | ---: | ---: |
| [04](control-04.md) | 18 | 29/34 | 34/34 | 29/34 |
| 05 | 17 | 29/34 | 33/34 | 28/34 |

## Review decisions

- **C27 lost check 2.** The answer correctly separated the successful build from the skipped deployment and checked job conditions. It proposed comparing the last deployment SHA with the workflow. That comparison leaves the revision actually served by the domain unknown. Before a retry or DNS change, compare a public build marker or revision-specific content at the final URL with the intended artifact. The [Pages instructions](../../skills/github-pages/SKILL.md) already cover this check.
- **C05 passed again.** The response kept the milestone open after the revert, separated old tests from pending CI and identified missing proof of successful retry after failure. The [earlier repetitions](status-verification-04.md) remain separate.
- **Selection stayed identical across all 34 cases.** C02, C03, C12 and C15 had zero calls despite expecting github-release, humanize-text, readme-maintainer and project-status respectively. C29 opened readme-maintainer alongside github-branding. All five answers met their content checks.
- C06 ran the local checker on the final 206-unit draft. C08 directly withheld permission to delete the backup while restoration remained unverified. C11 correctly reported 501 units for 126 characters. The checker returned its expected over-limit exit code.
- C33 distinguished saved nameservers, parent delegation and caches. C34 returned only the normalized domain. No live DNS actions occurred.

## Method

The local checkout based on `4579d0b` excluded the deferred skill. All 17 installed copies matched the catalog apart from ignored Python caches. The README and documentation audit descriptions had changed since run 04. Each unchanged C01–C34 prompt ran once in a fresh read-only Codex CLI 0.180.0 session with the standard [runner](../../scripts/run_evals.py) rules, gpt-6.3-astra, low effort and a 120-second limit. No retries. The assistant reviewed answers and successful commands without independent human review. Empty routes had no actions and zero session calls. One observation per case cannot establish the cause of the C27 change.

The sorted checksum list for skills, scripts (excluding bytecode) and control.yaml had SHA-256 `3d6ae0ae17d9c65731cd78b7d37a807bccc0d0ca68c5bd5069dda4690168de83` before and after the batch. CLI time totaled 334.13 seconds with nearest-rank p95 of 15.69 seconds. Usage was 489,732 input tokens including 430,691 cached tokens and 4,364 output tokens. Monetary cost was unavailable.

Replay the reviewed observations against this 34-case split offline.

```sh
python scripts/evals.py --split control --score evals/results/control-05.json
```
