---
name: "project-status"
description: "Report progress on an existing software project or milestone. Use for questions in any language such as \"What is done?\", \"What remains?\", \"Are we blocked?\" or \"What next?\" when the conversation concerns ongoing project work. Skip first-time repository tours, standalone Git command help and requests solely to implement, review or publish changes."
---

# Project Status

Answer the progress question against the agreed scope and the strongest available evidence.

## Establish the baseline

Use the milestone, branch, date range or task the user named. For a short follow-up, carry forward the last agreed goal and any corrections. If the user asks what changed, identify the comparison point. State a reasonable assumption when it affects the answer. Ask only if plausible scopes lead to materially different conclusions.

Read the relevant plan, acceptance criteria and project instructions. Treat suggestions as proposals until accepted. Keep unrelated worktree changes and future milestones outside the progress count.

## Reconcile claims with evidence

- Inspect the active branch, staged and unstaged changes, relevant untracked files and commits relative to the baseline. Check the actual implementation or artifact behind a completion claim. A clean working tree can still contain unpublished commits.
- Match checks to the revision and scope they covered. Distinguish local tests from CI, including skipped, failed or pending checks. Report missing evidence as unverified. A passing build alone cannot establish that a user workflow succeeds.
- When delivery matters, verify the remote branch, pull request, merge, published release or deployment through the relevant authorized source. Report only the stages that matter. Cached references may be stale. A tag alone does not establish a published release.
- If the plan and the checkout disagree, describe the discrepancy and its consequence. With limited access, give the supported local findings and identify the specific unknowns. Avoid guessed completion percentages, deadlines and owners.

## Answer the question

Lead with the result in the user's language. For a broad update, group completed work, remaining work and actual blockers. Link consequential claims to files, commits, checks or issues. Distinguish an outstanding task from a dependency that prevents progress.

For "What next?", recommend one concrete action, explain why it comes first and say how to recognize completion. Prefer closing gaps in the current milestone before expanding scope. If the request is only for status or advice, leave files and external systems unchanged. Continue separately authorized work within its original scope.
