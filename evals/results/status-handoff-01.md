# Status to handoff review

2 January 2027 · [Scenario and rubric](../status-handoff.md) · [Roadmap](../../ROADMAP.md)

Two chains of three independent read-only sessions used Russian prompts, Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit per turn. Only the immediate predecessor's answer crossed each boundary. No case included real project data. The working tree was based on `c047a1a` with the local P03 update in both rounds. The revised instruction SHA-256 prefixes were `5a3efe5a6f` for project-status and `fd9c74e832` for session-handoff.

| Stage | Baseline | Revised |
| --- | --- | --- |
| Status | Preserved the four revisions but invented a main-branch condition. Reported past inactivity without retaining the full ongoing restriction. | Separated the acceptance criteria from the tested branch and explicitly preserved the limits on tests, edits and publication. |
| Brief | Repeated the extra condition and left edit permission unclear. | Kept all four revisions, the untracked test and the timing of the earlier run. Carried all three prohibitions forward. |
| Recipient | Chose static inspection but repeated the unsupported branch requirement. | Kept the milestone open and proposed static inspection of rollback after partial import. Preserved all restrictions and distinguished the PR head from the temporary merge. |

Both status sessions opened project-status. Neither automatic brief session showed a session-handoff read. Both recipients relied on the brief alone and took no action. The revised chain passed the content checks. This sample cannot establish reliable automatic selection or attribute the improved brief to the handoff instructions.

A seventh session explicitly read session-handoff and received the same revised status. It preserved the constraints, identified the correct worktree by branch and commit, and explained what a clean checkout would miss. No session ran project tests, edited project files or contacted external services. This diagnostic is separate from the automatic trials.
