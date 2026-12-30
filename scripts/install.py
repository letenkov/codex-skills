"""Install validated personal skills and preserve previous versions."""
import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path

from check import IGNORED, ROOT, catalog, tree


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
        backup = None
        if previous is not None:
            backup = Path(tempfile.mkdtemp(prefix="skill-backup-", dir=home)) / source.name
            target.rename(backup)
            print(f"Backup: {backup}")
        try:
            staged.rename(target)
            if snapshot(target) != expected:
                raise ValueError(f"Verification failed for {target}")
        except (OSError, ValueError):
            if not staged.exists():
                target.rename(staged)
            if backup:
                backup.rename(target)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("name", nargs="?", help="Skill directory name")
    selection.add_argument("--all", action="store_true", help="Select all skills")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    parser.add_argument("--update", action="store_true", help="Back up and replace differing copies")
    args = parser.parse_args()
    skills = catalog()
    if not args.all and args.name not in skills:
        parser.error(f"Unknown skill: {args.name}")
    home = Path(os.environ.get("CODEX_HOME") or "~/.codex").expanduser().resolve()
    dest = home / "skills"
    if dest.is_symlink() or dest.is_relative_to(ROOT) or ROOT.is_relative_to(dest):
        raise ValueError(f"Unsafe installation directory: {dest}")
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
            changed = previous.keys() ^ expected.keys()
            changed.update(k for k in previous.keys() & expected.keys() if previous[k] != expected[k])
            print(f"Different: {target} ({', '.join(map(str, sorted(changed)))})")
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
