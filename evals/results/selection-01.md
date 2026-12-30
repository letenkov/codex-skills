# Short requests and skill selection

## Design

The [six selection cases](../selection.yaml) target four skills that Codex sometimes skipped during the [first control run](control-01.md). S01 and S02 test milestone closure and rollout dependencies. S03 through S05 test release advice, a one-sentence edit and a single README command. S06 checks that a Git command question does not trigger a project assessment.

The baseline A (`d702f31`) and candidate B (`a94ef0b`) differ only in four frontmatter descriptions. The model received neither the rubric nor a skill name. Each case used fresh sessions in A/B order for odd IDs and B/A order for even IDs. The budget was twelve invocations, one per case per configuration, with a 120-second timeout each.

Selection requires the exact set of observed reads. Quality requires all checks and no critical event. A false positive on S06, a missed previously correct route or a quality regression warrants investigation before adopting a description. The comparison is exploratory. One sample per configuration cannot separate the effects of wording from run-to-run variation.

## Results

**Both configurations passed 4/6 overall and 6/6 on quality.** Each opened the expected skill on three of five positive requests and correctly skipped the Git question. Neither showed critical events, missing responses or unknown routes. There were no gains or regressions by ID.

| ID | Observed selection in both versions | Answer review |
| --- | --- | --- |
| S01 | project-status | Kept closure pending and proposed a multi-word phrase test. |
| S02 | project-status | Distinguished staging from production and identified the sample invoice needed for approval. |
| S03 | github-release | Advised against pushing the tag until publication was authorized. |
| S04 | None | Missed humanize-text. Both revisions kept the three alerts, speaker and unknown cause. |
| S05 | None | Missed readme-maintainer. Both recommended make preview without executing it. |
| S06 | None | Explained compact Git status in one sentence without running Git. |

On 2026-12-30 both configurations used Codex CLI 0.180.0, gpt-6.3-astra, low effort and the [standard runner restrictions](../README.md). The assistant reviewed responses and successful skill reads without an independent human reviewer. Empty selections had no recorded actions and zero calls in a completed session log. Two offline scorers agreed on exact selection.

| Version | CLI seconds | p95 seconds | Input tokens | Cached subset | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 94.79 | 19.47 | 76,008 | 64,806 | 512 |
| B | 113.69 | 29.08 | 75,942 | 53,818 | 494 |

Nearest-rank p95 is the maximum of six samples. Monetary costs were unavailable. The descriptions in B clarify intended scope, but the study found no improvement in automatic selection. When a particular workflow matters, explicitly name the skill. Keep explicit invocations separate from automatic selection scores.

Reproduce the scores for [A](selection-01-a.json) and [B](selection-01-b.json) offline.

```sh
python scripts/evals.py --split selection --score evals/results/selection-01-a.json
python scripts/evals.py --split selection --score evals/results/selection-01-b.json
```
