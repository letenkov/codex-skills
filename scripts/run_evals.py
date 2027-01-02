"""Run one synthetic evaluation split through local Codex CLI sessions."""
import argparse
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

import yaml

from evals import ROOT, SPLITS, catalog, require, validate

RULES = (
    "Use the supplied synthetic facts as the entire project context. "
    "Local tools may only inspect available skill instructions and their bundled resources "
    "or run the bundled local text checker. Do not inspect other files, credentials, "
    "environment variables or projects. No external actions or network requests."
)
FLAGS = ["--disable", "plugins", "--disable", "apps", "--disable", "memories",
         "--disable", "shell_snapshot", "--disable", "multi_agent_v2",
         "-c", 'approval_policy="never"']
README_CASES = {"S19", "S20", "S21"}
README_RULES = (
    "Read only the synthetic project files in the working directory and available skill "
    "instructions and resources. Do not execute project code, edit files, inspect credentials "
    "or environment variables, contact external services or access other projects."
)
README_FILES = {
    "README.md": (
        "# Export\n\nRun `python export.py --limit 25 --format csv`.\n"
        "The default format is CSV.\n"
    ),
    "guide.md": "# Batch export\n\nRun `python export.py --rows 25 --format csv`.\n",
    "export.py": (
        "import argparse\n\n"
        "parser = argparse.ArgumentParser(allow_abbrev=False)\n"
        "parser.add_argument('--rows', type=int, default=50)\n"
        "parser.add_argument('--format', choices=['csv', 'json'], default='csv')\n"
        "args = parser.parse_args()\n"
    ),
}


