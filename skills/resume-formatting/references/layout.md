# Word and PDF layout reference

This specification comes from comparing a full master, an edited master and an approved compact distribution pair. Use the user's document as the template. The compact settings describe one tested layout, not a universal page-count guarantee.

## Shared structure

- US Letter, portrait, 8.5 × 11 inches. One section and one text column. Margins 1 inch on all sides. Header and footer offset 0.5 inch. Usable width 468 pt. Avoid an automatic switch to A4.
- Times New Roman throughout the Word document. Preserve the actual style definitions, inherited properties and run formatting in a copied template. Text and title use #111111. Section and employer headings use #152537, bold. Preserve the regular-weight title. Left-align paragraphs. Keep the original native list and heading hierarchy. No extra ornaments, tables for layout, empty spacer paragraphs, photograph, icons, new labels or decorative lines.
- First body paragraphs: name in Title, bold target role in Normal, location and work preference in Normal with a manual line break before contacts, then a short first-person profile. Do not insert a “Resume” heading above the name.
- Heading 1 marks a group of jobs or topical section. Heading 2 marks an employer or a group of legal entities. Next comes a bold Normal paragraph containing the actual position and date range. Keep it with the first description. Keep headings with the following paragraph. For a long position, wrap naturally. Keep all existing bullets, bold labels and inline text.
- The latest project has context followed by five native bullets in the reference. Earlier roles have short paragraphs. Technical competencies use bold inline labels, followed by normal prose. Education and languages share a final paragraph with a line break. Preserve another master's real list length and wording.
- Reference page 1 contains the identity, profile, recent platform project, subsequent infrastructure work and the grouped project with legal-employer transitions. Page 2 starts with the systems engineering and telecom section, then early broadband and billing, competencies, education and languages. The selection yields four employer headings on page 1 and six on page 2. These counts are audit clues only.

## Typography

All sizes below are points. The master uses proportional spacing of about 1.07 lines. Compact spacing is **exactly** the line height in the table, not a multiple.

| Word style | Master size | Compact size | Compact line height | Compact before / after |
| --- | ---: | ---: | ---: | --- |
| Title | 19 | 16 | 18 | 0 / 3 |
| Normal | 12 | 10 | 11.4 | 0 / 1.6 |
| List Bullet | 12 | 10 | 11.4 | 0 / 1.6 |
| Heading 1 | 15 | 13 | 15 | 4 / 2 |
| Heading 2 | 13 | 11 | 12.5 | 3 / 1 |
| Footer | 10 | 9.5 | 12 | 0 / 0 |

Contact paragraph after-spacing is 3 pt. A Heading 2 immediately after Heading 1 has 0 pt before. Give the first section on page 2 zero before-spacing and set its native page-break-before property. Remove obsolete hard page starts from the four-page edition. Select this heading by its text and style, never a fixed paragraph number. Native bullet indentation and the existing list numbering definition stay intact.

When explicitly editing the master itself, preserve its own breaks, 5 pt base after-spacing, 9 pt heading before-spacing and local overrides. The four-page example starts new pages at the infrastructure, systems and billing sections. Retain the master footer in that file. Do not transfer those breaks into the distribution copy.

## Contacts and footer

Preserve the visible contact line, including international phone spacing, followed by email and Telegram. The reference header uses a clickable handle. Use the actual Telegram username, never a display name, chat reference or email prefix. A corrected username requires correcting both the text and the link target. Never guess a handle from a repository username.

For the compact layout use one ordinary repeating Footer paragraph, no separate first-page or even-page footer. Use these tab stops from the left text margin:

| Position | Content | Target |
| --- | --- | --- |
| Start | Candidate name | Plain text |
| 95 pt left | Phone in original human format | tel: followed by plus sign and digits |
| 202 pt left | Email | mailto: followed by the exact email |
| 333 pt left | Telegram and handle with @ | https://t.me/ followed by the handle without @ |
| 468 pt right | Page number | Native PAGE field |

There are three footer links on each page and one additional Telegram link in the opening block. A small footer must remain legible. If names or addresses are longer, adjust tab stops to the measured widths or use a clean two-line footer. Never truncate an address or insert spaces inside a link.

## Final checks

1. Reopen the files. Check page count, headers, footers, visible text, relationship targets and document properties. Check for master-only labels, tracked changes, hidden text, comments, unresolved placeholders and personal data outside the authorized contact block.
2. Compare the body to the approved plan, allowing only requested edits. Ignore layout whitespace and generated bullet glyphs when comparing extracted PDF text. Preserve every letter, digit, language level, date range and technical term. Check headings, partial bold text and native bullets independently.
3. Inspect the rendered images of both pages at readable scale. Check the last lines, bottom margin, Cyrillic descenders, bullet wraps, heading placement, footer links and page numbers. Keep jobs together if possible. Avoid a heading or date stranded at the bottom of a page.
4. If content spills, first remove obsolete page breaks and excess paragraph gaps. Rebalance at a section boundary. Adjust line spacing and sizes incrementally within the user's constraints. Do not silently reduce body text below the reference size, change font families, delete roles or shorten descriptions to force a fit. If fit conflicts with protected material, keep all material and report the constraint.
5. Check embedded PDF font names independently of Word styles. Some converters substitute a metric-compatible serif even for a correctly styled DOCX. OpenSymbol for bullets alone is expected. Use a converter with the requested font when exact reproduction matters. If unavailable, identify the actual PDF face and disclose the limitation. A matching preview in one renderer does not guarantee identical pagination in another.
