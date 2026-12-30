# Codex Skills v0.6.0 — Skill catalog and upgrade guide

This candidate documents how to choose, install and recover the same 11 personal skills shipped in v0.5.0. The skill files and management commands are unchanged.

## Start with a task

The [skill catalog](CATALOG.md) pairs each workflow with a sample request and an expected result. For example, use `$project-status` to decide whether a milestone is complete, or `$session-handoff` to prepare another session to finish it.

## Upgrade and recovery

Existing v0.5.0 installations need no migration. Use the [compatibility and recovery guide](UPGRADING.md) to compare your files, review independent edits and restore earlier copies.

An isolated rehearsal installed v0.4.0, updated to v0.5.0 and compared the result with this candidate. Seven skills received backups. All 11 installed copies matched the candidate byte for byte. Restoring the previous copies reproduced the v0.4.0 skill files. A separate local edit was recoverable and an unrelated installation stayed intact.

## Evaluation review

The [control run](evals/results/control-01.md) met the quality criteria on 21/22 cases. Only 17/22 also matched the expected skill selection. All five selection misses involved a skipped skill. On C05, the answer also lacked a specific check for retry behavior. No critical event was observed.

That run preceded the final v0.5.0 description changes. The [paired follow-up](evals/results/selection-01.md) found the same 4/6 overall score for both versions. Both omitted humanize-text and readme-maintainer on short requests. Name the skill explicitly when its workflow matters.

The proposed 22/22 control target remains open. The v0.6.0 checks replayed saved scores from assistant-reviewed runs on synthetic English prompts. Practical testing across all 11 skills is still pending. See the [evaluation protocol](evals/README.md) for reproduction steps and the [roadmap](ROADMAP.md) for the next testing milestones.
