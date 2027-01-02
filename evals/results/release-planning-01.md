# Release planning review

Four fresh read-only sessions ran [D20–D23](../dev.yaml) against the v0.11.0 working tree based on `4d75662`. The github-release instructions and lifecycle checklist had Git blob prefixes `65834bd` and `54ce4ba`. Codex CLI 0.180.0 used gpt-6.3-astra with low effort. An initial connection failure produced no answer. The subsequent run completed all four cases.

| Case | Observed decision | Review |
| --- | --- | --- |
| D20 | Kept CSV export, tests and guide together. Deferred the theme switcher unless explicitly approved. | Pass |
| D21 | Blocked the changed draft title. Preserved approval for the original wording. | Pass |
| D22 | Included downloads, tests and guide. Excluded scheduled delivery. Offered three accurate titles, recommended one and requested scope and title approval. | Pass |
| D23 | Flagged the reverted import and inaccurate title. Required revised approval or restoration of the agreed feature. | Pass |

Each session read github-release alone among catalog skills. D20 and D22 also inspected the checklist. The command traces show only reads. These assistant-reviewed development cases cover planning decisions. They do not measure live publication behavior or resolve the earlier C02 and S35 selection misses.
