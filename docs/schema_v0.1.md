# HEO 文献证据库 Schema v0.1

目标：为 rocksalt HEO 第一阶段建立可审计的文献证据库。每条记录必须能追溯到 DOI/URL、页码、图表编号或短证据片段。

## 1. 记录粒度

- `paper`：一篇论文的元数据。
- `material_record`：同一论文中一个材料在一个制备条件下的一条记录。
- 同一配方但不同煅烧温度、气氛、时间或表征结论不同，应保留为不同 `material_record`。
- 同一材料被多篇论文报道，用 `duplicate_group_id` 连接，不直接合并。

## 2. 必填字段组

### paper

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `paper_id` | string | 是 | 内部编号，如 `P0001` |
| `doi` | string/null | 否 | 规范化 DOI |
| `title` | string | 是 | 论文题名 |
| `authors` | list[string] | 是 | 作者列表 |
| `journal` | string/null | 否 | 期刊 |
| `year` | integer | 是 | 发表年份 |
| `url` | string/null | 否 | 论文页面 |
| `open_access_status` | enum | 否 | `open`、`closed`、`unknown` |
| `license` | string/null | 否 | 文献许可 |

### material

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `material_id` | string | 是 | 内部材料记录编号 |
| `reported_formula` | string | 是 | 原文配方 |
| `normalized_formula` | string/null | 否 | 归一化配方 |
| `cation_site_elements` | list[string] | 是 | 主要阳离子 |
| `anion` | string | 是 | 第一阶段通常为 `O` |
| `num_cation_elements` | integer | 是 | 主要阳离子数量 |
| `composition_vector` | object/null | 否 | 元素摩尔分数 |
| `prototype` | enum | 是 | 第一阶段固定 `rocksalt`，备选 `fluorite` |
| `duplicate_group_id` | string/null | 否 | 重复/近重复材料组 |

### synthesis

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `synthesis_method` | string/null | 否 | solid-state、sol-gel 等 |
| `condition_id` | string | 是 | 同一论文内的条件编号，如 `C01` |
| `condition_notes` | string/null | 否 | 温度、气氛、热史、掺杂量等条件说明 |
| `precursors` | list[string]/null | 否 | 前驱体 |
| `calcination_temperature_c` | number/null | 否 | 煅烧温度 |
| `calcination_time_h` | number/null | 否 | 煅烧时间 |
| `sintering_temperature_c` | number/null | 否 | 烧结温度 |
| `sintering_time_h` | number/null | 否 | 烧结时间 |
| `atmosphere` | string/null | 否 | air、O2、Ar 等 |
| `cooling_rate` | string/null | 否 | 炉冷、淬火等 |

### characterization

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `xrd_available` | boolean | 是 | 是否有 XRD 证据 |
| `xrd_phase_assignment` | string/null | 否 | 原文相归属 |
| `rietveld_refinement_flag` | boolean | 是 | 是否有 Rietveld |
| `eds_mapping_available` | boolean | 是 | 是否有元素 mapping |
| `xps_available` | boolean | 是 | 是否有 XPS |
| `raman_available` | boolean | 是 | 是否有 Raman |
| `evidence_strength_score` | integer | 是 | 0-4，见标注规范 |

## 3. 三层标签

| 字段 | 枚举 | 必填 | 说明 |
|---|---|---|---|
| `phase_outcome` | `single_phase`、`multi_phase`、`unknown` | 是 | 相组成结论 |
| `synthesis_success` | `success`、`failed`、`unclear` | 是 | 目标相合成是否成功 |
| `stability_context` | `stable_reported`、`metastable`、`not_discussed` | 是 | 稳定性语境 |

## 4. evidence

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `evidence_id` | string | 是 | 证据编号 |
| `source_section` | string/null | 否 | Results、Methods 等 |
| `source_table` | string/null | 否 | 表号 |
| `source_figure` | string/null | 否 | 图号 |
| `page_number` | integer/null | 否 | 页码 |
| `quoted_text_short` | string/null | 否 | 短证据片段，不放长段落 |
| `human_verified` | boolean | 是 | 是否人工核验 |
| `verifier_id` | string/null | 否 | 标注者 |
| `adjudication_notes` | string/null | 否 | 分歧裁决说明 |

## 5. agent_metadata

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `llm_model` | string/null | 否 | 抽取模型 |
| `prompt_template_id` | string/null | 否 | prompt 模板版本 |
| `extraction_date` | string/null | 否 | ISO 日期 |
| `confidence` | number/null | 否 | Agent 置信度 |
| `needs_human_review` | boolean | 是 | 是否需要复核 |
| `raw_output_hash` | string/null | 否 | 原始输出 hash |

## 6. 进入 curated 层门槛

- `phase_outcome`、`synthesis_success`、`evidence_strength_score` 必须人工核验。
- `evidence_strength_score = 0` 的记录不得进入 curated 层。
- 缺 DOI 但有可靠 URL 的记录可进入 processed 层，进入 curated 层前必须补足来源。
