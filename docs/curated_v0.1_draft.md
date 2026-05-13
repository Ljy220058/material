# Curated v0.1 草案

日期：2026-05-12  
状态：草案，仅表示“可进入 curated 候选池”，还不是最终数据集。  
准入原则：必须有可追溯来源，标签符合 schema，证据强度不低于 3，且不依赖未审读 PDF/SI 的关键结论。

## 1. 可进入 curated 草案的记录

| record_id | curated_status | 理由 | 仍需复核 |
|---|---|---|---|
| REC-DRY-01A | include_candidate | Nature HTML 可定位 Fig. 1 XRD phase evolution，高温单相 rocksalt 证据明确；EXAFS/STEM-EDS 支持均匀性。 | 第二人确认条件说明与页码。 |
| REC-DRY-01B | include_candidate | 同一论文可定位热史导致单相/多相可逆转变，是关键边界样本。 | 第二人确认低温/热史条件描述。 |
| REC-DRY-04A | include_candidate | Nature HTML 明确 powder XRD + Rietveld 检查 phase purity/rock-salt structure。 | SI refinement 细节可补充。 |
| REC-DRY-05A | include_candidate | OSTI/Science Advances 可访问证据包含 XRD/NPD Rietveld、EXAFS、STEM-EDS。 | 第二人确认 Fig. 2/3/4 对应字段。 |

## 2. 暂留 processed 层的记录

| record_id | processed_status | 原因 | 下一步 |
|---|---|---|---|
| REC-DRY-02A | keep_processed | 正文/PDF 与 SI 支持 single-phase rock-salt 结论，但还未逐图审读 SI Fig. S1/S2a-c。 | 人工复核 SI 图像，确认有无杂峰和具体配方范围。 |
| REC-DRY-03A | keep_processed | 公开摘要/metadata 支持路线级结论，但还没有 PDF/XRD 图号；第二审稿人建议降级为 unknown/unclear。 | 获取 PDF，按 NSP/FSP/RCP 拆多条记录。 |
| REC-DRY-04B | hold_policy_decision | 标签可用作负样本，但它是四阳离子 MEO control，是否进入 HEO curated 训练集需定策略。 | 决定 failed controls 是否作为 negative labels 纳入。 |

## 3. 当前 curated 准入字段

- `record_id`
- `paper_id`
- `material_id`
- `condition_id`
- `reported_formula`
- `prototype`
- `condition_notes`
- `evidence_anchor`
- `phase_outcome`
- `synthesis_success`
- `stability_context`
- `evidence_strength`
- `needs_pdf_review`
- `second_reviewer_status`
- `curated_status`

## 4. 本轮复核规则

- `needs_pdf_review=true` 的记录不进入 curated，只能进 processed。
- 只凭摘要/metadata 的记录不进入 curated。
- 负样本可以进入数据体系，但是否用于模型训练必须另设 `negative_control_policy`。
- 条件依赖样本必须拆多条 record，不把条件写进标签枚举。
- `prototype` 不能写 `not single-phase`，失败应由 `phase_outcome` 和 `synthesis_success` 表示。

## 5. 机器可读草稿

- processed 草稿：`data/processed/records_v0.1_dry_run.jsonl`
- curated 草稿：`data/curated/curated_v0.1_draft.jsonl`
- 负样本策略：`docs/negative_control_policy.md`
