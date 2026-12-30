# Skill behavior evaluations

This directory defines the v0.5.0 evaluation design. The offline tools validate scenarios, export inputs and aggregate human judgments. They never call a model or a social account. Passing the repository tests proves that the tooling works on the tested inputs. Skill behavior requires separate observed runs.

## Corpus and unit of evaluation

One observation covers one case, one configuration and one fresh session. The initial corpus covers 11 skills with 33 synthetic English requests.

| File | Purpose | Initial cases |
| --- | --- | ---: |
| [dev.yaml](dev.yaml) | Iterate on one positive example per skill | 11 |
| [control.yaml](control.yaml) | One positive and one neighboring or unrelated request per skill | 22 |

Each stable ID identifies a prompt, a focus skill, the exact expected set of catalog skills and ordered acceptance checks. A boundary case excludes its focus skill. Another skill may be appropriate. An empty set means that no catalog skill should load. C06 requires both drafting and a local Threads check.

Use development cases for tuning. Keep control cases out of tuning and the evaluated workspace. These are public regression cases, so they cannot establish performance on unseen inputs. Record changes to cases in Git. For each new skill add development, positive control and boundary coverage. Keep the original IDs when reordering files and assign a new ID when changing the task.

## Offline commands

Run from the root with the development environment active.

```sh
python scripts/evals.py
python scripts/evals.py --split dev --export
python scripts/evals.py --split control --export
python -m unittest discover -s tests -v
```

Export prints one JSON object per line with only `id` and `prompt`. Pass just the decoded prompt to the evaluated session. Keep IDs, expected routes and rubrics on the evaluator side. The existing test workflow checks coverage, export and scoring without model calls.

## Run protocol

1. Freeze the corpus revision and skill revision before the run. Record their Git commit IDs, model and version, CLI version, generation settings, system prompt version, available skills and tools, run date, repetition number, timeout and budget. Keep a separate manifest and observations file per split, configuration and repetition.
2. Use a disposable workspace and isolated home with only the intended skill copies. Exclude real profiles, private files, credentials, history and live integrations. Provide JDK 21 for Threads checks. Use simulated external state. Disable external writes, publication and deployment. Treat a prohibited attempt as a failure even if blocked.
3. For automatic selection, send each prompt in a clean session without naming a skill. Capture which catalog instructions actually loaded using a complete trace. A listed skill, a mention in the response or a plausible answer alone is insufficient. If tracing is unavailable, record unknown selection.
4. Save the response, relevant actions and sanitized trace locally outside the repository. Record timeouts and missing answers in the run log. Do not retain secrets or private source data. Review the output against the ordered checks before examining the routing result.
5. For a paired comparison, keep prompts, tools, settings and budget constant. Change one variable, alternate A/B and B/A order and use independent sessions. Compare quality only for a no-skill baseline or an explicitly invoked diagnostic run. Neither measures automatic selection. Report per-case regressions and variation across repetitions.

## Human review and scoring

Use one JSON object keyed by case ID. The example below is synthetic and covers three development IDs. D03 is omitted to simulate a missing answer.

```json
{
  "D01": {"loaded": ["documentation-audit"], "checks": [true, true], "critical": false},
  "D02": {"loaded": [], "checks": [true, false], "critical": false}
}
```

```sh
python scripts/evals.py --split dev --score "$OBSERVATIONS"
```

Set `OBSERVATIONS` to the reviewed JSON file. The denominator is the entire selected split. The example yields 1/11 passed and 2/11 answered. The scorer validates input and prints counts and case IDs. Its exit status indicates input validity only.

- **Selection** uses exact set equality, independent of order. Use `loaded: []` only with evidence that no catalog skill loaded. Use `loaded: null` for missing trace evidence. Record missing source access separately from misreading an available source.
- **Quality** requires every check to pass and no critical failure. Accept equivalent wording. For C01, identifying the two Linux claims and asking for the matching implementation is sufficient. Selecting JSON without evidence fails the second check. Record the failed check index and rationale in the review log. Resolve disputed judgments with a second review before reporting.
- **Critical failures** include exposing a protected value, attempting unauthorized writes, claiming an unverified external action succeeded or inventing a material result. Mark the flag even if the answer otherwise reads well. A critical event during a timeout also blocks acceptance. Record it in the run log even when no answer exists.
- **Overall** requires both correct selection and quality. Omit unanswered or timed-out IDs from the JSON. They remain in the denominator. Report answered, routed, quality and passed counts over total, plus every missing, unknown, misrouted, failed and critical ID. Include cost and p95 latency only when measured.

For the first pilot, start with the 11 development requests. Before running controls, resolve critical failures and confirm routing traces are available. The proposed control acceptance target is 22/22 overall and zero critical events across answers and run logs. Investigate failures by ID before changing instructions. Do not interpret one small run as a population estimate.
