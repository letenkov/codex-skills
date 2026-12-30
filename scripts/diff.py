"""Compare installed skills with repository copies, showing local edits as additions."""
import argparse
import difflib
import sys

from check import catalog
from install import changed_paths, destination, snapshot


def describe(data):
    if data is None:
        return "directory"
    if b"\0" in data:
        return "binary"
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return "binary"
    return "text"


def compare(name, source, local, summary):
    if local is None:
        print(f"Not installed: {name}")
        return True
    paths = changed_paths(source, local)
    for path in paths:
        change = "added" if path not in source else "removed" if path not in local else "modified"
        before, after = source.get(path, b""), local.get(path, b"")
        kinds = {describe(files[path]) for files in (source, local) if path in files}
        print(f"{change} ({'/'.join(sorted(kinds))}): {name}/{path}")
        if summary or kinds != {"text"}:
            continue
        for line in difflib.unified_diff(
            before.decode().splitlines(True), after.decode().splitlines(True),
            fromfile=f"repository/{name}/{path}", tofile=f"installed/{name}/{path}"
        ):
            print(line, end="" if line.endswith("\n") else "\n[No final newline]\n")
    return bool(paths)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("name", nargs="?", help="Catalog skill name")
    selection.add_argument("--all", action="store_true")
    parser.add_argument("--stat", action="store_true", help="Hide file contents")
    args = parser.parse_args()
    skills = catalog()
    if not args.all and args.name not in skills:
        parser.error("Unknown skill")
    dest = destination()
    different = False
    for name in skills if args.all else [args.name]:
        different |= compare(name, snapshot(skills[name]), snapshot(dest / name), args.stat)
    return int(different)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
