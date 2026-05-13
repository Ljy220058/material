# Digital Discovery 可发表论文 TODO 工作流

> 目标论文：**A literature-evidence-informed machine-learning workflow for synthesizable rocksalt high-entropy oxides**  
> 目标期刊：**Digital Discovery**  
> 当前边界：第一篇只做 **rocksalt HEO**；不做湿实验；不宣称发现新材料；所有候选只称为 `screened / prioritized / predicted candidates`。  
> 当前状态：已完成 100 个 rocksalt HEO 结构生成、100/100 CHGNet single-point、诊断图、20 个 short relaxation subset。  
> 本 TODO 的用途：把可发表论文所需工作拆成 phase，每个 phase 固定 3 个并行 agents，并指定 skills、任务、交付物和 gate。

---

## 0. 总体 Team Pattern

| Agent | 常驻角色 | 主要职责 | 常用 skills |
|---|---|---|---|
| Agent A | Literature/Data Agent | 文献检索、证据抽取、schema、gold labels、数据表 | `paper-research-assistant`, `database-architect`, `academic-paper` |
| Agent B | Compute/Model Agent | 候选生成、结构验证、CHGNet、baseline、evaluation、图表脚本 | `project-flow-guardrails`, `senior-backend`, `systematic-debugging`, `test-driven-development` |
| Agent C | Reviewer/Repro Agent | 审稿风险、复现、合规、AI usage、过度主张检查 | `codex-work-team`, `academic-paper-reviewer`, `verification-before-completion`, `security-scanner` |

### 全局红线

- 不直接跑 10000 structures。
- 不把 CHGNet absolute energy 用作跨组成稳定性排名。
- 不把 CHGNet 结果写成“实验发现”“实验证明可合成”“confirmed synthesizable”。
- 不发布受版权限制的 PDF 全文或许可不清的原始 CIF。
- 所有主图、主表、统计指标必须可由脚本复现。

### 全局主终点

- Primary endpoint：在 held-out / temporal / composition-family split 中，workflow 对 `single_phase` 或 `metastable/success` HEO 的 `precision@k` 和 `enrichment factor@k` 优于 baselines。
- Secondary endpoints：标签抽取准确率、field-level evidence grounding、CHGNet/relaxation failure rate、OOD 可信域表现、ablation/negative control 稳定性。

---

## P0 主张冻结与论文边界

**目标**：把论文从“算材料”锁定为“文献证据约束的可复现筛选 workflow”。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 拟定标题、摘要骨架、三条 contribution、Introduction 叙事边界 | `academic-paper` | `docs/paper_claims.md` |
| Agent B | 固定 primary endpoint、split 类型、baseline 比较原则 | `project-flow-guardrails` | `configs/evaluation.yaml` 草案 |
| Agent C | 审稿人视角检查过度主张、Digital Discovery scope 对齐、AI/data disclosure 要求 | `academic-paper-reviewer`, `security-scanner` | `docs/claim_boundary_review.md` |

**TODO**

- [ ] 写一句话主张：公开文献证据 + 可复现计算筛选 + top-k enrichment。
- [ ] 写 3 条 contribution：证据库、workflow、benchmark/evaluation。
- [ ] 固定 forbidden wording：`discovered`, `confirmed`, `experimentally validated`, `synthesized new HEO`。
- [ ] 固定 allowed wording：`screened`, `prioritized`, `predicted`, `candidate list`, `workflow benchmark`。
- [ ] 明确第一篇只做 rocksalt HEO，不扩展到 spinel/perovskite/layered oxide。

**Gate**

- [ ] 摘要、Figure 1 caption、Conclusion 中都不出现过度主张。
- [ ] primary endpoint 在任何实验前固定。

---

## P1 文献检索协议与金标准计划

**目标**：建立可审计的 rocksalt HEO 文献来源和 30-50 篇 gold literature 计划。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 检索 rocksalt / entropy-stabilized / high-entropy oxide 文献，记录 DOI/URL | `paper-research-assistant` | `data/processed/papers_gold_candidates.jsonl` |
| Agent B | 维护纳排协议、检索式、数据库、检索日期、筛选日志 | `database-architect` | `docs/literature_search_protocol_v0.2.md` |
| Agent C | 审 PDF 版权、开放状态、短证据发布边界 | `security-scanner`, `academic-paper-reviewer` | `docs/data_source_compliance.md` 更新 |

**TODO**

- [ ] 检索式：`high-entropy oxide`, `entropy-stabilized oxide`, `rocksalt high entropy oxide`, `phase formation`, `synthesizability`。
- [ ] 数据源：Crossref、Google Scholar、publisher pages；可选 Web of Science/Scopus 手动补充。
- [ ] 每篇记录：`paper_id`, `doi`, `title`, `year`, `journal`, `url`, `open_access_status`, `license`, `needs_pdf_review`。
- [ ] 纳入标准：氧化物、实验合成、至少 5 种主阳离子或满足熵定义、有 phase/structure evidence。
- [ ] 排除标准：综述无新增样本、纯理论无实验、低浓度掺杂、非氧化物、无 phase evidence。

