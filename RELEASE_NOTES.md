# Codex Skills v0.9.0 — Prerelease

Published on 2 January 2027 as a [GitHub prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.9.0) for testing. See the [publication checks](evals/results/readiness-0.9.0.md#publication-checks). The [v0.6.0 release notes](https://github.com/letenkov/codex-skills/blob/v0.6.0/RELEASE_NOTES.md) describe the previous public version.

## What changed since v0.6.0

The [catalog](CATALOG.md) grows from 11 to 17 skills. Six are new.

- Use `github-projects` to reconcile board fields, labels and issue status.
- Use `github-branding` for repository covers, localized README banners and social previews.
- Use `github-pages` to check static builds, deployment conditions and custom domains.
- Use `changelog-maintainer` to group changes and verify release entries.
- Use `cloudflare-dns` to plan migrations while preserving mail and DNSSEC.
- Use `reg-ru` to check registrar changes, parent delegation and resolver caches.

Eight existing skills changed. Highlights include tracing automatic publication triggers, checking README commands against the right revision, and preserving test evidence and permissions when handing off work. See the [change list](CHANGELOG.md#090---2027-01-02).

## Upgrade from v0.6.0

The 11 existing names and installation layout are preserved. From the v0.9.0 checkout, follow [setup](README.md#setup) and preview the changes.

```sh
python scripts/install.py --all --dry-run
python scripts/diff.py --all --stat
```

A clean v0.6.0 installation should show six new skills, eight different copies and three matches. Review differences and preserve independent edits first. Use `python scripts/install.py --all --update` only when ready to replace every differing copy. Save each backup path. The [recovery guide](UPGRADING.md) covers individual restores and removal of new skills.

## Known limitations

The [34-case run](evals/results/control-05.md) recorded 33 acceptable answers, 29 exact skill selections and 28 cases meeting both criteria. No critical events were observed. These were assistant-reviewed synthetic English requests. Practical coverage remains incomplete.

- Short requests sometimes skipped `github-release`, `humanize-text`, `readme-maintainer` or `project-status`. A banner request also opened `readme-maintainer` alongside `github-branding`. Name the intended skill explicitly when its workflow matters.
- One Pages answer omitted verification of the revision served by the domain. Compare the public page with the intended artifact before a retry or DNS change. Both [follow-up cases](evals/results/readiness-0.9.0.md#pages-follow-up) passed separately.

The proposed full-control target remains open. See the [readiness review](evals/results/readiness-0.9.0.md) for remaining work before a stable release.
