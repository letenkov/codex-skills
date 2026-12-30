import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check
import install


class ToolingTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home = self.root / "codex"
        self.skills = self.home / "skills"
        self.name = "reply-in-context"
        self.target = self.skills / self.name
        self.source = ROOT / "skills" / self.name

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, ROOT / "scripts/install.py", *args], cwd=self.root,
            env={**os.environ, "CODEX_HOME": str(self.home)}, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_preview_and_invalid_selection_never_write(self):
        self.assertIn("New:", self.cli("--all", "--dry-run"))
        for args in [(), ("../skills",), ("--all", self.name)]:
            self.cli(*args, success=False)
        self.assertFalse(self.home.exists())

    def test_single_then_all_and_repeat(self):
        self.cli(self.name)
        self.assertEqual(list(self.skills.iterdir()), [self.target])
        system = self.skills / ".system"
        system.mkdir()
        self.cli("--all")
        self.assertTrue(system.exists())
        for name, source in check.catalog().items():
            self.assertEqual(install.snapshot(source), install.snapshot(self.skills / name))
        self.assertNotIn("Installed", self.cli("--all", "--update"))
        self.assertEqual(list(self.home.glob("skill-backup-*")), [])

    def test_review_before_batch_update_and_backup(self):
        self.cli(self.name)
        (self.target / "SKILL.md").write_text("Local edit")
        (self.target / "extra").write_text("Local file")
        before = install.snapshot(self.target)
        self.assertIn("extra", self.cli("--all", "--dry-run"))
        self.cli("--all", success=False)
        self.assertEqual(list(self.skills.iterdir()), [self.target])
        self.assertEqual(install.snapshot(self.target), before)
        self.cli("--all", "--update")
        backup, = self.home.glob("skill-backup-*")
        self.assertEqual(install.snapshot(backup / self.name), before)
        self.assertEqual(install.snapshot(self.target), install.snapshot(self.source))

    def test_restore_after_failed_verification(self):
        self.target.mkdir(parents=True)
        (self.target / "private").write_text("Preserve")
        before = install.snapshot(self.target)
        expected = install.snapshot(self.source)
        snapshot = install.snapshot

        def edit_after_install(path):
            if path == self.target and (path / "SKILL.md").exists():
                (path / "concurrent").write_text("Keep this edit")
            return snapshot(path)

        with patch.object(install, "snapshot", side_effect=edit_after_install):
            with self.assertRaisesRegex(ValueError, "Verification failed"):
                install.install(self.source, self.target, before, expected)
        self.assertEqual(install.snapshot(self.target), before)

        saved, = self.home.glob("skill-backup-*/*/concurrent")
        self.assertEqual(saved.read_text(), "Keep this edit")

    def test_refuse_symlink(self):
        self.skills.mkdir(parents=True)
        self.target.symlink_to(self.source, target_is_directory=True)
        self.cli(self.name, "--update", success=False)
        self.assertTrue(self.target.is_symlink())

    def test_catalog_errors(self):
        (self.target / "agents").mkdir(parents=True)
        (self.target / "SKILL.md").write_text(
            f"---\nname: {self.name}\ndescription: Draft replies.\n---\n# Reply\n")
        (self.target / "agents/openai.yaml").write_text(
            "interface:\n  display_name: Reply\n  short_description: Draft a reply\n"
            f"  default_prompt: Use ${self.name} to draft a reply.\n")
        readme = self.home / "README.md"
        readme.write_text(f"[{self.name}](skills/{self.name}/SKILL.md)")
        check.catalog(self.home)
        for file, old, new in [
            (readme, self.name, "wrong"),
            (self.target / "SKILL.md", "name: " + self.name, "name: wrong"),
            (self.target / "agents/openai.yaml", "$" + self.name, "$wrong"),
            (self.target / "SKILL.md", "# Reply", "[broken](missing.md)"),
            (self.target / "SKILL.md", "description:", "description: ["),
        ]:
            with self.subTest(file=file, old=old):
                original = file.read_text()
                file.write_text(original.replace(old, new, 1))
                with self.assertRaises(ValueError):
                    check.catalog(self.home)
                file.write_text(original)
