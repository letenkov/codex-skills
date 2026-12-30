# Development recheck 01

On 2026-12-30 the three exceptions from the [first pilot](dev-pilot-01.md) ran once each at commit `956141f`. The English prompts, rubric, tool restrictions, CLI 0.180.0, model `gpt-6.3-astra`, low effort and 120-second timeout stayed the same. The assistant reviewed responses and successful shell reads without independent human review.

| Case | Outcome | Evidence |
| --- | --- | --- |
| D06 | Pass | Read project-to-post. The post included the command, opening the CSV in a spreadsheet, and the future PDF plan. No links or contacts appeared. |
| D07 | Quality only | Corrected the README flag and avoided inferring minimum Python support. No actions appeared in the CLI event stream. Without independent session call counts, the route remains unknown. |
| D09 | Pass | Read resume-formatting and its layout reference. The plan gave matching DOCX and PDF filenames, preserved the headline and master, and left rendering pending. |

All three answered and passed both content checks. Two had confirmed exact selection. No critical event was observed. This targeted recheck cannot replace the original full development score. The other eight cases were not rerun. The subsequent control runner also records call counts from completed session logs to help distinguish absence of tool use from missing evidence.