**Gate**

- [ ] 至少 30 篇 gold candidate papers。
- [ ] 每篇有 DOI/URL 和 `needs_pdf_review`。
- [ ] 受限 PDF 不进入公开仓库。

---

## P2 文献证据库与三层标签

**目标**：形成 curated v0.2 数据集，标签可追溯到证据。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 抽取材料组成、结构类型、合成条件、XRD/EDS/Rietveld evidence | `paper-research-assistant` | `data/processed/records_v0.2.jsonl` |
| Agent B | 校验 schema、formula normalization、字段缺失、重复样本 | `database-architect` | `schema/heo_literature_schema_v0.2.yaml` |
| Agent C | 审 evidence strength、标签判定、curated gate | `academic-paper-reviewer` | `data/curated/curated_v0.2.jsonl` |

**TODO**

- [ ] 三层标签：`phase_outcome`, `synthesis_success`, `stability_context`。
- [ ] evidence 字段：`source_section`, `source_table`, `source_figure`, `page_number`, `quoted_text_short`, `evidence_id`, `human_verified`。
- [ ] synthesis 字段：`method`, `precursors`, `temperature`, `time`, `atmosphere`, `cooling_rate`, `condition_id`。
- [ ] 结构字段：`prototype=rocksalt`, `space_group`, `xrd_phase_assignment`, `rietveld_refinement_flag`。
- [ ] 质量字段：`evidence_strength_score`, `needs_human_review`, `adjudication_notes`。

**Gate**

- [ ] `needs_pdf_review=true` 不进入 curated。
- [ ] EDS mapping 不能单独证明 `single_phase`。
- [ ] XRD/Rietveld 优先于作者摘要里的笼统声明。

---

## P3 双人标注与一致性评估

**目标**：把文献标签从 dry-run 变成可审稿的人工验证数据。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 第一标注员：独立标注 30-50 篇 gold papers | `paper-research-assistant` | `data/annotations/annotator_a.jsonl` |
| Agent B | 第二标注员：独立标注 20-30% 样本和 100% 高风险字段 | `paper-research-assistant` | `data/annotations/annotator_b.jsonl` |
| Agent C | 仲裁员：计算一致性、处理冲突、记录规则改动 | `academic-paper-reviewer`, `project-flow-guardrails` | `docs/annotation_agreement_report.md` |

**TODO**

- [ ] 固定双人标注比例：至少 20-30%。
- [ ] 高风险字段 100% 双人复核：`phase_outcome`, `synthesis_success`, `evidence_strength_score`。
- [ ] 计算 Cohen's kappa / Gwet's AC1。
- [ ] 分歧样本写入 `adjudication_notes`。
- [ ] 更新 `docs/annotation_guidelines.md`，但不后验改已冻结的 primary endpoint。

**Gate**

- [ ] agreement 报告完成。
- [ ] 分歧处理规则可复现。
- [ ] curated v0.2 每条记录都有 evidence id。

---

## P4 M5 Short Relaxation 闭环

**目标**：在已完成 100 single-point 的基础上，补齐 20 个子集的短弛豫证据。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 维护 `relaxation_subset_20` 元数据、选择策略说明 | `database-architect` | `runs/benchmark_100/relaxation_subset_20_summary.json` |
| Agent B | 实现 `run_chgnet_relaxation.py`，先 `--limit 3` smoke，再 20 subset | `project-flow-guardrails`, `systematic-debugging` | `runs/benchmark_100/relaxation_subset_20_results.jsonl/csv` |
| Agent C | 审 failure logging、GPU/OOM、结构保持、跨组成排名风险 | `verification-before-completion`, `academic-paper-reviewer` | `docs/m5_relaxation_report.md` |

**TODO**

- [ ] 新增 `scripts/run_chgnet_relaxation.py`。
- [ ] 输入：`runs/benchmark_100/relaxation_subset_20.jsonl`。
- [ ] 输出字段：`candidate_id`, `composition_id`, `initial_energy_per_atom`, `relaxed_energy_per_atom`, `energy_drop`, `initial_max_force`, `final_max_force`, `volume_change_ratio`, `n_steps`, `converged`, `failure_type`, `wall_time_s`, `gpu_name`, `chgnet_version`。
- [ ] 失败类型：`relax_not_converged`, `structure_collapsed`, `atom_too_close`, `volume_outlier`, `gpu_oom`, `io_error`, `unknown_error`。
- [ ] 先只跑 2-3 个 smoke；稳定后再跑 20 个。

**Gate**

