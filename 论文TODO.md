# Digital Discovery 论文 TODO（Team Review 优化版）

> 目标期刊：Digital Discovery  
> 工作代号：C+ 方案  
> 推荐中文题目：文献实验证据约束的高熵氧化物可合成性数据集与机器学习筛选工作流  
> 推荐英文题目：A literature-evidence-informed machine-learning workflow for synthesizable high-entropy oxide discovery  
> 研究边界：本阶段只使用公开结构数据库、公开文献、可复现计算和少量高保真计算复核；不声称已完成新湿实验闭环。

## 0. Team Review 结论

- [ ] Digital Discovery 编辑角色结论：开放数据、代码、复现命令和数据审稿人可运行性不是收尾项，而是投稿硬门槛。
- [ ] 方法学审稿人结论：必须先定义 primary endpoint、标签边界、纳入排除协议、人工一致性指标，否则模型评价会散。
- [ ] CHGNet/计算材料角色结论：不能把 CHGNet 绝对能量当作跨组成稳定性；必须加入相对稳定性参照、可信域和小规模 DFT/MLIP 复核。
- [ ] 论文架构师结论：主线必须从“扫 10000 个结构”改为“证据约束的可审计发现工作流”，第一阶段范围要收缩到 1 个或最多 2 个结构原型。

## 1. 可发表主张

- [ ] 一句话主张：本文提出一个文献实验报道驱动、可审计、可复现的 HEO 可合成性发现工作流，将成功/失败文献证据、公开氧化物结构先验、虚拟无序结构生成、CHGNet/MLIP 扫描和可信域校准整合为 candidate prioritization pipeline。
- [ ] 明确不是：不是单纯“用 CHGNet 筛 10000 个材料”，不是泛材料数据库聚合，也不是没有验证的黑箱排行榜。
- [ ] 明确是：一个面向 HEO 的 literature-evidence-informed synthesizability workflow，用公开证据约束模型外推，用失败样本降低候选空间噪声。
- [ ] 与已有工作的差异：已有 HEO/HEA informatics 多关注组成-性能或稳定性，本工作强调文献证据链、失败样本、无序结构生成协议、CHGNet 可信域校准和可复现 top-k 评估。
- [ ] Digital Discovery 叙事：HEO 是示范场景，真正贡献是 chemistry/materials anchored 的 advanced data workflow，可迁移到其他多组元材料体系。

## 2. 研究边界与验证层级

- [ ] 本阶段不做新湿实验，不写成“实验闭环发现”。
- [ ] 主验证：文献回溯验证和 held-out 文献验证，证明推荐候选更容易命中已报道 single-phase/metastable HEO。
- [ ] 泛化验证：时间外推 split、composition-family 外推 split、结构原型外推 split。
- [ ] 高保真 sanity check：对分层抽样候选做少量 DFT 单点或小规模弛豫，或用另一种 MLIP/M3GNet/MACE 做交叉复核。
- [ ] 负证据验证：失败样本、多相样本、规则边界样本和 CHGNet 失败样本必须进入误差分析。
- [ ] 禁止过度主张：如果没有新实验，只能说 predicted/prioritized candidates，不说 experimentally discovered new catalysts。

## 3. Primary Endpoint 与评价指标

- [ ] Primary endpoint：在 held-out 文献/时间切分/组成族外推验证中，C+ 工作流对可合成 `single-phase` 或 `metastable` HEO 的 top-k enrichment / precision@k 显著优于规则、组成模型、MP 相似度检索和 CHGNet-only baseline。
- [ ] 推荐主指标：`precision@20`、`precision@50`、`enrichment factor@k`、`recall@k`。
- [ ] 次指标 1：文献抽取字段级准确率，包括 formula、phase_outcome、synthesis_condition、evidence grounding。
- [ ] 次指标 2：phase/synthesis 标签预测指标，包括 AUROC、AUPRC、macro-F1、calibration error。
- [ ] 次指标 3：CHGNet/DFT 或 CHGNet/MLIP 复核一致性，包括 rank correlation、energy-error vs distance calibration。
- [ ] 次指标 4：失败样本识别能力，包括 failed/multi-phase precision、OOD 高风险候选占比下降。
- [ ] 统计要求：多随机种子、bootstrap 置信区间、top-k 指标显著性检验。

## 4. Digital Discovery 投稿硬约束

