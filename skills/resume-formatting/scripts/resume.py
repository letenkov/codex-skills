"""Build or verify the single-column résumé described in references/layout.md."""
import argparse
from datetime import date
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Pt

# Size and exact line height in points. All styles retain their original face.
SIZES = {"Normal": (10, 11.4), "List Bullet": (10, 11.4), "Title": (16, 18),
         "Heading 1": (13, 15), "Heading 2": (11, 12.5), "Footer": (9.5, 12)}
FULL_DATE = re.compile(r"(?<!\d)\d{2}\.\d{2}\.\d{4}(?!\d)")
DASH = chr(0x2014)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_pairs(items):
    result = {}
    for key, value in items:
        require(key not in result, "Duplicate key in profile")
        result[key] = value
    return result


def read_profile(path):
    cfg = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    keys = {"version", "subject", "latin_name", "file_role", "telegram",
            "page_two", "employers", "exclude_if_present", "date_edits_if_present"}
    require(keys <= set(cfg) <= keys | {"master", "contact_line"}, "Missing or unexpected profile fields")
    require(cfg["version"] == 1, "Unsupported profile version")
    require(re.fullmatch(r"@[a-zA-Z0-9_]{5,32}", cfg["telegram"]), "Review Telegram handle")
    require(isinstance(cfg["employers"], dict) and cfg["employers"], "Map each retained employer")
    require(isinstance(cfg["exclude_if_present"], list), "Expected a list of excluded headings")
    require(not set(cfg["employers"]).intersection(cfg["exclude_if_present"]), "Conflicting selection")
    for key, label in cfg["employers"].items():
        require(label == key or label.startswith(key + ", "), "Only append approved location details")
    for key, value in cfg["date_edits_if_present"].items():
        require(FULL_DATE.fullmatch(key) and re.fullmatch(r"[^\d\s]+ " + key[-4:], value),
                "Check date replacements and years")
    return cfg


def check_template(doc, cfg):
    ps = doc.paragraphs
    require(len(doc.sections) == 1 and not doc.tables and len(ps) >= 5, "Use the manual layout workflow")
    require([p.style.name for p in ps[:3]] == ["Title", "Normal", "Normal"], "Unexpected header structure")
    require(ps[0].text == cfg["subject"], "Candidate does not match profile")
    require(all(p.style.name in SIZES for p in ps), "Review custom paragraph styles")
    require(all(doc.styles[k].font.name == "Times New Roman" for k in SIZES),
            "Preserve the source font with the manual workflow")
    sec = doc.sections[0]
    require([x.pt for x in (sec.page_width, sec.page_height, sec.left_margin, sec.right_margin,
                            sec.top_margin, sec.bottom_margin)] == [612, 792, 72, 72, 72, 72],
            "Unexpected page geometry")
    require(not sec.different_first_page_header_footer and not doc.settings.odd_and_even_pages_header_footer,
            "Review distinct first/even footers")
    require(not doc._element.xpath("//w:ins|//w:del|//w:txbxContent|//w:drawing|//w:commentRangeStart|//w:sdt"),
            "Review tracked changes, objects or comments manually")
    require(len(sec.footer.paragraphs) == 1 and not sec.footer.tables, "Unexpected footer layout")
    require(not sec.header.tables and not any(p.text for p in sec.header.paragraphs),
            "Preserve or remove custom headers manually")
    require(not any(p.hyperlinks for i,p in enumerate(ps) if i != 2), "Preserve additional links manually")


def select_jobs(doc, cfg):
    keep, omit = cfg["employers"], cfg["exclude_if_present"]
    seen = set()
    dropping = False
    for p in list(doc.paragraphs):
        if p.style.name == "Heading 1":
            dropping = False
        if p.style.name == "Heading 2":
            name = p.text
            require(name not in seen and (name in keep or name in omit),
                    "Repeated or unknown employer heading. Reconcile the profile with this master")
            seen.add(name)
            dropping = name in omit
            if not dropping:
                p.runs[-1].text += keep[name][len(name):]
        if dropping:
            p._p.getparent().remove(p._p)
    require(set(keep) <= seen, "A retained employer is missing from this master")
    ps = doc.paragraphs
    for i, p in enumerate(ps):
        if p.style.name.startswith("Heading"):
            require(i+1 < len(ps) and ps[i+1].style.name != "Heading 1", "Empty section after exclusions")
    return len(seen.intersection(omit))