- [ ] 不做跨组成 absolute energy 排名。
- [ ] 每个失败都有 `failure_type`。
- [ ] 报告结构保持度：体积变化、最大力、局域配位或 RDF 简要检查。

---

## P5 1000 Structures Pilot

**目标**：把 100 structures proof-of-work 扩展到 1000 pilot，但仍不直接 10000。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 扩展候选池规则、manifest、checksum、seed 记录 | `database-architect`, `project-flow-guardrails` | `data/candidates/rocksalt_1000_manifest.jsonl` |
| Agent B | 生成 1000 结构、跑 single-point，先 limit 20 smoke | `senior-backend`, `project-flow-guardrails` | `runs/benchmark_1000/single_point_results.jsonl` |
| Agent C | 审吞吐、失败率、缓存、硬件日志、扩大条件 | `observability-advisor`, `verification-before-completion` | `docs/m6_1000_pilot_report.md` |

**TODO**

- [ ] 复用 `generate_rocksalt_candidates.py --target-structures 1000`。
- [ ] 复用 `build_rocksalt_structures.py` 生成 1000 CIF/JSON/assignment。
- [ ] 先跑 `--limit 20` single-point smoke。
- [ ] 全量 1000 single-point 后生成 diagnostics。
- [ ] 按 balanced-by-composition 策略选择 relaxation subset，不按跨组成 energy 排名。

**Gate**

- [ ] 1000 结构验证失败率可解释。
- [ ] single-point 成功率、wall time、OOM 数量完整。
- [ ] 是否上 A100/是否扩 10000 必须基于 pilot 报告决定。

---

## P6 Baseline 与 Primary Endpoint Evaluation

**目标**：证明 workflow 优于合理 baseline，而不是只展示 CHGNet 结果。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 固定 gold labels、held-out/time/composition-family split | `paper-research-assistant`, `database-architect` | `configs/evaluation.yaml` |
| Agent B | 实现 required baselines 和 training/evaluation 脚本 | `test-driven-development`, `senior-backend` | `scripts/train_baselines.py`, `scripts/evaluate_primary_endpoint.py` |
| Agent C | 审同候选池、同 split、同指标、同预算 | `project-flow-guardrails`, `academic-paper-reviewer` | `docs/baseline_evaluation_report.md` |

**TODO**

- [ ] Baseline 0：random + rule filter。
- [ ] Baseline 1：氧化态、电中性、Shannon radius rule score。
- [ ] Baseline 2：composition descriptors + RF/XGBoost。
- [ ] Baseline 3：CHGNet-only。
- [ ] Baseline 4：MP/OQMD/AFLOW similarity retrieval。
- [ ] 指标：`precision@20`, `precision@50`, `enrichment@k`, `recall@k`, bootstrap CI。
- [ ] split：random held-out、temporal split、composition-family split。

**Gate**

- [ ] 所有 baseline 使用同一 candidate pool。
- [ ] 每个 split 都报告 primary endpoint。
- [ ] 不以后验挑选最好 split 作为主结果。

---

## P7 消融、负对照与误差分析

**目标**：让审稿人相信结果不是数据泄漏、偶然划分或单一模块造成。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 整理 failed/multi-phase/unknown/low-evidence 样本 | `paper-research-assistant` | `data/analysis/error_cases.jsonl` |
| Agent B | 实现 ablation 和 negative controls | `project-flow-guardrails`, `systematic-debugging` | `scripts/run_ablations.py` |
| Agent C | 审误差解释、结论边界、negative control 是否足够强 | `academic-paper-reviewer` | `docs/ablation_error_analysis.md` |

**TODO**

- [ ] Ablation 1：去掉失败样本。
- [ ] Ablation 2：去掉规则过滤。
- [ ] Ablation 3：去掉多随机构型采样。
- [ ] Ablation 4：去掉可信域校准。
- [ ] Ablation 5：CHGNet-only。
- [ ] Negative control：随机标签、打乱年份、综述误入、结构重复泄漏检查。

**Gate**

- [ ] 每个 ablation 都报告同一 primary endpoint。
- [ ] 失败样本不是被简单删除，而是进入误差分析。
- [ ] negative control 不应显著优于合理 baseline。

---

## P8 可信域与 DFT/MLIP 复核清单

**目标**：给 top candidates 标注可信等级，避免把外推候选写得太满。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 定义 composition/structure/local environment distance 特征 | `database-architect` | `configs/confidence_domain.yaml` |
| Agent B | 生成 A/B/C 可信域和 DFT/MLIP 分层复核名单 | `project-flow-guardrails` | `data/analysis/validation_priority_list.csv` |
| Agent C | 审“不等于实验验证”的论文表述 | `academic-paper-reviewer` | `docs/confidence_domain_report.md` |

**TODO**

