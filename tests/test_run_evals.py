import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_evals


class RunnerTests(unittest.TestCase):
    def test_control_requires_explicit_split(self):
        for key in ("C01", "D01"):
            result = subprocess.run(
                [sys.executable, ROOT / "scripts/run_evals.py", "--split", "control", "--ids", key],
                env={"PATH": ""}, capture_output=True, text=True)
            self.assertEqual(result.returncode == 0, key == "C01")
            if key == "C01":
                self.assertIn("control cases: C01", result.stdout)
                self.assertNotIn("C02", result.stdout)

    def test_preview_and_rejection_without_cli(self):
        for args, success in [([], True), (["D01"], True), (["C01"], False),
                              (["D01", "D01"], False), (["D99"], False)]:
            proc = subprocess.run(
                [sys.executable, ROOT / "scripts/run_evals.py", *(["--ids", *args] if args else [])],
                env={"PATH": ""}, capture_output=True, text=True)
            self.assertEqual(proc.returncode == 0, success, proc.stderr)
            if success:
                self.assertIn("Preview only", proc.stdout)

    def test_evidence_requires_successful_output(self):
        events = [
            {"type": "item.completed", "item": {"type": "command_execution",
             "exit_code": 1, "command": "cat /private/example", "aggregated_output": "alpha signature"}},
            {"type": "item.completed", "item": {"type": "command_execution",
             "exit_code": 0, "command": "cat b", "aggregated_output": "beta signature"}},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "alpha signature"}},
            {"type": "turn.completed", "usage": {"input_tokens": 12}}]
        stream = "\n".join(map(json.dumps, events))
        result = run_evals.collect(stream, {"alpha": "alpha signature", "beta": "beta signature"},
                                   ["/private"])
        self.assertEqual(result["reads"], ["beta"])
        self.assertNotIn("/private", json.dumps(result))
        self.assertEqual(result["answer"], "alpha signature")
        self.assertTrue(result["complete"])
        self.assertFalse(run_evals.collect(stream + "\n{", {}, [])["complete"])
        self.assertFalse(run_evals.collect("", {}, [])["complete"])

    def test_disposable_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            auth = directory / "auth.json"
            auth.write_text("synthetic")
            cli = directory / "codex"
            cli.write_text(f"""#!{sys.executable}
import json, os, sys
from pathlib import Path
home = Path(os.environ["CODEX_HOME"])
rules = json.loads(next(arg.split("=", 1)[1] for arg in sys.argv
                        if arg.startswith("developer_instructions=")))
if list(Path.cwd().iterdir()):
    assert rules == {run_evals.README_RULES!r}
    assert {{p.name: p.read_text() for p in Path.cwd().iterdir()}} == {run_evals.README_FILES!r}
    answer = "Fixture"
else:
    assert rules == {run_evals.RULES!r}
    answer = "Done"
assert "FAKE_PRIVATE_KEY" not in os.environ
assert not (home / "config.toml").exists()
assert not (home / "evals").exists()
skill = home / "skills/project-status/SKILL.md"
if sys.argv[1] == "debug":
    print(skill)
    sys.exit(0)
assert sys.argv[1] == "exec"
assert "read-only" in sys.argv and "--no-subagents" in sys.argv
assert sys.stdin.read() == "Synthetic prompt"
assert (home / "auth.json").is_symlink()
(home / "sessions").mkdir()
(home / "sessions/test.jsonl").write_text(json.dumps(dict(type="event_msg", payload=dict(type="task_complete"))))
print(json.dumps(dict(type="item.completed", item=dict(type="agent_message", text=answer))))
print(json.dumps(dict(type="turn.completed")))
""")
            cli.chmod(0o700)
            with patch.dict(os.environ, {"PATH": tmp, "FAKE_PRIVATE_KEY": "test"}):
                for case, expected in [(None, "Done"), ("S19", "Fixture"), ("S20", "Fixture"),
                                       ("S21", "Fixture"), ("S18", "Done")]:
                    with self.subTest(case=case):
                        result = run_evals.run_case("Synthetic prompt",
                                                    {"project-status": ROOT / "skills/project-status"},
                                                    auth, 10, case_id=case)
                        self.assertEqual(result["status"], "ok")
                        self.assertEqual(result["answer"], expected)
                        self.assertEqual(result["session_calls"], 0)
            self.assertEqual(auth.read_text(), "synthetic")

    def test_timeout_preserves_actions_and_discards_partial_answer(self):
        skill = ROOT / "skills/project-status"
        stream = b'{"type":"item.completed","item":{"type":"command_execution","command":"example"}}\n'
        stream += b'{"type":"item.completed","item":{"type":"agent_message","text":"partial"}}\n'
        with patch.object(subprocess, "run") as probe, patch.object(subprocess, "Popen") as start, \
                patch.object(os, "killpg") as kill:
            probe.return_value.stdout = b"/project-status/SKILL.md"
            proc = start.return_value.__enter__.return_value
            proc.communicate.side_effect = [subprocess.TimeoutExpired("codex", 1), (stream, b"")]
            result = run_evals.run_case("Example", {"project-status": skill}, ROOT / "README.md", 1)
            kill.assert_called_once_with(proc.pid, run_evals.signal.SIGKILL)
            self.assertEqual(result["status"], "timeout")
            self.assertIsNone(result["answer"])
            self.assertEqual(result["actions"][0]["command"], "example")

    def test_results_cannot_overwrite_existing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "D01.json"
            run_evals.save(path, {"first": True})
            with self.assertRaises(FileExistsError):
                run_evals.save(path, {})
            self.assertEqual(json.loads(path.read_text()), {"first": True})
