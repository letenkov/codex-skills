# v0.7.0 practical testing assessment

2 January 2027 · [Roadmap](../../ROADMAP.md) · [Trial matrix](../PRACTICAL.md)

**Decision: keep the milestone open.** The current evidence supports continued use and testing of the 17 skills. Four trials still need representative inputs, one is deferred and maintainer feedback is outstanding. The latest published version is [v0.6.0](https://github.com/letenkov/codex-skills/releases/tag/v0.6.0).

## First attempts

| Review | Attempts | Exact reads | Acceptable answers | Both |
| --- | ---: | ---: | ---: | ---: |
| [Original set](practical-02.md) | 10 | 7 | 7 | 5 |
| [Catalog and DNS](practical-03.md) | 3 | 3 | 3 | 3 |
| [Public projects](practical-04.md) | 3 | 3 | 2 | 2 |
| Total | 16 | 13 | 12 | 10 |

The 16 attempts include adapted tasks, synthetic inputs and supplied public snapshots. They span several revisions. P02 has no score. The three selection misses were P03, P05 and P08. P01, P05, P11 and P15 needed answer corrections. The [follow-ups](../improvement-plan.md) and [branding review](branding-01.md) preserve these first results.

## Open work

| Trial | Evidence still needed | Acceptance check |
| --- | --- | --- |
| P08 | A real reviewer question and the author's update | Draft an unsent reply that answers the reviewer and preserves prior commitments. |
| P10 | Approved résumé layout and target role | Verify both filenames, headline and page breaks without changing the master. |
| P15 | Two localized READMEs with actual banners | Check each asset, alt text and destination in the rendered files. The standard social card was already inspected. |
| P16 | A real staged zone and source inventory | Reconcile web, mail and verification records and check parent DS without switching delegation. |
| P02 | Maintainer decision to resume the deferred writing review | Check meaning and voice against an approved draft only after resumption. |

Collect the maintainer's assessment of the outputs and any remaining corrections before closing the milestone. Keep private inputs and feedback outside version control.

## Verification limits

[CI on main at 68b1196](https://github.com/letenkov/codex-skills/actions/runs/53247931168) passed the catalog checks and unit tests. The 70 scenario definitions are an inventory, not a count of successful live trials. The [selection comparison](selection-02.md) found acceptable content in 13 synthetic sessions including one isolated follow-up. Each configuration matched the expected skill set on only one of the three common prompts. The original descriptions were retained. No further wording changes are recommended on this evidence alone.
