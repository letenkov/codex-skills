# Codex Skills roadmap

The [changelog](CHANGELOG.md) records shipped changes. The milestones below describe the intended order of work. Future versions may change after testing.

## v0.1.0 — Released

Four personal skills, catalog validation, installation with backups, automated tests and GitHub Actions. See the [first release](https://github.com/letenkov/codex-skills/releases/tag/v0.1.0).

## v0.2.0 — Manage local skills

Finish the management tools before expanding the catalog.

- List repository skills and distinguish missing, matching and modified installations.
- Compare installed files with the repository, including added, removed and binary files.
- Uninstall a selected personal skill into a backup. Restore a specific backup without losing a newer local edit.
- Generate a skill directory, UI metadata and README entry from a template without overwriting existing work.
- Document and test previews, error cases and recovery with a temporary Codex home.

Acceptance requires a complete create, install, edit, compare, uninstall and restore cycle. Verify that unrelated skills and system directories stay unchanged and that a generated example passes both validators. Run the existing tests before release.

## v0.3.0 — Project and GitHub workflows

Evaluate project onboarding, status reports, release preparation and README maintenance. Check existing skills for overlap. Start with one project and verify every reported change against its source. Keep publication separate from preparation.

## v0.4.0 — Documentation and communication

Prioritize documentation audits, source-based project posts and session handoffs. Consider task decomposition, decision records and résumé tailoring if existing skills leave a gap. Test with synthetic inputs and review drafts before sending.

## v0.5.0 — Behavior evaluations

Build a repeatable set of positive and out-of-scope requests. Record expected behavior, observed results and failures separately from script tests. Include cases for factual accuracy, private data and publication consent.

## v1.0.0 — Stable collection

Document compatibility and upgrades, verify recovery from a previous installation and review evaluation results. Prepare a public catalog with examples and check its links before publication.
