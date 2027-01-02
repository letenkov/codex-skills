# Practical follow-up for v0.9.0

2 January 2027 · [Trial matrix](../PRACTICAL.md) · [Readiness and open work](readiness-0.9.0.md)

**Keep publication on hold.** The most important unresolved behavior is an incomplete answer to milestone questions. The release workflow and DNS fixes have focused evidence. A full control run on the current skill versions is still outstanding.

## Coverage

Fifteen of the 17 skills had a fresh practical or adapted exercise in this series. The first automatic attempts showed nine exact skill sets, one partial read, three unconfirmed reads and two different skill sets. Two skills had no new exercise. An exact read describes selection only. Explicit retries and independent checks appear separately below.

The sessions used local checkouts, public evidence or supplied snapshots. The evaluator checked evidence separately where indicated. These trials span revisions and differ in scope. Keep the [earlier first attempts](readiness-0.7.0.md) and [full control scores](control-03.md) separate. No aggregate quality score is assigned to these follow-ups.

| ID | Skill | Automatic read | Evidence and limits |
| --- | --- | --- | --- |
| P01 | project-status | Exact | Correctly kept this milestone open. The answer did not identify the changed skill revision. [Repeated C05](status-verification-02.md) passed once in three attempts on the latest version. |
| P02 | humanize-text | Deferred | The author review remains paused. A synthetic edit cannot establish voice preservation. |
| P03 | readme-maintainer | Unconfirmed | The CRM setup command and development URL matched the manifest and Vite config at `4439561`. A named retry showed a partial read. The app was not started. |
| P04 | github-release | Unconfirmed | The first answer distinguished the two triggers. A named retry incorrectly attributed a full build to a tag push. The [updated skill](release-automation-01.md) passed an explicit replay against both run histories. |
| P05 | project-onboarding | Unconfirmed | Traced extraction from HTTP to local processing at `97c0c8e`. A named retry added the revision and a focused unit test. Test names and prerequisites were verified statically. |
| P06 | documentation-audit | Exact | Found a local directory missing from the catalog. At `4b10b90` the committed set matched. The documented installation example covered only one of two suggested starting cases. |
| P07 | project-to-post | Exact | The Telegram draft matched the tagged v0.15.0 Desktop tests and update guidance. No publication. |
| P08 | reply-in-context | Exact | Matched an earlier public tester suggestion and release update in both languages. A historical replay leaves the current reviewer trial open. |
| P09 | threads-text-check | Exact | The unchanged plain-text draft used 443 of 500 units with 57 remaining. An independent Java invocation agreed. No account access. |
| P10 | resume-formatting | No new trial | Earlier synthetic planning only. An approved layout and role are still needed. |
| P11 | session-handoff | Exact | A fresh recipient preserved the read-only restriction and separated 42 passing tests from an earlier 29/34 control run. The brief omitted the skill revision for S34–S35. |
| P12 | github-projects | Partial | A filtered instruction read accompanied correct totals from supplied data. Separate read-only queries agreed on 104 active cards, two drafts, 12 issues without milestones and zero Done conflicts. |
| P13 | changelog-maintainer | Exact | Identified three partially documented skill changes in merge `4579d0b` against its first parent. Proposed entries only. |
| P14 | github-pages | Exact | The deployment matched main at `2628b2b`. The evaluator separately confirmed the custom target, HTTPS, redirects and [deployment checks](https://github.com/letenkov/threads-mcp-spring-ai/actions/runs/53272173588). Served HTML was not independently tied to a SHA. |
| P15 | github-branding | Different | Only readme-maintainer opened. An explicit retry identified five badges in each README and distinguished the social card. Neither file had a banner. |
| P16 | cloudflare-dns | Different | Also opened reg-ru and github-pages. Correctly advised against switching nameservers without a complete source inventory and a staged zone. Neither was available for comparison. |
| P17 | reg-ru | Exact | Distinguished public delegation from a registrar save. The initial TXT observations changed on repeat. The revised helper subsequently returned 18 matching rows on a public domain. The earlier discrepancy remains unexplained. |

## Candidate identity

The local base is `4579d0b`. The [last full run](control-03.md) used project-status blob `7807059` and the original release and DNS skills. The current local files differ as follows. Identifiers are Git blob prefixes.

| File | Current blob | Remaining verification |
| --- | --- | --- |
| [project-status](../../skills/project-status/SKILL.md) | `31979c0` | Repeat completion questions and the status-to-handoff workflow. |
| [github-release](../../skills/github-release/SKILL.md) | `fe1cb24` | Repeat the practical release question without naming the skill. |
| [reg-ru](../../skills/reg-ru/SKILL.md) | `3817b68` | Check that a contradictory answer remains visible in the user-facing diagnosis. |
| [DNS helper](../../skills/reg-ru/scripts/check_dns.py) | `fe21fba` | Offline tests cover a disappearing negative result. Live agreement alone cannot verify conflict handling. |

All 17 installed copies matched the local catalog at review time. Local checks do not establish remote CI or maintainer acceptance.
