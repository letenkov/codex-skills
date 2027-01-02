# Release lifecycle

Use this checklist for release planning, end-to-end coordination, readiness reviews and closeout. Apply the authorization and automation checks in SKILL.md throughout. For a review, describe missing work without making changes.

## Adapt the checklist

Read the user request, applicable AGENTS.md files, README, release policy, manifests, CI workflows, deployment configuration and previous release evidence. Identify each participating repository, owner, visibility, target branch, version line, source revision, distribution channel and supported locale. Derive build commands and supported platforms from the project. Separate independently versioned packages and sites.

Keep a short record for each applicable check with its status, revision or URL, evidence and next action. Use verified, local only, pending, blocked or not applicable. Give a reason for each omission. Missing access or missing evidence for a required check is a blocker. An absent optional component is not a blocker. Never add a board, database, Docker, website, language, article or social channel just to satisfy this list.

Plan dependent work early. Stage numbers group responsibilities. Project automation determines execution order. On resumption, re-read current state and repeat checks invalidated by changes. Preserve existing records and avoid duplicate writes.

## 1. Plan the release

Plan one feature on one branch through one PR to one release. Record explicit approval for any named exceptions. Record the included and excluded outcomes. Track scope, exact title and publication approvals separately. Offer two or three title options with a recommendation unless the user has chosen a title. Define the version, user outcome, acceptance criteria, scope, exclusions, dependencies, artifacts and compatibility impact. Follow the project's release cadence. Link the plan, release issue, milestone, implementation issues and PRs where used. Check labels, priority, ownership and board visibility. Start draft notes. Identify documentation, site and editorial owners early.

## 2. Review implementation

Compare the previous relevant tag with the proposed tree. Account for reverts, generated inputs and workspace dependencies. Check for missing agreed outcomes and unexpected additions. Reconcile any scope change with the user and reassess the title. Map each change to the feature or its required tests and documentation. Flag independent outcomes for separate releases unless the user explicitly approved the combination. Check affected interfaces, clients, examples, migrations, tests and compatibility. Move unfinished work out explicitly. Group authorized commits by task and verify required signatures.

## 3. Verify the feature

Turn the acceptance criteria into reproducible scenarios. Include normal use, boundary cases, invalid input, permissions, backward compatibility and regression checks appropriate to the change. For performance claims, record the workload, baseline, environment, measured results and limits. Separate untested claims from observed behavior.

## 4. Build and test

Use the project's declared tools, lockfiles, runtime matrix and CI commands. Inspect actual unit, integration, smoke and end-to-end results, including skipped suites. Where relevant, verify clean install, upgrade from the supported baseline, persistence across restart, migration, restore and rollback in an isolated environment. Preserve user data. Record the tested SHA and any local changes.

## 5. Prepare release documentation

Reconcile README, roadmap, issue records, version files, API examples, licenses, notices, upgrade steps, limitations and verification reports. Match the title, release notes and changelog to the diff. Remove claims about deferred features from the proposed notes and flag any misleading approved title for review. Keep future entries separate. Finalize only confirmed release content and dates. Leave publication evidence pending. Check links and disclosure boundaries in source and generated output.

## 6. Check the exact candidate before tagging

In every participating checkout inspect staged, unstaged and untracked files. Use git status --short --untracked-files=all, git diff and git diff --cached. Check required generated or ignored inputs against the distribution manifest. Review mixed files by task. Keep unrelated work intact. Screen the proposed tree and artifacts for secrets and private material.

Apply the candidate checks in SKILL.md to a clean snapshot of the exact approved revision. Verify its contents, remote ref, signatures and required pre-tag CI. Stop if required files exist only in the working tree. A new commit or merge result requires fresh verification. Track tag-only checks separately.

## 7. Prepare documentation sites when present

Preview supported locales, install and usage examples, search, direct links and navigation on relevant devices. For versioned guides preserve existing URLs and snapshots. Test topic and language switching, missing-topic fallback and patch-version rules. Keep the published version visible until the approved switch.

## 8. Prepare product sites when present

Preview the version label, exact release target, guide links, capabilities, examples, comparison tables, metadata and social cards where used. Check supported locales and layouts. Keep separate site changes and issue tracking in their owning repositories. For a shared site verify common elements once.

## 9. Publish the approved release

Follow the merge, automation and publication rules in SKILL.md. Compare the outgoing title with the exact title the user approved, including on automated publication paths. Resolve missing approval or a mismatch before triggering publication. Confirm trigger effects, target SHA, tag identity, signature policy and approvals before acting. Verify tag CI, release URL, visibility, draft, prerelease and latest settings. Check the expected archive contents, packages, checksums, image digests and attestations where applicable. Record UTC publication time. Never move a published tag to repair an omission.

## 10. Verify deployment when applicable

Obtain the required deployment approval. Verify the artifact and revision actually served over HTTPS. Check redirects, direct links, version selectors, locales, mobile and desktop pages as applicable. Verify destinations before switching dependent links. Compare stable labels with the intended stable channel. Keep failed or stale deployments open and record recovery options.

## 11. Coordinate an article when requested by the project or owner

Track the article separately. Plan a reader problem and reproducible example. Check measurements, limitations, illustrations, translations, house style and preview. Use external review services only when authorized. Verify release claims against the published version before announcing availability. Publish only with approval and verify the resulting URLs.

## 12. Coordinate announcements when requested

Prepare separate drafts for the release and article as needed. Check target account, language, audience, links, previews and embargoes. Respect owner-managed channels. Obtain the required approval for each external write. Confirm publication by reading back the result. If uncertain, investigate before retrying.

## 13. Close the release

Apply the closeout checks in SKILL.md across all participating repositories. Reconcile release evidence with issues, boards, local registers and milestones. Verify issue state separately from board status. Close only resolved work within authorization. Track optional editorial follow-ups separately unless the project makes them mandatory.

Report what is prepared, published, deployed and still pending separately. Include the version, exact SHA, checks, links, omissions and blockers. A published release can still have pending closeout work. For a full checklist request show all 13 stages with individual checks and evidence.
