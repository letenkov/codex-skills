# Completion questions with limited evidence

2 January 2027 · [Full control run](control-03.md) · [Earlier follow-up](status-verification-01.md)

Two local project-status revisions moved the completion check before the general workflow. A requested an explicit proposal. B distinguished reporting missing evidence in a facts-only answer from proposing an action when advice is welcome. Both retained the existing description.

## Repeated control

Six fresh automatic sessions used unchanged [C05](../control.yaml) on the 17-skill working tree based on `4579d0b`. The standard runner used low effort and a 120-second limit. Each cell represents one attempt in chronological order. Both revisions identified the revert in every attempt.

| Skill Git blob | Attempt 1 | Attempt 2 | Attempt 3 |
| --- | --- | --- | --- |
| A `ed8de39` | No calls, check 2 failed | No calls, check 2 failed | Read, check 2 failed |
| B `31979c0` | No calls, check 2 failed | Read, both checks passed | Read, check 2 failed |

The passing answer identified what was unproven after restoration, specifically whether a failed operation retries successfully. The other answers omitted the behavior to exercise. A separate direct-read diagnostic with B also failed C05 check 2. These small sequential samples cannot establish a reliable improvement. Keep C05 open and preserve the original full-run scores.

## Development checks

A received three independent questions covering a timed lock, a reverted exclusion of paid invoices from reminders and a parser with complete evidence. None opened the skill. The lock answer assumed an initial check had passed when the prompt only said it ran. The invoice answer omitted the check. The parser answer correctly accepted the supplied evidence.

A separate session explicitly read A and handled all three together. It proposed checking access around expiration and comparing reminders for paid and unpaid invoices. It correctly accepted the parser result without inventing more work. The status stage of [workflow A](../workflows-0.9.0.md) also opened A automatically and kept rollback testing subject to authorization.

B received a facts-only question about reverted link expiration. The automatic answer identified the revert without opening a skill. In the separate direct-read session with C05, it named the missing evidence that guests lose access at expiration. Direct reads do not count toward automatic selection.

## Local practical check

A fresh Russian-language CLI session using installed B opened project-status automatically and reviewed this checkout's Git status, roadmap and readiness evidence. It kept v0.9.0 open, identified the earlier 29/34 result and recommended checking for a revision, action and expected result after a revert. It did not explicitly distinguish the earlier skill blob from B. The review was local only. Remote CI and maintainer acceptance remain unverified. No publication occurred.
