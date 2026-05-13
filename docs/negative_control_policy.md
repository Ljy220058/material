# Negative Control Policy v0.1

日期：2026-05-12  
用途：决定 failed / multi-phase / lower-component controls 是否可以进入 HEO 可合成性数据体系。

## 1. 核心原则

- 负样本必须有明确实验尝试和相证据，不能由模型或常识推断。
- 负样本可以进入数据体系，但进入模型训练前必须标明来源类型。
- 不把“低阳离子数对照样本”和“真正 HEO 失败样本”混为一类。
- 负样本的存在是为了降低选择偏倚，但不能污染 primary endpoint。

## 2. 负样本类型

| 类型 | 定义 | 可否入库 | 可否用于训练 |
|---|---|---|---|
| `heo_failed_target` | 目标是 HEO，但实验未形成目标单相 | 可以 | 可以，优先作为负样本 |
| `heo_multiphase_by_condition` | 同一 HEO 配方在某温度/气氛/热史下变多相 | 可以 | 可以，但必须按 condition 拆记录 |
| `lower_component_control_failed` | 四阳离子或更低组元对照，不满足 HEO 定义，但用于证明五组元稳定性 | 可以 | 默认不进入主模型训练，只用于规则/消融 |
| `ambiguous_failure` | 文献描述模糊，缺少 XRD 或清晰相证据 | 只进 processed | 不用于训练 |

## 3. 当前项目中的应用

- `REC-DRY-01B`：`heo_multiphase_by_condition`，可进入 curated 候选池，因为它来自同一 HEO 配方的热史依赖相转变。
- `REC-DRY-04B`：`lower_component_control_failed`，暂不进入主模型训练；可作为规则测试和失败证据案例。
- `BND-01/BND-02`：后续拆记录后按 `heo_multiphase_by_condition` 或 `heo_failed_target` 判断。

## 4. 进入训练前的规则

- 主模型训练第一版只使用满足 HEO 定义的正/负样本。
- 低组元对照样本单独保存在 `control_records`，不参与 primary endpoint 训练。
- 消融实验可以加入低组元对照，检查其是否改善失败识别，但必须单独报告。
- 所有负样本必须保留 `failure_reason` 或 `condition_notes`。

## 5. 对 primary endpoint 的影响

- `precision@k` 与 `enrichment factor@k` 的正例只计算可合成 `single_phase` 或 `metastable single_phase` HEO。
- 低组元 failed controls 不作为 held-out 正负例主集合。
- HEO 条件依赖多相样本可作为负例，但必须与成功条件拆开。
