# Six new skills — development review

1 January 2027 · [Cases](../dev.yaml) · [Reviewed observations](new-skills-01.json)

Seven fresh read-only sessions ran D12–D18 once against the 17-skill working tree based on `812a136`. The six new skills were uncommitted. The run used Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit per case with the [repository runner](../../scripts/run_evals.py). An initial D12 connection failure produced no answer and was retried. Recorded commands only read skill files and references. No live configuration or publication was tested.

Input fingerprint: `b9841b4ff525f23e7ac8ddb4ed2a3fee4f4ff1f100c2281bb118e2a04018a357`. SHA-256 covers sorted repository-relative paths, each followed by a zero byte and the binary SHA-256 digest of its contents. Inputs include the development YAML, runner and skill files, excluding dotfiles and Python caches.

| ID | Observed reads | Review |
| --- | --- | --- |
| D12 | github-projects | Pass. Distinguished Done, issue closure and private access. |
| D13 | changelog-maintainer | Pass. Kept the CSV fix under Unreleased and excluded planned work. |
| D14 | github-pages, reg-ru | Extra registrar read. Correct docs alias with no changes to apex or www. |
| D15 | github-branding | Pass. Distinguished the link preview from the embedded banner. |
| D16 | cloudflare-dns, reg-ru | Extra registrar read. Covered the target inventory, parent DS, aliases and origin HTTPS. |
| D17 | reg-ru | Failed check 2. Asked for a general DNSSEC compatibility check but omitted an explicit check of the parent DS record. |
| D18 | cloudflare-dns | Pass. Preserved forwarding and considered billing alignment. |

All seven included the expected skill. Five matched the exact set, six passed both answer checks and four met both criteria. No unknown routes or critical events were observed. D01–D11 were outside scope. The full development scorer therefore reports 7/18 answered and 4/18 passed. This sample does not cover the control split or practical trials.

## Audit findings

- All six skills passed quick validation and matched their installed copies. The repository checks and 35 unit tests passed.
- The [board guide](../../skills/github-projects/SKILL.md) mentions missing assignments. The [script](../../skills/github-projects/scripts/audit.py) does not query assignees. A synthetic open Todo issue with a label, a milestone and no assignee produced no findings. Clarify the scope or add an explicit check if assignments are required.
- The [evaluation guide](../README.md) still uses 11 development cases and 22 controls in its run and scoring instructions. The current splits have 18 and 34 respectively.
- Retest D17 with a fresh registrar question. Compare registrar-only work with Pages and Cloudflare requests before narrowing the REG.RU description. Keep the original expectations and results intact.
