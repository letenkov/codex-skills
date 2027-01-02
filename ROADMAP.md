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

## v0.6.0 — Released

The [task catalog](CATALOG.md) includes all 11 skills. The [upgrade guide](UPGRADING.md) covers existing installations and rollback. The [release notes](RELEASE_NOTES.md) record the recovery rehearsal and review the known selection misses.

## v0.7.0 — Practical testing paused

The [manual review](evals/results/practical-01.md) covered all 11 skills. The [automatic selection review](evals/results/practical-02.md) covered 10 of 11 in fresh sessions. Seven opened the expected skill, seven produced acceptable answers and five met both criteria. The [catalog and DNS review](evals/results/practical-03.md) brought coverage to 13 of 17 automatic trials, including adapted cases. The [public GitHub review](evals/results/practical-04.md) brought coverage to 16 of 17. The [readiness assessment](evals/results/readiness-0.7.0.md) summarizes first attempts, limitations and the evidence still needed. The milestone remains open. Resume individual trials when the maintainer provides suitable material. P02 stays deferred until explicitly resumed.

- [x] Record first attempts for P01 and P03–P11, including the short P05 request and adapted P08 and P10 cases.
- [x] Repeat P05 with the full walkthrough request and verify the proposed test from the documented directory. See the [P05 retest](evals/improvement-plan.md#p05-retest).
- [x] Review P12 and P14 against public board and deployment evidence.
- [x] [Recheck P15](evals/results/branding-01.md) with separate README excerpts and inspect the retrieved social preview.
- [ ] Verify actual localized banners for P15 and compare a real staged inventory for P16.
- [ ] Use a real reviewer question for P08 and an approved layout and role for P10.
- [x] Verify that a new session receiving the P11 brief can identify a safe next action. The [synthetic handoff retest](evals/improvement-plan.md) passed.
- [ ] Keep P02 deferred until the maintainer resumes the writing review.
- [ ] Collect maintainer feedback and review outstanding corrections before closing the milestone.

## v0.8.0 — Fixes from practical use in progress

Start from the [five-skill improvement plan](evals/improvement-plan.md). The earlier P11 handoff, P01 CI evidence and P05 walkthrough checks are recorded there. Preserve first attempts and keep the [selection comparison](evals/results/selection-02.md) separate from practical feedback.

- [x] P03 — [Clarify static file inspection](evals/results/static-review-01.md) and test a command correction, a valid default and a cross-guide comparison in isolated directories.
- [x] P01 and P11 — The [status and handoff recheck](evals/results/status-handoff-01.md) preserved tested revisions and permissions. Automatic selection of session-handoff remains unconfirmed.
- [x] P08 — The [reply review](evals/results/reply-review-01.md) covered bilingual drafts, an English-only override and a single-sentence edit. The real reviewer trial in v0.7.0 remains open.

## v0.9.0 — Broader testing and stabilization

Test workflows that combine skills, such as checking project status before preparing a handoff. Repeat installation, upgrade and recovery checks. Compare fresh evaluation results with earlier runs and report practical feedback separately.

## v1.0.0 — Future stable release

Stay on 0.x until the maintainer reviews the evidence and explicitly confirms readiness for a stable release.

- [ ] Every skill has been tried on a real task.
- [ ] Feedback from practical use has been collected and reviewed.
- [ ] Critical issues found during testing have been fixed and the fixes verified.
- [ ] Workflows that combine skills have been tested.
- [ ] The maintainer is satisfied with the practical results and approves the move to v1.0.0.
