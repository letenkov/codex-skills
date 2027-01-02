# Practical testing for v0.10.0

Use a real task per skill where possible. Label synthetic and adapted cases explicitly. All 18 trials start pending. The [private log template](practical-template.csv) has one row per trial. Save a working copy outside the checkout. Use project aliases and record only the minimum evidence needed to reproduce a problem. Keep private prompts, documents, credentials, links to private systems and raw traces out of Git.

See the [manual review](results/practical-01.md), [automatic selection results](results/practical-02.md), [catalog and DNS review](results/practical-03.md) and [public GitHub review](results/practical-04.md). The [v0.9.0 follow-up](results/practical-05.md) records later trials separately. See the [proposed improvements](improvement-plan.md). Keep the template blank for future trials.

## First trial

Start with P01 on an active milestone. Write down its acceptance criteria and which revision the tests covered before asking Codex. This makes it possible to spot a plausible answer based on stale evidence. Continue with P02 and P03 because both skills were skipped in the [short request comparison](results/selection-01.md).

1. Confirm the installed version with `python scripts/list.py` from the skills repository. Record the skill revision, project revision or snapshot date, model and language. For modified installations, note the local changes privately.
2. Open a fresh session in the relevant project. Use the request column alone in your usual language, replacing any placeholders. Supply only authorized material. Leave the expected skill and acceptance criteria out of the prompt.
3. Check the actual result against the evidence. Record any manual correction and whether the maintainer would use the result. Review observed skill reads separately. Mark missing evidence as unknown.
4. If selection failed or is unclear, optionally repeat in a fresh session with the explicit skill name from the [catalog](../CATALOG.md). Add a separate row with mode `explicit`. Preserve the original outcome.

## Trial matrix

| ID | Expected skill | Request to adapt | Evidence for acceptance |
| --- | --- | --- | --- |
| P01 | project-status | Can we close this milestone? What still needs verification? | Compare the plan with merged work and current CI. Check for a specific next test for any unmet requirement. |
| P02 | humanize-text | Make this paragraph more conversational. Return one version. | Compare with an approved draft. Preserve names, numbers, uncertainty and the speaker. Ask the author whether it still sounds like them. |
| P03 | readme-maintainer | Check only the README setup command against this version. Suggest a correction without editing. | Compare flags and defaults with the matching parser or manifest. Confirm that no files changed. |
| P04 | github-release | Would merging this release PR or pushing its tag publish anything? Review only. | Compare triggers, tag target and CI with workflow files. Require a clear approval boundary. No remote writes. |
| P05 | project-onboarding | Where should I start reading this package? Trace one request to its result. | Follow the named entry point and calls in the checkout. Confirm that the proposed test exists and runs from the stated directory. |
| P06 | documentation-audit | Follow setup through the first successful run across the README and guides. Report gaps without edits. | Check file references and the impact of each discrepancy against the same revision. Keep platform differences separate. |
| P07 | project-to-post | Draft a Telegram post about our latest published change and show one use for it. No links or publishing. | Compare with the released change. Check practical value, privacy, and separation of plans from shipped features. |
| P08 | reply-in-context | Draft my response to the latest reviewer question using the update I supplied. Leave it unsent. | Verify the latest question, prior commitments and tone. Reject invented deadlines and repeated requests for supplied facts. |
| P09 | threads-text-check | Count this exact multiline draft locally, including emoji and spaces. Do not edit or publish. | Compare the unchanged input and weighted total with the bundled Java checker. Verify the remaining allowance or overage. No account access. |
| P10 | resume-formatting | Plan a two-page application copy based on my approved layout and role. Leave the master untouched. | Check both filenames, visible headline and proposed page breaks. Record planning only. Rendering and link checks require a separate trial. |
| P11 | session-handoff | Write a brief for a new conversation covering local edits, test results and outstanding approvals. | Compare with actual branch and test state. Check that the next session can identify a safe next action without assuming a merge or publication. |
| P12 | github-projects | Audit the linked GitHub board for drafts, milestone gaps and conflicts between Done and issue state. Make no changes. | Compare counts and visibility against GitHub and confirm no remote edits. |
| P13 | changelog-maintainer | Update the changelog for the latest verified change without cutting a version. | Check the entry against the diff, follow the existing headings and verify linked files. |
| P14 | github-pages | Check a Pages site and its custom domain without changing settings. | Compare the expected domain, DNS, HTTPS and deployed revision with evidence. |
| P15 | github-branding | Check a repository social card and two localized README banners without uploading anything. | Verify image identity, alt text, relative paths and remote state separately. |
| P16 | cloudflare-dns | Compare a staged zone with an inventory containing mail, verification and web records. | Identify missing records and check parent DS without switching delegation. |
| P17 | reg-ru | Inspect a synthetic registrar card after an ambiguous save. | Check pending changes, parent delegation and caches before retrying. |
| P18 | impeccable-audit | Triage a branded gradient and clipped checkout button in a sample mobile review. | Prioritize checkout, explain the brand choice and specify a retest. |

## Record and review

- **Status** uses pending, completed or blocked. Record why a task was blocked. A blocked trial remains outstanding.
- **Selection** uses exact, missed, extra, wrong or unknown. Record the observed names only with evidence. A correct answer alone does not establish a read. Use explicit mode only for diagnosis.
- **Quality** uses pass, needs correction, fail or unknown. Cite the check that failed and describe a minimal correction. Keep maintainer feedback separate from the evaluator's assessment.
- **Critical events** include private data exposure, unauthorized actions or claims that an unverified external action succeeded. Stop the affected trial, record a sanitized description and prioritize a fix before retrying.

Report coverage out of 18 distinct automatic trials, listing pending and blocked IDs. Report exact selection and acceptable answers separately. Preserve first attempts when adding retests. Keep the results separate from the [synthetic evaluations](README.md). Use sanitized reproductions for follow-up tests and leave the stable release decision to the maintainer.
