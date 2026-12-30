"""List catalog skills and their local installation status."""
import argparse
import sys

from check import catalog
from install import destination, snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backups", action="store_true", help="Include saved backup paths")
    args = parser.parse_args()
    dest = destination()
    skills = catalog()
    for name, source in skills.items():
        local = snapshot(dest / name)
        status = "missing" if local is None else "matching" if local == snapshot(source) else "modified"
        print(f"{name}\t{status}")
    if args.backups:
        for folder in sorted(dest.parent.glob("skill-backup-*")):
            if folder.is_symlink() or not folder.is_dir():
                continue
            for path in sorted(folder.iterdir()):
                if path.name in skills and not path.is_symlink() and path.is_dir():
                    print(f"Backup: {path}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
