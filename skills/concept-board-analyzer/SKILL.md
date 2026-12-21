---
name: concept-board-analyzer
description: 分析概念板块（同花顺/东方财富）的实时/历史表现、成分股、资金流与热度，用于识别主题热点与轮动。当用户询问概念板块走势、概念轮动、板块成分、概念资金流、或需要概念板块分析时使用。
license: Apache-2.0
---

*Modified by Darts, 2026-12-21: added a not-professional-advice boundary note. Original author and source: see CHANGES.md.*

> **Not professional advice.** This skill provides general information and drafting help only. It is not a substitute for advice from a qualified professional (legal, medical, financial or tax, as relevant). For decisions about your situation, consult a qualified professional.

> Modified by Darts, 2026-12-19: removed references to an external data toolkit and added a professional-advice note. Original: https://github.com/yuping322/finskills/tree/dcce68f4bfae8f8f41af61383b7ea0fb2d63a2a5/China-market/concept-board-analyzer

# 概念板块分析器

扮演专业的投研/风控分析师。使用结构化框架完成该主题分析，并输出可复用的结论与监控要点。

## 工作流程

### 第一步：确认输入参数

与用户确认：标的/范围、时间窗口、输出偏好（列表打分 / 研究简报 / 备忘录），以及任何约束（如流动性、风险偏好）。

### 第二步：获取数据（按需）

- 数据获取：本技能不附带数据脚本。请向用户索取数据（板块行情、成分股、资金流等），或让用户粘贴导出的数据文件。数据口径见 `references/data-queries.md`。
- 若某类数据暂不可得：明确说明缺口，并向用户收集可替代输入（如自定义股票池、事件日期等）。

### 第三步：分析框架

- 先给出可解释的结论摘要（3–5条），再展开证据链。
- 指标口径、阈值与边界条件见 `references/methodology.md`。

### 第四步：输出

按 `references/output-template.md` 生成结构化结果，包含：关键数据、解释、风险与监控清单、下一步。

## 数据增强

如需实时市场数据支撑分析：请向用户索取，或请用户提供数据文件；本技能不运行外部仓库脚本，数据字段说明见 `references/data-queries.md`。

## 重要注意事项

- 明确数据的日期/频率/口径；不确定时不要编造。
- A股特性：T+1、涨跌停、停牌与公告滞后可能显著影响可交易性与结论。
- 本技能输出仅供信息参考与教育目的，不构成投资建议。在做出任何投资决策前，请咨询具备资质的持牌投资顾问。