- [ ] 对齐 scope：machine learning、AI、screening、databases、advanced data workflows、data provenance、reproducible discovery，且锚定 chemistry/materials 问题。
- [ ] 评审阶段提供匿名或受控访问的代码、数据、模型输出和最小复现命令。
- [ ] 接收前准备 GitHub release + Zenodo DOI 或等价长期仓库 DOI。
- [ ] 提供 data reviewer checklist：环境安装、数据下载、训练/评估、候选筛选、主图复现。
- [ ] Data Availability Statement 必须列出数据仓库、DOI/URL、访问限制和第三方数据再分发策略。
- [ ] AI usage 必须披露 LLM/Agent 在文献抽取、代码草拟、语言润色中的用途、模型标识、日期和人工审核方式。
- [ ] 参考依据：Digital Discovery scope、author guidelines、RSC data sharing policy。

## 5. 第一阶段范围收缩

- [ ] 第一投稿故事优先只做 rocksalt HEO；若数据不足，再扩展到 fluorite。
- [ ] 暂不同时铺开 perovskite、spinel、layered oxide，避免标签规则、位点规则和候选空间失控。
- [ ] 每个结构原型必须定义阳离子子晶格：rocksalt 单阳离子位点；fluorite 阳离子位点；spinel/perovskite 仅作为第二阶段。
- [ ] 高熵约束按混合子晶格计算 `S_config`，不能只按总体阳离子元素数计算。
- [ ] 先完成 30-50 篇金标准文献和 1000 个结构 dry run，再决定是否扩展到 10000。

## 6. 文献检索与纳入排除协议

- [ ] 检索式：`high-entropy oxide`、`entropy-stabilized oxide`、`multicomponent oxide`、`rocksalt high entropy oxide`、`fluorite high entropy oxide`、`synthesizability`、`phase formation`。
- [ ] 数据源：Web of Science、Scopus、Crossref、Google Scholar、publisher pages；记录检索日期和检索式。
- [ ] 纳入标准：含实验合成证据；含氧化物；含至少 5 种主要阳离子或满足配置熵定义；给出 phase/structure 表征。
- [ ] 排除标准：综述无新增样本；理论预测无实验合成；低浓度掺杂氧化物；非氧化物；只作为载体混合物且无明确晶体相。
- [ ] 同一材料多篇报道处理：保留独立合成条件和独立表征记录，用 `duplicate_group_id` 连接，不直接合并为单条。
- [ ] preprint 与正式发表版本建立映射，优先使用正式发表版本。
- [ ] 每条记录必须绑定 DOI/URL、页码、图表编号或短证据片段。

## 7. HEO 文献证据库 Schema

- [ ] 文献基础字段：`paper_id`、`doi`、`title`、`authors`、`journal`、`year`、`url`、`open_access_status`、`license`、`citation_text`。
- [ ] 材料字段：`material_id`、`reported_formula`、`normalized_formula`、`cation_site_elements`、`anion`、`num_cation_elements`、`composition_vector`、`structure_type`、`prototype`。
- [ ] 制备字段：`synthesis_method`、`precursors`、`calcination_temperature`、`calcination_time`、`sintering_temperature`、`sintering_time`、`atmosphere`、`cooling_rate`、`post_treatment`。
- [ ] 表征字段：`xrd_available`、`xrd_phase_assignment`、`rietveld_refinement_flag`、`eds_mapping_available`、`xps_available`、`raman_available`、`evidence_strength_score`。
- [ ] 标签字段拆分为三层：`phase_outcome`、`synthesis_success`、`stability_context`，避免单一 `phase_label` 承担过多含义。
- [ ] 证据溯源字段：`source_section`、`source_table`、`source_figure`、`page_number`、`quoted_text_short`、`evidence_id`、`human_verified`、`verification_notes`。
- [ ] Agent 字段：`llm_model`、`prompt_template_id`、`extraction_date`、`confidence`、`needs_human_review`、`raw_output_hash`。

## 8. 标签判定规则

