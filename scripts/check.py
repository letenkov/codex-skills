"""Validate the skill catalog without requiring a local Codex installation."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
IGNORED = {".DS_Store", "__pycache__"}


def entries(directory):
    for path in sorted(directory.iterdir()):
        if path.name in IGNORED or path.suffix in {".pyc", ".pyo"}:
            continue
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError(f"Unsupported file or symbolic link: {path}")
        yield path


def tree(directory):
    for item in entries(directory):
        yield item
        if item.is_dir():
            yield from tree(item)


def check_links(path, base):
    links = LINK.findall(path.read_text(encoding="utf-8"))
    for _, target in links:
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        local = (path.parent / unquote(url.path)).resolve()
        if not local.is_relative_to(base) or not local.exists():
            raise ValueError(f"{path}: broken or out-of-scope link {target}")
    return links


def check_skill(skill):
    if not NAME.fullmatch(skill.name) or len(skill.name) > 64:
        raise ValueError("Invalid directory name")
    for item in tree(skill):
        if item.suffix == ".md" and item.is_file():
            check_links(item, skill)
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match or not match[2].strip():
        raise ValueError("Expected YAML frontmatter and instructions")
    fields = yaml.safe_load(match[1])
    if not isinstance(fields, dict) or fields.get("name") != skill.name:
        raise ValueError("Frontmatter name must match the directory")
    if fields.keys() - {"name", "description", "license", "metadata", "allowed-tools"}:
        raise ValueError("Unexpected frontmatter field")
    desc = fields.get("description")
    if not isinstance(desc, str) or not 1 <= len(desc.strip()) <= 1024 or re.search("[<>]", desc):
        raise ValueError("Invalid description")
    if desc.strip().startswith("[TODO:") or re.search(r"(?m)^ *\[TODO:", match[2]):
        raise ValueError("Unfinished instructions")
    ui = yaml.safe_load((skill / "agents/openai.yaml").read_text(encoding="utf-8"))
    interface = ui.get("interface") if isinstance(ui, dict) else None
    if not isinstance(interface, dict):
        raise ValueError("Missing interface in agents/openai.yaml")
    for key in ("display_name", "short_description", "default_prompt"):
        if not isinstance(interface.get(key), str) or not interface[key].strip():
            raise ValueError(f"Missing interface.{key}")
    if not re.search(r"\$" + re.escape(skill.name) + r"(?![\w-])", interface["default_prompt"]):
        raise ValueError(f"Default prompt must reference ${skill.name}")


def catalog(root=ROOT):
    directory = root / "skills"
    if directory.is_symlink():
        raise ValueError("Expected a local skills directory")
    skills = list(entries(directory))
    if not skills or any(not skill.is_dir() for skill in skills):
        raise ValueError("Expected skill directories under skills/")
    links = check_links(root / "README.md", root)
    for skill in skills:
        if links.count((skill.name, f"skills/{skill.name}/SKILL.md")) != 1:
            raise ValueError(f"Expected one README entry for {skill.name}")
        try:
            check_skill(skill)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            raise ValueError(f"{skill.name}: {exc}") from exc
    return {skill.name: skill for skill in skills}


if __name__ == "__main__":
    try:
        for name in catalog():
            print(f"OK: {name}")
    except (OSError, ValueError) as error:
        sys.exit(f"Validation failed: {error}")
