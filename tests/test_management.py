import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ManagementTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "repo"
        self.home = self.base / "home"
        self.skills = self.home / "skills"
        self.name = "example-review"
        self.local = self.skills / self.name
        self.source = self.root / "skills" / self.name
        for directory in ("skills", "scripts", "evals"):
            shutil.copytree(ROOT / directory, self.root / directory)
        for file in ROOT.glob("*.md"):
            shutil.copy(file, self.root)
        shutil.copy(ROOT / "LICENSE", self.root)
        self.template = ["--description", "Review sample notes: preserve dates.",
                         "--instructions", "Compare the notes with the supplied dates."]

    def cli(self, tool, *args, code=0):
        result = subprocess.run(
            [sys.executable, self.root / "scripts" / (tool + ".py"), *args],
            cwd=self.base, env={**os.environ, "CODEX_HOME": str(self.home)},
            capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_round_trip(self):
        self.cli("new", self.name, *self.template)
        self.cli("check")
        self.assertIn(self.name + "\tmissing", self.cli("list"))
        self.assertFalse(self.home.exists())
        for other in (".system", "unrelated"):
            (self.skills / other).mkdir(parents=True)
            (self.skills / other / "keep").write_text("unchanged")
        self.cli("install", self.name)
        self.assertIn(self.name + "\tmatching", self.cli("list"))
        self.cli("diff", "--all", code=1)
        self.cli("diff", self.name)
        notes = self.local / "SKILL.md"
        notes.write_text(notes.read_text() + "\nLocal edit\n")
        (self.local / "file.bin").write_bytes(b"\0\xff")
        (self.local / "agents/openai.yaml").unlink()
        self.assertIn(self.name + "\tmodified", self.cli("list"))
        diff = self.cli("diff", self.name, code=1)
        for expected in ["+Local edit", "added (binary)", "removed (text)"]:
            self.assertIn(expected, diff)
        self.assertNotIn("Local edit", self.cli("diff", self.name, "--stat", code=1))
        self.cli("uninstall", self.name, "--dry-run")
        self.assertTrue(notes.exists())
        self.cli("uninstall", self.name)
        self.assertFalse(self.local.exists())
        backup, = self.home.glob("skill-backup-*/*")
        self.assertIn(str(backup), self.cli("list", "--backups"))
        self.cli("restore", backup, "--dry-run")
        self.assertFalse(self.local.exists())
        self.cli("restore", backup)
        self.assertIn("Local edit", notes.read_text())
        self.assertEqual((self.local / "file.bin").read_bytes(), b"\0\xff")
        self.assertTrue(backup.is_dir())
        self.assertIn("Unchanged", self.cli("restore", backup))
        for other in (".system", "unrelated"):
            self.assertEqual((self.skills / other / "keep").read_text(), "unchanged")

    def test_mixed_upgrade_and_reverse_restore(self):
        def contents(root):
            return {p.relative_to(root): p.read_bytes() if p.is_file() else None
                    for p in root.rglob("*")}

        self.cli("install", "--all")
        clean = contents(self.skills)
        shutil.rmtree(self.skills / "github-pages")
        changed = ("project-status", "session-handoff")
        for name in changed:
            (self.skills / name / "local.bin").write_bytes(name.encode() + b"\x00\xff")
        for name in (".system", "unrelated"):
            (self.skills / name).mkdir()
            (self.skills / name / "keep").write_text("unchanged")
        original = contents(self.home)
        self.cli("install", "--all", "--dry-run")
        self.assertEqual(contents(self.home), original)
        self.cli("install", "--all", code=2)
        self.assertEqual(contents(self.home), original)

        self.cli("install", "--all", "--update")
        backups = list(self.home.glob("skill-backup-*/*"))
        self.assertCountEqual([p.name for p in backups], changed)
        upgraded = contents(self.home)
        self.cli("install", "--all", "--update")
        self.assertEqual(contents(self.home), upgraded)
        for backup in backups:
            target = self.skills / backup.name
            saved = contents(backup)
            self.assertEqual(saved[Path("local.bin")], backup.name.encode() + b"\x00\xff")
            previous = set(self.home.glob("skill-backup-*/*"))
            self.cli("restore", backup, "--replace")
            self.assertEqual(contents(target), saved)
            undo, = set(self.home.glob("skill-backup-*/*")) - previous
            self.cli("restore", undo, "--replace")
            self.assertEqual(contents(backup), saved)
        for name in (".system", "unrelated"):
            clean[Path(name)] = None
            clean[Path(name) / "keep"] = b"unchanged"
        self.assertEqual(contents(self.skills), clean)

    def test_restore_installer_backup_with_conflict(self):
        name = "humanize-text"
        self.cli("install", name)
        file = self.skills / name / "SKILL.md"
        file.write_text("First edit")
        self.cli("install", name, "--update")
        backup, = self.home.glob("skill-backup-*/*")
        file.write_text("Second edit")
        self.cli("restore", backup, code=2)
        self.cli("restore", backup, "--rep", code=2)
        self.cli("install", name, "--up", code=2)
        self.assertEqual(file.read_text(), "Second edit")
        self.cli("restore", backup, "--replace")
        self.assertEqual(file.read_text(), "First edit")
        self.assertEqual({p.read_text() for p in self.home.glob("skill-backup-*/*/SKILL.md")},
                         {"First edit", "Second edit"})

    def test_restore_through_home_alias(self):
        name = "humanize-text"
        self.cli("install", name)
        self.cli("uninstall", name)
        backup, = self.home.glob("skill-backup-*/*")
        alias = self.base / "alias"
        alias.symlink_to(self.home, target_is_directory=True)
        self.cli("restore", alias / backup.relative_to(self.home))
        self.assertEqual((self.skills / name / "SKILL.md").read_bytes(),
                         (backup / "SKILL.md").read_bytes())

    def test_invalid_paths(self):
        self.cli("uninstall", ".system", code=2)
        self.cli("restore", self.root / "skills/humanize-text", code=2)
        self.home.mkdir()
        (self.home / "skill-backup-link").symlink_to(self.root / "skills")
        self.cli("restore", self.home / "skill-backup-link/humanize-text", code=2)
        self.skills.symlink_to(self.root / "skills")
        self.cli("uninstall", "humanize-text", code=1)
        self.assertTrue((self.root / "skills/humanize-text").is_dir())

    def test_yaml_names_and_readme_line_endings(self):
        readme = self.root / "README.md"
        original = readme.read_text().replace("\n", "\r\n")
        readme.write_bytes(original.encode())
        for name in ("on", "123", "2030-01-15"):
            self.cli("new", name, *self.template)
        self.cli("check")
        self.assertNotIn(b"\n", readme.read_bytes().replace(b"\r\n", b""))

    def test_generation_guards(self):
        readme = self.root / "README.md"
        original = readme.read_bytes()
        self.cli("new", self.name, *self.template, "--dry-run")
        for bad in ["../bad", "bad--name", "humanize-text", "A", "x" * 65]:
            self.cli("new", bad, *self.template, code=1)
        self.cli("new", self.name, *self.template, "--instructions", "[broken](missing)", code=1)
        self.assertFalse(self.source.exists())
        self.assertEqual(readme.read_bytes(), original)