- [ ] `phase_outcome = single_phase`：XRD/Rietveld 或作者明确单相声明，且无明显 secondary phases；EDS mapping 只能支持元素均匀性，不能单独证明单相。
- [ ] `phase_outcome = multi_phase`：XRD、Rietveld、TEM/SAED 或作者文字显示 impurity phase、secondary phase、phase separation。
- [ ] `phase_outcome = unknown`：只有配方或性能，无足够 phase evidence。
- [ ] `synthesis_success = success`：作者明确获得目标 HEO 相，或表征证据支持目标主相。
- [ ] `synthesis_success = failed`：作者明确未形成目标相，或表征显示目标相失败、严重偏析、杂相主导。
- [ ] `stability_context = metastable`：作者声明亚稳、需快速淬火/非平衡工艺，或相在特定条件下才保持；可与 `single_phase` 同时成立。
- [ ] 冲突处理：Rietveld/XRD 证据优先于摘要或结论中的笼统声明；原始表征优先于作者推测；不能判定时标为 `unknown`。
- [ ] 每条标签必须保留 `evidence_strength_score` 和 `adjudication_notes`。

## 9. Evidence Strength 与人工校验

- [ ] 证据等级 0：无可定位证据，仅模型推断，不进入 curated 层。
- [ ] 证据等级 1：作者文字声明，但无 XRD/表征图表。
- [ ] 证据等级 2：有 XRD 或等价 phase evidence，但无 refinement。
- [ ] 证据等级 3：XRD + Rietveld 或 XRD + 多种互补表征。
- [ ] 证据等级 4：XRD/Rietveld + 元素均匀性 + 反应前后/稳定性证据。
- [ ] 建立 30-50 篇金标准文献集，每类结构、每类标签至少有最小样本数。
- [ ] 至少 20%-30% 记录双人独立标注；高风险字段 100% 双人复核。
- [ ] 分歧仲裁：第三人/adjudicator 依据预定义规则裁决，并记录裁决原因。
- [ ] 报告 inter-annotator agreement：Cohen's kappa、Krippendorff's alpha 或 Gwet's AC1。
- [ ] 报告 Agent 抽取质量：字段级 precision/recall、evidence grounding accuracy、hallucination rate、formula normalization accuracy。

## 10. AI Agent 文献抽取流程

- [ ] DOI 查询和元数据补全。
- [ ] PDF 入库或人工上传，记录版权/开放状态；不发布版权受限 PDF。
- [ ] PDF 转文本、表格抽取、图注抽取、章节切分。
- [ ] Prompt 模板版本化，输出 JSONL，每行一条材料-实验-性能记录。
- [ ] 字段缺失必须为 `null`，不得由模型补编。
- [ ] 每条记录绑定 `evidence_id`、页码、图表编号和短证据片段。
- [ ] 保存可审计日志：prompt template、模型名称/版本、调用日期、输入文档 hash、原始输出 hash、人工审核记录。
- [ ] 对不可公开 PDF，只发布 DOI、元数据、短证据片段、字段值和 hash，不发布全文或长段落。
- [ ] 建立错误样本集：公式抽错、单位抽错、phase label 错、证据不支持字段、综述误入。

## 11. 第三方数据源合规与发布决策树

- [ ] Materials Project：确认 API 条款、引用要求、批量访问限制；优先发布 material IDs、query scripts、derived descriptors、checksums。
- [ ] OQMD：确认许可、引用、批量下载限制；若再分发不清晰，只发布 IDs、查询参数和派生特征。
- [ ] AFLOW：确认 REST API 规范、引用格式和再发布限制；按许可决定是否发布 CIF。
- [ ] 文献 PDF：不发布版权受限全文，只发布 DOI、URL、元数据、短证据片段和结构化字段。
- [ ] 每行数据增加：`source`、`source_id`、`access_date`、`license`、`citation`、`redistribution_flag`、`derived_only_flag`。
- [ ] 如果原始结构不能再分发，降级方案为：发布 material IDs + 拉取脚本 + 标准化脚本 + 派生描述符 + hash，不发布原始 CIF。
- [ ] 建立 `data_source_compliance.md`，记录每个数据源的访问日期、API 参数、许可和再分发策略。

## 12. 结构数据库处理

- [ ] 筛选规则：必含 O，排除非晶、分子晶体、异常占位、缺失晶胞参数结构。
- [ ] 拉取字段：`source`、`source_material_id`、`formula_pretty`、`composition`、`elements`、`structure_cif_or_id`、`lattice`、`space_group`、`energy_above_hull`、`formation_energy_per_atom`、`source_url`、`citation`。
- [ ] 保留 `raw`、`processed`、`curated` 三层目录语义；raw 层可为外部 ID 和 hash，不必包含受限结构文件。
- [ ] 每次抓取记录 API 参数、日期、代码 commit/hash。
- [ ] 统一结构格式为 pymatgen JSON + 可选 CIF。
- [ ] 源内按 `source + source_material_id` 去重。
- [ ] 跨库按 normalized composition + StructureMatcher 去重，保留重复来源映射。
- [ ] 标记与 CHGNet 训练域可能重叠的材料，作为可信域和泄漏控制字段。

