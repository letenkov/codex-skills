"""Restore a saved personal skill while keeping the original backup."""
import argparse
import sys
from pathlib import Path

from check import catalog
from install import destination, install, snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("backup", type=Path, help="Exact skill path from list.py --backups")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--replace", action="store_true", help="Back up and replace a different copy")
    args = parser.parse_args()
    dest = destination()
    source = args.backup.expanduser().absolute()
    folder = source.parent
    if (source.name not in catalog() or not folder.name.startswith("skill-backup-")
            or folder.is_symlink() or folder.parent.resolve() != dest.parent):
        parser.error("Select a personal skill backup from list.py --backups")
    expected = snapshot(source)
    if expected is None:
        parser.error("Missing backup")
    target = dest / source.name
    previous = snapshot(target)
    if previous == expected:
        print(f"Unchanged: {target}")
        return
    if args.dry_run:
        action = "back up and replace" if previous is not None else "restore"
        print(f"Would {action}: {target}")
        return
    if previous is not None and not args.replace:
        parser.error("Installed copy differs. Use --replace to save it before restoring.")
    install(source, target, previous, expected)
    print(f"Restored and verified: {target}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
