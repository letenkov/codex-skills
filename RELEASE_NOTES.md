# Codex Skills v0.10.0 — Prerelease candidate

This candidate contains 18 skills. It adds interface reviews and updates two GitHub workflows. See the [change list](CHANGELOG.md#unreleased) and [previous release](https://github.com/letenkov/codex-skills/releases/tag/v0.9.0).

## What changed

- [impeccable-audit](skills/impeccable-audit/SKILL.md) reviews existing interfaces from screenshots, source or detector findings. It prioritizes obstacles to user tasks and explains how to verify fixes. Reviews leave files unchanged unless edits are requested.
- [github-projects](skills/github-projects/SKILL.md) distinguishes native issue types from labels and board item kinds. Use `--require-issue-types` when your board requires a type on each repository issue. The default audit skips that check.
- [github-release](skills/github-release/SKILL.md) adds a [13-stage checklist](skills/github-release/references/lifecycle.md) for planning, checking the exact candidate, publication and follow-up. It marks optional activities according to project scope.

## Upgrade from v0.9.0

From the candidate root, follow [setup](README.md#setup) and preview the changes.

```sh
python scripts/install.py --all --dry-run
python scripts/diff.py --all --stat
```

A clean v0.9.0 installation should show one new skill, two differing copies and 15 matches. The diff exits with code 1 when files differ or are missing. Review and preserve local edits before using `python scripts/install.py --all --update`. Save the printed backup paths. For a full rollback, restore the replaced copies and uninstall the new skill only if it was absent before the upgrade. See the [upgrade and recovery guide](UPGRADING.md#upgrade-rehearsal-from-v090).

## Known limitations

- [Run 06](evals/results/control-06.md) recorded 36 acceptable answers and 34 exact skill selections. C02 skipped github-release and C12 skipped readme-maintainer. The [short automation review](evals/results/release-automation-02.md) also recorded a skipped read on S35. Name the skill explicitly when its workflow matters.
- The [Projects follow-up](evals/results/github-projects-01.md) covered the later issue-type update separately. The three checks used synthetic data. Live board permissions and API behavior remain unverified.
- The [interface pilot](evals/results/impeccable-audit-01.md) used supplied notes. Real-site and detector testing remain open.

These are assistant-reviewed results. No critical events were observed in the full run or the Projects follow-up. The full-control target remains open.
