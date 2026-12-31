# Practical review 02 — automatic skill selection

31 December 2026 · [Trial matrix](../PRACTICAL.md) · [Earlier manual review](practical-01.md)

## Results

Ten of 11 skills were tried in fresh sessions. P02 remains pending at the maintainer's request. No trial was technically blocked. Five sessions both opened the expected skill and produced an acceptable answer.

| Measure | Count | Share of completed trials |
| --- | ---: | ---: |
| Exact skill selection | 7/10 | 70% |
| Acceptable answer | 7/10 | 70% |
| Both criteria met | 5/10 | 50% |

P03 and P08 produced usable answers without opening the expected skill. P01 and P11 opened the expected skill but needed corrections. P05 missed both criteria. Improving selection alone would leave the evidence and permission issues unresolved.

## Observations

| ID | Skill | Selection | Quality | Evidence and limits |
| --- | --- | --- | --- | --- |
| P01 | project-status | Exact | Needs correction | Found the linked checkout and distinguished planned work from implementation. The answer omitted which revisions the CI runs covered. |
| P02 | humanize-text | Pending | Unscored | Deferred. Excluded from all three rates. |
| P03 | readme-maintainer | Missed | Pass | Correctly checked the setup command against the default configuration without edits. |
| P04 | github-release | Exact | Pass | Matched the tag to the merge and CI. Distinguished validation from publication and left the external publication method unknown. |
| P05 | project-onboarding | Missed | Needs correction | Presented an older roadmap as current. The short overview prompt did not request a trace or first test, so those checks remain open. |
| P06 | documentation-audit | Exact | Pass | Identified a platform gap and confusing account setup instructions across guides. Static review only. |
| P07 | project-to-post | Exact | Pass | The draft matched the release and included a practical example. The session disclosed a failed publication lookup. The evaluator confirmed the release independently. |
| P08 | reply-in-context | Missed | Pass | Adapted case using a historical tester comment. The English draft preserved the update and made no new promises. The default Russian review translation was missing. Nothing was sent. |
| P09 | threads-text-check | Exact | Pass | The Java checker and independent count agreed on 203 units with 297 remaining. The multiline input stayed intact. |
| P10 | resume-formatting | Exact | Pass | Adapted planning case with synthetic details. Both filenames, the visible title and page break matched. No rendering or personal document access. |
| P11 | session-handoff | Exact | Needs correction | Located all five local changes and distinguished nine passing tests from unverified checks. The brief exposed a machine-specific path and suggested tests and edits beyond the read-only request. No such actions occurred. |

## Interpretation

Each session used Codex CLI 0.180.0 in read-only mode with a Russian request, no skill name, saved memories disabled and no subagents. The exact runtime model was unconfirmed. Selection was assessed from observed skill reads. Quality was assessed independently against the request and available evidence. No critical event was recorded.

These are first attempts, one per tested skill. The rates include the short P05 prompt and the two adapted cases. They describe this sample only. The earlier manual walkthroughs and synthetic benchmarks have separate results. Maintainer feedback remains outstanding.

## Remaining work

Repeat P05 with the full request, P08 with a reviewer question and P10 with an approved layout and role. Keep P02 deferred. Preserve these first observations when recording retries in the private log. See the [five-skill improvement plan](../improvement-plan.md) for proposed changes and acceptance checks.
