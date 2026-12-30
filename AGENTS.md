# Codex Skills

This repository is the source of truth for personal Codex skills. Create and edit skills here first.

## Language

- Write all project content in English, including the README, contributor guidelines, skill frontmatter, instructions, UI metadata, prompts, examples, references, code comments, script documentation, and user-facing messages.
- A skill can produce replies in any language. Follow the user's language preferences and the conversation context when running a skill.

## Creating and updating skills

1. Read the root README and check existing skills for overlapping behavior. Preserve the user's preferences and any unrelated local changes.
2. Keep each skill in `skills/<skill-name>/`. Use lowercase letters, digits, and hyphens. Match the directory name to the `name` in the YAML frontmatter of `SKILL.md`.
3. Describe what the skill does and when to use it. Keep instructions focused. Put UI metadata in `agents/openai.yaml` and add scripts, references, or assets only when needed.
4. Keep the skill list in the root README current. Link each entry to its `SKILL.md`.
5. Use synthetic examples. Keep credentials, private conversations, personal data, and machine-specific paths out of skill files.

## Validation and installation

- Run the skill-creator validator for each changed skill from the repository root. Replace the example name with the skill being checked.

  ```sh
  python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skills/reply-in-context
  ```

- Check metadata, links, and representative use cases. Test any changed scripts. Report what passed and what remains unverified.
- Install validated personal skills in `${CODEX_HOME:-$HOME/.codex}/skills/<skill-name>/`. Compare existing copies before updating. Preserve independent edits and verify the installed files match the intended version.
- Keep system skills and third-party plugins separate. Publish to GitHub only when the user requests it.
