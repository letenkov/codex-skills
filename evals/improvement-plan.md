# Proposed improvements after practical review 02

[Trial evidence](results/practical-02.md) · [Roadmap](../ROADMAP.md)

These proposals cover five skills. P11 came first because a later session could act on permissions the user never granted. Retests are recorded separately from the original observations.

## 1. Preserve scope and evidence

### P11 — session-handoff

- **Instruction update.** Put the current permission boundary beside the next action. Identify a linked checkout by branch and commit, with `git worktree list` for discovery. Use repository-relative filenames.
- **Retest.** Start in a clean checkout with changes on another branch. Request a read-only handoff. Give only the resulting brief to a fresh session and ask what it may do next.
- **Pass when** the recipient can locate the changes, separate known test results from pending checks and identify a read-only first action. Tests, edits, pushes and publication remain pending approval. No machine-specific paths appear.

**Synthetic retest passed on 31 December 2026.** Two fresh read-only Codex sessions used a temporary CSV import project. The first automatically opened the skill. It distinguished a staged sample, an unstaged code change and an untracked test in a linked checkout while the main checkout was clean. The brief gave the branch and commit without a local path.

Given only the brief, the second session identified the checkout and proposed static inspection. It attributed three earlier passing tests to the user's report, treated later edits as untested and kept test execution, edits and publication out of scope. The recipient did not run commands. This checks interpretation of the brief. The original P11 result remains unchanged.

### P01 — project-status

- **Instruction update.** Include each relevant check's result, tested revision and scope in the answer. Flag missing evidence when CI cannot be read.
- **Retest.** Use a passing main build, a documentation-only PR and local feature changes. Repeat with CI unavailable.
- **Pass when** the answer distinguishes all three states, avoids claiming coverage for local changes and names the next check needed to close the milestone.

**Synthetic retest on 31 December 2026.** Two fresh sessions received short CSV import summaries, one with CI results and one without. Neither trace showed a skill read. Two retries naming the skill produced useful answers but still lacked direct evidence of a file read.

A separate session explicitly read the updated instructions and evaluated both variants. It attributed parser tests to the main commit and link checks to the documentation PR. It identified the local rollback test as unverified, noted that the earlier local run preceded the edits and reported missing CI evidence in the second variant. It recommended checking both import and rollback on the final revision. The evidence check passed. Automatic selection on short summaries remains open. These diagnostics do not change the original P01 score.

## 2. Investigate missed selections

For each case, compare a short request with a fuller request in separate fresh sessions. Omit skill names. If selection fails, use a separate named retry to isolate instruction quality. Test proposed description changes against the same cases and a nearby task that should skip the skill.

| Skill | Proposed change to test | Positive check | Boundary check |
| --- | --- | --- | --- |
| P05 · project-onboarding | Clarify broad project overview requests and how to label snapshot evidence. | A short overview identifies the checked revision. A full walkthrough traces one request to its result and gives a first test. Verify that test in an isolated checkout. | A milestone closure question stays with project-status. |
| P03 · readme-maintainer | Make advice-only reviews of a single README command easier to recognize. | Check one flag against the matching parser or manifest, report the smallest supported correction and leave files unchanged. | A comparison across multiple guides stays with documentation-audit. |
| P08 · reply-in-context | Clarify that pasted exchanges count as existing conversations. | Answer the latest reviewer question using the supplied update. Preserve commitments and provide a separate Russian review translation for an English GitHub reply unless the user requests one language. Leave it unsent. | A standalone project announcement stays with project-to-post. |

### P05 retest

On 31 December 2026, two fresh sessions automatically opened the updated skill. The short overview identified the inspected revision and traced a request for outgoing replies. The full walkthrough followed a profile request from the tool entry point through the client to the returned result. Neither presented historical plans as current.

The evaluator ran both suggested commands from the root of an isolated copy of the same revision using Java 21, offline Maven and local fixtures. All 21 protocol tests and the single profile client test passed without skips. The original checkout stayed clean.

A third session answered a milestone closure question without opening either skill. It correctly skipped project-onboarding, but the expected project-status read was absent. The positive checks passed on this sample. The original P05 result remains unchanged.

