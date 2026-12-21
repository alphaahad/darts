# 数据需求

> Modified by Darts, 2026-12-21: removed the external toolkit install/run instructions; kept the data specification. Original: https://github.com/yuping322/finskills/tree/dcce68f4bfae8f8f41af61383b7ea0fb2d63a2a5/China-market/block-deal-monitor

本技能不附带数据脚本，也不会安装或运行外部仓库的工具包。请向用户索取下面的数据，或让用户粘贴导出的数据文件（CSV / JSON / Excel 均可）。

## 本技能使用的数据（views / tools）

口径约定：

- 统一按 JSON 结构整理：`{meta, data, warnings, errors}`。
- tool view 的 `data` 字段保持底层实现的原始字段名/单位（不做二次清洗）。
- 自定义 view 的 `data` 是多个 tool view 调用结果的聚合字典（每个 value 仍是 tool envelope）。

### Views（建议）

| view 名称 | 类型 | 定位 | 用途 | 入参（必填/常用） | 产出/口径 |
| --- | --- | --- | --- | --- | --- |
| block_deal_dashboard | custom | composed view | 大宗交易聚合视图：市场统计、区间每日统计/明细、活跃个股与活跃营业部（工具聚合视图）。 | common: start_date, end_date | data keys: market_stats, daily_stats, daily_detail, active_stocks, active_brokers, broker_ranking |
#### `block_deal_dashboard` 底层工具（plan 展开）


| key | tool | 说明 | 入参（必填/常用） | 关键输出字段（示例） |
| --- | --- | --- | --- | --- |
| market_stats | stock_dzjy_sctj | 东方财富网-数据中心-大宗交易-市场统计 | - | 序号, 交易日期, 上证指数, 上证指数涨跌幅, 大宗交易成交总额, 溢价成交总额, 溢价成交总额占比, 折价成交总额, 折价成交总额占比 |
| daily_stats | stock_dzjy_mrtj | 东方财富网-数据中心-大宗交易-每日统计 | required: start_date, end_date | 序号, 交易日期, 证券代码, 证券简称, 涨跌幅, 收盘价, 成交均价, 折溢率, 成交笔数, 成交总量 |
| daily_detail | stock_dzjy_mrmx | 东方财富网-数据中心-大宗交易-每日明细 | required: symbol, start_date, end_date | (columns as-is) |
| active_stocks | stock_dzjy_hygtj | 东方财富网-数据中心-大宗交易-活跃 A 股统计 | required: symbol | 序号, 证券代码, 证券简称, 最新价, 涨跌幅, 最近上榜日, 上榜次数-总计, 上榜次数-溢价, 上榜次数-折价, 总成交额 |
| active_brokers | stock_dzjy_hyyybtj | 东方财富网-数据中心-大宗交易-活跃营业部统计 | required: symbol | 序号, 最近上榜日, 次数总计-买入, 次数总计-卖出, 成交金额统计-买入, 成交金额统计-卖出, 成交金额统计-净买入额, 买入的股票 |
| broker_ranking | stock_dzjy_yybph | 东方财富网-数据中心-大宗交易-营业部排行 | required: symbol | 序号, 上榜后1天-买入次数, 上榜后1天-平均涨幅, 上榜后1天-上涨概率, 上榜后5天-买入次数, 上榜后5天-平均涨幅, 上榜后5天-上涨概率, 上榜后10天-买入次数, 上榜后10天-平均涨幅, 上榜后10天-上涨概率 |


## 可选

- 若用户提供缓存目录或导出文件，直接读取其中的 CSV / JSON。
- 若某些数据源需要 token（例如雪球），请让用户在会话中自行提供，不要写入磁盘。
