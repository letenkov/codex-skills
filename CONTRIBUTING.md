# Contributing to Codex Skills

Start with the [skill catalog and setup instructions](README.md) and the [repository guidelines](AGENTS.md). Work in a branch based on the latest `main`. Edit the repository copy first.

## Add or change a skill

1. Check whether an existing skill already handles the request. Describe the new behavior and a case where the skill should stay inactive.
2. Use a directory such as `skills/reply-in-context/`. Match its name to the YAML `name` in `SKILL.md`. Use lowercase letters, digits and single hyphens between words.
3. Explain when to use the skill in `description`. Keep the instructions focused. Put optional detail in linked references and include scripts only when needed.
4. Set `display_name`, `short_description` and `default_prompt` under `interface` in `agents/openai.yaml`. Mention the exact skill in the prompt, for example `$reply-in-context`.
5. Add a development case and both a positive and a boundary control case for each new skill. Follow the [evaluation protocol](evals/README.md) and run `python scripts/evals.py`.
6. Add a row to the [task catalog](CATALOG.md) with a synthetic prompt and expected result. Link the skill from the README using its directory name as the link text. Record user-visible changes under [Unreleased](CHANGELOG.md#unreleased).

Write project content in English. Use synthetic examples and fixtures. Keep personal documents, private messages, credentials, local paths and backups out of commits and test output shared in pull requests.

## Verify the change

From the repository root with the development environment active, run the same checks as CI.

```sh
python scripts/check.py
python -m unittest discover -s tests -v
```

For each changed skill, replace the example name below and run the local skill-creator validator. Then preview the installed file differences.

```sh
skill=reply-in-context
python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" "skills/$skill"
python scripts/install.py "$skill" --dry-run
```

Try a representative request and a nearby request outside the skill's scope. For example, check that a request to draft a reply stays unsent and that a request for a standalone article does not trigger the reply skill. Add a regression test for changed script behavior.

Follow the [installation and backup instructions](README.md#install-and-update) to preserve independent local edits. After installation, repeat the preview and confirm it reports `Unchanged`.

## Open a pull request

Describe the problem, the changes and how you verified them. Include any checks you could not run. Review the diff for unrelated files and private data before pushing.
