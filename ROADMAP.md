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

## v1.0.0 — Stable collection (in preparation)

The [task catalog](CATALOG.md) includes all 11 skills. The [upgrade guide](UPGRADING.md) covers existing installations and rollback. The [candidate notes](RELEASE_NOTES.md) record the recovery rehearsal and review the known selection misses.

The proposed 22/22 behavior target remains open. Keep the existing control results separate from any future live reruns.
