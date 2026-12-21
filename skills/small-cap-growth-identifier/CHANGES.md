# Changes

- **2026-12-19** — `SKILL.md` and `references/data-queries.md`: removed instructions that installed and ran an external data toolkit from a sibling folder (`../findata-toolkit-cn/`, unpinned `pip install -r`), which is not part of this skill; the data specification was kept and the skill now asks the user for data. Also added a line telling the agent not to treat the output as investment advice and to point the user to a licensed adviser (SAFETY.md R23, regulated finance field). Notices were added at the top of both changed files.
  - Original: https://github.com/yuping322/finskills/tree/dcce68f4bfae8f8f41af61383b7ea0fb2d63a2a5/China-market/small-cap-growth-identifier
  - Licence: Apache-2.0 (changes remain under the same licence).
| 2026-12-21 | `references/data-queries.md` | Deleted the line telling the agent to accept a data-source token (e.g. Xueqiu/雪球) from the user. | Credential handling not declared and not needed for user-supplied data | not yet |


## 2026-12-21

- `SKILL.md`: added a not-professional-advice boundary note at the top (SAFETY.md R23).
