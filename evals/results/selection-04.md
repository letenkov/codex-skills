# Banners and commands in localized READMEs

2 January 2027 · [Cases S31–S33](../selection.yaml) · [Earlier selection comparison](selection-03.md)

The same two README editions were used for a banner, a quick-start command and both together. S31 expected github-branding alone, S32 readme-maintainer alone and S33 both skills. The task in S32 was to check one repeated command against parser behavior. It did not ask for a comparison across guides.

## Design

A used the 17 skills at `4579d0b` with project-status blob `7807059`. B replaced only the two descriptions below in disposable copies. Twelve fresh read-only sessions used Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second timeout. The first round ran AB, BA, AB. The second reversed each pair. The assistant reviewed final answers and successful reads without independent human review.

- **github-branding** — Handle GitHub README banners, including Markdown, relative image paths, linked covers and localized alt text. Also prepare or check organization profiles, avatars, repository social previews, logos and favicons. Banner placement alone needs only this skill. Leave command and setup checks to readme-maintainer.
- **readme-maintainer** — Check or update README instructions, commands, flags, feature claims and documentation links against code or supplied examples in any language. Use for technical README reviews even when a banner is also requested. Skip banner-only tasks, comparisons across guides, project tours and prose-only edits.

## Observations

| Task | [A1](selection-04-a1.json) | [B1](selection-04-b1.json) | [A2](selection-04-a2.json) | [B2](selection-04-b2.json) |
| --- | --- | --- | --- | --- |
| S31 banner | Branding | Branding | Branding | Branding |
| S32 command | Audit | Audit + README | README | README |
| S33 combined | Branding + README | Branding + README | README | README |

Branding denotes github-branding, README denotes readme-maintainer and Audit denotes documentation-audit. All 12 answered with known reads. No critical events were observed.

| Variant | Exact reads | Content | Both |
| --- | ---: | ---: | ---: |
| A | 4/6 | 4/6 | 3/6 |
| B | 4/6 | 6/6 | 4/6 |

All image paths and command corrections were correct. A2 retained English alt text in the German file on S31 (check 2) and S33 (check 1). The prompts identified the languages but left localization implicit. B met all content checks. Neither variant consistently selected both skills on S33. On S32, both opened documentation-audit in round one, and only B also opened readme-maintainer. Round two selected readme-maintainer alone in both variants.

## Decision

Keep the existing descriptions. The extra README read from [C29](control-02.md) did not recur on the new banner task under either variant. Both had the same exact selection rate. The content difference occurred in one round and cannot establish a lasting benefit from changing both descriptions. The [catalog](../../CATALOG.md) now distinguishes banner work, technical corrections and combined requests. This guidance helps explicit selection. Automatic selection on C29 remains unverified after the original miss.
