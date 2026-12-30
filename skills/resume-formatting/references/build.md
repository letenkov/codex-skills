# Build and verify a local application edition

## Tools and supported inputs

Use a Python 3.10+ runtime with python-docx 1.2 and pypdf 6 or compatible versions. Prefer the bundled Documents runtime and its render_docx.py when available. Resolve paths from the current environment. No network service is required. The helper uses native Word content and never launches a converter itself.

Use [resume.py](../scripts/resume.py) for the approved single-section template described in [layout.md](layout.md). It expects a Title followed by the headline, a two-line location/contact paragraph, native Heading 1 sections, Heading 2 employers and one regular footer. It processes an already edited master with the same headings even if approved exclusions or date conversions were completed previously. It does not merge multiple source résumés.

For other layouts, preserve the original document structure and use the manual workflow below. For an isolated change to an already formatted release, edit a copy of that release directly. Rebuilding an application copy as if it were the master could duplicate city and contact details.

## Private profile

Read the candidate's existing profile first. Store a new profile outside any skills or code repository. Use a protected working copy for temporary changes. A reusable private profile records only user-approved distribution choices. This synthetic example illustrates the shape, not real career facts.

```json
{
  "version": 1,
  "master": "Approved/Master.docx",
  "subject": "Alex Example",
  "latin_name": "Alex_Example",
  "file_role": "DevOps_Engineer",
  "contact_line": "+1 202 555 0143, alex@example.invalid",
  "telegram": "@example_contact",
  "page_two": "Earlier experience",
  "employers": {
    "Example Cloud": "Example Cloud, Sample City, remote",
    "Example Networks, Sample City": "Example Networks, Sample City"
  },
  "exclude_if_present": ["Example Temporary Assignment"],
  "date_edits_if_present": {
    "15.03.2020": "March 2020",
    "10.04.2022": "April 2022"
  }
}
```

- The optional master path is a discovery hint. Confirm it locally, then supply the source path explicitly. Never load a remote path or blindly follow an unrelated profile. Keep the approved file and output directory separate.
- The subject must match the name in the Title paragraph exactly. Use the accepted transliteration for the file stem. The optional contact_line locks the phone and email on the second line of the contact paragraph. The source must have a phone beginning with +, comma, space, email and optionally a comma followed by Telegram and a handle. The latest approved profile handle replaces a former one. The tool builds links from these fields.
- Map **every retained** exact employer heading, including existing punctuation and city, to itself or itself followed by a comma and confirmed location details. Use the document language. Do not copy one employer's mode to another. Omitted roles require explicit headings in exclude_if_present. An unknown, repeated or missing retained heading requires review. The script never guesses from dates, order, career length or a company name.
- Use date_edits_if_present for employment dates written as DD.MM.YYYY. Map each date to its correct month and year. In an inflected language the month following a preposition may differ from a standalone month. Review the sentence. Keep years in narrative and education unchanged. If one date needs two forms, perform a scoped manual edit on the working copy. Review any other input date formats manually.
- page_two must match exactly one retained Heading 1 after the dash conversion. Choose a natural break. The target is two complete, balanced pages. The script does not estimate page count from character counts.

## Commands

Set the variables to the selected Python executable, installed skill directory, confirmed source and profile paths, trusted renderer path and a fresh private staging directory. Use the same date, role and headline for build and verification. The local date is the default. Passing the chosen date explicitly keeps a run reproducible across midnight.

```sh
BUILD_DATE=$(date +%F)
"$PYTHON" "$SKILL/scripts/resume.py" "$MASTER" "$PROFILE" "$STAGE" --date "$BUILD_DATE"
"$PYTHON" "$RENDER_DOCX" "$STAGE"/*.docx --output_dir "$STAGE" --emit_pdf
"$PYTHON" "$SKILL/scripts/resume.py" "$MASTER" "$PROFILE" "$STAGE" --date "$BUILD_DATE" --verify
```

Use a new empty directory containing just one DOCX for that render command. Without the Documents renderer, export the same DOCX using a trusted local word processor. For example, with LibreOffice installed, use `soffice --headless --convert-to pdf --outdir "$STAGE" "$STAGE"/*.docx`. Inspect the PDF visually, rendering both pages to images if necessary.

Optional overrides for both calls:

- `--role Lead_Platform_Engineer` changes the filename component only.
- `--headline "Lead Platform Engineer"` changes the visible headline and document title only when explicitly authorized. Keep the source language by default.
- `--date 2030-01-15` uses that specific preparation date. It does not change employment dates.

The build refuses an existing pair. Verification rebuilds the intended document in memory and checks the body, style and footer XML, document and footer relationships, page count, extracted page text and actual PDF link targets. It reports PDF font names. It assumes the same Python environment and an unmodified DOCX. Do not let a converter resave the Word file. A PDF with different reading order, split annotations or a different font requires inspection. Never suppress failed checks or claim verification on the basis of file existence. Open the rendered pages and compare the selected employers, date values and role-specific claims independently of the profile.

## Manual path

For a different master, richer contacts, missing dependencies, other dates or nonstandard document structure:

1. Inventory source sections, native styles, inline formatting, links, headers and footers. If only a PDF exists, extract text, verify the reading order against rendered pages and rebuild a structured working DOCX. Do not silently use OCR guesses for names or dates.
2. Apply only approved differences to a working copy. Edit run text or specific XML text nodes, keeping run properties and link relationships. Preserve lists and bold labels. Use semantic boundaries to remove a complete job. Check no employer heading, salary, date fragment or orphan bullet is left behind.
3. Match the requested template, following the reference layout for a new compact edition. Create the footer with a PAGE field and real link targets. Preserve the actual font family. Check that exported PDF text remains searchable.
4. Compare the edited paragraphs to the original with an explicit list of allowed changes. Reopen, inspect and compare both formatted files as described in the layout guide. If a custom result cannot pass the tool's strict template checks, report the manual checks separately.
5. Copy only the final matching Word and PDF pair to the requested output location. Confirm both copies match their verified sources. Leave test variants, screenshots, private profiles and contact data out of the public skill bundle.
