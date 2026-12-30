# Compatibility, upgrades and recovery

## Compatibility

The v1.0.0 candidate keeps the 11 skill names, directory layout and management commands from v0.5.0. Existing v0.5.0 installations need no file conversion. A repository update alone leaves installed skills unchanged.

| Task | Requirements and limits |
| --- | --- |
| Install, inspect and restore skills | Use Python 3.12 and PyYAML from [requirements-dev.txt](requirements-dev.txt). Run commands in the repository root. |
| Run all offline checks | Follow [setup](README.md#setup) for the full Python environment and JDK 21 with java and javac. The development workflow targets macOS and Linux. Windows remains unverified. |
| Check a Threads draft | Use JDK 21 for the [local counter](skills/threads-text-check/SKILL.md). Its count does not establish server acceptance. |
| Build a résumé | The [build guide](skills/resume-formatting/references/build.md) describes the supported Word layout, Python dependencies and separate PDF export. A planning request requires no converter. |
| Run new evaluations | The [runner](evals/README.md) targets Codex CLI 0.180.0 with a file-backed login. Live sessions consume model usage. Offline scoring needs neither the login nor a model. |

## Compare before installing

Start in a clean checkout of the intended revision with the [development environment](README.md#setup) active. Confirm the revision and the destination before replacing any files. Use the same Codex home throughout the procedure. The default is `~/.codex`. Keep private installations and backups outside the checkout.

```sh
git describe --tags --always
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
