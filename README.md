# Codex Skills

A personal collection of skills for Codex.

- [humanize-text](skills/humanize-text/SKILL.md) edits drafts and translations while preserving facts and the author's voice. On request, it checks the text with PR-CY and revises it to bring the score closer to a target or to the original text's score.
- [reply-in-context](skills/reply-in-context/SKILL.md) drafts replies that match the language and tone of an ongoing conversation and respect earlier agreements.
- [resume-formatting](skills/resume-formatting/SKILL.md) prepares a two-page résumé for job applications from a master résumé and checks the text, layout, and contact details in both Word and PDF.
- [threads-text-check](skills/threads-text-check/SKILL.md) checks the length of Threads posts and replies locally using the counting rules in `threads-mcp`, including how it counts emoji and line breaks.

Each skill has its own directory under `skills/`. The `SKILL.md` file contains the instructions, and `agents/openai.yaml` controls how Codex displays the skill.

This repository is the source of truth. Changes here do not automatically update the installed copies in `~/.codex/skills/`.