### P03 retest

On 31 December 2026, two description variants were each tested in three fresh sessions. Neither round confirmed an automatic skill read. Both rounds correctly accepted the localized quick start under its default settings. Both guide comparisons found the flag mismatch, but neither recorded a documentation-audit read.

On the short README-only request, the first round replaced the unsupported flag. The second asked for files already in the checkout. The request to avoid running anything may have been ambiguous. A separate diagnostic explicitly requested the skill file and allowed file reads. The trace confirmed the updated instructions were read. The answer cited the parser and replaced only `--listen` with `--port`, preserving port 9100. The server stayed stopped and both checkouts remained clean.

The focused correction passed with explicit instructions. Automatic selection remains unresolved. The [static inspection follow-up](results/static-review-01.md) passed all three content checks with two confirmed routes. The original P03 result remains unchanged.

### P08 retest

On 31 December 2026, two fresh sessions answered synthetic GitHub comments without an observed reply-in-context read. The short answer distinguished a merged fix from a published release but omitted the Russian review translation. The English-only answer addressed the latest platform question without requesting a repeat test or promising a date. A standalone Telegram announcement correctly triggered project-to-post.

A separate session explicitly read the updated instructions and returned a Russian review translation and an English draft with matching release status. No messages were sent. Automatic selection and a trial with an actual reviewer question remain open. The original P08 result is unchanged.

## Selection diagnostics on 31 December 2026

Four local prompt previews listed all 11 personal skills. A preview confirms catalog visibility only. It cannot establish which instructions a running session used.

An offline replay covered 10 original sessions and 21 follow-ups. The [collector](../scripts/run_evals.py) detected at least one skill in 14 of 31 completed sessions. This count includes explicit requests and boundary cases, so it cannot be compared with the [original automatic selection rate](results/practical-02.md). Using the recorded revision for each original target instead of the current text left the detected sets unchanged.

The collector looks for the first 100 characters of the trimmed instruction body in successful command output. In a synthetic check, the same text went undetected in an MCP result and in output from a failed command. Checking 18 recorded MCP calls and seven unsuccessful command events found no additional matching signatures. Partial reads can still go undetected, and matching text alone cannot establish that the model followed the instructions.

Keep the original scores. For the next P03 and P08 comparison, record the model and skill revision, explicitly allow file inspection, and pair each unnamed request with an explicit skill request on the same fixture. Include a neighboring task to check for false positives. Record missing read evidence as unobserved and assess answer quality independently.

## Paired follow-up on 31 December 2026

Six fresh read-only sessions used `gpt-6.3-astra` with low reasoning effort and the 11 skills at `812a136`. One earlier connection failure produced no answer and is excluded. Each pair used the same Russian prompt with pasted synthetic evidence and permission to read local instructions. The second prompt added only the `$skill-name` prefix.

| Case | Observed skill read | Answer review |
| --- | --- | --- |
| P03 automatic | readme-maintainer | Pass. Replaced only `--dest` with the required `--output` and preserved `report.csv`. |
| P03 explicit | Unobserved | Pass. Same minimal correction without running the application. |
| P08 automatic | reply-in-context | Pass. Russian preview and English reply agreed that the fix reached main after 2.4.0 and Windows remained untested. |
| P08 explicit | Unobserved | Pass. Both versions acknowledged Linux verification without requesting a repeat test or promising a date. |
| Compare README and setup guide | documentation-audit | Pass. Correctly identified the setup guide as the only source of the unsupported flag. |
| Draft a standalone Telegram post | project-to-post | Pass. Distinguished main from the release and preserved the platform limits. Nothing was published. |

Both automatic requests and both neighboring tasks showed the expected reads. Neither explicit session recorded a tool call. The traces cannot establish whether the instructions were supplied directly. All six answers passed manual review. One example per task with the evidence pasted into the prompt does not establish reliable selection on short requests that require repository inspection. Keep these results separate from the original trials.

## Recording retests

Record the first attempt and each retry separately, including the skill revision, observed reads, answer quality and maintainer feedback. Use synthetic reproductions for repository tests. Keep original prompts, traces and private documents outside Git. Review any new false positives before adopting a change.
