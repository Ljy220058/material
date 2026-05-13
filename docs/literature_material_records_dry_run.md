# DRY-01 到 DRY-05 文献 material records v0.1

日期：2026-05-12  
用途：把首批 5 篇 rocksalt HEO 文献从“论文候选”拆成可标注的材料记录。  
状态说明：本表为 `processed` 层草案，尚未完成双人复核；带 `needs_pdf_review=true` 的记录不得进入 curated 层。

## 1. 记录表

| record_id | paper_id | material_id | condition_id | reported_formula | prototype | synthesis / condition | evidence anchor | phase_outcome | synthesis_success | stability_context | evidence_strength | needs_pdf_review | status |
|---|---|---|---|---|---|---|---|---|---|---|---:|---|---|
| REC-DRY-01A | DRY-01 | E1 | C-highT | `Mg0.2Co0.2Ni0.2Cu0.2Zn0.2O` | rocksalt | E1 pellet equilibrated at high temperature in air and quenched; full conversion reported between 850-900 C, high-temperature state has no extra peaks. | Nature HTML: Fig. 1 XRD phase evolution; text states full conversion to single-phase rocksalt between 850-900 C and no additional peaks; methods describe XRD monitoring. | single_phase | success | metastable | 4 | false | curated_candidate_after_second_review |
| REC-DRY-01B | DRY-01 | E1 | C-lowT-return | `Mg0.2Co0.2Ni0.2Cu0.2Zn0.2O` | rocksalt + secondary phases | Same E1 after low-temperature anneal / thermal excursion; reversible single-phase to multiphase to single-phase behavior reported. | Nature HTML: Fig. 1 thermal excursion; text describes transformation from single phase to multiphase and back. | multi_phase | success | metastable | 4 | false | curated_candidate_after_second_review |
| REC-DRY-02A | DRY-02 | HEOx-LiNaK | C-air-quench-1000C | `(MgCoNiCuZn)1-x-yGayAxO`, A = Li/Na/K | rocksalt | Solid-state synthesis; air-quench from 1000 C; multiple alkali/Ga substituted compositions. | RSC article/PDF states Li/Ga and Na series are single-phase rock salt; SI contains Fig. S1 and Fig. S2a-c powder XRD/lattice-parameter evidence. Independent peak-level review still needed. | single_phase | success | stable_reported | 2 | true | processed_only_until_SI_checked |
| REC-DRY-03A | DRY-03 | TM-HEO-route-test | C-route-dependent | `(Co,Cu,Mg,Ni,Zn)O` and `(Co,Mg,Ni,Zn)O` | rocksalt | Nanocrystalline synthesis route comparison: NSP/FSP/RCP; route and heat treatment affect single-phase formation. | Public abstract/metadata confirms 4- and 5-cation systems can be stabilised into single rocksalt directly only by NSP; FSP/RCP require thermal treatment. Full PDF needed for route-specific XRD evidence. | unknown | unclear | metastable | 1 | true | processed_only_until_pdf_checked |
| REC-DRY-04A | DRY-04 | TM-HEO | C-as-prepared | `(Co0.2Cu0.2Mg0.2Ni0.2Zn0.2)O` | rocksalt | As-prepared TM-HEO, used as Li-cell active material without further heat treatment. | Nature HTML: Results say phase purity and rock-salt structure were examined by powder XRD followed by Rietveld refinement; SI has refinement details. | single_phase | success | metastable | 3 | false | curated_candidate_after_second_review |
| REC-DRY-04B | DRY-04 | TM-MEO-minus-Mg-or-Ni | C-four-cation-controls | Four-cation medium-entropy controls without Mg or Ni | rocksalt | Attempted rocksalt-target four-cation MEO controls; paper reports they could not be stabilized as single-phase compounds even at higher temperatures. | Nature HTML: Results section states TM-MEO(-Mg) and TM-MEO(-Ni) could not be stabilized as single-phase compounds. | multi_phase | failed | not_discussed | 3 | false | useful_negative_control_after_policy_decision |
| REC-DRY-05A | DRY-05 | FeO-HEO | C-bottom-up | `(Mg,Mn,Fe,Co,Ni)O` | rocksalt | Bottom-up synthesis of Mn/Fe-containing HEO; designed to stabilize divalent Mn and Fe in rocksalt HEO. | OSTI PDF / Science Advances: abstract and results state single-phase rocksalt structure; Fig. 2 includes XRD and NPD Rietveld profiles; STEM-EDS and EXAFS support random/homogeneous cation occupancy. | single_phase | success | stable_reported | 4 | false | curated_candidate_after_second_review |

