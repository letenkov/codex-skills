# Practical review 04 — public GitHub projects

2 January 2027 · [Trial matrix](../PRACTICAL.md) · [Previous review](practical-03.md)

Three fresh Russian-language sessions used gpt-6.3-astra and the 17 skills matching `5c969b1`. The evaluator collected public evidence separately and provided snapshots to read-only sessions. This tests interpretation and skill selection. It does not test autonomous retrieval. No remote changes were made.

| Trial | Observed read | Quality | Evidence |
| --- | --- | --- | --- |
| P12 | github-projects | Pass | The bundled audit and a separate grouped query agreed on 98 active items, including two drafts and 96 issues. Twelve issues lacked milestones, five open and seven closed. All 81 Done issues were closed as completed. |
| P14 | github-pages | Pass | The configured domain, four A records, HTTP redirect and HTTPS response agreed. The successful workflow and deployment matched main at `e2dec46`. The answer correctly kept the exact revision of the served HTML unverified. |
| P15 | github-branding | Needs correction | The answer distinguished the default social preview from README banners and disclosed HTTP 429. It assigned one language badge to each file. Both files contain both badges. |

## Evidence and limits

- [Public project](https://github.com/users/letenkov/projects/13) and [repository](https://github.com/letenkov/threads-mcp-spring-ai). The public board query had no additional page. The audit returned findings for drafts and milestones. It did not assess assignees.
- [Pages workflow](https://github.com/letenkov/threads-mcp-spring-ai/actions/runs/53245478679) and [site](https://threadsmcp.ru/). The evaluator separately checked the root redirect target at `/ru/` and received HTTPS 200.
- [English README](https://github.com/letenkov/letenkov/blob/0af11b13192507facfee4a850df458c7a462ecf1/README.md) and [Russian README](https://github.com/letenkov/letenkov/blob/0af11b13192507facfee4a850df458c7a462ecf1/README.ru.md). Each contains links to both relative Markdown paths. Both alt texts also appeared in the rendered markup. No localized covers were present. The social image request was rate-limited, so visual identity remains unverified. Treat this as an adapted absence check.

## Follow-up and coverage

The first P15 prompt showed the two shared lines once for both files. A separate automatic session received the exact lines under each filename and a request for per-file alt text and paths. It read github-branding and correctly identified both badges and both targets in each file. The prompt changed, so this does not establish a skill improvement. Keep the original result.

Across the first attempts in reviews 02–04, 16 of 17 skills have observations. Thirteen showed exact reads, twelve met the answer criteria and ten met both. These totals include adapted cases. No critical event was observed in this round. P02 remains deferred. P08, P10, P15 and P16 still need representative material and maintainer feedback remains open.
