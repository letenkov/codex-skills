# Changelog

## Unreleased

## 0.11.0 - 2027-01-02

[GitHub prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.11.0) · [Release notes](RELEASE_NOTES.md)

### Changed

- Plan a single feature per release with [github-release](skills/github-release/SKILL.md). Agree on included and deferred work, choose an accurate title and recheck both against the final changes.
- Require explicit approval for bundling independent features or changing an approved title. Keep publication permission separate.

## 0.10.0 - 2027-01-02

[GitHub prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.10.0) · [Release notes](https://github.com/letenkov/codex-skills/blob/afb9b5520eecbe8df05374b6d225e2eaa59bb2b72c587e39d6ff590fca99e1ea/RELEASE_NOTES.md)

### Added

- Add [impeccable-audit](skills/impeccable-audit/SKILL.md) for website design reviews and Impeccable scan triage.

### Changed

- Check native issue types separately from labels in [github-projects](skills/github-projects/SKILL.md). Use `--require-issue-types` to report missing types when the project requires them.
- Extend [github-release](skills/github-release/SKILL.md) with a project-specific checklist covering planning, verification, publication and closeout. Site, article and announcement checks apply only where relevant.

### Tests and documentation

- Record the [control comparison](evals/results/control-06.md), [issue-type checks](evals/results/github-projects-01.md) and [upgrade rehearsal](UPGRADING.md#upgrade-rehearsal-from-v090).

## 0.9.0 - 2027-01-02

[GitHub prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.9.0) · [Release notes](https://github.com/letenkov/codex-skills/blob/7f113156f74ba4c64deb61045af44f622a71f30522153b6cf52b1c7c69efe5a4/RELEASE_NOTES.md)

### Added

- Add [reg-ru](skills/reg-ru/SKILL.md) for registrar DNS changes and delegation checks.
- Add [cloudflare-dns](skills/cloudflare-dns/SKILL.md) for DNS migrations, forwarding, mail authentication and unused-domain protection.
- Add [github-branding](skills/github-branding/SKILL.md) for repository covers, profile images, README banners and favicons.
- Add [github-pages](skills/github-pages/SKILL.md) for static publishing, custom domains, HTTPS and deployment checks.
- Add [changelog-maintainer](skills/changelog-maintainer/SKILL.md) for grouped Unreleased entries, dated versions and evidence links.
- Add [github-projects](skills/github-projects/SKILL.md) for board setup, issue maintenance and a read-only audit of single-repository GitHub Projects.

### Changed

- [github-release](skills/github-release/SKILL.md) traces event filters, helper scripts and job conditions to distinguish tag pushes from release publication, even on the same commit.
- [reg-ru](skills/reg-ru/SKILL.md) now retries empty, failed or conflicting DNS lookups, preserves earlier observations and supports optional Google and Cloudflare checks with `--doh`.
- After a nameserver save times out, `reg-ru` distinguishes the registrar request, parent NS delegation and cached answers before considering a retry.
- `reply-in-context` now distinguishes pasted reviewer comments from the author's updates and clarifies the default bilingual GitHub preview.
- Clarify when to use `documentation-audit` for distinct guides and `readme-maintainer` for README checks against code, tests or manifests.
- `readme-maintainer` now covers short, advice-only questions about localized README commands and distinguishes defaults from optional settings. For static reviews it checks the parser or manifest without invoking the application, including `--help`.
- `project-onboarding` now identifies the inspected revision, distinguishes snapshot plans from current milestones and connects a walkthrough to a focused check.
- `project-status` now reports which revisions and acceptance criteria each relevant check covered. Its instructions distinguish missing evidence from proposed checks and preserve limits on the next action.
- `session-handoff` now distinguishes past actions from current permissions and proposed checks from agreed criteria. It identifies linked checkouts by branch and commit without exposing local paths.
- Updated the `threads-text-check` instructions to reflect the text validation rules verified against `threads-mcp` v0.14.0. The counting algorithm is unchanged.
- `project-status` and `session-handoff` now check relevant Git worktrees for local changes even when the current checkout is clean.

### Tests and documentation

- Expand the [evaluation corpus](evals/README.md) to 99 cases and add isolated static file reviews to the optional runner.
- Document the [candidate evaluation](evals/results/control-05.md), [known limitations](https://github.com/letenkov/codex-skills/blob/7f113156f74ba4c64deb61045af44f622a71f30522153b6cf52b1c7c69efe5a4/RELEASE_NOTES.md#known-limitations) and [upgrade rehearsal](UPGRADING.md#upgrade-rehearsal-from-v060).

## [0.6.0](https://github.com/letenkov/codex-skills/releases/tag/v0.6.0) - 2026-12-31

### Added

- A [task catalog](CATALOG.md) with an example and expected outcome for each of the 11 skills.
- A [compatibility and recovery guide](UPGRADING.md) and a [review of upgrade and evaluation results](https://github.com/letenkov/codex-skills/blob/v0.6.0/RELEASE_NOTES.md).
- Offline tests for catalog coverage, named prompts and documentation links.

## [0.5.0](https://github.com/letenkov/codex-skills/releases/tag/v0.5.0) - 2026-12-30

### Added

- A skill evaluation protocol with 39 synthetic scenarios covering all 11 skills.
- Offline scenario validation, prompt export and scoring of reviewed observations.
- An opt-in Codex CLI runner with separate development, selection and control runs, a reviewed 11-case pilot and a 22-case control report.

### Changed

- Clarified when to use four skills for short requests and recorded a paired comparison on six new cases.
- Clarified README review scope, concrete uses for announced features and planning for paired résumé files.

### Known limitations

- Automatic selection missed five expected skills in 22 control cases. Changing descriptions produced no gains on a separate six-case comparison. See the [v0.5.0 release notes](https://github.com/letenkov/codex-skills/releases/tag/v0.5.0).

## [0.4.0](https://github.com/letenkov/codex-skills/releases/tag/v0.4.0) - 2026-12-30

### Added

- [Documentation Audit](skills/documentation-audit/SKILL.md) for cross-document consistency checks and evidence-based corrections.
- [Project to Post](skills/project-to-post/SKILL.md) for platform-specific social drafts grounded in project sources.
- [Session Handoff](skills/session-handoff/SKILL.md) for transferring task context, decisions and verification results to another chat or teammate.

## [0.3.0](https://github.com/letenkov/codex-skills/releases/tag/v0.3.0) - 2026-12-30

### Added

- [GitHub Release](skills/github-release/SKILL.md) for staged preparation, merge and publication with tag, CI and asset verification.
- [Project Onboarding](skills/project-onboarding/SKILL.md) for a first look at an unfamiliar repository, with a walkthrough and local verification steps.
- [Project Status](skills/project-status/SKILL.md) for progress reports that distinguish local changes, verified results and published releases.
- [README Maintainer](skills/readme-maintainer/SKILL.md) for read-only audits and targeted updates based on project files.

## [0.2.0](https://github.com/letenkov/codex-skills/releases/tag/v0.2.0) - 2026-12-30

### Added

- Catalog status, backup discovery and file comparisons with an optional summary.
- Uninstall with a verified backup and restore with protection for newer edits.
- A skill generator with preview, UI metadata and README registration.
- A [roadmap](ROADMAP.md) and isolated management tests.

### Fixed

- Preserve edits made during installation when verification triggers a rollback.
- Require the full `--update` and `--replace` options before replacing an installed copy.

## [0.1.0](https://github.com/letenkov/codex-skills/releases/tag/v0.1.0) - 2026-12-30

### Added

- Four personal Codex skills for [editing drafts](skills/humanize-text/SKILL.md), [drafting replies](skills/reply-in-context/SKILL.md), [formatting résumés](skills/resume-formatting/SKILL.md) and [checking Threads text length](skills/threads-text-check/SKILL.md).
- A [catalog validator](scripts/check.py) for skill names, instructions, UI metadata, README entries and local links.
- A [skill installer](scripts/install.py) with previews, explicit updates, backups and recovery after failed verification.
- Automated tests for the catalog, installer, Threads character counts and résumé generation. GitHub Actions runs the checks on pull requests and pushes to main.
- [Setup and recovery instructions](README.md) and a [contribution guide](CONTRIBUTING.md).
- The [MIT License](LICENSE) for the code, skill instructions and documentation.
