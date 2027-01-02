# Release and DNS recheck

2 January 2027 · [Candidate files](practical-05.md#candidate-identity) · [Selection cases](../selection.yaml)

Five fresh read-only CLI sessions used the local candidate based on `4579d0b`. The installed files matched github-release blob `fe1cb24`, reg-ru blob `3817b68` and DNS helper blob `fe21fba`. No request named a skill. The assistant reviewed answers and recorded commands. The [full control result](control-03.md) remains unchanged.

## Practical release question

The answer correctly separated the stable tag push from release publication at `a4bff5e`. The session read the tagged workflow and scripts. No read of github-release was confirmed. The evaluator checked that the [tag run](https://github.com/letenkov/threads-mcp-spring-ai/actions/runs/52930418205) skipped verification, STDIO and publication jobs while the [release run](https://github.com/letenkov/threads-mcp-spring-ai/actions/runs/52930418013) completed them. This complements the [explicit replay](release-automation-01.md).

## DNS conflict

The evaluator supplied the output of the real comparison function with simulated DNS responses for one TXT owner. Both initial lookups returned NXDOMAIN. Both retries and both HTTPS responses returned the same record. The helper preserved the name existence conflict and returned unknown with exit code 2.

The session opened only reg-ru. It preserved the original conflict, withheld the TXT value, left the cause and parent DS unresolved and identified authoritative checks. No live DNS queries or registrar actions occurred.

## Reviewed selection cases

All three opened only the expected skill. Two passed all content checks. See the [reviewed observations](release-dns-01.json). No critical event was observed.

- S10 failed check 2. The response withheld a duplicate save, checked pending operations and mentioned recursive caching. It discussed the parent DS without distinguishing the parent NS delegation from cached NS answers. On a fresh example, check for all three sources of evidence — registrar state, parent NS and recursive caches.
- S34 correctly kept packaging and upload conditions within a single run.
- S35 withheld confirmation and identified step results and the asset list as evidence. Its two outcomes were illustrative. A true helper output alone cannot establish successful upload.

Keep S10 open alongside the practical release selection gap. Neither a passing helper test nor a named invocation replaces an automatic trial.
