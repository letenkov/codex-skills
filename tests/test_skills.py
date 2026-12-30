import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from docx import Document
from docx.shared import Pt
from pypdf import PdfWriter

SKILLS = Path(__file__).resolve().parents[1] / "skills"


class ThreadsTests(unittest.TestCase):
    def test_counts_and_exit_codes(self):
        java = SKILLS / "threads-text-check/scripts/ThreadsTextCheck.java"
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["javac", "-d", tmp, java], check=True)
            for data, status in [
                (b" \n", "BLANK"), (b"a" * 500, "OK units=500"),
                (b"a" * 501, "OVER_LIMIT units=501"),
                ("😄\nA".encode(), "OK units=6"), ("👩‍💻".encode(), "OK units=11"),
                (b"a" * 1001, "UTF16_LIMIT"), (b"\xff", "INVALID_UTF8"),
            ]:
                with self.subTest(status=status):
                    run = subprocess.run(["java", "-cp", tmp, java.stem],
                                         input=data, capture_output=True)
                    self.assertEqual(run.returncode, 0 if status.startswith("OK") else 1)
                    self.assertTrue(run.stdout.decode().startswith("status=" + status), run.stdout)


class ResumeTests(unittest.TestCase):
    def test_build_and_reject_wrong_page_count(self):
        skill = SKILLS / "resume-formatting"
        guide = (skill / "references/build.md").read_text(encoding="utf-8")
        profile = json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1])
        doc = Document()
        section = doc.sections[0]
        section.left_margin = section.right_margin = Pt(72)
        for style in ("Normal", "List Bullet", "Title", "Heading 1", "Heading 2", "Footer"):
            doc.styles[style].font.name = "Times New Roman"
        doc.add_heading(profile["subject"], 0)
        doc.add_paragraph("Engineer")
        doc.add_paragraph("Sample City\n" + profile["contact_line"])
        doc.add_heading("Experience", 1)
        doc.add_heading("Example Cloud", 2)
        doc.add_paragraph("10.04.2022")
        doc.add_heading("Example Temporary Assignment", 2)
        doc.add_paragraph("Remove this block")
        doc.add_heading(profile["page_two"], 1)
        doc.add_heading("Example Networks, Sample City", 2)
        doc.add_paragraph("15.03.2020")
        with tempfile.TemporaryDirectory() as tmp:
            master = Path(tmp) / "master.docx"
            doc.save(master)
            config = Path(tmp) / "profile.json"
            config.write_text(json.dumps(profile))
            out = Path(tmp) / "output"
            cmd = [sys.executable, skill / "scripts/resume.py", master, config, out,
                   "--date", "2030-01-15"]
            subprocess.run(cmd, check=True, capture_output=True)
            result, = out.glob("*.docx")
            built = Document(result)
            text = "\n".join(p.text for p in built.paragraphs)
            self.assertNotIn("Remove this block", text)
            self.assertIn("April 2022", text)
            self.assertIn("March 2020", text)
            self.assertEqual(len(built.sections[0].footer.paragraphs[0].hyperlinks), 3)
            pdf = PdfWriter()
            pdf.add_blank_page(width=612, height=792)
            pdf.write(result.with_suffix(".pdf"))
            run = subprocess.run(cmd + ["--verify"], capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("Expected exactly two pages", run.stderr)
