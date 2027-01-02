# Codex skill catalog

Choose a task below and paste the example into Codex after [installing the skill](README.md#install-and-update). Replace the synthetic details with your own. The first column links to the full instructions.

## Understand a project

| Skill | Example request | Expected result |
| --- | --- | --- |
| [github-projects](skills/github-projects/SKILL.md) | `$github-projects` Check why Done contains drafts on our public board. The linked repository is private. Do not edit anything. | An inventory, an explanation of access limits and a proposed conversion plan. |
| [project-onboarding](skills/project-onboarding/SKILL.md) | `$project-onboarding` I am new to this repository. Trace one import from the CLI to storage and suggest a first test. | A reading order, the relevant files and a way to check the flow. |
| [project-status](skills/project-status/SKILL.md) | `$project-status` Can we close the import milestone? CSV merged yesterday. The required rollback test only exists locally. | A distinction between merged and unverified work, with a specific next check. |
| [session-handoff](skills/session-handoff/SKILL.md) | `$session-handoff` Prepare a brief for a new chat. The parser branch is local, one test fails and merging is pending approval. | A reusable brief with remaining work and approval boundaries. |

## Review website design

| Skill | Example request | Expected result |
| --- | --- | --- |
| [impeccable-audit](skills/impeccable-audit/SKILL.md) | `$impeccable-audit` Review the supplied checkout screenshots for AI slop. | Prioritized visual findings, intentional choices and limits of screenshot evidence. |

## Check documentation and releases

Choose by the documentation under review. Checking README installation steps against a parser, manifest and tests needs only `$readme-maintainer`. Those files provide evidence for the same review.

For localized READMEs, choose by task. Use `$github-branding` for banner Markdown, relative image paths and localized alt text. Use `$readme-maintainer` for a command repeated across translations. Request both when checking the banner and the command together. Use `$documentation-audit` when comparing instructions across separate guides.

| Skill | Example request | Expected result |
| --- | --- | --- |
| [changelog-maintainer](skills/changelog-maintainer/SKILL.md) | `$changelog-maintainer` Group the verified import fixes under Unreleased and retain the dated baseline. | A concise journal with evidence links and accurate release status. |
| [readme-maintainer](skills/readme-maintainer/SKILL.md) | `$readme-maintainer` Review the README install example against the released CLI flags. Report corrections only. | A scoped review of the README with evidence for each correction. |
| [documentation-audit](skills/documentation-audit/SKILL.md) | `$documentation-audit` The quickstart creates app.yml but the operations guide opens config.yml. Check the implementation and report the impact. | A comparison across documents that identifies which instructions a reader can follow. |
| [github-branding](skills/github-branding/SKILL.md) | `$github-branding` Add the approved repository preview to both localized READMEs. | A self-contained image with localized alt text, checked paths and preserved navigation. |
| [reg-ru](skills/reg-ru/SKILL.md) | `$reg-ru` Check how to switch example.org to external DNS at REG.RU. Do not save changes. | Confirm the registrar card, destination records, DS status and the rollback path. |
| [cloudflare-dns](skills/cloudflare-dns/SKILL.md) | `$cloudflare-dns` Compare the REG.RU zone for example.org with Cloudflare and check mail records. Keep delegation unchanged. | A record comparison, DNSSEC status and a rollback plan. |
| [github-pages](skills/github-pages/SKILL.md) | `$github-pages` Our Pages build passed but docs.example.org returns NXDOMAIN. What should we check first? | A read-only diagnosis of the DNS zone, publishing source and deployment state. |
| [github-release](skills/github-release/SKILL.md) | `$github-release` Check whether pushing the proposed tag would publish a package. Give advice only. | A release decision based on the workflow and approved actions. No tag push. |

## Write and review

| Skill | Example request | Expected result |
| --- | --- | --- |
| [humanize-text](skills/humanize-text/SKILL.md) | `$humanize-text` Make this direct. “We conducted an investigation of two delays. The cause remains unknown.” | One natural revision preserving the count, speaker and uncertainty. |
| [project-to-post](skills/project-to-post/SKILL.md) | `$project-to-post` Draft a Telegram post from the published changelog. Explain one use for CSV export. Omit links. | A standalone draft based on verified changes, ready for review. |
| [reply-in-context](skills/reply-in-context/SKILL.md) | `$reply-in-context` A reviewer asked if the bug is fixed. I reproduced it but have no fix yet. Draft a short reply. | An unsent reply that answers the reviewer without promising a deadline. |
| [threads-text-check](skills/threads-text-check/SKILL.md) | `$threads-text-check` Check just the text between the quotes locally. “A😄B” | Six weighted units, with 494 remaining. No account access. |
| [resume-formatting](skills/resume-formatting/SKILL.md) | `$resume-formatting` Plan a two-page application copy for Alex Example, role Data Engineer, dated 2030-01-15. Leave the master untouched. | A page plan and matching Word and PDF filenames. Rendering remains pending. |

## Choosing between nearby tasks

Use a README review for one README and a documentation audit for a workflow spanning several guides. Ask for project status when deciding what remains and a handoff when another person or session needs to continue. Drafting a post or reply gives no permission to send it.

Automatic selection can miss short requests. The [paired comparison](evals/results/selection-01.md) found that Codex answered two of them without opening the intended instructions. Use an explicit skill name when the workflow matters. See [compatibility and recovery](UPGRADING.md) for runtime requirements and update steps.

### Short requests that need a specific workflow

The [DNS and README comparison](evals/results/selection-02.md) found that correct short answers did not always show a read of the intended instructions. These prompts state the task and the evidence to return.

- `$reg-ru` The parent DS lookup timed out before a nameserver change at REG.RU. Assess whether we can proceed and identify the missing checks. The destination provider is unknown. Advice only.
- `$github-pages` Which DNS record should point docs.example.org to the Pages site for example-org/guide? Give the host and target only. Leave the registrar settings unchanged.
- `$github-branding` Compare the banners in README.md and fr/README.md. For each file, list the alt text, resolved image path and click destination. State whether rendering was verified.
