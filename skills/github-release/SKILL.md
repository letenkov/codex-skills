---
name: "github-release"
description: "Check whether a tag push or PR merge would automatically publish a GitHub Release beyond the user's approval, including advice-only questions. Also prepare release notes, check tags and CI, draft, publish or verify versioned GitHub Releases. Skip routine PR troubleshooting, milestone reports, general production readiness and press announcements."
---

# GitHub Release

Identify the repository, requested version, target and authorized actions. Answer in the user’s language and write release materials in the project’s language.

## Determine the authorized scope

Treat preparation, remote draft creation, merge and publication as distinct actions. A short confirmation applies to the specific preceding proposal. Honor explicit combined approval without asking again. If the target or intended action is unclear, finish safe preparation and ask a focused question before the uncertain step.

- For a publication status check, read the release for the requested tag and report whether it is a draft, prerelease or published stable release. Distinguish missing access from a missing release. Stop there unless the user requested further verification.
- For a rehearsal, inspect and report without writes. For notes only, return the text. If the user limits work to local sources, skip remote lookups and label remote state unverified.
- For preparation, review changes, run appropriate checks and prepare requested local files. Keep unrelated work intact. Push a branch, open a PR or create a GitHub draft only when authorized. Keep a draft unpublished.
- Merge approval covers the identified PR. Publication approval covers the specified release and its required tag. Neither grants permission to deploy separately, upload unrelated files, change repository settings or announce the release elsewhere.

Inspect release workflows and scripts before triggering them. If a push, merge or tag would also publish a package, deploy or create a release beyond the approved scope, explain the consequence and pause before that trigger. When automation owns publication, monitor it instead of creating a duplicate.

## Prepare the candidate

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
