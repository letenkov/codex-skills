"""Check the task catalog and local documentation links offline."""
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
