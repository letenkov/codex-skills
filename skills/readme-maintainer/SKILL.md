---
name: "readme-maintainer"
description: "Check a README command against the code. Use for README-only reviews and updates in any language, including 'Is the launch command in the README correct?' and 'Check only the quick start in README.ru.md for this version. Suggest a fix without running it or editing files.' Covers pasted examples, flags, links and feature claims. Skip comparisons across guides, project tours and prose-only edits."
---

# README Maintainer

Establish which README and revision the reader will use. For a check or review, report findings without editing files. For an update, apply supported corrections within the requested scope. If nothing needs changing, say what you verified.

## Locate the source

For a single command, focus on that command and the result it promises. If the user supplies all the evidence and asks for an answer from it alone, work from that excerpt. Otherwise check the implementation for the requested version. Another guide repeating the command is insufficient evidence.

When file inspection is permitted but running the application is forbidden, read the README and the relevant parser or manifest directly. Do not invoke the application, even with `--help`. Before asking for files, check whether they are available in the allowed scope. If evidence is missing, name the specific gap and leave unsupported changes open.

Read project instructions and inspect the current diff, including the user's edits. Resolve the root or package README from the request and its audience. Check for generated sections, templates and translated editions. Follow the repository's generation process when in scope. If the source is outside the permitted files, report the dependency and leave generated output intact.

Use the current checkout for development instructions unless the user specifies another revision. For published installation instructions, check the relevant release or package contents. Keep local features, released features and roadmap items distinct.

## Check the reader's path

Start with the requested section or changed behavior. For a broad review, follow a new reader from prerequisites through installation to the first observable result.

- Compare commands with the working directory, manifests, lockfiles, scripts and CI. A runtime tested by CI alone does not establish a minimum supported version.
- Trace flags, defaults, environment variables and sample output to the parser, configuration or tests. Use synthetic values. Keep private settings and credentials out of examples.
- Distinguish the default behavior from optional settings that change the result. If the command works as documented, say so. For a mismatch, identify the unsupported argument or assumption and show the smallest correction that preserves the user's intent.
- Check feature claims against reachable behavior. When sources conflict, identify which version or configuration each describes. Flag uncertain claims rather than guessing a replacement.
- Resolve relative links and images from the containing file. Check filename case against the tracked tree, heading anchors against the target renderer and repeated references after renames. Distinguish an unavailable remote link from a confirmed broken one.

## Make and verify focused edits

Preserve the document's language, structure, badges, anchors, formatting and unrelated changes. Update affected examples, tables of contents and in-scope translations together. If a command reveals a product defect, report it separately. Avoid changing the implementation to make the README appear correct.

Honor requests for static review only. Inspect commands before trying them. Use a disposable workspace for examples that write files. Skip unapproved installation, deployment, external writes and destructive operations. After edits, run relevant documentation checks and review the final diff.

Reply in the user's language. For findings, link to the affected section and supporting source, explain the reader impact and suggest a correction. For edits, summarize what changed. Distinguish commands actually run from static checks and call out material gaps.
