---
name: changelog-maintainer
description: Write, update, reformat or audit a repository CHANGELOG.md, including Unreleased entries, evidence links and dated version sections. Use for requests to match another project's changelog style. Skip GitHub release publication, standalone release announcements and general progress reports.
---

# Changelog Maintainer

Write the changelog in the repository's language. Reply to the user in their language. For review-only requests, report proposed corrections without changing files.

## Establish scope

Read the project instructions, current changelog and any requested style reference. Check the working tree, existing edits, latest verified release or baseline, and the changes since it. If only supplied notes are available, use those facts and identify what could not be verified. Preserve unrelated edits and older entries.

When a reference is provided, copy its heading hierarchy, ordering, date style, voice, spacing and link conventions. Never transfer its product details, dates, issue numbers, URLs or private context. Check whether a release parser relies on the headings before changing them.

## Organize entries

Follow established conventions first. For a new journal or a request for the grouped format, use this structure with only relevant sections.

```markdown
# Changelog

## Unreleased

### Added

- Add a CSV export guide with a sample file.

### Fixed

- Preserve quoted commas when importing customer names (#42).

## 1.2.0 — 2026-03-10

### Changed

- Raise the default batch size from 50 to 100 rows.
```

- Keep Unreleased first and order versions newest first. Use an em dash and an ISO date for a confirmed version. Keep an engineering baseline explicitly labeled. A build version, tag, planned milestone or successful test alone does not establish a public release.
- Keep changes under Unreleased until a version cut is requested or confirmed. When cutting a version, move only entries in scope and leave later work under Unreleased. Preserve the difference between a draft and published history.
- Use Added for new capabilities, Changed for modified behavior, Fixed for corrections and Removed for deleted features. Use Tests and Documentation for substantial standalone verification or guidance. Preserve security and migration notes. Skip empty categories and duplicate entries.
- Start bullets with an imperative verb in English. Describe the observable effect, affected users and any required action. Prefer one change per entry. Group related commits and omit routine merge noise. Separate tests that were added from tests actually run.
- Link to the exact guide, migration, test or decision. Use repository issue numbers only when the mapping is verified. For a migration or private tracker, prefer a stable task key linked to a local document. Never infer an issue number from a task key.

## Verify

Compare each claim to the diff, code, issue or recorded check. Confirm the tested revision and distinguish local validation from CI. Check local paths and anchors, run the repository's documentation checks and inspect the final diff. Preserve public information boundaries. Flag missing evidence instead of inventing dates or links. Report changed sections and checks performed. A changelog request does not authorize commits, tags, pushes, releases or external posts.
