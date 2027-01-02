---
name: github-projects
description: Audit, set up or maintain GitHub Projects boards, convert drafts to repository issues, assign and audit native issue types, reconcile labels, priorities, milestones and completion evidence, and sync a local roadmap. Use for board operations or questions about board state. Skip general progress assessments, release publishing and unrelated Git commands.
---

# GitHub Projects

Answer in the user's language. Use the project's management language for issue text, fields, views, milestones and roadmap updates. Preserve existing translations of user guides.

## Inspect before changing anything

Resolve the owner, project number, exact repository and requested outcome. A project number is scoped to its owner. Confirm the linked repositories, visibility, item types, fields, views and relevant workflows. A filter cannot isolate private work. Keep separate audiences on separate projects when required. Never copy private titles, identifiers or links into public drafts or descriptions.

Use available GitHub tools. If project support is missing, use authenticated GitHub CLI. For a single-repository board, run the bundled [read-only audit](scripts/audit.py) from this skill directory with Python 3 and gh.

```sh
python3 scripts/audit.py example-org 7 example-org/sample
```

Add `--user` for a personal board. The report counts active items and flags drafts, missing issue labels or milestones, status mismatches and access boundaries. Check assignees separately when relevant. The script does not query them. It omits issue text. Exit 0 means no findings under the default checks, 1 means review findings and 2 means incomplete access or invalid input. Inspect custom field names, workflows, archived items and intentionally shared boards separately. Treat missing access as unknown. Report only what the current audience can see.

## Classify repository issues

Check repository instructions and the owning organization's enabled issue types before creating, converting or synchronizing issues. Use the native Issue Type field independently of labels, project item kind and custom board fields. For example, an issue with the label `bug` can still have no type. Respect custom taxonomies. When the standard types are available, classify by the primary acceptance criterion.

- **Feature** adds a capability for users, including new API operations or navigation.
- **Bug** restores expected behavior. Verify the failure against a documented or reproducible expectation.
- **Task** covers engineering work such as optimization, measurement, tests, documentation maintenance and release coordination.

For new issues, set the enabled type during creation or immediately after conversion and read it back. When types are required, run the audit with `--require-issue-types` before and after a sync. It counts types and flags missing values on active board issues, including closed issues. It cannot judge whether a chosen type matches the issue. If the field is unavailable, report the limitation. Do not invent labels or enable organization settings as a fallback.

For bulk changes, confirm the authorized repository and issue set. Review titles, descriptions and acceptance criteria. Preserve existing types unless reclassification is authorized. Leave ambiguous cases for review. Snapshot the issue and board fields, update only the native type on each intended issue and verify the resulting type, item identity, status, priority, milestone, labels, assignees and state. Report counts and unresolved items. A read-only audit never authorizes edits.

## Plan and apply within authorization

For a question or preview, explain the findings and stop before writes. For an authorized change, reuse existing labels, options, milestones and views. Propose only missing structure. Keep dates and version promises unset unless agreed. Use stable task keys alongside issue numbers. Match by repository and issue identity, then by a unique task key. Stop on ambiguous matches.

- A draft can have a Done status without being a closed issue. Repository labels and milestones require an issue. Converting a public draft to a private issue hides its details from visitors without repository access. Explain this before conversion and confirm that the audience change is within scope.
- For an approved conversion, use the existing item ID and target repository node ID with `convertProjectV2DraftIssueItemToIssue`. Re-read the item to obtain the issue number. Preserve its body, status, priority, assignees and existing labels. Avoid creating a second card.
- For each issue, set the agreed native issue type, area labels, priority and milestone. Reconcile priority labels with the project field when both are used. Look up option IDs on the target project. Merge labels with unrelated existing ones. Check automation after edits.
- Verify completion against acceptance criteria and relevant CI on the exact revision. Treat local tests, CI, merge and release as distinct events. Update issue state and project status separately when authorized. Preserve intentional closures such as duplicates. Do not close a milestone just because all issues are closed.
- On interruption, re-read GitHub and resume only missing operations. Never replay a creation or conversion with an unknown outcome. Respect rate limits.

## Verify the result

Check every affected issue against the planned repository, native issue type, milestone, labels, status and priority. Reconcile original and final item counts, closed reasons and remaining drafts. Keep the local roadmap and backlog aligned when in scope. Report links, verified totals, visibility limitations and pending actions. Board maintenance alone grants no permission to commit, push, publish code or change repository visibility.
