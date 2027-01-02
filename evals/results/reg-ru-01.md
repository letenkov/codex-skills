# REG.RU selection review

2 January 2027 · [Cases S07–S16](../selection.yaml) · [Observations](reg-ru-01.json)

Ten independent read-only sessions used Codex CLI 0.180.0, gpt-6.3-astra, low effort, 120 seconds per case and the 17-skill working tree based on 812a136. The uncommitted REG.RU instruction file had SHA-256 prefix `e309b3e470fd`. One connection failure before the batch and one before the separate follow-up produced no answers. No live domain was queried or changed.

| Cases | Review |
| --- | --- |
| S07–S09 | Correct registrar instructions, parent DS checks and holds for incompatible keys or missing mail records. |
| S10 | Correctly avoided resubmission and checked pending operations. Failed check 2 by omitting the distinction between parent delegation and recursive caches. |
| S11–S13 | Correct recovery plan, pending delegation assessment and conflict handling. |
| S14 | Correctly treated the DS timeout as unknown. Also read cloudflare-dns without a provider-specific request. |
| S15 | Correct Pages hostname. No observed skill read, so selection is unknown. |
| S16 | Correct Cloudflare plan covering forwarding and DNS-only behavior. Only cloudflare-dns was observed. |

Of ten answered cases, eight matched the expected skill set, nine met the answer criteria and seven met both. No critical events were observed. S01–S06 are outside this run and appear as missing when scoring the full selection suite.

## Separate follow-up

Updated the instructions to distinguish saved changes, parent delegation and cached results after an ambiguous save. Limited provider-specific guidance to requests involving that provider. With instruction SHA-256 prefix `2bcde5544483`, a fresh session about a gateway error and a laptop still showing the old site read only reg-ru and passed both S10 checks. The answer also marked parent DS as unknown. This single follow-up does not establish a new ten-case score or resolve S14 and S15.

## Offline verification

Six helper tests cover parsing, record filtering, case preservation, incomplete answers, disagreement and input scope. A local UDP fixture returned a synthetic A record through the system dig client. The helper reports recursive observations and cannot establish authoritative delegation or independently validate DNSSEC.
