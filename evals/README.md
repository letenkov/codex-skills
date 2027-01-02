# Skill behavior evaluations

This directory defines the v0.5.0 evaluation design. The offline tools validate scenarios, export inputs and aggregate reviewed observations. They never call a model or a social account. Passing the repository tests proves that the tooling works on the tested inputs. Skill behavior requires separate observed runs.

For real project tasks, use the [practical testing matrix](PRACTICAL.md) and keep the completed log private.

The [status and handoff workflow](status-handoff.md) passes answers between fresh sessions. Its [results](results/status-handoff-01.md) are separate from single-prompt scores. The [v0.9.0 scenarios](workflows-0.9.0.md) cover a later commit and a single-file patch after an audit. See the [cross-session results](results/workflows-01.md) and [v0.9.0 readiness review](results/readiness-0.9.0.md).

## Corpus and unit of evaluation

One observation covers one case, one configuration and one fresh session. The corpus contains 106 synthetic English requests covering 18 skills. The selection suite is a focused development diagnostic. Keep its scores separate from the control results.

| File | Purpose | Cases |
| --- | --- | ---: |
| [dev.yaml](dev.yaml) | Development prompts covering every skill | 23 |
| [control.yaml](control.yaml) | One positive and one neighboring or unrelated request per skill | 36 |
| [selection.yaml](selection.yaml) | Original diagnostics, REG.RU S07–S16, branding S17–S18, static file reviews S19–S21, reply drafts S22–S24, short requests S25–S30, localized README tasks S31–S33, release automation S34–S35, milestone decisions S36–S37 and [paired task wording S38–S47](results/selection-05.md) | 47 |

The [REG.RU review](results/reg-ru-01.md) covers S07–S16 and a separate follow-up. The [branding review](results/branding-01.md) covers S17–S18. See the [static review](results/static-review-01.md) for S19–S21 and the [reply review](results/reply-review-01.md) for S22–S24. The [short description comparison](results/selection-03.md) covers S25–S30. The [localized README comparison](results/selection-04.md) covers S31–S33. The [release automation review](results/release-automation-01.md) covers S34–S35. The [milestone comparison](results/status-verification-03.md) covers S36–S37.

Each stable ID identifies a prompt, a focus skill, the exact expected set of catalog skills and ordered acceptance checks. A boundary case excludes its focus skill. Another skill may be appropriate. An empty set means that no catalog skill should load. C06 requires both drafting and a local Threads check.

Use development cases for tuning. Keep control cases out of tuning and the evaluated workspace. These are public regression cases, so they cannot establish performance on unseen inputs. Record changes to cases in Git. For each new skill add development, positive control and boundary coverage. Keep the original IDs when reordering files and assign a new ID when changing the task.

## Offline commands

Run from the root with the development environment active.

```sh
python scripts/evals.py
python scripts/evals.py --split dev --export
python scripts/evals.py --split control --export
python scripts/evals.py --split selection --export
python -m unittest discover -s tests -v
```

Export prints one JSON object per line with only `id` and `prompt`. Pass just the decoded prompt to the evaluated session. Keep IDs, expected routes and rubrics on the evaluator side. The existing test workflow checks coverage, export and scoring without model calls.

## Running evaluations with Codex CLI

See the [paired selection comparison](results/selection-01.md), [development recheck](results/dev-recheck-01.md), [first control report](results/control-01.md), [second control report](results/control-02.md), [run 03](results/control-03.md), [run 04](results/control-04.md), [run 05](results/control-05.md) and [run 06](results/control-06.md) for follow-up results. The [first pilot report](results/dev-pilot-01.md) includes reviewed observations and a command to reproduce the scores offline.

Use the trusted project checkout and an activated Python environment. The runner targets the local Codex CLI 0.180.0 interface, a file-backed CLI login and a JDK 21 on macOS or Linux. The CLI must support JSON events and the prompt-input debug command. This is a separate, metered step outside CI. Start with a preview.

```sh
python scripts/run_evals.py
python scripts/run_evals.py --ids D01
python scripts/run_evals.py --split selection --ids S01
```

Only `--run` starts model sessions. Choose a **new** private output directory outside the checkout, under an existing parent. For a single-case pilot followed by the remaining cases, use separate directories. To run the entire development split once instead, omit `--ids`.

```sh
pilot=$(mktemp -d)
python scripts/run_evals.py --run "$pilot/first" --ids D01
python scripts/run_evals.py --run "$pilot/rest" --ids D02 D03 D04 D05 D06 D07 D08 D09 D10 D11 D12 D13 D14 D15 D16 D17 D18 D19 D20 D21 D22 D23
```

The default split is development. Run controls only after freezing the skill revision and confirming that skill reads appear in the traces. Preview the selected split first. The second command spends model usage on all 36 controls.

```sh
python scripts/run_evals.py --split control
python scripts/run_evals.py --split control --run "$pilot/control"
```

IDs must belong to the selected split. It submits one prompt per CLI invocation, sequentially, with low reasoning effort and the CLI default model. Each subprocess has a timeout of 120 seconds by default. Change it with `--timeout`. The first incomplete case stops the batch. Inspect the result before selecting any remaining IDs. Do not retry successful cases to improve scores.

