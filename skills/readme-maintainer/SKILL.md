---
name: "readme-maintainer"
description: "Review or update a README, including a single example or command checked against parser behavior. Use this skill alone for README-only reviews, even when code or CI supplies the evidence. Use when asked to check README accuracy, fix stale setup steps, or sync examples, options and feature lists after changes. Skip general project tours, status reports, release publication and prose-only edits."
---

# README Maintainer

Establish which README and revision the reader will use. For a check or review, report findings without editing files. For an update, apply supported corrections within the requested scope. If nothing needs changing, say what you verified.

## Locate the source

Read project instructions and inspect the current diff, including the user's edits. Resolve the root or package README from the request and its audience. Check for generated sections, templates and translated editions. Follow the repository's generation process when in scope. If the source is outside the permitted files, report the dependency and leave generated output intact.

Use the current checkout for development instructions unless the user specifies another revision. For published installation instructions, check the relevant release or package contents. Keep local features, released features and roadmap items distinct.

## Check the reader's path

Start with the requested section or changed behavior. For a broad review, follow a new reader from prerequisites through installation to the first observable result.

- Compare commands with the working directory, manifests, lockfiles, scripts and CI. A runtime tested by CI alone does not establish a minimum supported version.
- Trace flags, defaults, environment variables and sample output to the parser, configuration or tests. Use synthetic values. Keep private settings and credentials out of examples.
- Check feature claims against reachable behavior. When sources conflict, identify which version or configuration each describes. Flag uncertain claims rather than guessing a replacement.
- Resolve relative links and images from the containing file. Check filename case against the tracked tree, heading anchors against the target renderer and repeated references after renames. Distinguish an unavailable remote link from a confirmed broken one.

## Make and verify focused edits

Preserve the document's language, structure, badges, anchors, formatting and unrelated changes. Update affected examples, tables of contents and in-scope translations together. If a command reveals a product defect, report it separately. Avoid changing the implementation to make the README appear correct.

Inspect commands before trying them. Use a disposable workspace for examples that write files. Skip unapproved installation, deployment, external writes and destructive operations. Run relevant documentation checks and review the final diff.

Reply in the user's language. For findings, link to the affected section and supporting source, explain the reader impact and suggest a correction. For edits, summarize what changed. Distinguish commands actually run from static checks and call out material gaps.