## 2. 逐篇标注说明

### DRY-01 Rost 2015

这是第一批必须保留的核心样本，因为它同时提供：

- 高温单相 rocksalt 正样本。
- 低温/热史诱导的多相边界样本。
- XRD、EXAFS、STEM-EDS 多重证据。
- 明确的 entropy-stabilized / metastable 语境。

标注策略：同一论文至少拆成 `REC-DRY-01A` 和 `REC-DRY-01B`。不要把“E1”简单标成永久 single-phase；它是条件依赖的相行为。

### DRY-02 Bérardan 2016

这是功能化 rocksalt HEO 样本，适合测试 schema 是否能处理掺杂、氧空位和性能字段。

当前状态：RSC 正文/PDF 能确认 single-phase rock-salt 结论，并指向 SI 的 Fig. S1 与 Fig. S2a-c。由于还没有逐图人工判断弱杂峰/检测限，仍保留 `needs_pdf_review=true`，暂不进 curated。

### DRY-03 Sarkar 2017

这是合成路线压力测试样本。它不是最适合直接进 curated 的第一条记录，因为路线、温度和相结构要逐条件拆分。

当前处理：第二审稿人认为仅凭摘要/metadata 不足以标为 `single_phase/success`。已降级为 `phase_outcome=unknown`、`synthesis_success=unclear`、`evidence_strength=1`。等 PDF 确认后拆成 NSP/FSP/RCP 多条记录。

### DRY-04 Sarkar 2018

这是应用论文，但非常适合 dry run，因为 HTML 明确给出 as-prepared TM-HEO 的 XRD + Rietveld 相纯度证据，并且还包含 4-cation 失败/对照样本。

标注策略：至少拆出一个正样本 `REC-DRY-04A` 和一个负样本/失败样本 `REC-DRY-04B`。`REC-DRY-04B` 的 `prototype` 保持 schema 合规的 `rocksalt`；失败由 `phase_outcome=multi_phase` 和 `synthesis_success=failed` 表达，目标结构信息写入 condition/evidence notes。

### DRY-05 Pu 2023

这是新的 rocksalt HEO 扩展样本，重要性在于它跳出经典 Mg-Co-Ni-Cu-Zn 组合，引入 Mn/Fe。

OSTI 可访问 PDF 中能定位到：

- 摘要/引言声明 `(Mg,Mn,Fe,Co,Ni)O` 为 single-phase rocksalt。
- Fig. 2D 为 XRD refined structure。
- Fig. 2E 为 NPD Rietveld refinement。
- Fig. 3/4 为 EXAFS 与 STEM-EDS 相关证据。

该记录适合做高证据强度正样本。

## 3. 本轮暴露出的 schema 修改需求

- 已新增 `condition_id` 和 `condition_notes`，因为同一论文/配方可因温度、气氛、热史或路线不同而得到不同相标签。
- `phase_outcome` 仍应保持简单枚举：`single_phase`、`multi_phase`、`unknown`。条件依赖信息不要写进枚举，而应写进 `condition_notes`。
- `synthesis_success` 也保持 `success`、`failed`、`unclear`。同一配方不同条件下成功/失败时拆多条 record。

## 4. 下一步人工动作

1. 对 `REC-DRY-01A/B`、`REC-DRY-04A/B`、`REC-DRY-05A` 做第二人复核。
2. 下载或打开 DRY-03 的 PDF，补足 XRD 图号、表号、具体路线条件，再决定是否恢复 `single_phase/success`。
3. 对 DRY-02 的 SI Fig. S1/S2a-c 做逐图复核，确认是否可以去掉 `needs_pdf_review`。
4. 若复核通过，把 `curated_candidate_after_second_review` 记录迁移到 curated 层模板。
5. 对 `REC-DRY-04B` 这种负样本确认是否单独作为 failed record 进入模型训练，还是只用于规则测试。

## 5. 来源链接

- Rost 2015: https://doi.org/10.1038/ncomms9485
- Bérardan 2016: https://doi.org/10.1039/C6TA03249D
- Sarkar 2017: https://doi.org/10.1016/j.jeurceramsoc.2016.09.018
- Sarkar 2018: https://doi.org/10.1038/s41467-018-05774-5
- Pu 2023: https://doi.org/10.1126/sciadv.adi8809
