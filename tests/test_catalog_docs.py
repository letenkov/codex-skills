"""Check the task catalog and local documentation links offline."""
import csv
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check import catalog, check_links


class CatalogDocumentationTests(unittest.TestCase):
    def test_one_example_per_skill(self):
        names = catalog()
        rows = (ROOT / "CATALOG.md").read_text(encoding="utf-8").splitlines()
        seen = []
        for row in rows:
            if not row.startswith("| ["):
                continue
            link, example, outcome = [part.strip() for part in row.strip("|").split("|")]
            name = link.split("]")[0][1:]
            self.assertEqual(link, f"[{name}](skills/{name}/SKILL.md)")
            prefix = f"`${name}` "
            self.assertTrue(example.startswith(prefix) and example[len(prefix):].strip(), row)
            self.assertTrue(outcome, row)
            seen.append(name)
        self.assertCountEqual(seen, names.keys())

    def test_practical_trials_match_catalog_and_blank_log(self):
        folder = ROOT / "evals"
        trials = []
        for line in (folder / "PRACTICAL.md").read_text(encoding="utf-8").splitlines():
            if line.startswith("| P"):
                key, skill, prompt, evidence = [part.strip() for part in line.strip("|").split("|")]
                self.assertRegex(key, r"^P[0-9]{2}$")
                self.assertTrue(prompt and evidence)
                trials.append((key, skill))
        self.assertEqual(len({key for key, _ in trials}), len(trials))
        self.assertCountEqual([skill for _, skill in trials], catalog().keys())
        with (folder / "practical-template.csv").open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual([(r["id"], r["expected_skill"]) for r in rows], trials)
        for row in rows:
            self.assertEqual(row.pop("mode"), "automatic")
            self.assertEqual(row.pop("status"), "pending")
            for key, value in row.items():
                if key not in ("id", "expected_skill"):
                    self.assertEqual(value, "", key)

    def test_local_documentation_links(self):
        docs = [*ROOT.glob("*.md"), *(ROOT / "evals").rglob("*.md")]
        for doc in docs:
            with self.subTest(document=doc.name):
                for _, href in check_links(doc, ROOT):
                    url = urlsplit(href)
                    if url.scheme or url.netloc:
                        continue
                    target = (doc.parent / unquote(url.path)).resolve() if url.path else doc
                    # Check exact case even on case-insensitive development systems.
                    parent = ROOT
                    for part in target.relative_to(ROOT).parts:
                        self.assertIn(part, {p.name for p in parent.iterdir()})
                        parent = parent / part
                    if url.fragment:
                        headings = re.findall(r"^#{1,6} +(.+)$", target.read_text(encoding="utf-8"), re.M)
                        anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                        self.assertIn(unquote(url.fragment), anchors, href)
