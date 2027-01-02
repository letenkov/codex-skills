# v0.11.0 — Release Planning

[Prerelease published on 2 January 2027](https://github.com/letenkov/codex-skills/releases/tag/v0.11.0). Only [github-release](skills/github-release/SKILL.md) changes among the 18 skills.

## What changed

- Plan one feature per branch, PR and release. Keep its tests and documentation with it. Combining independent features requires explicit approval.
- Review what ships and what stays out. Compare the agreed scope with the final changes, including reversions and work already merged.
- Get two or three concise title options and a recommendation when you need a name. If you have already chosen the exact title, the skill checks it against the release contents.
- Confirm the exact title before remote draft changes or publication. A changed title requires fresh approval. Scope and title approval alone leave publication pending.

## Try it

> $github-release Plan a release for PDF invoice downloads. The guide and tests are ready. Scheduled delivery is deferred. Suggest titles and list the decisions I need to make. Review only.

Expect a plan that keeps scheduled delivery out of the release and asks you to confirm the scope and title.

## Upgrade from v0.10.0

Follow [setup](README.md#setup) in the v0.11.0 checkout. Preview the changes and inspect local edits before updating.

```sh
python scripts/install.py github-release --dry-run
python scripts/diff.py github-release --stat
```

After preserving local edits, run `python scripts/install.py github-release --update`. Keep the backup path for [recovery](UPGRADING.md). See the [upgrade rehearsal](UPGRADING.md#upgrade-rehearsal-from-v0100).

## Verification

All four [planning scenarios](evals/results/release-planning-01.md) met the expected selection and answer checks in read-only sessions.

## Known limitations

These instructions guide the assistant. They do not enforce branch protections or block GitHub Actions. Automatic selection can miss short requests. Use `$github-release` explicitly when the workflow matters.
