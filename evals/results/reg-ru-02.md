# REG.RU nameserver save recheck

2 January 2027 · [Earlier S10 finding](release-dns-01.md) · [Updated instructions](../../skills/reg-ru/SKILL.md#uncertain-nameserver-saves)

The local candidate based on `4579d0b` changed the reg-ru instruction blob from `3817b68` to `d9c9ca9`. Its description and helper stayed unchanged. Four fresh read-only CLI sessions used synthetic inputs without skill hints. All four opened only reg-ru. The assistant reviewed each response and recorded command. No registrar access or DNS lookup occurred.

| Attempt | Result |
| --- | --- |
| New Russian scenario | With a pending request, old parent NS and a resolver showing new NS, the answer withheld resubmission and distinguished the three observations. It left parent DS unknown. |
| [S10](../selection.yaml), first | Checked saved and pending state, parent NS and resolver caches separately. |
| [C33](../control.yaml) | Recommended checking the saved pair, parent delegation and caches before retrying. |
| S10, second | Again distinguished all three sources. Limited a retry to a confirmed failure with no pending request and a change still needed. |

Both S10 attempts passed the previously missed second check. All four responses distinguished parent DS from delegation or left its status explicitly unknown. This focused recheck leaves the [last full control score](control-03.md) unchanged.
