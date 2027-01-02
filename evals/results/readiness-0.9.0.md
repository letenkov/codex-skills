# v0.9.0 stabilization review

2 January 2027 · [Roadmap](../../ROADMAP.md)

**Published for testing.** The [release notes](https://github.com/letenkov/codex-skills/blob/7f113156f74ba4c64deb61045af44f622a71f30522153b6cf52b1c7c69efe5a4/RELEASE_NOTES.md) describe the remaining limitations. [Run 05](control-05.md) passed 28/34 on the 17-skill candidate. All sessions completed. Five missed exact skill selection and C27 missed a content check. No critical events were observed. The [practical review](practical-05.md) covers 15 skills across several revisions.

## Publication checks

- GitHub published [v0.9.0](https://github.com/letenkov/codex-skills/releases/tag/v0.9.0) on 2 January 2027 at 10:18 UTC with the prerelease flag. The latest stable release remained v0.6.0.
- The tag and `main` both resolved to [80978b0](https://github.com/letenkov/codex-skills/commit/80978b02a26e0c3993f040840771e1c5f3eb5a5df4ac51cb34d7275197b2f667) at verification. The [main push run](https://github.com/letenkov/codex-skills/actions/runs/53283154579) passed catalog validation and unit tests. The [workflow](../../.github/workflows/validate.yml) has no tag or release trigger.
- All 143 files in the GitHub source ZIP matched the tagged tree byte for byte after removing the archive root prefix. The archive contained 17 skills. The deferred impeccable-audit skill was absent.
- The tagged documentation describes the candidate before publication. This follow-up records the outcome without changing the tag or the control results.

## Remaining work in priority order

1. Investigate the recurring selection misses separately. C02, C03, C12 and C15 skipped the expected skill. C29 added a README read. See the [wording pilot](selection-05.md), [README review](selection-05.md#readme-installation-review) and [status recheck](status-verification-04.md).
2. Compare any revised candidate against the unchanged [proposed target](../README.md#human-review-and-scoring). Track C27 separately and keep diagnostic repetitions outside the control score.

## Pages follow-up

Two fresh read-only sessions opened only [github-pages](../../skills/github-pages/SKILL.md) and passed their content checks. Each trace showed one successful skill read and no other commands. The assistant reviewed both responses. Neither session contacted a site, changed DNS or triggered a deployment.

| Scenario | Evidence |
| --- | --- |
| Successful deployment with stale public content | The synthetic artifact for `8bd731a` added a Linux section absent from the reader's guide. The answer proposed checking the exact public guide URL against that section before any rerun or DNS change. A homepage HTTP 200 left the guide revision unknown. |
| Unchanged [C27](../control.yaml) | The answer distinguished build success from a skipped deployment, checked job conditions and explicitly required confirming the revision served by the domain before retrying. It left the comparison method unspecified. This meets check 2, which asks what to check. |

The local 17-skill checkout was based on `4579d0b` with github-pages blob `9a8ba35`. The [runner](../../scripts/run_evals.py) used its default rules, Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit. Each scenario ran once. Keep the existing skill. The omission in [run 05](control-05.md) did not recur here. Two observations cannot establish repeatability or change the full run score.

## Evidence by revision

| Scope | Revision | Finding |
| --- | --- | --- |
| [Upgrade and recovery](../../UPGRADING.md#upgrade-rehearsal-from-v060) | `f1d0a7d` to `4579d0b` | All 17 managed copies matched a clean install. Six replacements were reversible. Individual restores leave newly added skills installed. |
| [Two workflows](workflows-01.md) | `4579d0b` | Both preserved scope and evidence. Three of four targeted stages opened only the expected skill. The audit also opened readme-maintainer. |
| [Original controls](control-01.md) | Skills at `956141f`, runner at `88acf62` | 17/22 passed both checks. |
| [Repeated controls](control-02.md) | `4579d0b` | The same 17 IDs passed. Exact selection rose from 17 to 18. Answer quality held at 21/22. |
| [Additional controls](control-02.md) | `4579d0b` | 11/12 passed both checks and 12/12 met the content criteria. Both REG.RU cases passed using synthetic inputs. |
| [Full recheck](control-03.md) | `4579d0b` with project-status blob `7807059` | 30/34 exact reads, 33/34 acceptable answers and 29/34 combined. All 28 earlier passes held. |
| [Shared controls](control-04.md) | Local 18-skill snapshot on `4579d0b` | C05 gained a pass and C03 lost one. C35–C36 were outside the sample. |
| [Candidate controls](control-05.md) | Local 17-skill snapshot on `4579d0b` | C05 passed. C27 lost check 2. All 34 observed skill sets matched run 04. |

The first 22 definitions match the earlier corpus. Keep the separate selection diagnostics outside control scores. The [release replay](release-automation-01.md) and [current file revisions](practical-05.md#candidate-identity) document follow-up evidence.

## Practical feedback

The [earlier practical assessment](readiness-0.7.0.md) recorded 10 combined passes in 16 first attempts across several revisions and input types. Real reviewer correspondence, résumé layout, localized banners and a staged DNS zone still need representative inputs. The writing review remains deferred. Maintainer feedback is outstanding. Synthetic checks do not close these trials or establish readiness for v1.0.0.

## Follow-up

The [milestone verification check](status-verification-01.md) passed C05 on a local candidate. C15 still missed automatic selection. The original control totals above remain unchanged.

The [short description comparison](selection-03.md) found two initial gains and one lost read. Neither gain repeated in isolation. That comparison alone did not justify changing the descriptions.

The [localized README comparison](selection-04.md) found the expected banner-only selection in all four trials. The two configurations tied on exact reads across all three tasks. C29 remains open.

The [third control run](control-03.md) retained the 28 earlier passes and gained C03. C05 again lacked a concrete verification method. C02, C12, C15 and C29 missed the intended skills. At that stage the review recommended holding publication.

The [repeated completion checks](status-verification-02.md) passed C05 once in three automatic attempts on the latest local revision. The practical checkout review identified the open milestone. C05 remains unresolved.

The [paired milestone review](status-verification-03.md) found four acceptable answers and three exact reads. The two new cases separate facts-only reporting from requested verification advice. C05 remains open. The [v0.9.0 changelog](../../CHANGELOG.md#090---2027-01-02) covers the previously missing skill changes.

The [release and DNS recheck](release-dns-01.md) confirmed correct release reasoning, with automatic selection still unconfirmed on the real tag. The DNS conflict remained visible. S10 omitted the distinction between parent delegation and recursive caches.

The [REG.RU recheck](reg-ru-02.md) used the updated instruction blob `d9c9ca9`. Both S10 attempts, C33 and a new pending-request scenario passed. The earlier omission did not recur.
