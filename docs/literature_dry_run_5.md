# Rocksalt HEO 文献人工标注 Dry Run v0.1

检索日期：2026-05-12  
目标：先用 5-10 篇 rocksalt HEO 文献测试 schema、标签规则和证据链是否可执行。  
规则：不编造页码/图号；公开 HTML 能定位到图/段落时记录；只看摘要或二级页面时标 `needs_pdf_review = true`。

## 1. 本轮 team 分工结果

- 经典起点线：找到 Rost 2015、Bérardan 2016、Sarkar 2017、Sarkar 2018。
- 负样本/边界线：找到 Dupuy 2023、Almishal 2025、Pu 2023。
- 质量审查线：确认缺 PDF/SI、缺图号页码、只凭摘要判断、证据冲突时必须标 `needs_pdf_review`。

## 2. 推荐首批 5 篇 dry run 主样本

| ID | 论文 | DOI/URL | 材料/体系 | 可见证据摘要 | 建议标签 | evidence strength | needs_pdf_review |
|---|---|---|---|---|---|---:|---|
| DRY-01 | Rost et al., *Entropy-stabilized oxides*, 2015 | https://doi.org/10.1038/ncomms9485 | `Mg0.2Co0.2Ni0.2Cu0.2Zn0.2O`, E1 | Nature HTML 显示 E1 在高温处理后由多相转为 single-phase rocksalt；Fig. 1 为 XRD phase evolution；Fig. 4/5 给出 EXAFS 与 STEM-EDS 均匀性证据。 | `phase_outcome=single_phase_by_condition`; `synthesis_success=success`; `stability_context=metastable` | 4 | false；入库页码仍建议 PDF 复核 |
| DRY-02 | Bérardan et al., *Room temperature lithium superionic conductivity in high entropy oxides*, 2016 | https://doi.org/10.1039/C6TA03249D | Li/Na/K substituted `(MgCoNiCuZn)O` 基体 | RSC 页面显示该类高熵氧化物被成功合成，围绕 rocksalt HEO 基体引入单价离子和氧空位；需要核对 XRD 图与具体配方。 | `phase_outcome=single_phase`; `synthesis_success=success`; `stability_context=metastable` | 2 | true；需定位 XRD/SI |
| DRY-03 | Sarkar et al., *Nanocrystalline multicomponent entropy stabilised transition metal oxides*, 2017 | https://doi.org/10.1016/j.jeurceramsoc.2016.09.018 | `(Co,Mg,Ni,Zn)O` 与 `(Co,Cu,Mg,Ni,Zn)O` | KIT/摘要页显示四/五阳离子体系可稳定为 single rocksalt，且比较 NSP/FSP/RCP 合成路线；需要逐路线确认条件与 XRD。 | `phase_outcome=single_phase_by_route`; `synthesis_success=success`; `stability_context=metastable` | 2 | true；需 PDF 核对路线-相标签 |
| DRY-04 | Sarkar et al., *High entropy oxides for reversible energy storage*, 2018 | https://doi.org/10.1038/s41467-018-05774-5 | `(Co0.2Cu0.2Mg0.2Ni0.2Zn0.2)O` TM-HEO | Nature HTML 显示 TM-HEO 的 rock-salt phase purity 由 powder XRD 和 Rietveld refinement 检查，SI 有 refinement 细节。 | `phase_outcome=single_phase`; `synthesis_success=success`; `stability_context=metastable` | 3 | false；SI 细节建议复核 |
| DRY-05 | Pu et al., *(Mg,Mn,Fe,Co,Ni)O: A rocksalt high-entropy oxide containing divalent Mn and Fe*, 2023 | https://doi.org/10.1126/sciadv.adi8809 | `(Mg,Mn,Fe,Co,Ni)O` | PMC/ORNL 页面显示作者合成 Mn/Fe-containing rocksalt HEO，并验证晶体结构、随机阳离子占位与 Fe/Mn 价态。 | `phase_outcome=single_phase`; `synthesis_success=success`; `stability_context=stable_reported` | 3 | true；需定位 XRD/SAED/XANES 图号 |

## 3. 边界/负证据候选

| ID | 论文 | DOI/URL | 材料/体系 | 可见证据摘要 | 建议标签 | evidence strength | needs_pdf_review |
|---|---|---|---|---|---|---:|---|
| BND-01 | Dupuy et al., *Nucleation and growth behavior of multicomponent secondary phases in entropy-stabilized oxides*, 2023 | https://doi.org/10.1557/s43578-022-00784-y | `(Co,Cu,Mg,Ni,Zn)O` ESO | Springer HTML 明确讨论 rocksalt ESO 形成 Cu-rich tenorite 与 Co-rich spinel secondary phases；XRD 确认热处理后多相状态。 | `phase_outcome=multi_phase_by_heat_treatment`; `synthesis_success=success`; `stability_context=metastable` | 4 | false |
| BND-02 | Almishal et al., *Thermodynamics-inspired high-entropy oxide synthesis*, 2025 | https://doi.org/10.1038/s41467-025-63567-z | Mn/Fe-containing rocksalt HEOs；`MgCoNiZnMnFeO` 等 | Nature HTML 显示空气中 Mn/Fe 体系形成 spinel + rocksalt mixture；Ar 条件下形成 single-phase rocksalt；过还原条件可能出现金属相。 | `phase_outcome=condition_dependent`; `synthesis_success=failed_in_air/success_in_Ar`; `stability_context=condition_controlled` | 4 | false；拆记录时需 SI 表 |

## 4. 合成路线/非等摩尔扩展候选

