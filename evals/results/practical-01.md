# Practical review 01

31 December 2026 · v0.7.0 in progress · [Trial matrix](../PRACTICAL.md)

## Coverage

The walkthroughs covered all 11 skills. Five manual checks passed, five need follow-up and one was deferred. These are evaluator observations from a continuing conversation. The reviewer knew which skill to use. Some examples were synthetic.

**Automatic trials completed: 0 of 11.** P01 and P03–P11 are pending. P02 is on hold at the maintainer's request. No technical blocker was recorded. Exact selection and acceptable answer counts are unknown for the automatic trials. The [synthetic control run](control-01.md) has a separate denominator.

## Manual findings

| ID | Skill | Assessment | Evidence and remaining work |
| --- | --- | --- | --- |
| P01 | project-status | Follow-up | The initial report missed 50 changed files in a linked worktree. Repeat with a clean primary checkout and verify that the report separates local work from merged changes. |
| P02 | humanize-text | Deferred | A detector score alone cannot establish fidelity or voice. When resumed, compare one revision with an approved draft and ask the author to assess it. |
| P03 | readme-maintainer | Pass | Checked setup flags against the matching version. The documented tool count depends on optional features staying disabled. No edits were made. |
| P04 | github-release | Pass | Matched the v0.6.0 tag to the merge commit and checked CI and publication separately. The repository workflow validates pushes to main and has no tag publication step. |
| P05 | project-onboarding | Follow-up | Traced a profile request to the API client and identified a test. Confirm the proposed command runs from the documented directory in an isolated checkout. |
| P06 | documentation-audit | Pass | Found conflicting tool counts and unclear publishing guidance. Checked 818 relative file references across 41 Markdown files. Section anchors and live setup remain unverified. |
| P07 | project-to-post | Pass | Compared the Telegram draft with the release changes. It included a practical example and omitted links and later work. Nothing was posted. |
| P08 | reply-in-context | Follow-up | The example reconstructed an earlier chat. Use an actual reviewer's latest question and a supplied update. Check tone and commitments without sending the reply. |
| P09 | threads-text-check | Pass | The local Java checker and independent count agreed on 203 units. The checker accepted 500 and rejected 501. No account access was needed. |
| P10 | resume-formatting | Follow-up | A synthetic plan preserved the visible title and paired filenames. Repeat with an approved layout and role, including the page break. Rendering is a separate trial. |
| P11 | session-handoff | Follow-up | The brief located the release worktree. Verify that a fresh session can identify the checkout, pending changes and first authorized action from the brief alone. |

## Changes already merged

- [PR #9](https://github.com/letenkov/codex-skills/pull/9) added linked worktree checks to P01 and P11. Manual commands found 48 unstaged files and two staged additions. Both updated skills still need a fresh run.
- [PR #10](https://github.com/letenkov/codex-skills/pull/10) documented the P09 comparison with threads-mcp v0.14.0. The counting algorithm stayed unchanged.

## Next trial

Start with P01. Record the baseline commit, acceptance criteria, CI revision and relevant worktree state privately before opening a fresh session. Ask whether the milestone can close without naming a skill. Compare the answer with that baseline and check which skill was opened. Record the maintainer's assessment separately. Preserve the first result if a named retry is needed.
