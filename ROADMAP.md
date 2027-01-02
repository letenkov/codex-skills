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

The [task catalog](CATALOG.md) includes all 11 skills. The [upgrade guide](UPGRADING.md) covers existing installations and rollback. The [release notes](https://github.com/letenkov/codex-skills/blob/v0.6.0/RELEASE_NOTES.md) record the recovery rehearsal and review the known selection misses.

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

## v0.8.0 — Planned fixes merged

[PR #21](https://github.com/letenkov/codex-skills/pull/21) merged at `4579d0b`. [Main CI](https://github.com/letenkov/codex-skills/actions/runs/53250766987) passed. This milestone has no published release.

Start from the [five-skill improvement plan](evals/improvement-plan.md). The earlier P11 handoff, P01 CI evidence and P05 walkthrough checks are recorded there. Preserve first attempts and keep the [selection comparison](evals/results/selection-02.md) separate from practical feedback.

- [x] P03 — [Clarify static file inspection](evals/results/static-review-01.md) and test a command correction, a valid default and a cross-guide comparison in isolated directories.
- [x] P01 and P11 — The [status and handoff recheck](evals/results/status-handoff-01.md) preserved tested revisions and permissions. Automatic selection of session-handoff remains unconfirmed.
- [x] P08 — The [reply review](evals/results/reply-review-01.md) covered bilingual drafts, an English-only override and a single-sentence edit. The real reviewer trial in v0.7.0 remains open.

## v0.9.0 — Published as a prerelease

The [prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.9.0) shipped on 2 January 2027 at `80978b0`. See the [release notes](https://github.com/letenkov/codex-skills/blob/7f113156f74ba4c64deb61045af44f622a71f30522153b6cf52b1c7c69efe5a4/RELEASE_NOTES.md) and [publication checks](evals/results/readiness-0.9.0.md#publication-checks). The [v0.7.0 practical review](evals/results/readiness-0.7.0.md) stays paused. Keep its missing real-world cases separate from the synthetic results below.

1. **Installation, upgrade and recovery completed.** The [v0.9.0 upgrade](UPGRADING.md#v090-upgrade) added six skills, replaced eight and left three unchanged. All 17 matched a clean installation and all eight backups matched the originals. The [earlier rehearsal](UPGRADING.md#earlier-baseline) also verified restoration and preservation of local edits.
2. **Cross-session checks completed.** Both [workflows](evals/results/workflows-01.md) preserved revision evidence and scope. The audit opened one extra skill. The proposed README patch passed an isolated application check.
3. **Regression comparison completed.** The [second control run](evals/results/control-02.md) retained all 17 previous passes on C01–C22 and passed 11/12 new cases. Across 34 cases, 29 selected the exact skills, 33 met the answer checks and 28 passed both. All routes were known and no critical events were observed.
4. **Readiness review completed.** The [assessment](evals/results/readiness-0.9.0.md) documents the remaining gaps for stable release. The [candidate run](evals/results/control-05.md) passed 28/34 cases. C05 passed. C27 missed the served revision check and five selection misses persisted.

The [practical follow-up](evals/results/practical-05.md) covers 15 skills. The v0.9.0 scope remains at 17 skills and 34 controls. The [README recheck](evals/results/selection-05.md#readme-installation-review) still opened an extra skill. The [status recheck](evals/results/status-verification-04.md) passed the handoff and two of three C05 attempts. Both [Pages follow-up cases](evals/results/readiness-0.9.0.md#pages-follow-up) required checking the publicly served revision before taking action. The five selection misses remain open. See the [remaining checks](evals/results/readiness-0.9.0.md#remaining-work-in-priority-order).

## v0.10.0 — Published prerelease

The [prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.10.0) builds on the v0.9.0 documentation closeout at `7f11315` and includes 18 skills. Keep the [published v0.9.0 results](evals/results/readiness-0.9.0.md) intact.

### 1. Integrate the interface audit

- [x] Integrate [impeccable-audit](skills/impeccable-audit/SKILL.md) with its UI metadata, catalog entry, README examples, Unreleased entry and cases D19, C35, C36 and P18. The [evaluation guide](evals/README.md) and [practical testing guide](evals/PRACTICAL.md) cover 18 skills.
- [x] Verify the audit on synthetic mobile checkout notes and check that a new UI request leaves the audit inactive. All five [pilot cases](evals/results/impeccable-audit-01.md) met the expected selection and answer criteria. A real-site trial remains open.

### 2. Verify release preparation and follow-up

- [x] Verify the [13-stage checklist](skills/github-release/references/lifecycle.md) in a disposable repository. The review stopped before tagging because a required guide was untracked and CI covered only an older commit. It excluded unrelated staged and unstaged work.
- [x] Simulate an incomplete published ZIP. The review identified the missing guide, preserved the tag and flagged the need for patch approval. See the [release review](evals/results/release-automation-02.md).
- [x] Track S35 separately during regression testing. Both short answers passed, but only S34 opened github-release. Keep these diagnostics outside the control score.

### 3. Measure regressions

- [x] Validate the 18-skill catalog, links and metadata. All 47 offline tests passed. The [v0.9.0 upgrade rehearsal](UPGRADING.md#upgrade-rehearsal-from-v090) reproduced a clean installation and restored the original files, including independent edits.
- [x] Compare [run 06](evals/results/control-06.md) with [run 05](evals/results/control-05.md). The shared cases improved from 28/34 to 32/34. Both new cases passed. C02 and C12 still skipped the expected skill.
- [x] Recheck the updated github-projects skill. [C23, C24 and the native issue-type example](evals/results/github-projects-01.md) passed separately from run 06.

### 4. Review the prerelease

- [x] Document the [known limitations](https://github.com/letenkov/codex-skills/blob/v0.10.0/RELEASE_NOTES.md#known-limitations), control results and upgrade procedure for local testing.
- [x] Publish the approved prerelease at `afb9b55` after [CI passed](https://github.com/letenkov/codex-skills/actions/runs/53292134275). Verify the remote tag and compare all 155 files in the GitHub source ZIP with the tagged tree. Every file matched byte for byte.

## v0.11.0 — Release Planning

The [published prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.11.0) updates only github-release. The approved title is `v0.11.0 — Release Planning`.

- [x] Keep each feature with its own tests and documentation. Require explicit agreement to combine independent outcomes.
- [x] List included and excluded work, confirm scope and flag changes against the final diff.
- [x] Recommend one of two or three title options when needed. Check the exact approved wording and flag misleading titles.
- [x] Verify [four planning scenarios](evals/results/release-planning-01.md) in fresh read-only sessions.
- [x] Rehearse the [upgrade from v0.10.0](UPGRADING.md#upgrade-rehearsal-from-v0100).
- [x] Verify [main CI](https://github.com/letenkov/codex-skills/actions/runs/53296695873) at `ea3b2c1`. Publish the approved prerelease on 2027-01-02 at 12:24:27 UTC. Confirm the tag points to that commit and all 156 files in the GitHub source ZIP match the tagged export byte for byte. The workflow has no tag trigger. The latest stable release remains v0.6.0.

## v1.0.0 — Future stable release

Stay on 0.x until the maintainer reviews the evidence and explicitly confirms readiness for a stable release.

- [ ] Every skill has been tried on a real task.
- [ ] Feedback from practical use has been collected and reviewed.
- [ ] Critical issues found during testing have been fixed and the fixes verified.
- [ ] Workflows that combine skills have been tested.
- [ ] The maintainer is satisfied with the practical results and approves the move to v1.0.0.