def update_dates(doc, cfg):
    mapping = cfg["date_edits_if_present"]
    for p in doc.paragraphs:
        for node in p._p.xpath(".//w:t"):
            text = node.text or ""
            updated = FULL_DATE.sub(lambda m: mapping.get(m[0], m[0]), text).replace(DASH, "-")
            if text != updated:
                node.text = updated
        require(not FULL_DATE.search(p.text), "Unmapped day-level date or split run. Review before delivery")


def hyperlink(p, text, target):
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), p.part.relate_to(target, RT.HYPERLINK, is_external=True))
    link.append(p.add_run(text)._r)
    p._p.append(link)


def contacts(doc, cfg):
    p = doc.paragraphs[2]
    lines = p.text.splitlines()
    require(len(lines) == 2, "Expected location and a separate contact line")
    match = re.fullmatch(r"(\+[0-9 ()-]+), ([^\s,<>@]+@[^\s,<>@]+)(?:, Telegram @[\w]+)?", lines[1])
    require(match, "Review contact format before building")
    phone, mail = match.groups()
    if "contact_line" in cfg:
        require(cfg["contact_line"] == phone + ", " + mail, "Phone or email differs from the approved profile")
    handle = cfg["telegram"]
    tg_url = "https://t.me/" + handle[1:]
    links = [(phone, "tel:+" + re.sub(r"\D", "", phone)), (mail, "mailto:" + mail),
             ("Telegram " + handle, tg_url)]
    require(len(p.hyperlinks) <= 1 and all(h.address.startswith("https://t.me/") for h in p.hyperlinks),
            "Unexpected contact link")
    for h in p.hyperlinks:
        rid = h._hyperlink.get(qn("r:id"))
        p.part.drop_rel(rid)
    p.clear()
    p.add_run(lines[0] + "\n" + phone + ", " + mail)
    p.add_run(", Telegram ")
    hyperlink(p, handle, tg_url)
    footer = doc.sections[0].footer.paragraphs[0]
    require(not footer.hyperlinks, "Use the master, not the previously exported copy")
    footer.clear()
    footer.style = "Footer"
    doc.styles["Footer"].paragraph_format.tab_stops.clear_all()
    pf = footer.paragraph_format
    pf.space_before = pf.space_after = Pt(0)
    pf.tab_stops.clear_all()
    for stop in (95, 202, 333):
        pf.tab_stops.add_tab_stop(Pt(stop))
    pf.tab_stops.add_tab_stop(Pt(468), WD_TAB_ALIGNMENT.RIGHT)
    footer.add_run(cfg["subject"])
    for label, url in links:
        footer.add_run("\t")
        hyperlink(footer, label, url)
    footer.add_run("\t")
    page = OxmlElement("w:fldSimple")
    page.set(qn("w:instr"), "PAGE")
    footer._p.append(page)
    return links


def layout(doc, cfg):
    for name, (size, height) in SIZES.items():
        doc.styles[name].font.size = Pt(size)
        doc.styles[name].paragraph_format.line_spacing = Pt(height)
    ps = doc.paragraphs
    anchors = [i for i,p in enumerate(ps) if p.style.name == "Heading 1" and p.text == cfg["page_two"]]
    require(len(anchors) == 1, "Page two needs one matching section heading")
    for i,p in enumerate(ps):
        pf = p.paragraph_format
        pf.page_break_before = True if i in anchors else None
        before, after = 0, (3 if i in (0, 2) else 1.6)
        if p.style.name == "Heading 1":
            before, after = (0 if i in anchors else 4), 2
        if p.style.name == "Heading 2":
            before, after = (0 if ps[i-1].style.name == "Heading 1" else 3), 1
        pf.space_before, pf.space_after = Pt(before), Pt(after)
    return anchors[0]


