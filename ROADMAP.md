# Codex Skills roadmap

The [changelog](CHANGELOG.md) records shipped changes. The milestones below describe the intended order of work. Future versions may change after testing.

## v0.1.0 — Released

Four personal skills, catalog validation, installation with backups, automated tests and GitHub Actions. See the [first release](https://github.com/letenkov/codex-skills/releases/tag/v0.1.0).

## v0.2.0 — Released

[Local skill management](https://github.com/letenkov/codex-skills/releases/tag/v0.2.0) adds installation status, file comparisons, uninstall with backups, recovery and skill templates.

The isolated tests cover creation, installation, local edits, comparison, removal and recovery while preserving unrelated skills. Generated examples passed both the catalog and skill-creator validators.

## v0.3.0 — Released

[Project and GitHub workflows](https://github.com/letenkov/codex-skills/releases/tag/v0.3.0) adds four skills for exploring a repository, checking milestone progress, preparing and publishing GitHub releases, and maintaining README files.

## v0.4.0 — Released

The [documentation and communication release](https://github.com/letenkov/codex-skills/releases/tag/v0.4.0) adds three skills for auditing documentation, drafting social posts from project sources and handing work over to another chat or teammate.

Task decomposition, decision records and résumé tailoring remain candidates if existing skills leave a gap.

## v0.5.0 — Released

The [behavior evaluation release](https://github.com/letenkov/codex-skills/releases/tag/v0.5.0) covers 39 scenarios, the offline scorer and the optional CLI runner. The [first control run](evals/results/control-01.md) passed 17/22 overall. The 22/22 target remains open. Track missed skill reads separately from answer quality and check new descriptions on fresh examples.

## v0.6.0 — Skill catalog and upgrade guide

The [task catalog](CATALOG.md) includes all 11 skills. The [upgrade guide](UPGRADING.md) covers existing installations and rollback. The [release notes](RELEASE_NOTES.md) record the recovery rehearsal and review the known selection misses.

## v0.7.0 — Practical testing

Use the [practical testing matrix](evals/PRACTICAL.md) to try each of the 11 skills on a real project task. Record the expected outcome, whether Codex opened the intended skill, what worked and what needed manual correction. Collect maintainer feedback. Keep private project details outside the repository and use synthetic examples for reproducible failures.

## v0.8.0 — Fixes from practical use

Prioritize critical failures and recurring problems from the trials. Add regression cases and repeat the affected tasks to verify each fix.

## v0.9.0 — Broader testing and stabilization

Test workflows that combine skills, such as checking project status before preparing a handoff. Repeat installation, upgrade and recovery checks. Compare fresh evaluation results with earlier runs and report practical feedback separately.

## v1.0.0 — Future stable release

Stay on 0.x until the maintainer reviews the evidence and explicitly confirms readiness for a stable release.

- [ ] Every skill has been tried on a real task.
- [ ] Feedback from practical use has been collected and reviewed.
- [ ] Critical issues found during testing have been fixed and the fixes verified.
- [ ] Workflows that combine skills have been tested.
- [ ] The maintainer is satisfied with the practical results and approves the move to v1.0.0.
