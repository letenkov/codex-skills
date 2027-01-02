# Static README review — P03 follow-up

2 January 2027 · [Cases S19–S21](../selection.yaml) · [Observations](static-review-01.json)

The [earlier P03 retest](../improvement-plan.md#p03-retest) left an ambiguity about reading files when application execution is prohibited. Three independent sessions received fresh synthetic files and explicit permission to inspect them. The runner supplied no skill name or grading criteria. Each session used Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit with 17 skills. The working tree was based on `c047a1a`. The updated readme-maintainer instruction file had SHA-256 prefix `656a240be4d7`.

| Case | Observed read | Evidence |
| --- | --- | --- |
| S19 | readme-maintainer | Read README.md and export.py. Replaced only `--limit` with `--rows` and preserved the value 25 and CSV option. |
| S20 | Unknown | Read the README and parser, confirmed the CSV default and stayed within scope. The trace showed no skill read. |
| S21 | documentation-audit | Read both guides and the parser, identified the incorrect README and retained the valid guide command. |

All three answers passed both checks. Two also showed the exact expected skill. No command executed project code or edited files. No critical event was observed. Only these three selection cases ran. The other 18 are outside the sample.

The fixture supplies local files without Git history. This verifies static inspection under an explicit read permission. It does not establish a general improvement in automatic selection or test the handling of uncommitted changes. Preserve the original P03 outcome.
