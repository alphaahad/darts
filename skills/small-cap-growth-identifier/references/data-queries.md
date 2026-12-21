# 数据需求

> Modified by Darts, 2026-12-19: removed the external toolkit install/run instructions; kept the data specification. Original: https://github.com/yuping322/finskills/tree/dcce68f4bfae8f8f41af61383b7ea0fb2d63a2a5/China-market/small-cap-growth-identifier

*Modified by Darts, 2026-12-21: removed the line telling the agent to accept a data-source token (e.g. Xueqiu/雪球) from the user.*

本技能不附带数据脚本，也不会安装或运行外部仓库的工具包。请向用户索取下面的数据，或让用户粘贴导出的数据文件（CSV / JSON / Excel 均可）。

## 本技能使用的数据（views / tools）

口径约定：

- 统一按 JSON 结构整理：`{meta, data, warnings, errors}`。
- tool view 的 `data` 字段保持底层实现的原始字段名/单位（不做二次清洗）。
- 自定义 view 的 `data` 是多个 tool view 调用结果的聚合字典（每个 value 仍是 tool envelope）。

### Views（建议）

| view 名称 | 类型 | 定位 | 用途 | 入参（必填/常用） | 产出/口径 |
| --- | --- | --- | --- | --- | --- |
| stock_zh_a_spot_em | tool | tool view (1:1) | 东方财富网-沪深京 A 股-实时行情数据 | - | 序号, 代码, 最新价, 涨跌幅, 涨跌额, 成交量, 成交额, 振幅, 最高, 最低 |
| stock_a_indicator_lg | tool | tool view (1:1) | 乐咕乐股-A 股个股指标: 市盈率, 市净率, 股息率 | required: symbol | trade_date, pe, pe_ttm, pb, ps, ps_ttm, dv_ratio, dv_ttm, total_mv |
| stock_financial_abstract_ths | tool | tool view (1:1) | 同花顺-财务指标-主要指标 | required: symbol, indicator | 报告期, 净利润, 净利润同比增长率, 扣非净利润, 扣非净利润同比增长率, 营业总收入, 营业总收入同比增长率, 基本每股收益, 每股净资产, 每股资本公积金 |

## 可选

- 若用户提供缓存目录或导出文件，直接读取其中的 CSV / JSON。
