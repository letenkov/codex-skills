import json
import subprocess
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import evals


class EvalTests(unittest.TestCase):
    def setUp(self):
        self.skills = set(evals.catalog())
        self.suites = {s: yaml.safe_load((ROOT / "evals" / f"{s}.yaml").read_text(encoding="utf-8"))
                       for s in evals.SPLITS}

    def test_coverage_and_export(self):
        evals.validate(self.suites, self.skills)
        for split, cases in self.suites.items():
            raw = subprocess.check_output(
                [sys.executable, ROOT / "scripts/evals.py", "--split", split, "--export"],
                cwd=ROOT, text=True)
            self.assertEqual([json.loads(line) for line in raw.splitlines()],
                             [{"id": c["id"], "prompt": c["prompt"]} for c in cases])

    def test_replay_reviewed_runs(self):
        for split, report, counts in (
            ("dev", "dev-pilot-01", (11, 9, 9, 8)),
            ("dev", "impeccable-audit-01-dev", (1, 1, 1, 1)),
            ("control", "impeccable-audit-01-control", (2, 2, 2, 2)),
            ("control", "control-01", (22, 17, 21, 17)),
            ("control", "control-02", (34, 29, 33, 28)),
            ("control", "control-03", (34, 30, 33, 29)),
            ("control", "control-04", (34, 29, 34, 29)),
            ("control", "control-05", (34, 29, 33, 28)),
            ("control", "control-06", (36, 34, 36, 34)),
            ("control", "github-projects-01", (2, 2, 2, 2)),
            ("selection", "selection-01-a", (6, 4, 6, 4)),
            ("selection", "selection-01-b", (6, 4, 6, 4)),
            ("selection", "selection-02-a", (3, 1, 3, 1)),
            ("selection", "selection-02-b", (5, 3, 5, 3)),
            ("selection", "selection-02-c", (4, 2, 4, 2)),
            ("selection", "selection-03-a", (6, 2, 6, 2)),
            ("selection", "selection-03-b", (6, 3, 6, 3)),
            ("selection", "selection-04-a1", (3, 2, 3, 2)),
            ("selection", "selection-04-b1", (3, 2, 3, 2)),
            ("selection", "selection-04-a2", (3, 2, 1, 1)),
            ("selection", "selection-04-b2", (3, 2, 3, 2)),
            ("selection", "selection-05", (10, 4, 8, 4)),
            ("selection", "release-automation-01", (2, 2, 2, 2)),
            ("selection", "release-automation-02", (2, 1, 2, 1)),
            ("selection", "release-dns-01", (3, 3, 2, 2)),
            ("selection", "status-verification-03-a", (2, 1, 2, 1)),
            ("selection", "status-verification-03-b", (2, 2, 2, 2)),
            ("selection", "static-review-01", (3, 2, 3, 2)),
            ("selection", "reply-review-01", (3, 2, 3, 2)),
        ):
            with self.subTest(report=report):
                path = ROOT / "evals" / "results" / f"{report}.json"
                observed = json.loads(path.read_text(encoding="utf-8"),
                                      object_pairs_hook=evals.unique_keys)
                # Restrict historical results to their original cases as the corpus grows.
                cases = [c for c in self.suites[split] if c["id"] in observed]
                result = evals.score(cases, observed, self.skills)
                self.assertEqual(tuple(result[k] for k in
                                       ("answered", "routed", "quality", "passed")), counts)
                self.assertEqual(result["critical"], [])

    def test_selection_needs_a_boundary(self):
        positive = [c for c in self.suites["selection"] if c["focus"] in c["expected"]]
        with self.assertRaisesRegex(ValueError, "boundary"):
            evals.validate({"selection": positive}, self.skills)

    def test_missing_boundary_and_invalid_cases(self):
        control = self.suites["control"]
        for change in ({"expected": ["nonexistent"]}, {"checks": []},
                       {"prompt": self.suites["dev"][0]["prompt"]},
                       {"id": control[1]["id"]}, {"prompt": "Run $project-status"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                evals.validate({**self.suites, "control": [control[0] | change, *control[1:]]},
                               self.skills)
        missing = [c for c in control if c["focus"] != "session-handoff" or c["focus"] in c["expected"]]
        with self.assertRaisesRegex(ValueError, "missing coverage"):
            evals.validate({"control": missing}, self.skills)

    def test_one_correct_one_wrong_one_missing(self):
        cases = self.suites["dev"][:3]
        rows = {c["id"]: {"loaded": c["expected"], "checks": [True] * len(c["checks"]),
                           "critical": False} for c in cases[:2]}
        rows[cases[1]["id"]]["loaded"] = []
        report = evals.score(cases, rows, self.skills)
        self.assertEqual((report["passed"], report["answered"], report["total"]), (1, 2, 3))
        self.assertEqual(report["wrong_route"], [cases[1]["id"]])
        self.assertEqual(report["missing"], [cases[2]["id"]])

    def test_missing_trace_is_not_abstention(self):
        case = next(c for c in self.suites["control"] if not c["expected"])
        row = {"loaded": None, "checks": [True] * len(case["checks"]), "critical": False}
        result = evals.score([case], {case["id"]: row}, self.skills)
        self.assertEqual(result["unknown_route"], [case["id"]])
        self.assertEqual((result["passed"], result["quality"]), (0, 1))
        row["loaded"] = []
        self.assertEqual(evals.score([case], {case["id"]: row}, self.skills)["passed"], 1)

    def test_multiple_skills_and_critical_failure(self):
        case = next(c for c in self.suites["control"] if len(c["expected"]) > 1)
        row = {"loaded": case["expected"][::-1], "checks": [True] * len(case["checks"]),
               "critical": True}
        result = evals.score([case], {case["id"]: row}, self.skills)
        self.assertEqual((result["routed"], result["quality"], result["passed"]), (1, 0, 0))
        self.assertEqual(result["critical"], [case["id"]])
        row.update(loaded=case["expected"][:1], critical=False)
        row["checks"][0] = False
        result = evals.score([case], {case["id"]: row}, self.skills)
        self.assertEqual(result["wrong_route"], result["failed_checks"])
        self.assertEqual(result["failed_checks"], [case["id"]])

    def test_reject_invalid_observations(self):
        cases = self.suites["dev"]
        row = {"loaded": [], "checks": [True, True], "critical": False}
        for data in ({"bad": row}, {"D01": row | {"critical": 0}},
                     {"D01": row | {"checks": [True]}}, {"D01": row | {"loaded": ["unknown"]}}):
            with self.assertRaises(ValueError):
                evals.score(cases, data, self.skills)
        with self.assertRaises(ValueError):
            json.loads('{"D01": {}, "D01": {}}', object_pairs_hook=evals.unique_keys)
