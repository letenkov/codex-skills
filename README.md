# Codex Skills

A personal collection of skills for Codex. [Choose a skill by task](CATALOG.md) or [check compatibility and upgrade an existing installation](UPGRADING.md).

- [changelog-maintainer](skills/changelog-maintainer/SKILL.md) groups verified changes, preserves unreleased work and checks version dates and evidence links.
- [cloudflare-dns](skills/cloudflare-dns/SKILL.md) checks delegation, HTTPS, mail routing and SPF, DKIM and DMARC records.
- [documentation-audit](skills/documentation-audit/SKILL.md) traces reader workflows across guides and checks conflicting claims, missing steps and broken links against project files.
- [github-branding](skills/github-branding/SKILL.md) prepares and checks organization profile READMEs, avatars, social previews, README banners and project icons.
- [github-pages](skills/github-pages/SKILL.md) configures static hosting and checks DNS, HTTPS, workflow artifacts and deployed revisions.
- [github-projects](skills/github-projects/SKILL.md) audits board visibility and reconciles drafts, native issue types, labels, milestones and completion evidence.
- [github-release](skills/github-release/SKILL.md) coordinates the [release lifecycle](skills/github-release/references/lifecycle.md) with one feature per release by default, agreed scope, title options, explicit title approval and publication checks.
- [humanize-text](skills/humanize-text/SKILL.md) edits drafts and translations while preserving facts and the author's voice. On request, it checks the text with PR-CY and revises it to bring the score closer to a target or to the original text's score.
- [impeccable-audit](skills/impeccable-audit/SKILL.md) reviews existing interfaces for AI slop and prioritizes findings by user impact.
- [project-onboarding](skills/project-onboarding/SKILL.md) explains what a repository does, traces a typical workflow and points to the files and commands to start with.
- [project-status](skills/project-status/SKILL.md) checks progress against the agreed milestone, identifies blockers and recommends a next step based on verified work.
- [project-to-post](skills/project-to-post/SKILL.md) turns verified project changes into drafts for Threads, LinkedIn and Telegram.
- [readme-maintainer](skills/readme-maintainer/SKILL.md) checks README instructions, examples and links against the project and applies requested corrections.
- [reply-in-context](skills/reply-in-context/SKILL.md) drafts replies that match the language and tone of an ongoing conversation and respect earlier agreements.
- [reg-ru](skills/reg-ru/SKILL.md) checks REG.RU delegation, parent DS and rollback readiness. Its [DNS comparison script](skills/reg-ru/scripts/check_dns.py) retries ambiguous results from two resolvers and supports optional DNS over HTTPS checks.
- [resume-formatting](skills/resume-formatting/SKILL.md) prepares a two-page résumé for job applications from a master résumé and checks the text, layout, and contact details in both Word and PDF.
- [session-handoff](skills/session-handoff/SKILL.md) prepares a brief for a new chat or teammate with decisions, verified results, outstanding work and the next step.
- [threads-text-check](skills/threads-text-check/SKILL.md) checks the length of Threads posts and replies locally using the counting rules in `threads-mcp`, including how it counts emoji and line breaks.

Each skill has its own directory under `skills/`. The `SKILL.md` file contains the instructions, and `agents/openai.yaml` controls how Codex displays the skill.

This repository is the source of truth. Changes here do not automatically update the installed copies in `~/.codex/skills/`.