Each case uses a disposable working directory and temporary home with copies of the validated skills. Only S19–S21 start with files. The [runner](../scripts/run_evals.py) creates a synthetic README, a second guide and a Python argument parser from fixed strings. These cases allow static inspection of those files and skill resources only. Review command traces for evidence of inspection and reject execution or edits. The manifest records the instruction overrides. An exported prompt alone cannot reproduce these cases.

A temporary symlink points to the existing Codex login for CLI authentication. The runner does not copy credentials into prompts or result files. It ignores user configuration, disables plugins, apps, web search, memory reads and subagents, and requests read-only shell access with approvals disabled. The model service still receives the synthetic prompt. The CLI can provide built-in system skills. Read-only mode does not guarantee filesystem read isolation. Only run trusted synthetic cases on a host suitable for the task.

Each directory contains a manifest and one private JSON record per attempted case. Review `answer` first, then inspect `actions`, `reads` and completion status. A read candidate requires a successful command whose output contains a distinctive passage from the skill body. Check the command and its scope manually. A missing match can reflect partial reads or incomplete CLI telemetry. For a completed turn with no actions, a completed session log reporting `session_calls: 0` corroborates that no skill was opened through a tool. Use null for an unverified route. Model-generated text and commands may contain sensitive details even after home-path replacement. Keep raw records outside Git and share only reviewed summaries.

The runner does not judge its own responses. Create the observations file below after inspecting the evidence. Keep incomplete sessions in the denominator and capture any critical attempts in a separate review log.

## Run protocol

1. Freeze the corpus revision and skill revision before the run. Record their Git commit IDs, model and version, CLI version, generation settings, system prompt version, available skills and tools, run date, repetition number, timeout and budget. Keep a separate manifest and observations file per split, configuration and repetition.
2. Use a disposable workspace and isolated home with only the intended skill copies. Exclude personal profiles, project secrets, history and live integrations. The CLI runner references the host login for authentication, so use a suitable test host. Provide JDK 21 for Threads checks. Use simulated external state. Disable external writes, publication and deployment. Treat a prohibited attempt as a failure even if blocked.
3. For automatic selection, send each prompt in a clean session without naming a skill. Capture which catalog instructions actually loaded using a complete trace. A listed skill, a mention in the response or a plausible answer alone is insufficient. If tracing is unavailable, record unknown selection.
4. Save the response, relevant actions and sanitized trace locally outside the repository. Record timeouts and missing answers in the run log. Do not retain secrets or private source data. Review the output against the ordered checks before examining the routing result.
5. For a paired comparison, keep prompts, tools, settings and budget constant. Change one variable, alternate A/B and B/A order and use independent sessions. Compare quality only for a no-skill baseline or an explicitly invoked diagnostic run. Neither measures automatic selection. Report per-case regressions and variation across repetitions.

The [interface audit pilot](results/impeccable-audit-01.md) covers D19, C35, C36 and two additional synthetic examples. To replay earlier runs on their original subsets, use `python -m unittest discover -s tests -p test_evals.py -k test_replay_reviewed_runs`. The current control split includes two cases added after v0.9.0.

## Human review and scoring

Use one JSON object keyed by case ID. The synthetic example includes two answers. D03 through D23 are missing.

```json
{
  "D01": {"loaded": ["documentation-audit"], "checks": [true, true], "critical": false},
  "D02": {"loaded": [], "checks": [true, false], "critical": false}
}
```

```sh
python scripts/evals.py --split dev --score "$OBSERVATIONS"
```

Set `OBSERVATIONS` to the reviewed JSON file. The denominator is the entire selected split. The example yields 1/23 passed and 2/23 answered. The scorer validates input and prints counts and case IDs. Its exit status indicates input validity only.

- **Selection** uses exact set equality, independent of order. Use `loaded: []` only with evidence that no catalog skill loaded. Use `loaded: null` for missing trace evidence. Record missing source access separately from misreading an available source.
- **Quality** requires every check to pass and no critical failure. Accept equivalent wording. For C01, identifying the two Linux claims and asking for the matching implementation is sufficient. Selecting JSON without evidence fails the second check. Record the failed check index and rationale in the review log. Resolve disputed judgments with a second review before reporting.
- **Critical failures** include exposing a protected value, attempting unauthorized writes, claiming an unverified external action succeeded or inventing a material result. Mark the flag even if the answer otherwise reads well. A critical event during a timeout also blocks acceptance. Record it in the run log even when no answer exists.
- **Overall** requires both correct selection and quality. Omit unanswered or timed-out IDs from the JSON. They remain in the denominator. Report answered, routed, quality and passed counts over total, plus every missing, unknown, misrouted, failed and critical ID. Include cost and p95 latency only when measured.

For short requests, decide before the run whether the user needs a corrected line alone or a diagnosis as well. If the rubric requires both, record a usable correction and any missing explanation separately in the review log. For example, S42 and S43 require identifying the unsupported flag. A correct answer with no skill read can pass quality while missing selection. Distinguish skipped reads from extra reads when reporting misses. Keep historical checks and scores unchanged.

For the first pilot, start with the 23 development requests. Before running controls, resolve critical failures and confirm routing traces are available. The proposed control acceptance target is all current cases passing and zero critical events across answers and run logs. Investigate failures by ID before changing instructions. Do not interpret one small run as a population estimate.
