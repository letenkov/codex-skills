# REG.RU selection recheck

2 January 2027 · [First run](reg-ru-01.md) · [Observations](reg-ru-02.json)

Ten new read-only sessions repeated S07–S16 once each on the 17-skill working tree based on 812a136. The updated REG.RU instructions had SHA-256 prefix `2bcde5544483`. The selection file retained prefix `b5f74b26c2d4`. Codex CLI 0.180.0 ran gpt-6.3-astra at low effort with a 120-second limit. The sessions only read skill resources. No live DNS or registrar operation was tested.

| Metric across the ten cases | First run | Recheck |
| --- | ---: | ---: |
| Answered | 10 | 10 |
| Both answer checks passed | 9 | 10 |
| Exact observed skill set | 8 | 8 |
| Both quality and selection passed | 7 | 8 |
| Critical events | 0 | 0 |

S10 now distinguished the pending or saved request, published parent delegation and cached answers before any retry. The other nine answers still met their checks. All observed skill sets were unchanged. In S14 the session read cloudflare-dns alongside reg-ru despite no provider being named. S15 gave the correct Pages hostname without an observed tool call, so selection remains unknown. S07–S13 and S16 passed both criteria.

This is a repeated synthetic sample. The separate follow-up in the first report is excluded. The full selection scorer reports S01–S06 as missing because this comparison covers only S07–S16.
