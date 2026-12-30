"""Install validated personal skills and preserve previous versions."""
import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path

from check import IGNORED, ROOT, catalog, tree


def destination():
    home = Path(os.environ.get("CODEX_HOME") or "~/.codex").expanduser().resolve()
    dest = home / "skills"
    if dest.is_symlink() or dest.is_relative_to(ROOT) or ROOT.is_relative_to(dest):
        raise ValueError(f"Unsafe installation directory: {dest}")
    return dest


def changed_paths(before, after):
    paths = before.keys() ^ after.keys()
    paths.update(p for p in before.keys() & after.keys() if before[p] != after[p])
    return sorted(paths)


def move_to_backup(target):
    folder = tempfile.mkdtemp(prefix="skill-backup-", dir=target.parent.parent)
    backup = Path(folder) / target.name
    target.rename(backup)
    print(f"Backup: {backup}")
    return backup


def snapshot(directory):
    if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
        raise ValueError(f"Expected a directory, not a file or link: {directory}")
    if not directory.exists():
        return None
    return {p.relative_to(directory): p.read_bytes() if p.is_file() else None
            for p in tree(directory)}


def install(source, target, previous, expected):
    home = target.parent.parent
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=home) as staging:
        staged = Path(staging) / source.name
        shutil.copytree(source, staged, symlinks=True,
                        ignore=shutil.ignore_patterns(*IGNORED, "*.pyc", "*.pyo"))
        if snapshot(staged) != expected or snapshot(target) != previous:
            raise ValueError(f"Files changed during installation of {source.name}")
        backup = move_to_backup(target) if previous is not None else None
        try:
            staged.rename(target)
            if snapshot(target) != expected:
                raise ValueError(f"Verification failed for {target}")
        except (OSError, ValueError):
            # A concurrent edit can cause verification to fail. Keep it outside
            # the temporary staging directory so cleanup cannot discard it.
            if not staged.exists() and (target.exists() or target.is_symlink()):
                move_to_backup(target)
            if backup:
                backup.rename(target)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("name", nargs="?", help="Skill directory name")
    selection.add_argument("--all", action="store_true", help="Select all skills")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    parser.add_argument("--update", action="store_true", help="Back up and replace differing copies")
    args = parser.parse_args()
    skills = catalog()
    if not args.all and args.name not in skills:
        parser.error(f"Unknown skill: {args.name}")
    dest = destination()
    pending = []
    for source in skills.values() if args.all else [skills[args.name]]:
        target = dest / source.name
        previous, expected = snapshot(target), snapshot(source)
        if previous == expected:
            print(f"Unchanged: {target}")
            continue
        if previous is None:
            print(f"New: {target}")
        else:
            changed = changed_paths(previous, expected)
            print(f"Different: {target} ({', '.join(map(str, changed))})")
        pending.append((source, target, previous, expected))
    if args.dry_run:
        return
    if not args.update and any(previous is not None for _, _, previous, _ in pending):
        parser.error("Review differences and merge local edits first. Use --update to replace with a backup.")
    for plan in pending:
        install(*plan)
        print(f"Installed and verified: {plan[1]}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"Installation failed: {error}")
