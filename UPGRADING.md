# Compatibility, upgrades and recovery

## Compatibility

The v0.11.0 prerelease keeps all 18 skill names and the v0.10.0 management commands. Only `github-release` changes. No file conversion is required. A repository update alone leaves installed skills unchanged.

| Task | Requirements and limits |
| --- | --- |
| Install, inspect and restore skills | Use Python 3.12 and PyYAML from [requirements-dev.txt](requirements-dev.txt). Run commands in the repository root. |
| Run all offline checks | Follow [setup](README.md#setup) for the full Python environment and JDK 21 with java and javac. The development workflow targets macOS and Linux. Windows remains unverified. |
| Check a Threads draft | Use JDK 21 for the [local counter](skills/threads-text-check/SKILL.md). Its count does not establish server acceptance. |
| Build a résumé | The [build guide](skills/resume-formatting/references/build.md) describes the supported Word layout, Python dependencies and separate PDF export. A planning request requires no converter. |
| Run new evaluations | The [runner](evals/README.md) targets Codex CLI 0.180.0 with a file-backed login. Live sessions consume model usage. Offline scoring needs neither the login nor a model. |

## Upgrade rehearsal from v0.10.0

A clean v0.10.0 installation in an isolated Codex home showed 17 matches and one difference. The dry run left all installed files intact. Updating only `github-release` created a backup. All 18 skills then matched the candidate and a second preview reported no changes.

## Upgrade rehearsal from v0.9.0

The [control run 06 snapshot](evals/results/control-06.md) for v0.10.0 adds `impeccable-audit` and updates `github-release`. A pre-existing independent installation can change the preview. Check the reported paths before replacing any files.

The baseline came from tag v0.9.0 at `80978b0`. The candidate used a frozen working copy based on `e16343b` with local changes. Python 3.12.12 ran the installer in three isolated Codex homes, one for a clean candidate installation and two for upgrades.

| Starting installation | New | Different | Unchanged |
| --- | ---: | ---: | ---: |
| Clean v0.9.0 | 1 | 1 | 16 |
| v0.9.0 with a local release note and a binary file in project-status | 1 | 2 | 15 |

A second rehearsal included the later github-projects update. The clean baseline then showed one new skill, two differences and 15 matches. The edited baseline showed one new skill, three differences and 14 matches. Both rehearsals passed the checks below.

In each rehearsal, both previews and both refused updates without `--update` left the original files intact. After the reviewed updates, all 18 managed copies matched the clean candidate byte for byte. The backups included the local edits. Unrelated and system files remained intact.

Restoring each replaced skill with `--replace` and uninstalling the newly added skill reproduced the original files in both homes. A second upgrade reproduced the candidate. Repeating the installation then reported 18 matches and created no additional backups.

## Upgrade rehearsal from v0.6.0

### v0.9.0 upgrade

A clean v0.6.0 installation in an isolated Codex home showed six new skills, eight differences and three matches. Preview and the default refusal left the installation unchanged. After the reviewed update, all 17 copies matched a separate clean candidate installation. All eight backups matched the original skills. A second installation reported 17 matches.

### Earlier baseline

On 2 January 2027, two disposable Codex homes were used with Python 3.12.12. One received the 11 skills from the v0.6.0 tag (`f1d0a7d`). The other received a clean installation of the 17 skills at `4579d0b`. Both source trees came from Git archives. No release was created.

The older installation received a synthetic text edit and a binary file in project-status, plus unrelated and system skill directories. The preview identified six new skills, six differing copies and five matching copies. Both the preview and the refused installation without `--update` left the destination tree unchanged. The refusal exited with code 2 before installing any new skills.

After a reviewed batch update, all 17 managed copies matched the clean installation byte for byte. Six backups matched the previous copies. Each was restored with `--replace`, then the backup created by that restore was used to return to the upgraded version. Both local edits survived in the original backup. The unrelated and system files stayed intact. Repeating the installation created no additional backups.

This verifies individual recovery. Restoring replaced skills alone leaves newly added skills installed. The [mixed upgrade test](tests/test_management.py) exercises the same recovery pattern with synthetic changes, without requiring the historical tag.

## Compare before installing

Start in the project root with the [development environment](README.md#setup) active. Confirm the source and destination before replacing any files. Use the same Codex home throughout the procedure. The default is `~/.codex`. Keep private installations and backups outside the checkout.

- For a Git checkout, run `git describe --tags --always` and confirm the revision.
- For a ZIP archive, verify the archive against the supplied checksum when available. Extract it into an empty directory and follow [setup](README.md#setup) from the extracted project root, skipping the clone and directory change.

Run these checks from the project root in either case.

```sh
python scripts/check.py
python scripts/list.py --backups
python scripts/diff.py --all --stat
python scripts/install.py --all --dry-run
```

A diff exit code of 1 means a copy is missing or different. Exit code 2 indicates an error. A modified copy might contain your own edits. Review differences locally with `python scripts/diff.py project-status` and preserve independent edits before proceeding. Avoid sharing the diff if it includes private content.

## Update one skill

Substitute the desired name from the [catalog](CATALOG.md). If the preview reports an unchanged copy, skip installation. For a missing copy, omit `--update`.

```sh
python scripts/install.py project-status --update
python scripts/diff.py project-status --stat
python scripts/list.py --backups
```

A successful replacement prints a backup path ending in the skill name. Save that path. The diff should now exit with 0. For a reviewed collection-wide update, use `python scripts/install.py --all --update`. Each replacement gets its own backup. A failure leaves earlier successful replacements in place. Check the list again before resuming.

## Recover a previous copy

Set `BACKUP` to the exact skill directory printed after `Backup:`, without the label. Inspect its contents before restoring. Backup names alone do not identify their release or guarantee that local edits are safe.

```sh
python scripts/restore.py "$BACKUP" --dry-run
```

If the skill is missing, run `python scripts/restore.py "$BACKUP"`. If the preview reports a different installed copy and you want to retain it as a new backup before restoring, run the following for the project-status example.

```sh
python scripts/restore.py "$BACKUP" --replace
python scripts/list.py --backups
python scripts/diff.py project-status --stat
```

Restore verifies the saved files and retains the original backup. An older copy can correctly appear as modified against the new checkout. To undo the recovery, use the new backup path printed by the replacement. For a skill that was absent before the upgrade, [uninstall it with a backup](README.md#uninstall-and-restore).
