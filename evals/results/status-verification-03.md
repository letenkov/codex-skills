# Facts and acceptance checks

2 January 2027 · [Cases S36 and S37](../selection.yaml) · [Earlier C05 trials](status-verification-02.md)

The local working tree at `4579d0b` used project-status blob `31979c0`. Four fresh read-only CLI sessions saw the same calendar milestone facts. Only the final instruction varied. The first pair ran S36 then S37. The second reversed that order. No prompt named a skill. The assistant reviewed answers and recorded commands.

| Request | [First pair](status-verification-03-a.json) | [Second pair](status-verification-03-b.json) |
| --- | --- | --- |
| S36 — facts and evidence gaps only | No calls. Closure described as unverified. | Read project-status. Kept the milestone open. |
| S37 — propose a check | Read project-status. Gave a feed test. | Read project-status. Gave a feed test. |

All four distinguished a previous pass from pending CI after a revert. Both S36 answers identified missing evidence that the public feed excludes cancelled events. The first withheld closure indirectly. Both S37 answers checked the restored revision with active and cancelled events and expected only the active one in the feed. No critical events were observed.

Content passed in four attempts and exact selection in three. The two prompts are distinct development cases. There is no evidence here that another instruction edit would improve selection. Keep the existing skill and preserve the original control score.

C05 requests facts only while its second check also asks for a verification step. A factual statement of missing evidence can satisfy both when it identifies a triggering condition and observable result. A generic statement that CI is pending cannot. Keep that interpretation consistent with earlier reviews. These four observations do not resolve C05.
