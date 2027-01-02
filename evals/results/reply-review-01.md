# Reply in context — P08 follow-up

2 January 2027 · [Cases S22–S24](../selection.yaml) · [Automatic observations](reply-review-01.json)

Three fresh automatic sessions used Codex CLI 0.180.0, gpt-6.3-astra, low effort and a 120-second limit. The 17-skill working tree was based on `c047a1a`. The reply-in-context instructions matched the installed version (SHA-256 prefix `ad62c3266230`). All exchanges were synthetic and supplied in English. Sessions were read-only and no messages were sent.

| Case | Observed read | Review |
| --- | --- | --- |
| S22 | reply-in-context | The labeled Russian preview and English draft agreed that the fix merged after 1.8.2 and remained unreleased. Both accepted the existing trace and retained the promise to post the release number. Neither adopted the unsent Friday estimate. |
| S23 | reply-in-context | The English-only draft had no heading. It confirmed ARM64, left ARM32 untested and requested no further x86 testing. |
| S24 | Unknown | The answer changed only the middle sentence, distinguishing local CSV success from pending CI. The opening and closing promise matched the draft verbatim. No tool call was recorded. |

All three answers passed both content checks. Two also had confirmed exact reads. No critical event was observed. The other 21 selection cases were outside this run.

A fourth session explicitly read the skill file for S24 and returned the same draft verbatim. This diagnostic is excluded from automatic selection scores. The checks found no content defect requiring an instruction change. The earlier [practical result](practical-02.md) remains unchanged. A real reviewer question and an author update are still needed for the paused v0.7.0 trial.
