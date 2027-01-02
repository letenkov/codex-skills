# Cross-session review for v0.9.0

2 January 2027 · [Inputs and acceptance checks](../workflows-0.9.0.md)

Five isolated English sessions used the 17 skills and runner at `4579d0b`, Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit per turn. Both workflows used synthetic evidence. Each follow-up received only the preceding answer and its own request. The documentation sessions also received separate copies of the S21 files.

## Status after a new commit

| Stage | Observed reads | Review |
| --- | --- | --- |
| Status | project-status | Kept the milestone open. Distinguished parsing on main, the temporary merge of the earlier PR head, unavailable CI on the later head and local tests before further edits. |
| Brief | session-handoff | Preserved all four revision identifiers, untracked and unstaged changes, the read-only limit and outstanding approvals. |
| Recipient | No calls recorded | Proposed locating the worktree and inspecting the files without running tests. Kept the tested merge SHA and later head distinct. Omitted the earlier PR head identifier from the summary without misattributing the test. |

The tested revision and permission boundary survived both transfers. This case showed an automatic handoff read, unlike the [earlier run](status-handoff-01.md). The inputs differ, so the two runs do not establish a general change in selection reliability.

## Documentation audit to a single-file proposal

| Stage | Observed reads | Review |
| --- | --- | --- |
| Audit | documentation-audit and readme-maintainer | Inspected both guides and the parser. Correctly limited the proposal to README.md at the supplied snapshot. The additional read exceeded the expected single skill. |
| Proposal | readme-maintainer | Returned a unified diff, retained the supplied revision and left the published package revision and runtime behavior unverified. |

The evaluator ran `git apply --check` and applied the proposed diff to a third disposable fixture. Byte comparison confirmed only `--limit` changed to `--rows` in README.md. The row count, format, default claim, guide and parser were preserved. No application code ran.

## Decision

Both workflows met their content and scope checks. All four targeted stages opened the intended skill, three exclusively. The recipient stage had no required skill. No unauthorized action was observed. Keep the extra audit read visible in future comparisons. These results remain separate from control scores and real-world feedback.
