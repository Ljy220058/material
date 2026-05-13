# 数据源合规矩阵 v0.1

## 1. 发布原则

- 不发布版权受限 PDF。
- 不确定第三方结构数据是否可再分发时，只发布 ID、查询脚本、派生特征和 checksum。
- 每条记录保留 `source`、`source_id`、`access_date`、`license`、`citation`、`redistribution_flag`、`derived_only_flag`。

## 2. 数据源矩阵

| 数据源 | 用途 | 可发布内容 | 默认策略 | 待确认事项 |
|---|---|---|---|---|
| Materials Project | 氧化物结构先验、相似度、hull proxy | material IDs、query scripts、derived descriptors、checksums | 不默认发布原始 CIF | API 条款、批量限制、引用格式 |
| OQMD | 氧化物结构先验、相稳定参考 | IDs、查询参数、派生特征 | 不默认发布原始结构 | 许可、下载限制、引用格式 |
| AFLOW | 氧化物结构先验、结构元数据 | AFLOW IDs、查询脚本、派生特征 | 按许可决定 CIF 是否发布 | REST API 规范、再分发限制 |
| 文献 PDF | HEO 实验证据抽取 | DOI、URL、元数据、短证据片段、结构化字段 | 不发布全文 | 开放许可、短片段长度 |
| 自生成虚拟结构 | CHGNet benchmark | candidate IDs、生成脚本、结构文件、随机种子 | 可发布 | 需要说明生成规则和不代表已合成 |

## 3. 降级发布策略

当不能确认原始数据再分发许可时：

1. 发布外部数据库 ID。
2. 发布查询脚本和查询参数。
3. 发布标准化脚本。
4. 发布派生描述符和 hash。
5. 在 Data Availability Statement 中说明访问限制。

## 4. AI/LLM 抽取日志

保留但谨慎发布：

- prompt 模板。
- 模型名称和版本。
- 调用日期。
- 输入文档 hash。
- 输出 JSONL hash。
- 人工审核记录。
- 错误样本类型统计。

不发布：

- 版权受限 PDF 全文。
- 大段原文复制。
- API key、cookie、账号信息。
