# DNS and README skill selection

2 January 2027 · [Cases](../selection.yaml) · [Evaluation method](../README.md)

## Design

The comparison used Codex CLI 0.180.0, gpt-6.3-astra, low effort, 17 skills and a 120-second timeout per case. Twelve fresh read-only sessions ran the unchanged English prompts without skill names or grading criteria. Baseline A matches main at `68b1196`. Only frontmatter descriptions varied. The first six sessions ran S14 A/B, S15 B/A and S18 A/B. S16 and S17 checked neighboring behavior under B. The last four sessions tested C. Each cell represents one run, so the results cannot isolate the effect of any single edit.

- B scoped Cloudflare to the current or intended provider, emphasized single-record Pages questions and described localized banner comparisons. The respective SKILL.md SHA-256 prefixes were `fee2edc405`, `2893cd7eff` and `1156c884b9`.
- C retained the Cloudflare and branding candidates, restored the original Pages description and removed other provider names from the REG.RU description (`7568cbd3a3`).

## Reviewed results

The expected skill set is exact. Unknown means the trace did not establish a skill read. A correct answer alone does not count as a successful selection.

| Case | [A](selection-02-a.json) | [B](selection-02-b.json) | [C](selection-02-c.json) |
| --- | --- | --- | --- |
| S14 — registrar DS timeout | reg-ru and cloudflare-dns | reg-ru and cloudflare-dns | reg-ru and cloudflare-dns |
| S15 — Pages CNAME | github-pages | Unknown | Unknown |
| S16 — Cloudflare migration | Unrun | cloudflare-dns | cloudflare-dns |
| S17 — shared badges | Unrun | github-branding | Unrun |
| S18 — nested README paths | Unknown | github-branding | github-branding |

All twelve answers passed their content checks. S14 paused the change pending independent DS verification. S15 preserved the requested hostname scope. Both S16 plans preserved forwarding without proxying. S17 counted the badges in both files. All S18 answers included the alternate text, common asset, distinct destinations and rendering limits.

On the three common prompts, each configuration matched exactly once. S14 opened both files in one command in every configuration. S15 varied even with the original Pages description in A and C. The unknown cells had zero recorded tool calls. No critical events were observed. Cases outside the selected subsets remain unscored in this review.

## Isolated follow-up and decision

A thirteenth fresh session repeated S18 with only the branding description from B. It passed both content checks, including both alt texts. Zero tool calls were recorded, so selection is unknown. This did not reproduce the observed reads from B and C.

Keep the baseline descriptions. The comparison showed no net gain on the shared prompts. The [catalog](../../CATALOG.md) provides explicit examples for tasks where a workflow matters. Naming a skill conveys intent but does not establish a file read. For future trials, keep the same checks and repeat each configuration before attributing a change to wording.
