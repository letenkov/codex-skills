"""Move one installed personal skill into a recoverable backup."""
import argparse
import sys

from check import catalog
from install import destination, move_to_backup, snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=catalog())
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    target = destination() / args.name
    previous = snapshot(target)
    if previous is None:
        print(f"Already absent: {target}")
        return
    if args.dry_run:
        print(f"Would move to backup: {target}")
        return
    backup = move_to_backup(target)
    try:
        if snapshot(backup) != previous:
            raise ValueError(f"Backup verification failed: {backup}")
    except (ValueError, OSError):
        backup.rename(target)
        raise


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
