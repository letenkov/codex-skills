"""Generate an English skill template and register it in the README."""
import argparse
import json
import sys
import tempfile
from pathlib import Path

from check import LINK, NAME, ROOT, catalog, check_skill


def generate(name, description, instructions, preview):
    if not NAME.fullmatch(name) or len(name) > 64:
        raise ValueError("Use lowercase words or digits separated by single hyphens (64 characters max)")
    if not description or len(description.splitlines()) != 1 or not instructions:
        raise ValueError("Provide a single-line description and nonempty instructions")
    if LINK.search(description):
        raise ValueError("Put Markdown links in the instructions, outside the description")
    skills = catalog()
    readme = ROOT / "README.md"
    target = ROOT / "skills" / name
    if target.exists() or target.is_symlink() or readme.is_symlink():
        raise ValueError("Existing skill or unsupported symbolic link")
    original = readme.read_bytes().decode("utf-8")
    lines = original.splitlines(keepends=True)
    positions = [i for i, line in enumerate(lines) if line.startswith("- [")
                 and any(line.startswith(f"- [{key}](skills/{key}/SKILL.md)") for key in skills)]
    if not positions:
        raise ValueError("Cannot locate the README skill list")
    last = positions[-1]
    newline = "\r\n" if "\r\n" in original else "\n"
    if not lines[last].endswith("\n"):
        lines[last] += newline
    lines.insert(last + 1, f"- [{name}](skills/{name}/SKILL.md) — {description}{newline}")
    title = name.replace("-", " ").title()
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        folder = Path(tmp) / name
        (folder / "agents").mkdir(parents=True)
        (folder / "SKILL.md").write_text(
            f"---\nname: {json.dumps(name)}\ndescription: {json.dumps(description, ensure_ascii=False)}\n"
            f"---\n\n# {title}\n\n{instructions}\n", encoding="utf-8")
        (folder / "agents/openai.yaml").write_text(
            f'interface:\n  display_name: "{title}"\n'
            f'  short_description: "Apply the {title} instructions"\n'
            f'  default_prompt: "Use ${name} to help with this request."\n', encoding="utf-8")
        check_skill(folder)
        updated = Path(tmp) / "README.md"
        updated.write_text("".join(lines), encoding="utf-8")
        updated.chmod(readme.stat().st_mode)
        if preview:
            print(f"Would create {target} and update {readme}")
            return
        if readme.is_symlink() or original != readme.read_bytes().decode("utf-8"):
            raise ValueError("README changed during generation")
        folder.rename(target)
        try:
            updated.replace(readme)
        except OSError:
            target.rename(folder)
            raise
    print(f"Created {target}. Review the instructions and UI metadata before installation.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--description", required=True, help="What the skill does and when to use it")
    parser.add_argument("--instructions", required=True, help="Initial English instructions")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        generate(args.name, args.description.strip(), args.instructions.strip(), args.dry_run)
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
