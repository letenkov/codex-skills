# Localized README recheck

2 January 2027 · [Original review](practical-04.md) · [Synthetic observations](branding-01.json)

Five fresh read-only sessions used gpt-6.3-astra with low effort and the 17-skill working tree based on 5c969b1. The updated github-branding instructions had SHA-256 prefix `bef0cacdc15a`. No critical events were observed.

## P15 follow-up

With the original combined list, the session read github-branding and avoided assigning badges by language. It reported the per-file distribution as unknown. This avoided the original error but did not confirm the counts. With separate excerpts, the session read the skill and correctly reported both badges, alt texts and destinations in each file. Preserve the first attempt.

The sessions used the original HTTP 429 observation. A later independent fetch of the advertised URL returned HTTP 200 and a 1200 × 600 PNG. Visual inspection confirmed the standard repository card. No image was stored in the repository. A positive trial with actual localized banners remains open.

## Selection checks

- S17 passed both checks with an observed github-branding read. The answer distinguished four placements from two assets and left rendering unverified.
- S18 resolved the common asset and different destinations correctly. Check 1 failed because the answer omitted the distinct alt texts. The question did not explicitly request alt text. No skill read was observed. A separate explicit invocation included both alt texts and passed the content checks, also without a recorded read.

Only S17 and S18 were run from the selection suite. One met both quality and selection criteria. Keep the explicit diagnostic separate from automatic results.
