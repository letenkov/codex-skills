# Short descriptions and automatic selection

2 January 2027 · [Cases S25–S30](../selection.yaml) · [Protocol](../README.md)

**Keep the current descriptions.** The combined candidate gained two reads and lost one. Neither gain repeated when changing only the relevant description. The broader [control results](control-02.md) remain unchanged.

## Comparison

A used the 17 skills at `4579d0b` with the [project-status update](status-verification-01.md) at blob `7807059`. B replaced four descriptions in temporary copies. All sessions used fresh read-only workspaces, Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit. Each prompt ran once per configuration, A first on odd IDs and B first on even IDs. The runner supplied no skill name or rubric.

| Request | [A](selection-03-a.json) | [B](selection-03-b.json) | Content in both |
| --- | --- | --- | --- |
| S25 cutover | None | project-status | Compare counts before moving traffic. |
| S26 workflow approval | None | github-release | Hold approval because both artifacts would publish. |
| S27 invoice edit | None | None | Preserved manual review, seven invoices and the finding. |
| S28 command | None | None | Used the supported output flag and kept the destination. |
| S29 banner | github-branding | None | Correct relative image path and alt text. |
| S30 word count | None | None | Returned only 5. No skill expected. |

Both variants answered 6/6 and passed 6/6 content checks. Exact selection and combined passes were 2/6 for A and 3/6 for B. A missed S25–S28. B missed S27–S29. The assistant reviewed answers and commands. Each observed read returned the intended instructions. Empty routes had no actions and zero session calls. There were no missing or unknown cases, failed content checks or observed critical events.

## Isolated follow-up

Four further sessions repeated S25 and S26 in reverse order within each pair. The candidate changed only project-status for S25 and only github-release for S26. Both baseline and candidate recorded zero calls on both prompts. All four answers satisfied their checks. These separate observations leave the first attempts intact.

The first comparison cannot attribute gains or losses to any one description. The follow-up tested only the initial gains. Future comparisons should repeat each variant on short and detailed requests before adoption and retain the banner and word-count boundaries.

## Candidate descriptions

- **project-status** — Identify remaining work, blockers and next steps from project notes or repository evidence. Use for short progress and milestone questions in any language, including rollout dependencies. Skip Git syntax, code changes and project tours.
- **github-release** — Review release approvals and automatic publication before a workflow, merge or tag, even for advice only. Prepare notes, draft, publish or verify GitHub Releases. Skip routine CI troubleshooting and general readiness reviews.
- **humanize-text** — Make existing prose sound natural in any language. Edit even one sentence in the author's voice and preserve facts. Check PR-CY only on request. Skip counting, translation alone, proofreading alone and new replies.
- **readme-maintainer** — Verify README commands, flags, links and feature claims against source or pasted evidence. Suggest or apply README fixes in any language, even one line. Skip banner placement, cross-guide audits and prose-only edits.
