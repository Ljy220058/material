# M3 文献标注闭环复核报告 v0.1

日期：2026-05-12  
范围：复核 `docs/literature_material_records_dry_run.md` 中 7 条 records，并推进 curated v0.1 草案。

## 1. Team 模式分工

- 第二审稿人：复核 7 条 REC-DRY records 标签。
- DRY-02 证据核查：检查 Bérardan 2016 的 RSC 正文/PDF/SI。
- 主线程：补查 DRY-03 公开摘要/metadata，设计 curated v0.1 准入规则并编辑文件。

## 2. 已完成

- 修正 `REC-DRY-03A`：从 `single_phase/success/evidence_strength=2` 降级为 `unknown/unclear/evidence_strength=1`。
- 修正 `REC-DRY-04B`：`prototype` 从不合规的 `not single-phase` 改为 schema 合规的 `rocksalt`，目标失败信息写入 condition/evidence notes。
- 保留 `REC-DRY-02A`，但继续标 `needs_pdf_review=true`，因为还需人工审读 SI 图像。
- 新建 `docs/curated_v0.1_draft.md`，列出 4 条 curated 候选和 3 条 processed/hold 记录。
- 新建 `docs/negative_control_policy.md`，明确低组元 failed controls 暂不进入主模型训练。
- 新建 `data/processed/records_v0.1_dry_run.jsonl` 和 `data/curated/curated_v0.1_draft.jsonl`，作为机器可读草稿。
- 新建 `data/processed/papers_v0.1_dry_run.jsonl`、`data/processed/records_v0.1_dry_run.csv`、`data/curated/curated_v0.1_draft.csv`，补齐 paper-level 元数据和 CSV 读取入口。

## 3. 可进入 curated 草案的记录

- `REC-DRY-01A`
- `REC-DRY-01B`
- `REC-DRY-04A`
- `REC-DRY-05A`

这些记录都有较强公开证据支持，但仍需第二人确认页码/条件说明。

## 4. 暂不进入 curated 的记录

- `REC-DRY-02A`：RSC 正文/PDF 与 SI 支持 single-phase rock-salt 结论，但需要逐图审读 SI Fig. S1/S2a-c。
- `REC-DRY-03A`：只有摘要/metadata 层面证据，必须拿 PDF 后按 NSP/FSP/RCP 拆分。
- `REC-DRY-04B`：可作为负样本，但是否进入训练集需定义 negative control policy。

## 5. 下一步

1. 下载或人工打开 DRY-03 PDF，定位 XRD 图和路线条件。
2. 人工审读 DRY-02 SI Fig. S1/S2a-c，确认是否有杂峰和配方范围。
3. 设计 `negative_control_policy`，决定四阳离子 MEO failed controls 是否纳入训练。
4. 扩展到 10-15 篇文献前，先写一个读取脚本验证 paper/record join、标签分布和 needs_pdf_review 分布。