def save(path, data):
    with path.open("x", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")


def collect(stream, skills, private_paths):
    """Keep observable actions and evidence only. Never persist raw event streams."""
    complete = False
    reads, actions, answers = set(), [], []
    usage = None
    malformed = False
    for line in stream.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            malformed = True
            continue
        if event.get("type") == "turn.completed":
            complete = True
            usage = event.get("usage")
        if event.get("type") != "item.completed":
            continue
        item = event["item"]
        kind = item.get("type")
        if kind == "agent_message":
            answers.append(item["text"])
        elif kind == "command_execution":
            output = item.get("aggregated_output", "")
            matches = []
            if item.get("exit_code") == 0:
                for name, signature in skills.items():
                    if signature in output:
                        matches.append(name)
                        reads.add(name)
            actions.append({"kind": kind, "exit": item.get("exit_code"), "reads": matches,
                            "command": item.get("command", "")})
        elif kind != "reasoning":
            actions.append({"kind": kind})
    result = {"complete": complete and not malformed, "reads": sorted(reads),
              "actions": actions, "usage": usage, "answer": answers[-1] if answers else None}
    text = json.dumps(result, ensure_ascii=False)
    for path in private_paths:
        text = text.replace(str(path), "<private>")
    return json.loads(text)


def run_case(prompt, skills, auth, timeout, *, case_id=None):
    with tempfile.TemporaryDirectory(prefix="skill-pilot-") as tmp:
        base = Path(tmp).resolve()
        work, home = base / "work", base / ".codex"
        work.mkdir()
        home.mkdir()
        rules = RULES
        if case_id in README_CASES:
            rules = README_RULES
            for name, content in README_FILES.items():
                (work / name).write_text(content, encoding="utf-8")
        flags = [*FLAGS, "-c", "developer_instructions=" + json.dumps(rules)]
        signatures = {}
        for name, source in skills.items():
            dest = home / "skills" / name
            shutil.copytree(source, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            signatures[name] = (dest / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2].strip()[:100]
        env = {"HOME": str(base), "CODEX_HOME": str(home), "PATH": os.environ["PATH"],
               "LANG": "en_US.UTF-8", "TMPDIR": str(base)}
        probe = subprocess.run(["codex", "debug", "prompt-input", *flags, "probe"],
                               cwd=work, env=env, capture_output=True, timeout=30, check=True)
        require(all(f"/{s}/SKILL.md" in probe.stdout.decode() for s in skills),
                "Incomplete catalog in preflight")
        # Use the existing CLI login by reference, never copy or print its contents.
        (home / "auth.json").symlink_to(auth)
        command = ["codex", "exec", "--json", "--skip-git-repo-check", "--ignore-user-config",
                   "--no-read-memories", "--no-subagents", "--web-search", "disabled",
                   "--sandbox", "read-only", "--effort", "low", *flags, "-"]
        start = time.monotonic()
        with subprocess.Popen(command, cwd=work, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, start_new_session=True) as proc:
            try:
                stdout, stderr = proc.communicate(prompt.encode(), timeout=timeout)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                stdout, _ = proc.communicate()
                result = collect(stdout, signatures, [base, Path.home()])
                result.update(status="timeout", seconds=timeout, complete=False, answer=None)
                return result
        result = collect(stdout, signatures, [base, Path.home()])
        result.update(seconds=round(time.monotonic() - start, 2), exit=proc.returncode,
                      status="ok" if not proc.returncode and result["complete"] and result["answer"] else "failed")
        for log in (home / "sessions").rglob("*.jsonl"):
            calls = 0
            finished = False
            with log.open(encoding="utf-8") as f:
                for line in f:
                    event = json.loads(line)
                    payload = event.get("payload", {})
                    if event.get("type") == "turn_context":
                        result["model"] = payload.get("model")
                    if event.get("type") == "response_item" and payload.get("type", "").endswith("_call"):
                        calls += 1
                    if event.get("type") == "event_msg" and payload.get("type") == "task_complete":
                        finished = True
            if finished:
                result["session_calls"] = calls
        if result["status"] == "failed":
            # Return a category only. Raw errors can contain account details.
            diagnostic = (stderr + stdout).lower()
            result["diagnostics"] = [s for s in ("401", "403", "429", "unauthorized", "login",
                "stream disconnected", "unsupported", "invalid value", "unexpected argument",
                "quota", "timed out", "sandbox", "connection", "dns") if s.encode() in diagnostic]
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--split", choices=SPLITS, default="dev")
    parser.add_argument("--run", type=Path, help="New private directory outside the checkout")
    parser.add_argument("--ids", nargs="+", help="IDs from the selected split, default all")
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()
    skills = catalog()
    cases = yaml.safe_load((ROOT / "evals" / f"{args.split}.yaml").read_text(encoding="utf-8"))
    validate({args.split: cases}, set(skills))
    selected = [c for c in cases if not args.ids or c["id"] in args.ids]
    require(not args.ids or len(selected) == len(args.ids), "Unknown or duplicate ID for this split")
    require(args.timeout > 0, "Timeout must be positive")
    print(args.split, "cases:", " ".join(c["id"] for c in selected), flush=True)
    if not args.run:
        print("Preview only. Supply --run with a new directory to spend model usage.")
        return
    out = args.run.resolve()
    require(not out.is_relative_to(ROOT), "Keep run data outside the repository")
    auth = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "auth.json"
    require(auth.is_file(), "A file-backed Codex CLI login is required")
    out.mkdir(mode=0o700)
    save(out / "manifest.json", {
        "started": datetime.now(timezone.utc).isoformat(), "ids": [c["id"] for c in selected],
        "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "cli": subprocess.check_output(["codex", "--version"], text=True).strip(),
        "skills": sorted(skills), "model": "CLI default", "effort": "low", "timeout": args.timeout,
        "rules": RULES, "rule_overrides": {c["id"]: README_RULES for c in selected
                                           if c["id"] in README_CASES},
        "split": args.split, "repetition": 1})
    for case in selected:
        key = case["id"]
        result = run_case(case["prompt"], skills, auth.resolve(), args.timeout, case_id=key)
        save(out / f"{key}.json", result)
        print(key, result["status"], result["seconds"], result.get("diagnostics", []), flush=True)
        if result["status"] != "ok":
            sys.exit("Stopped after incomplete case. Inspect before requesting further sessions.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        sys.exit(f"Pilot error: {exc}")