- [ ] composition distance：Magpie/matminer descriptors、元素 embedding、半径/氧化态统计。
- [ ] structure distance：space group、volume/atom、coordination、StructureMatcher proxy。
- [ ] local environment：CrystalNN 或等价局域环境统计。
- [ ] 可信等级：A 近训练域、B 边界外推、C 高风险探索。
- [ ] DFT/MLIP 复核分层：高分高可信、高分低可信、边界、失败、baseline 分歧。

**Gate**

- [ ] A/B/C 阈值不能纯拍脑袋，至少由距离分位数或误差趋势支持。
- [ ] top-k 表中必须带 confidence class 和 recommended validation action。

---

## P9 图表、主稿与 SI

**目标**：形成 Digital Discovery 论文主稿、图表和补充材料。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 写 Introduction、Methods、Results、Discussion 初稿 | `academic-paper` | `manuscript/main_draft.md` |
| Agent B | 生成 Figure 1-6、Table 1-4 和 SI tables | `project-flow-guardrails`, `academic-paper` | `figures/`, `tables/` |
| Agent C | 逐图逐表审 claims、caption、统计来源 | `academic-paper-reviewer`, `verification-before-completion` | `docs/figure_claim_audit.md` |

**TODO**

- [ ] Figure 1：workflow overview。
- [ ] Figure 2：literature evidence schema + label rules。
- [ ] Figure 3：candidate generation funnel。
- [ ] Figure 4：CHGNet/relaxation/confidence diagnostics。
- [ ] Figure 5：primary endpoint vs baselines。
- [ ] Figure 6：ablation + negative controls。
- [ ] Table 1：dataset summary。
- [ ] Table 2：label/evidence rules。
- [ ] Table 3：baseline/evaluation protocol。
- [ ] Table 4：screened candidates with confidence class。
- [ ] SI：schema、search strings、prompt templates、annotation protocol、license matrix、repro commands。

**Gate**

- [ ] 所有图表由脚本生成。
- [ ] 图题和 caption 不出现 confirmed/discovered/synthesized。
- [ ] 主稿 Discussion 明确无湿实验边界。

---

## P10 投稿包、复现包与合规声明

**目标**：达到 Digital Discovery 可审稿和可发布的 data/code/reproducibility 要求。

| Agent | 并行任务 | 调用 skills | 交付物 |
|---|---|---|---|
| Agent A | 整理 Data Availability、Code Availability、AI Usage、Author Contributions | `academic-paper` | `manuscript/statements.md` |
| Agent B | 实现 `reproduce_all.py --no-large-run` 和环境文件 | `senior-backend`, `verification-before-completion` | `scripts/reproduce_all.py`, `environment.yml` |
| Agent C | 审 license、受限数据、匿名包、Zenodo/GitHub release checklist | `security-scanner`, `academic-paper-reviewer` | `docs/submission_release_checklist.md` |

**TODO**

- [ ] 新增 `environment.yml` 或 `requirements.txt`。
- [ ] 新增 `CITATION.cff`。
- [ ] 新增 `CHANGELOG.md`。
- [ ] 新增 `scripts/reproduce_all.py --no-large-run`。
- [ ] 记录 checksum：curated data、candidate manifest、results、figures。
- [ ] Data Availability Statement：说明第三方数据限制和再分发策略。
- [ ] AI Usage Statement：说明 LLM/Agent 用途、模型标识、日期、人审流程。
- [ ] 准备匿名审稿包；接收前 GitHub release + Zenodo DOI。

**Gate**

- [ ] 审稿人能用最小命令复现核心表格和诊断图。
- [ ] 不发布受限 PDF/CIF。
- [ ] AI 不能列作者，作者对 AI 生成内容负责。

---

## 当前立即优先级

| 优先级 | 任务 | 原因 |
---|---|---|
| P0 | 完成 P4 short relaxation runner 和 3-structure smoke | 当前 M5 只到 single-point，发表级计算链路还差 relaxation sanity check |
| P0 | 扩充 P1-P3 gold literature 到 30-50 篇 | 没有 gold labels 就无法做 primary endpoint |
| P0 | 固定 P6 evaluation split 与 baselines | Digital Discovery 审稿会重点看是否同池同指标公平比较 |
| P1 | 1000 pilot | 只有 100 structures 更像 proof-of-work，1000 pilot 更能支撑 workflow |
| P1 | 图表脚本和 reproducibility package | 这是 Digital Discovery 的硬门槛 |

## 当前禁止事项

- [ ] 禁止直接跑 10000。
- [ ] 禁止先写“发现新 HEO 催化剂”的摘要。
- [ ] 禁止只报 CHGNet-only 结果。
- [ ] 禁止删除失败样本来提高指标。
- [ ] 禁止把 copyrighted PDF 放进公开仓库。
- [ ] 禁止把 current top candidates 写成 experimentally validated。