这些论文适合 dry run 第二批，不建议第一批 5 篇全塞进去。原因是它们通常需要 PDF/SI 核对路线、温度、XRD 图和配方表。

| ID | 论文 | DOI/URL | 材料/体系 | 可见证据摘要 | 建议标签 | evidence strength | needs_pdf_review |
|---|---|---|---|---|---|---:|---|
| EXT-01 | Gautam & Ahmad, *Low-temperature synthesis of five component single phase high entropy oxide*, 2021 | https://doi.org/10.1016/j.ceramint.2021.04.128 | `(Co0.2Cu0.2Mg0.2Ni0.2Zn0.2)O` | 出版商摘要显示 glycine + 金属硝酸盐 auto-combustion，在低温条件得到 phase-pure 五组分 HEO；元素 mapping 支持均匀性。 | `phase_outcome=single_phase`; `synthesis_success=success`; `stability_context=not_discussed` | 2-3 | true |
| EXT-02 | Sushil et al., *High entropy phase evolution and fine structure of five component oxide (Mg, Co, Ni, Cu, Zn)O by citrate gel method*, 2021 | https://doi.org/10.1016/j.matchemphys.2020.124014 | 等摩尔 `(Mg,Co,Ni,Cu,Zn)O` | 出版商摘要显示 230 C 后约 85% rocksalt HEO 且仍有 CuO/ZnO；高于 850 C 后为 phase-pure rocksalt；适合按温度拆记录。 | 230 C: `multi_phase`; >850 C: `single_phase`; `synthesis_success=condition_dependent` | 3 | true |
| EXT-03 | Jacobson et al., *Thin Film Growth Effects on Electrical Conductivity in Entropy Stabilized Oxides*, 2021 | https://doi.org/10.1016/j.jeurceramsoc.2020.12.021 | PLD thin film `(Mg0.2Co0.2Ni0.2Cu0.2Zn0.2)O` | NREL/出版商摘要显示 polycrystalline ESO thin films via PLD；XRD 确认 rock salt structure，XRF/EDX 支持阳离子分布。 | `phase_outcome=single_phase`; `synthesis_success=success`; `stability_context=metastable` | 3 | true |
| EXT-04 | Du et al., *Non-equimolar high-entropy oxides with superior electrochemical performance: an example of (Mg-Co-Ni-Cu-Zn)O rock-salt oxides*, 2025 | https://doi.org/10.1007/s10853-025-11922-2 | 非等摩尔 `(Mg,Co,Ni,Cu,Zn)O` 系列 | 元数据/摘要显示高温固相法制备非等摩尔 rock-salt-type HEO，1100 C 后形成 single-phase rock-salt structures，并有元素均匀分布证据。 | `phase_outcome=single_phase`; `synthesis_success=success`; `stability_context=unclear` | 2-3 | true |

## 5. 暂不纳入或只作为背景

| 论文/方向 | 原因 |
|---|---|
| 综述类 high-entropy ceramics / HEO review | 无新增实验样本，不进入 dry run 数据表。 |
| perovskite、spinel、layered HEO 催化论文 | 非第一阶段 rocksalt 范围。 |
| 只有催化性能但无明确 phase/XRD 证据的论文 | 证据链不足，先排除。 |

## 6. 第一轮人工标注动作

1. 先标 DRY-01 到 DRY-05，每篇至少抽 1 条 material record。
2. 对 Rost 2015 和 Almishal 2025 按条件拆记录：温度/气氛不同，`phase_outcome` 可不同。
3. BND-01 和 BND-02 用作标签压力测试，检查 `multi_phase_by_heat_treatment` 和 `failed_in_air/success_in_Ar` 是否需要扩展枚举。
4. 所有 `needs_pdf_review=true` 的论文不得进入 curated 层，只能进入 processed 层。
5. 标注后记录字段缺失、证据冲突、枚举不够用和是否需要修改 schema。

## 7. 当前发现的 schema 风险

- `phase_outcome` 目前只有 `single_phase/multi_phase/unknown`，但 Rost、Dupuy、Almishal 都需要按条件拆分。建议记录层面仍用三枚举，另加 `condition_id` 与 `condition_notes`。
- `stability_context` 的 `metastable` 与 `condition_controlled` 接近，但不是完全相同。第一轮先写入 notes，不急着扩枚举。
- `synthesis_success=failed` 对 Almishal 2025 的空气条件适用，但同一配方在 Ar 条件下为 success，必须拆成两条记录。

## 8. 本轮主要来源

- Rost 2015 Nature Communications: https://doi.org/10.1038/ncomms9485
- Bérardan 2016 Journal of Materials Chemistry A: https://doi.org/10.1039/C6TA03249D
- Sarkar 2017 Journal of the European Ceramic Society: https://doi.org/10.1016/j.jeurceramsoc.2016.09.018
- Sarkar 2018 Nature Communications: https://doi.org/10.1038/s41467-018-05774-5
- Pu 2023 Science Advances: https://doi.org/10.1126/sciadv.adi8809
- Dupuy 2023 Journal of Materials Research: https://doi.org/10.1557/s43578-022-00784-y
- Almishal 2025 Nature Communications: https://doi.org/10.1038/s41467-025-63567-z
- Gautam 2021 Ceramics International: https://doi.org/10.1016/j.ceramint.2021.04.128
- Sushil 2021 Materials Chemistry and Physics: https://doi.org/10.1016/j.matchemphys.2020.124014
- Jacobson 2021 Journal of the European Ceramic Society: https://doi.org/10.1016/j.jeurceramsoc.2020.12.021
- Du 2025 Journal of Materials Science: https://doi.org/10.1007/s10853-025-11922-2
