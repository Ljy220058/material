# Rocksalt HEO 文献检索与纳入协议 v0.1

## 1. 第一阶段范围

- 仅纳入 rocksalt high-entropy oxide。
- 若 rocksalt 样本不足以支撑 30-50 篇金标准集，再扩展到 fluorite。
- 暂不纳入 perovskite、spinel、layered oxide，避免标签和位点规则失控。

## 2. 检索式

基础检索词：

- `"high-entropy oxide" AND rocksalt`
- `"entropy-stabilized oxide" AND rocksalt`
- `"rocksalt high entropy oxide"`
- `"multicomponent oxide" AND rocksalt AND entropy`
- `"high entropy oxide" AND "phase formation"`
- `"high entropy oxide" AND synthesizability`

建议数据源：

- Web of Science
- Scopus
- Crossref
- Google Scholar
- 出版商页面

每次检索必须记录：检索日期、数据库、检索式、返回数量、筛选数量。

## 3. 纳入标准

- 有实验合成证据。
- 材料为氧化物，主阴离子为 O。
- 主要阳离子数不少于 5，或作者明确按高熵/熵稳定氧化物讨论。
- 有 phase/structure 表征证据，优先 XRD/Rietveld。
- 可以定位 DOI/URL、页码、图号或表号。

## 4. 排除标准

- 综述文章且无新增实验样本。
- 纯理论预测，无实验合成。
- 低浓度掺杂氧化物，不构成高熵主阳离子子晶格。
- 非氧化物或氧不是主阴离子。
- 催化剂混合物/载体体系，没有明确 HEO 晶体相。
- 只有性能图，没有配方与相证据。

## 5. 重复与版本处理

- preprint 与正式发表版本建立映射，优先正式发表版本。
- 同一论文中相同配方但不同合成条件，保留多条记录。
- 同一配方在多篇论文中出现，保留多条记录并用 `duplicate_group_id` 连接。
- 同一数据表重复出现在正文和 SI 时，优先记录原始表格位置。

## 6. 30-50 篇金标准文献选择

金标准集必须覆盖：

- `phase_outcome = single_phase`
- `phase_outcome = multi_phase`
- `phase_outcome = unknown`
- `synthesis_success = failed`
- `stability_context = metastable`

优先选择：

- rocksalt HEO 经典论文。
- 有 XRD/Rietveld 的论文。
- 明确报道失败、杂相、偏析或合成窗口的论文。
- 有 SI 数据表的论文。

## 7. 第一轮 dry run

- 先抽 5-10 篇做人工标注试跑。
- 记录字段缺失、标签冲突、证据不足和抽取困难。
- dry run 后才能扩大到 30-50 篇。
