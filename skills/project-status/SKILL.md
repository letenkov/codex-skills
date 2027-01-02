---
name: "project-status"
description: "Assess project progress, blockers or milestone completion, including short questions based only on supplied notes. Use for 'Can we close this?', 'What remains?' or 'What is blocking rollout?' in any language. Check acceptance evidence and identify the next verifiable step. Skip Git command explanations, project tours and implementation-only requests."
---

# Project Status

Answer the progress question against the agreed scope and the strongest available evidence.

## Decide whether the work is done

For a completion question, lead with the decision and the evidence that determines it. If required behavior is missing or unverified, describe one concrete check in the answer. Respect explicit output limits.

- For facts only, state the missing evidence directly. “No result shows whether submitting the same order twice creates only one order on the current build.” Avoid advice or assumptions about how the system works.
- When advice is welcome, label the proposed check separately. “On the revision that restores duplicate detection, submit the same order twice and confirm only one order exists.”

After a revert, distinguish restoring the behavior from verifying it. Describe the revision if its SHA is unknown. Before replying, replace vague phrases like “verify both features” with the action and observable result. Never invent a test command.

## Establish the baseline

Use the milestone, branch, date range or task the user named. For a short follow-up, carry forward the last agreed goal and any corrections. If the user asks what changed, identify the comparison point. State a reasonable assumption when it affects the answer. Ask only if plausible scopes lead to materially different conclusions.

Read the relevant plan, acceptance criteria and project instructions. Treat suggestions as proposals until accepted. Keep unrelated worktree changes and future milestones outside the progress count.

## Reconcile claims with evidence

- For a local Git repository, run `git worktree list` to locate the active checkout and any others relevant to the milestone. In each relevant checkout, use `git --no-optional-locks -C "<path>" status --short --branch` to check staged, unstaged and untracked changes. Flag any relevant checkout you cannot inspect.
- Compare each relevant HEAD with the baseline. Report local progress separately from merged work, counting shared commits only once. Check the implementation or artifact behind a completion claim.
- For a milestone decision, identify the revision containing the required behavior. Within the allowed sources, compare the CI run's tested commit and executed checks with that revision and the acceptance criteria. Check whether a PR run tested the head or a temporary merge. Keep local test evidence separate.
- When delivery matters, verify the remote branch, pull request, merge, published release or deployment through the relevant authorized source. Report only the stages that matter. Cached references may be stale. A tag alone does not establish a published release.
- If the plan and the checkout disagree, describe the discrepancy and its consequence. With limited access, give the supported local findings and identify the specific unknowns. Avoid guessed completion percentages, deadlines and owners.

## Answer the question

Lead with the result in the user's language. For a broad update, group completed work, remaining work and actual blockers. Link consequential claims to files, commits, checks or issues. Distinguish an outstanding task from a dependency that prevents progress.

Separate acceptance criteria from recommendations. A passing check on a named branch identifies the tested revision. It does not make that branch, a merge or a deployment a condition of acceptance. Require a specific destination only when the user or plan does.

When the user limits the work, state the active permission boundary beside the next step. Preserve explicit prohibitions on tests, edits and publication as ongoing constraints. Reporting that you took no action describes history only. Identify any later verification that needs separate approval.

When verification affects the decision, include the evidence in the answer. For each relevant check, give its result, tested revision (short SHA when known) and what it covered. Separate main, PR and local work when they differ. A green documentation check cannot verify a local feature. Flag changes made after a test and distinguish failed, pending and skipped checks from unavailable results. If CI or the tested revision is unknown, say exactly what is unverified and how to confirm it.

For "What next?", recommend one concrete action, explain why it comes first and say how to recognize completion. Prefer closing gaps in the current milestone before expanding scope. If the request is only for status or advice, leave files and external systems unchanged. Continue separately authorized work within its original scope.
