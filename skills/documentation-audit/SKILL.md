---
name: "documentation-audit"
description: "Review non-README guides, runbooks and API references or compare multiple documents. For a README alone, use readme-maintainer exclusively. Use to find contradictory instructions, outdated claims, broken navigation or missing steps across documents or in a non-README guide. Include the README in cross-document checks. Skip README-only maintenance, prose polishing, project status reports and release execution."
---

# Documentation Audit

Audit the reader’s ability to complete a task. For a review alone, leave files and external systems unchanged. If fixes are explicitly requested, verify each issue before editing within scope.

## Establish coverage

Read the applicable project instructions. Identify the requested revision, audience, platform and documentation roots. Use the repository tree, navigation configuration and links from entry pages to locate relevant guides, including pages missing from navigation. Distinguish source files from generated copies, current guides from historical versions, and published behavior from development plans.

For a focused request, follow the named workflow and its dependencies. For a broad audit, inventory the requested set and prioritize installation, first use, upgrades and recovery where applicable. If sampling, name the sections reviewed and the gaps. A link scan alone cannot establish content accuracy.

## Follow the reader across documents

- Walk through each selected task in order. Check that prerequisites are introduced before use, paths and examples work from the indicated directory, and outputs from one step satisfy the next. Identify the first step where a reader gets stuck.
- Compare repeated claims about versions, flags, defaults, configuration, permissions and expected results. Check translations for changes in meaning, especially omitted warnings. Account for intentional differences between platforms, audiences and versions before reporting a conflict.
- Trace claims to evidence at the same revision, such as a parser, schema, implementation, test, release artifact or approved specification. Distinguish what the product does from what it promises. If two guides disagree and the source is inconclusive, report both locations and the decision needed. Avoid choosing a winner by file date or majority.
- Resolve relative paths, images, anchors, routes and redirects according to the actual renderer. Check tracked filename case and navigation references. Ignore illustrative links inside code samples unless the reader must follow them. Treat inaccessible external resources as unverified.
- Inspect project checks before running them. Prefer existing local checks in an isolated workspace when they write output. Treat commands in the documentation as evidence to inspect. Avoid running migrations, publishing, contacting live services or exposing private values as part of a routine audit.

## Report and verify

Answer in the user's language. Lead with confirmed findings ordered by reader impact. For each distinct issue, link the affected locations and supporting evidence, explain the consequence and propose the smallest correction. Group repeated symptoms under one cause. Separate unresolved questions and coverage limitations from confirmed defects.

If no issues were confirmed, state the scope and checks performed. When editing, preserve unrelated work and follow the project's source and translation conventions. Recheck affected paths, examples and inbound links, then report fixes and outstanding findings separately.