This checkout prepares [v0.11.0 — Release Planning](RELEASE_NOTES.md). The latest published [prerelease](https://github.com/letenkov/codex-skills/releases/tag/v0.10.0) includes 18 skills. [v0.6.0](https://github.com/letenkov/codex-skills/releases/tag/v0.6.0) remains the latest stable release.

## Setup

Use Python 3.12 and a JDK 21 with both `java` and `javac` on your PATH. The validator and installer need only Python and PyYAML. The full test suite also uses python-docx, pypdf and the JDK.

Run these commands in a macOS or Linux shell. If you already have a checkout, start in its root directory and skip the first two commands.

```sh
git clone https://github.com/letenkov/codex-skills.git
cd codex-skills
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/check.py
```

## Install and update

Preview the changes, then choose one skill or the whole collection.

```sh
python scripts/install.py --all --dry-run
python scripts/install.py humanize-text
python scripts/install.py --all
```

The installer validates the catalog and compares files under `${CODEX_HOME:-$HOME/.codex}/skills/`. It skips identical copies and leaves unrelated skills alone. A dry run lists new, unchanged and different skills without writing to the destination. If any selected copy differs, the default command stops before installing anything.

Review the reported files and merge any changes you want to keep into the repository first. To replace a particular installed copy, run:

```sh
python scripts/install.py humanize-text --update
```

Each replacement moves the previous directory to a unique `skill-backup-*/<skill-name>` under the Codex home directory. Save the printed path. If verification fails after replacement, the installer tries to save the failed copy in a separate backup and restore the previous directory. If either step fails, inspect the destination and the printed backup paths before retrying. Updates run one skill at a time. Earlier successful installs remain in place if a later one fails.

## Inspect local skills

```sh
python scripts/list.py
python scripts/list.py --backups
python scripts/diff.py --all --stat
python scripts/diff.py humanize-text
```

The list covers the repository catalog only. Each installation is missing, matching or modified. The diff shows local edits as additions. Use `--stat` to avoid printing private file contents. Binary changes appear by filename only. Exit codes are 0 for a match, 1 for differences or missing installations and 2 for errors.

## Uninstall and restore

```sh
python scripts/uninstall.py humanize-text --dry-run
python scripts/uninstall.py humanize-text
python scripts/list.py --backups
```

Uninstall moves one skill into a backup, including local edits. To recover a copy from an update or uninstall, set `BACKUP` to the exact printed skill path under your Codex home. Review its contents before restoring. The backup may contain local changes that have never passed catalog validation.

```sh
python scripts/restore.py "$BACKUP" --dry-run
python scripts/restore.py "$BACKUP"
```

Restore keeps the original backup. If a different copy is installed, review it first. Use `--replace` to save that copy in a new backup before restoring. The tools ignore Python caches and Finder metadata. They support catalog skills only and reject symbolic links in managed paths.

## Create a skill

Preview the template in a working checkout. Remove `--dry-run` to create the files and add the README entry.

```sh
python scripts/new.py example-review --dry-run \
  --description "Review sample notes when checking dates." \
  --instructions "Compare each date with the supplied timeline and flag discrepancies."
```

Review the generated instructions and UI prompt, then follow the [contribution guide](CONTRIBUTING.md) to validate and install the skill. Generation does not install it.

## Example prompts

For short requests, name the skill when its workflow matters. In a [paired selection test](evals/results/selection-01.md), Codex answered a sentence edit and a README correction correctly without opening the expected skills.

- `$documentation-audit` Compare the setup guide, API reference and examples. Report discrepancies with file locations and suggested fixes.
- `$github-branding` Check why our uploaded repository cover is missing from the README. Leave GitHub unchanged.
- `$github-pages` Check why our docs domain fails after a successful Pages build. Leave DNS and GitHub unchanged.
- `$github-release` Prepare local release notes for the next version and list any blockers. Leave GitHub unchanged.
- `$humanize-text` Edit the attached draft in my voice. Keep all dates and measurements.
- `$impeccable-audit` Review the homepage and pricing page for generic design patterns. Leave the site unchanged.
- `$project-onboarding` Take a look at this project. Where should I start reading, and how can I check it locally?
- `$project-status` What have we completed since the last release, what remains and what should we do next?
- `$project-to-post` Draft a Threads post about the latest release. Ask how others solve the same problem and omit links.
- `$readme-maintainer` Update the README examples to match the current CLI and preserve unrelated edits.
- `$reply-in-context` Draft a reply to the latest review comment in this thread. Leave it unsent.
- `$resume-formatting` Prepare a two-page résumé from the attached master and check the contact links.
- `$session-handoff` Prepare a brief I can paste into a new chat. Include local changes, test results and what still needs approval.
- `$threads-text-check` Check this draft locally and tell me how much space remains.

The [résumé build guide](skills/resume-formatting/references/build.md) describes the supported Word template and the separate PDF export step. The [Threads checker](skills/threads-text-check/SKILL.md) runs locally and does not publish posts.

## Development checks

```sh
python scripts/check.py
python -m unittest discover -s tests -v
```

GitHub Actions runs both commands on pull requests and pushes to `main`. The catalog check covers names, frontmatter, UI metadata, README entries and local inline Markdown links. The tests use temporary directories and synthetic documents. They do not require a Codex account or a PDF renderer.

For each changed skill, also run the installed skill-creator validator as described in [AGENTS.md](AGENTS.md).

## Skill evaluations

Run `python scripts/evals.py` to validate the synthetic scenarios. The [evaluation protocol](evals/README.md) explains how to export prompts and score reviewed observations. The offline checks do not run a model.

Preview the development cases with `python scripts/run_evals.py`. Only `--run` starts metered Codex sessions. See the [release notes](RELEASE_NOTES.md) for compatibility and known limitations.

In [run 06](evals/results/control-06.md), all 36 answers met the content checks and 34 selected the exact skills. The [GitHub Projects follow-up](evals/results/github-projects-01.md) tested the later issue-type update separately.

## Project documentation

See the [roadmap](ROADMAP.md) for milestones, the [contribution guide](CONTRIBUTING.md) for the development workflow and the [changelog](CHANGELOG.md) for user-visible changes.

## License

The code, skill instructions and documentation are available under the [MIT License](LICENSE).
