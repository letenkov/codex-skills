---
name: "project-onboarding"
description: "Use for a first look at a project, even a two-word request in any language to inspect or explore the repo with no specific task. Explain what it does, how a request flows and where to start reading or testing. Skip standalone progress and milestone decisions, targeted fixes, PR reviews and release checks."
---

# Project Onboarding

Treat a brief request to look at the project as an invitation to give a concise walkthrough. Trace a representative workflow from its entry point to its result.

## Find the right scope

Use the repository or component the user named. Otherwise start in the active workspace. In a monorepo, use workspace manifests and the current directory to identify the relevant package. If several projects are equally plausible, give a short map or ask which one to explore before going deeper.

Read applicable contributor instructions and the nearest README. Inspect the tracked tree and local changes when Git is available. Include relevant untracked source files. Skip generated output, dependencies, private configuration and credentials. If only a snapshot or a remote view is available, state material limits and work with the available evidence.

Name the revision you inspected in the answer, using a short commit ID when available. Flag local edits that change the example. Omit roadmap updates unless relevant. Attribute plans to the inspected snapshot unless you verified their current status against an authoritative source. A detached checkout can predate changes to the live milestones.

## Follow one real example

- Identify who uses the project and what they get from it. Check the README against entry points, manifests, tests and CI. Separate planned features from implemented behavior.
- Pick a representative input, follow it through the main components and show the result. For a library, start with a public call in a test. For a content site, follow one source page through the build. For an early scaffold, explain what exists and where the trace ends.
- Find a focused test or example that exercises the workflow. Verify its name and command against the checkout. Give the working directory, prerequisites and expected result. If documentation and automation disagree, show the specific difference and explain which command is supported by the checkout.

## Report what you verified

For an overview alone, keep the workspace intact. Inspect commands before running them. Prefer a small local check when it is safe and informative. Leave dependency installation, migrations, service startup and external writes to separately requested work. If the user also asked for implementation, continue that task within its scope.

Answer in the user's language. Lead with the project's purpose, then walk through the example with links to the few files worth opening first. Give the relevant command and distinguish observed results from commands the user can try. Mention a concrete obstacle or discrepancy only when supported by evidence. End with a useful first step tied to the user's goal. Keep the answer proportional to the request.
