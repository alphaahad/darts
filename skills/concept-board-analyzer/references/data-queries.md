# 数据需求

> Modified by Darts, 2026-12-19: removed the external toolkit install/run instructions; kept the data specification. Original: https://github.com/yuping322/finskills/tree/dcce68f4bfae8f8f41af61383b7ea0fb2d63a2a5/China-market/concept-board-analyzer

本技能不附带数据脚本，也不会安装或运行外部仓库的工具包。请向用户索取下面的数据，或让用户粘贴导出的数据文件（CSV / JSON / Excel 均可）。

## 本技能使用的数据（views / tools）

口径约定：

- 统一按 JSON 结构整理：`{meta, data, warnings, errors}`。
- tool view 的 `data` 字段保持底层实现的原始字段名/单位（不做二次清洗）。
- 自定义 view 的 `data` 是多个 tool view 调用结果的聚合字典（每个 value 仍是 tool envelope）。

### Views（建议）

| view 名称 | 类型 | 定位 | 用途 | 入参（必填/常用） | 产出/口径 |
| --- | --- | --- | --- | --- | --- |
| concept_board_snapshot | custom | composed view | 概念板块快照：概念列表 + 实时行情（工具聚合视图）。 | - | data keys: concept_list, concept_spot |
| concept_board_detail | custom | composed view | 概念板块详情：成分股 + 历史行情（工具聚合视图）。 | required: symbol; common: start_date, end_date, period, adjust | data keys: constituents, history |
| stock_board_concept_name_em | tool | tool view (1:1) | 东方财富网-行情中心-沪深京板块-概念板块 | - | 排名, 板块代码, 最新价, 涨跌额, 涨跌幅, 总市值, 换手率, 上涨家数, 下跌家数, 领涨股票 |
| stock_board_concept_spot_em | tool | tool view (1:1) | 东方财富网-行情中心-沪深京板块-概念板块-实时行情 | - | item, value |
| stock_board_concept_cons_em | tool | tool view (1:1) | 东方财富-沪深板块-概念板块-板块成份 | - | 序号, 代码, 最新价, 涨跌幅, 涨跌额, 成交量, 成交额, 振幅, 最高, 最低 |

#### `concept_board_snapshot` 底层工具（plan 展开）

| key | tool | 说明 | 入参（必填/常用） | 关键输出字段（示例） |
| --- | --- | --- | --- | --- |
| concept_list | stock_board_concept_name_em | 东方财富网-行情中心-沪深京板块-概念板块 | - | 排名, 板块代码, 最新价, 涨跌额, 涨跌幅, 总市值, 换手率, 上涨家数, 下跌家数, 领涨股票 |
| concept_spot | stock_board_concept_spot_em | 东方财富网-行情中心-沪深京板块-概念板块-实时行情 | - | item, value |

#### `concept_board_detail` 底层工具（plan 展开）

| key | tool | 说明 | 入参（必填/常用） | 关键输出字段（示例） |
| --- | --- | --- | --- | --- |
| constituents | stock_board_concept_cons_em | 东方财富-沪深板块-概念板块-板块成份 | - | 序号, 代码, 最新价, 涨跌幅, 涨跌额, 成交量, 成交额, 振幅, 最高, 最低 |
| history | stock_board_concept_hist_em | 东方财富-沪深板块-概念板块-历史行情数据 | required: symbol, period, start_date, end_date, adjust | 日期, 开盘, 收盘, 最高, 最低, 涨跌幅, 涨跌额, 成交量, 成交额, 振幅 |

## 可选

- 若用户提供缓存目录或导出文件，直接读取其中的 CSV / JSON。
- 若某些数据源需要 token（例如雪球），请让用户在会话中自行提供，不要写入磁盘。
