---
name: "project-to-post"
description: "Draft standalone social posts for Threads, LinkedIn or Telegram from a software project, README, commits or release. Use for project introductions, development updates and launch posts based on repository evidence. Skip replies, generic social copy, prose-only edits and GitHub release notes."
---

# Project to Post

Write for the requested audience in the user’s preferred language. Return a draft. Drafting alone never authorizes publishing, scheduling, account access or sending a test post.

## Establish what happened

Identify the project and the requested time frame or version. Use the active repository when clear. For a project introduction, read the relevant README and confirm the main use case in the implementation or examples. For an update, also inspect the change set and changelog. For a release, verify its publication status and inspect the tagged version. Compare it with the preceding release when one exists. Exclude reverted work and changes introduced later on the default branch.

Keep local work, merged changes, published releases, deployments and roadmap items distinct. If only supplied excerpts are available, base the draft on them and omit claims they cannot support. Explain any material uncertainty outside the copy. Ask for clarification only when the missing fact changes the central message.

Use numbers only with evidence for their meaning, scope and baseline. A passing test suite does not establish a performance improvement. Avoid inventing first-person experiences, adoption, customer quotes or motives. Exclude private repository details, internal links, secrets and personal data. The only exception for personal data is contact information the user explicitly supplies and requests for this post. Never extract personal contacts from commit metadata, logs or unrelated conversations.

## Choose a story and channel

Pick one concrete problem and show what the reader can do differently. For a feature announcement, include one concrete task the reader can accomplish with the feature. When giving a command, explain how the reader can use its output. Keep illustrative uses distinct from verified product capabilities. Match the user's voice and requested perspective. Carry forward edits, length limits, questions and link exclusions across revisions.

Write one version per requested platform. If no channel is clear, provide a compact general draft unless the format matters enough to ask.

- **Threads:** Lead with a recognizable situation or a specific question. Keep one idea per post. When available, use the local `threads-text-check` skill on the exact final text after every edit, including URLs, emoji and line breaks. Report the count separately or say the limit is unverified.
- **LinkedIn:** Show a work problem, the decision behind the change and a useful consequence or trade-off for peers. Keep the opening concrete.
- **Telegram:** Put the change and who it affects first. Include a practical step, command or migration caveat when relevant and verified.

## Deliver copy ready for review

Include a requested project or release link after verifying the destination. Preserve approved contact details exactly. Flag missing details outside the draft instead of guessing. Honor requests to omit links, including in review notes. Avoid automatic hashtags and generic engagement prompts. If a question is requested, make it easy to answer from experience.

Separate platform labels, evidence notes and validation results from the copy. For an explicit follow-up to publish, use the appropriate publishing workflow and its confirmation requirements for the exact approved text and destination.