## 13. 虚拟 HEO 结构生成协议

- [ ] 第一阶段只生成 rocksalt；备选扩展为 fluorite。
- [ ] 明确母相原型、子晶格、位点占位、氧空位规则和电中性规则。
- [ ] 高熵约束：目标混合子晶格阳离子种类数 >= 5，或 `S_config >= 1.5R`。
- [ ] 单元素摩尔分数限制在 5%-35%，并保留非等摩尔设计。
- [ ] 枚举常见氧化态并求解电中性；无法电中性时允许少量氧空位/混合价态并显式标记。
- [ ] 使用 Shannon ionic radius、半径失配、配位数相容性做 hard/soft filtering。
- [ ] 每个组成生成 `n=3-5` 个随机/SQS 构型；记录随机种子、SQS correlation error、超胞大小和位点映射。
- [ ] 控制超胞规模在 40-160 atoms；dry run 后根据吞吐调整。
- [ ] 不混合比较不同物理假设的构型；同一组成先汇总均值、标准差、最小值/中位值后再排序。

## 14. CHGNet 扫描与相对稳定性

- [ ] 先执行 CHGNet 快速单点预测，筛除原子过近、体积异常、明显失败结构。
- [ ] 结构弛豫只对 dry run 后可承受的 top fraction 执行，不预设 top 20%-30%。
- [ ] 记录初始能量、弛豫后能量、能量下降量、最大力、平均力、应力、体积变化率。
- [ ] 记录失败类型：弛豫失败、结构坍塌、原子过近、晶格畸变过大、局域环境异常。
- [ ] 不用跨组成 CHGNet absolute energy 直接排序。
- [ ] 相对稳定性参照 1：同一组成不同无序构型的能量均值/方差/最小值。
- [ ] 相对稳定性参照 2：相对母相原型或近邻原型的能量差。
- [ ] 相对稳定性参照 3：与已知氧化物分解产物、MP hull proxy 或相似组成稳定相的距离。
- [ ] 计算结构保持度：RDF、配位数、局域环境、空间群/原型保持。
- [ ] 最终评分由可合成性模型、规则过滤、相对稳定性、结构保持度、可信域等级共同决定。

## 15. 可信域校准与 DFT/MLIP 复核

- [ ] 组成距离：Magpie/matminer descriptors、element embedding、氧化态/半径统计距离。
- [ ] 结构距离：StructureMatcher、空间群、体积/原子、配位数、原型距离。
- [ ] 局域环境距离：CrystalNN local environment statistics、SOAP 或等价 fingerprint。
- [ ] 定义 A/B/C 可信等级：A 为训练域近邻且结构合理；B 为边界外推需复核；C 为高风险探索候选。
- [ ] A/B/C 阈值尽量由 DFT/MLIP 误差分位数或保序校准支持，避免纯人工阈值。
- [ ] DFT/MLIP 复核采用分层抽样：高分高可信、高分低可信、边界样本、CHGNet 失败样本、baseline 分歧样本。
- [ ] 预先固定 DFT 复核设置：泛函、U 值策略、磁性初始化、超胞大小、单点/小弛豫策略。
- [ ] 输出 CHGNet error vs distance calibration curve 和 rank correlation。

## 16. Baseline 与预注册评估协议

- [ ] 所有模型使用同一候选池、同一 split、同一指标、同一计算预算记录。
- [ ] Required baseline 0：随机采样 + 规则过滤。
- [ ] Required baseline 1：氧化态/电中性/半径规则打分。
- [ ] Required baseline 2：Magpie/matminer + Random Forest 或 XGBoost。
- [ ] Required baseline 3：CHGNet-only 排序，不使用文献证据和可信域校准。
- [ ] Required baseline 4：MP/OQMD/AFLOW 相似度检索排序。
- [ ] Optional baseline：M3GNet、MACE、ALIGNN、DFT 小样本复核。
- [ ] 报告均值、标准差、置信区间、计算成本、失败率、OOD 分层表现。
- [ ] 明确 baseline 比较目标：top-k 文献命中、single-phase/metastable 标签预测、失败率降低、DFT/MLIP 排名一致性。

