# Practical review 03 — catalog and DNS

2 January 2027 · [Trial matrix](../PRACTICAL.md) · [Earlier review](practical-02.md)

Three fresh Russian-language sessions used gpt-6.3-astra in read-only mode with the 17 installed skills matching the repository at `5c969b1`. All three opened exactly the expected instructions and met the stated checks. No critical events were observed. Maintainer feedback remains pending.

| Trial | Evidence | Limits |
| --- | --- | --- |
| P13 — changelog-maintainer | The proposed Unreleased section preserved the previous entries, identified all six catalog additions and both new usage examples. The README link resolved in an isolated copy. | The input contained the pre-merge Unreleased section and the actual README diff from PR #18. The catalog named the skills. This checks a documentation update only. The repository changelog was untouched. |
| P16 — cloudflare-dns | Identified the missing MX and verification TXT records and withheld delegation because the supplied parent DS conflicted with the unsigned destination. | Synthetic inventory. No live zone or DNS lookup. Keep the live comparison outstanding. |
| P17 — reg-ru | Checked the pending request, distinguished the parent delegation from a cached answer and advised against duplicate submission. | Synthetic registrar card as required by the matrix. No registrar access. |

## Coverage

The [earlier review](practical-02.md) recorded ten first attempts. Including these three gives 13 of 17 distinct automatic trials with observations, including adapted cases. Ten showed exact reads, ten passed quality review and eight met both criteria. These counts describe the samples and do not establish release readiness.

- P02 remains deferred. P12, P14 and P15 need suitable targets. This repository had no visible linked project, Pages site, custom social image or localized README pair at review time.
- P08 and P10 still need a real reviewer question and an approved résumé layout and role. No review threads were visible on PRs 1–18.
- Keep the original first attempts separate from follow-ups and the synthetic selection suite.
