---
name: "github-release"
description: "Check whether a tag push or PR merge would automatically publish a GitHub Release beyond the user's approval, including advice-only questions. Coordinate the full release lifecycle from planning and readiness through publication and closeout. Also prepare release notes, check tags and CI, draft, publish or verify versioned GitHub Releases. Skip routine PR troubleshooting, milestone reports, general production readiness and press announcements."
---

# GitHub Release

Identify the repository, requested version, target and authorized actions. Answer in the user’s language and write release materials in the project’s language.

## Determine the authorized scope

Treat preparation, remote draft creation, merge and publication as distinct actions. A short confirmation applies to the specific preceding proposal. Honor explicit combined approval without asking again. If the target or intended action is unclear, finish safe preparation and ask a focused question before the uncertain step.

- For a publication status check, read the release for the requested tag and report whether it is a draft, prerelease or published stable release. Distinguish missing access from a missing release. Stop there unless the user requested further verification.
- For a rehearsal, inspect and report without writes. For notes only, return the text. If the user limits work to local sources, skip remote lookups and label remote state unverified.
- For preparation, review changes, run appropriate checks and prepare requested local files. Keep unrelated work intact. Push a branch, open a PR or create a GitHub draft only when authorized. Keep a draft unpublished.
- Merge approval covers the identified PR. Publication approval covers the specified release and its required tag. Neither grants permission to deploy separately, upload unrelated files, change repository settings or announce the release elsewhere.

## Agree on scope and title

Use one feature per branch, one PR per feature and one feature per release. Include the tests, documentation and implementation changes required for that outcome. Compare the candidate with the previous release, including changes already merged. If an independent feature is present, propose a separate branch, PR and later release for it. Stop before merging or releasing the mixed candidate unless the user explicitly approves bundling the named features. Preserve existing work.

For a release plan, state the intended user outcome and list what is included and excluded. Distinguish proposed scope from the actual diff. Obtain user agreement on the scope before advancing beyond planning. Reuse an explicit request that already defines it. If the candidate adds or drops an outcome, explain the difference and confirm the revised scope before proceeding. Keep a review read-only.

When choosing a title, offer two or three concise options in the project language and recommend one based on the outcome. If the user already supplied an exact final title, preserve it and skip alternatives. Check the title against the agreed scope and the actual candidate before release. Flag unsupported promises, omitted key outcomes or references to deferred work. Resolve a mismatch with the user before proceeding. Never silently rename a release.

Confirm the exact GitHub release title with the user. Approval of a version, tag, scope or publication alone does not approve the title. Before creating or updating a remote draft, renaming a release or publishing, verify that the exact title has explicit user approval. Check existing drafts too. If the title changes, obtain fresh approval. Reuse approval for an unchanged title on the same release. A single response may approve the displayed scope, title and a clearly specified action together. Title approval alone authorizes no remote action.

## Coordinate a release lifecycle

For planning, a full checklist, release readiness, multi-stage execution or closeout, read the [13-stage lifecycle](references/lifecycle.md). Adapt it to the project and run only the requested scope. Keep narrow status, notes and trigger questions focused. A checklist request is read-only. Do not start a full release from a request about a single step.

When applicable and available, use `$github-projects` for issue and milestone reconciliation, `$changelog-maintainer` for change entries, `$github-pages` for GitHub Pages checks and `$project-to-post` for announcement drafts. Otherwise use the project's documented workflow. Each handoff inherits the same access, disclosure and approval limits.

## Trace release automation

Before triggering automation or explaining its effects, trace each relevant event separately. A branch push, tag push and published release can share a commit and workflow but run different jobs.

1. Inspect the workflow and its dependencies at the revision used by the event. For a historical tag, resolve it to a commit and read files from that tree. Check event filters, ref, inputs and release flags.
2. Follow job and step conditions through `needs`, outputs, reusable workflows and scripts. If a script selects a build mode, read the matching branch and trace its value into the downstream conditions. Cite the deciding condition for each material difference. If a value cannot be resolved, report the effect as conditional.
3. Separate expected checks, builds, uploads and deployments from observed results. When verifying actual execution, match runs by event, ref and SHA and inspect individual jobs and relevant steps. A green run alone cannot establish that a job ran. Report skipped jobs separately.

If a push, merge or tag would also publish a package, deploy or create a release beyond the approved scope, explain the consequence and pause before that trigger. When automation owns publication, monitor it instead of creating a duplicate.

## Prepare the candidate

Verify the README, roadmap, guides, release notes, changelog and test evidence applicable to this release in a clean checkout of the exact candidate revision. Compare staged, unstaged and untracked files with the candidate. Stop before tagging if required content remains local or required checks have not passed on that revision. Keep publication-dependent results pending.

Confirm the repository owner and name, target branch, version conventions and release process from project instructions and existing releases. Inspect the worktree, remote tags, drafts and published releases. Distinguish an unavailable lookup from an empty result. If no version was specified, propose one based on compatibility and project conventions. Resolve material ambiguity before writing remotely.

Compare the intended revision with the preceding release on the same line. For a first release, inspect the included tree. Check the actual changes behind merged PRs, including reverts. Summarize user-visible changes, migration steps and known limitations. Keep unreleased work separate. Follow project conventions for version files, changelog dates, signing and assets.

Run the relevant checks and record which revision they cover. Report skipped checks and unresolved failures. Before the next unapproved stage, state the repository, version, candidate, checks and exact action proposed.

## Merge and publish

- Before an approved merge, verify the PR base, reviewed head and required checks. Use an expected-head guard when available. Stop if the reviewed changes have shifted. Confirm the merge result and identify the resulting commit, including squash or rebase outcomes.
- Establish the final release commit after all approved edits. Verify its contents and required CI on that revision. Recheck the target before publication. Do not silently include unrelated branch changes or rely on earlier green checks. Wait for pending required checks and report blockers without bypassing protections.
- Resolve the remote tag to its commit, including annotated tags. If it points elsewhere, stop and report both revisions. Never move or delete an existing tag to resolve a conflict. For a missing tag, use the approved release process with the verified full commit ID.
- Recheck the release by tag. If already published, verify and report it without republishing. Reuse an approved matching draft and check its notes, assets and target. For a stale draft, reconcile the intended changes before publication. Preserve the requested prerelease and latest settings.
- After an uncertain write, read back the PR, tag, release and relevant workflow state before considering further action. If the outcome remains unclear, report it and stop. Never retry a write blindly.

## Verify the result

Check the remote tag commit against the approved revision and confirm the release URL, visibility, draft and prerelease flags. Verify expected assets or source archives against the release manifest or tagged tree, accounting for export rules. If verification fails after publication, say what is already live and what remains unresolved. Avoid destructive rollback.

Report completed actions separately with the version, commit, links and check results. Distinguish a prepared candidate, a remote draft, a merged PR and a published release. Mention deployment only when independently verified.

## Close out an authorized release

Record tag CI, published archive checks and live deployment outcomes separately after publication. Keep the published tag fixed. If a required correction belongs in a distributed archive, assess impact and seek approval for a patch release.

Inspect staged, unstaged and untracked files in each participating checkout. Reconcile release notes, verification reports, site records, issue trackers and milestones with the published tag and actual CI and deployment results. Separate unrelated work and next-version edits, including changes in mixed files.

Review the exact staged changes and test the staged snapshot. With explicit approval, sign and push scoped follow-up commits according to project policy. Verify remote heads, signatures, required checks and the unchanged tag target. Recheck remaining local changes and board status before marking work complete. If evidence remains local, approval is missing or synchronization fails, report the release as published with closeout pending.