def validate_pdf(path, doc, links, split):
    from pypdf import PdfReader
    def compact(t):
        return re.sub(r"[\s\u2022\uf0b7]", "", t)
    pdf = PdfReader(path)
    require(len(pdf.pages) == 2, "Expected exactly two pages. Reflow without dropping text")
    fonts = set()
    ps = doc.paragraphs
    for number, (page, group) in enumerate(zip(pdf.pages, (ps[:split], ps[split:])), 1):
        content = compact(page.extract_text())
        footer = compact(doc.sections[0].footer.paragraphs[0].text + str(number))
        body = compact("".join(p.text for p in group))
        require(content in (body + footer, footer + body), f"Page {number} text, order or footer differs")
        expected = [url for _,url in links] + ([links[-1][1]] if number == 1 else [])
        actual = []
        for annotation in page.get("/Annots", []):
            action = annotation.get_object().get("/A")
            if action:
                actual.append(str(action.get_object().get("/URI", "")))
        require(sorted(actual) == sorted(expected), f"Page {number} has missing, split or stale links")
        for font in page["/Resources"]["/Font"].get_object().values():
            fonts.add(str(font.get_object().get("/BaseFont", "")).split("+")[-1])
    print("PDF verified: two pages, text in order, repeated contacts and link targets")
    print("PDF fonts:", ", ".join(sorted(fonts)))
    if not any("timesnewroman" in f.lower().replace(" ", "") for f in fonts):
        print("NOTICE: Times New Roman is absent from PDF font names. Inspect font substitution.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("master", type=Path)
    parser.add_argument("profile", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--date", type=date.fromisoformat, default=date.today())
    parser.add_argument("--role", help="ASCII filename role only")
    parser.add_argument("--headline", help="Explicitly approved new headline, independent of the filename")
    parser.add_argument("--verify", action="store_true", help="Read the exported pair instead of writing")
    args = parser.parse_args()
    cfg = read_profile(args.profile)
    parts = [cfg["latin_name"], args.role or cfg["file_role"]]
    require(all(re.fullmatch(r"[A-Za-z0-9]+(?:_[A-Za-z0-9]+)*", s) for s in parts),
            "Use ASCII words separated by underscores")
    stem = "_".join(parts + ["Resume", args.date.isoformat()])
    output = args.output_dir / (stem + ".docx")
    doc = Document(args.master)
    check_template(doc, cfg)
    if args.headline is not None:
        title = doc.paragraphs[1]
        require(len(title.runs) == 1 and len(args.headline.splitlines()) == 1
                and args.headline.strip() == args.headline and args.headline,
                "Check headline and run structure")
        title.runs[0].text = args.headline
    count = select_jobs(doc,cfg)
    update_dates(doc,cfg)
    links = contacts(doc,cfg)
    split = layout(doc,cfg)
    doc.core_properties.title = doc.paragraphs[0].text + " - " + doc.paragraphs[1].text
    print(f"Retained {len(cfg['employers'])} employer blocks, excluded {count}")
    buf = BytesIO()
    doc.save(buf)
    if args.verify:
        with ZipFile(buf) as expected, ZipFile(output) as actual:
            for part in ("word/document.xml", "word/styles.xml", "word/footer1.xml",
                         "word/_rels/document.xml.rels", "word/_rels/footer1.xml.rels"):
                require(actual.read(part) == expected.read(part), f"DOCX differs from planned output in {part}")
        validate_pdf(output.with_suffix(".pdf"), doc, links, split)
    else:
        require(not output.with_suffix(".pdf").exists(), "Choose a new directory for the output pair")
        args.output_dir.mkdir(parents=True, exist_ok=True)
        with output.open("xb") as dest:
            dest.write(buf.getvalue())
        print("DOCX created. Export PDF, run --verify and inspect both pages.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"Review required: {exc}")