## 17. 消融实验与泄漏控制

- [ ] 消融 1：去掉文献失败样本，看 precision@k 和失败候选比例变化。
- [ ] 消融 2：去掉氧化态/电中性/半径过滤，看无效结构和 CHGNet 失败率。
- [ ] 消融 3：去掉无序构型重复采样，看排序稳定性变化。
- [ ] 消融 4：去掉可信域校准，看 top-k 高风险外推样本比例。
- [ ] 消融 5：只用 CHGNet energy，不用结构保持度和相对稳定性。
- [ ] 消融 6：只用组成特征，不用结构弛豫。
- [ ] 负对照：随机标签测试、打乱文献年份测试、综述误入测试。
- [ ] 泄漏控制：按 DOI/year 时间切分；按 composition family group split；StructureMatcher 去重；标记 MP/OQMD/AFLOW 与候选/CHGNet 训练域重叠。
- [ ] 每个 split 都报告 primary endpoint，不只报告随机划分。

## 18. A100 24h 执行计划

- [ ] Stage 0：环境与 IO benchmark，确认 CHGNet、pymatgen、ASE、GPU/CPU 调度正常。
- [ ] Stage 1：100 structures dry run，测量 `single-point structures/hour`、`relax steps/hour`、失败率、平均内存占用。
- [ ] Stage 2：1000 structures pilot，完成单点预测、少量弛豫、失败日志、评分表和吞吐估计。
- [ ] Stage 3：根据 pilot 决定是否扩大到 10000；若弛豫吞吐不足，只对 top 5%-10% 或最多 300-500 个候选弛豫。
- [ ] Stage 4：计算可信域距离、baseline 排名、核心消融子集。
- [ ] Stage 5：输出 top-k 候选、失败样本、可信等级、DFT/MLIP 复核列表。
- [ ] 不做大规模重训；若需要校准，只做轻量校准、ensemble 或最后层/温度校准。
- [ ] 每次运行保存配置、随机种子、日志、失败结构、硬件信息和 wall time。

## 19. 图表清单

- [ ] Figure 1：整体工作流与 primary endpoint：literature evidence -> candidate generation -> CHGNet/MLIP -> confidence calibration -> top-k evaluation。
- [ ] Figure 2：文献证据库 schema、标签体系、人工校验和 evidence strength。
- [ ] Figure 3：候选空间与过滤漏斗：元素池、氧化态、电中性、半径、原型、无序构型。
- [ ] Figure 4：CHGNet 扫描、相对稳定性、可信域校准和 DFT/MLIP 小样本对照。
- [ ] Figure 5：主终点结果：C+ vs baselines 的 precision@k、enrichment factor、外推 split。
- [ ] Figure 6：消融实验：失败样本、规则过滤、可信域、CHGNet-only 的贡献。
- [ ] Figure 7：top-k 候选和失败案例的化学解释。
- [ ] Table 1：数据集摘要：样本数、来源、标签、缺失率、许可、DOI/URL。
- [ ] Table 2：标签判定规则和 evidence strength 锚点。
- [ ] Table 3：baseline 和评估协议。
- [ ] Table 4：推荐候选清单：组成、原型、相对稳定性、可信等级、复核建议。
- [ ] SI：完整 schema、检索式、prompt 模板、人工校验规范、数据许可矩阵、复现命令。

## 20. 论文结构

- [ ] Title：突出 `literature-evidence-informed`、`machine-learning workflow`、`synthesizable high-entropy oxides`。
- [ ] Abstract：问题、证据库、工作流、primary endpoint、验证、开放资源。
- [ ] Introduction：HEO 可合成性瓶颈、失败样本缺失、无序结构外推风险、数字发现工作流机会。
- [ ] Workflow overview：端到端框架和主终点，不先堆算法。
- [ ] Literature evidence database：检索协议、schema、标签规则、人工校验。
- [ ] Candidate generation：原型选择、子晶格、无序构型、电中性和规则过滤。
- [ ] Screening and calibration：CHGNet、相对稳定性、可信域、DFT/MLIP 复核。
- [ ] Results：数据质量、主终点、baseline、消融、top-k 候选和失败案例。
- [ ] Discussion：工作流贡献、没有湿实验的边界、可迁移性、局限性。
- [ ] Data/code availability and conclusions：开放资源、复现入口、下一步实验验证计划。

