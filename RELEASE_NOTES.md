# Codex Skills v0.5.0 — Behavior evaluations

A correct answer can hide a skipped skill. The evaluation tools now report answer quality and skill selection separately, so you can see which instructions Codex actually opened.

## What's included

- 39 synthetic English requests for the 11 existing skills, covering routine tasks, neighboring requests, private data and publication consent.
- Offline validation, prompt export and scoring of reviewed observations. The optional Codex CLI runner uses a fresh session per request.
- Clearer guidance for short requests, README reviews, release advice, feature announcements and résumé planning.

## Try it offline

From the repository root with the [development environment](README.md#setup) active, validate the corpus and reproduce the recorded control results.

```sh
python scripts/evals.py
python scripts/evals.py --split control --score evals/results/control-01.json
```

These commands need no Codex account. Existing installations require no migration. To update the skills, preview changes with `python scripts/install.py --all --dry-run` and follow the [backup and update instructions](README.md#install-and-update).

## Known limitations

The [control run](evals/results/control-01.md) met the quality checks on 21/22 requests and passed both criteria on 17/22. Codex skipped the expected skill five times. No critical events were observed. The proposed 22/22 behavior target remains unmet.

That run preceded the final description changes. In a separate [six-case comparison](evals/results/selection-01.md), both versions passed 4/6 overall and 6/6 on quality. Both skipped humanize-text and readme-maintainer on short prompts. Name the skill explicitly when following its workflow matters.

These results come from single runs per configuration reviewed by the assistant. They cannot establish general reliability. A missing trace can leave selection unknown. The offline scorer's exit status indicates valid input, even if some cases failed.

## Running new sessions

Review the [runner setup and restrictions](evals/README.md) before using `--run`. Live sessions consume model usage and require a compatible Codex CLI and file-backed login. The temporary home references the existing login. Read-only shell access still permits file reads. Use trusted synthetic inputs and keep raw records outside the repository.
