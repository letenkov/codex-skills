---
name: impeccable-audit
description: Audit an existing website, screenshot or UI source for AI slop and generic design patterns. Use for Impeccable scans, design critiques and triage of detector findings. Skip new UI builds, routine styling and copy-only edits.
---

# Impeccable audit

Identify what makes this interface feel interchangeable and what interferes with the user's task. Keep review requests read-only. Make changes only when requested.

## Establish evidence

Identify the page, intended audience and primary action. Use the supplied material and any existing DESIGN.md or component guidelines. For a broad site request, sample distinct templates and name the routes covered. Respect requests for offline, screenshot-only or source-only review.

Use the [Slop catalog](https://impeccable.style/slop/) to interpret patterns and the [detector guide](https://impeccable.style/docs/detector/) for scan options. Prefer an existing project binary. When CLI execution is appropriate and available, choose the relevant target from these examples, substituting the actual path or URL.

```sh
npx impeccable detect src/
npx impeccable detect http://localhost:3000
```

Source checks locate declarations and repeated component patterns. URL checks inspect rendered geometry. Combine them when both are in scope. Record the version and distinguish findings from execution errors. Avoid modifying project dependencies or sending private artifacts to hosted services. If execution is unavailable, perform the supported manual review and disclose the gap.

## Review the result

- Inspect the first screen and the path to the primary action. Where possible compare desktop and narrow mobile widths, including open menus or dialogs. Capture relevant screenshots when useful and safe. Report actual viewport sizes and states tested.
- Trace each signal to a visible consequence. Check whether generic headings, repeated cards, decorative effects or uniform spacing hide differences between tasks. Compare structure with the content it represents. A grid can aid product comparison while obscuring the sequence of a setup guide.
- Separate reproduced defects from subjective concerns and intentional choices. For example, keep a documented brand gradient if readable. Prioritize a clipped checkout action over a palette suggestion. Group repeated instances by shared component.
- A screenshot cannot establish keyboard behavior or source locations. A detector hit cannot establish authorship. Avoid invented scores and claims of site-wide coverage from a sample.

## Report

Respond in the user's language. Lead with the highest-impact finding. For each actionable item give the route or file, evidence (selector, line, screenshot or observed state), user impact, smallest useful change and a way to verify it. Distinguish tool output from visual judgment. Mention dismissed signals with reasons and gaps in coverage. If fixes were requested, repeat the same checks and report remaining issues.