## 21. 数据与代码开放

- [ ] GitHub 仓库结构：`data/raw_metadata/`、`data/processed/`、`data/curated/`、`schema/`、`scripts/`、`docs/`、`notebooks/`、`models/`、`LICENSE`、`README.md`、`CITATION.cff`、`CHANGELOG.md`。
- [ ] 提供最小复现命令：`prepare_data`、`train_baselines`、`screen_candidates`、`evaluate_primary_endpoint`、`reproduce_figures`。
- [ ] 提供 `environment.yml`、`requirements.txt` 或 `Dockerfile`，记录 CUDA/CHGNet/pymatgen/ASE 版本。
- [ ] 提供数据版本号、checksum、随机种子、硬件说明和运行时间。
- [ ] 评审阶段提供匿名仓库或受控访问包。
- [ ] 接收前 GitHub release + Zenodo DOI。
- [ ] 如果第三方数据不能再分发，发布 IDs、拉取脚本、派生特征、hash 和复现说明。
- [ ] 所有主图和关键表格必须由脚本自动生成。

## 22. 声明与合规段落

- [ ] Data Availability Statement：列出数据、代码、模型输出、候选库、特征矩阵、第三方数据访问限制。
- [ ] Code Availability Statement：列出训练脚本、推理脚本、绘图脚本、环境文件和模型权重/输出。
- [ ] AI Usage Statement：披露 AI 工具用于文献抽取、代码草拟、语言润色；说明人工审核、模型标识、日期和责任归属。
- [ ] Conflict of Interest Statement。
- [ ] Funding Statement。
- [ ] Author Contributions，建议使用 CRediT。
- [ ] Ethics/Safety Statement：说明不涉及人体数据；候选生成排除危险/受限/强放射性元素。
- [ ] Cover letter：强调 Digital Discovery 读者价值、开放数据代码、可复现性和 data-first workflow。

## 23. 第一阶段里程碑

- [ ] M1：确定 primary endpoint、标签三层结构和 Digital Discovery narrative。
- [ ] M2：完成 HEO 文献检索式、纳入排除协议和 schema v0.1。
- [ ] M3：完成 30-50 篇金标准文献与人工一致性评估。
- [ ] M4：完成 MP/OQMD/AFLOW 合规矩阵和小样本结构先验拉取。
- [ ] M5：完成 rocksalt HEO 100 structures dry run 与吞吐 benchmark。
- [ ] M6：完成 1000 structures pilot、CHGNet 单点/小弛豫和失败日志。
- [ ] M7：完成 required baselines 和 primary endpoint 评估。
- [ ] M8：完成可信域校准设计和 DFT/MLIP 分层复核列表。
- [ ] M9：完成 Figure 1-3、Table 1-3 初稿。
- [ ] M10：根据 pilot 决定是否扩展到 10000 候选。

## 24. 当前优先级

- [ ] P0：先写 primary endpoint 和标签规则，不先写大规模爬取脚本。
- [ ] P0：第一阶段只做 rocksalt；数据不足再加 fluorite。
- [ ] P0：先完成 30-50 篇人工金标准，不直接大规模 Agent 抽取。
- [ ] P0：先跑 100 structures benchmark，再跑 1000 pilot，不直接跑 10000。
- [ ] P0：baseline 先做 required 五类，不被 optional 模型拖慢。
- [ ] P1：补可信域距离、CHGNet 相对稳定性和 DFT/MLIP 复核协议。
- [ ] P1：搭 GitHub/Zenodo 复现框架和数据许可矩阵。
- [ ] P1：同步写 Introduction/Workflow overview 草稿，用论文主线反向约束数据工程。
- [ ] P2：扩展更多结构原型、更多 MLIP、更多候选规模。

## 25. 参考依据

- [ ] Digital Discovery scope：https://www.rsc.org/publishing/journals/digital-discovery
- [ ] Digital Discovery author guidelines：https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/digital-discovery
- [ ] RSC data sharing policy：https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/data-sharing
- [ ] CHGNet documentation：https://chgnet.lbl.gov/
- [ ] Materials Project API documentation：https://docs.materialsproject.org/downloading-data/using-the-api
