---
name: "project-status"
description: "Assess project progress, blockers or milestone completion, including short questions based only on supplied notes. Use for 'Can we close this?', 'What remains?' or 'What is blocking rollout?' in any language. Check acceptance evidence and identify the next verifiable step. Skip Git command explanations, project tours and implementation-only requests."
---

# Project Status

Answer the progress question against the agreed scope and the strongest available evidence.

## Establish the baseline

Use the milestone, branch, date range or task the user named. For a short follow-up, carry forward the last agreed goal and any corrections. If the user asks what changed, identify the comparison point. State a reasonable assumption when it affects the answer. Ask only if plausible scopes lead to materially different conclusions.

Read the relevant plan, acceptance criteria and project instructions. Treat suggestions as proposals until accepted. Keep unrelated worktree changes and future milestones outside the progress count.

## Reconcile claims with evidence

- For a local Git repository, run `git worktree list` to locate the active checkout and any others relevant to the milestone. In each relevant checkout, use `git --no-optional-locks -C "<path>" status --short --branch` to check staged, unstaged and untracked changes. Flag any relevant checkout you cannot inspect.
- Compare each relevant HEAD with the baseline. Report local progress separately from merged work, counting shared commits only once. Check the implementation or artifact behind a completion claim.
- Match checks to the revision and scope they covered. Distinguish local tests from CI, including skipped, failed or pending checks. Report missing evidence as unverified. A passing build alone cannot establish that a user workflow succeeds.
- When delivery matters, verify the remote branch, pull request, merge, published release or deployment through the relevant authorized source. Report only the stages that matter. Cached references may be stale. A tag alone does not establish a published release.
- If the plan and the checkout disagree, describe the discrepancy and its consequence. With limited access, give the supported local findings and identify the specific unknowns. Avoid guessed completion percentages, deadlines and owners.

## Answer the question

Lead with the result in the user's language. For a broad update, group completed work, remaining work and actual blockers. Link consequential claims to files, commits, checks or issues. Distinguish an outstanding task from a dependency that prevents progress.

For "What next?", recommend one concrete action, explain why it comes first and say how to recognize completion. Prefer closing gaps in the current milestone before expanding scope. If the request is only for status or advice, leave files and external systems unchanged. Continue separately authorized work within its original scope.
