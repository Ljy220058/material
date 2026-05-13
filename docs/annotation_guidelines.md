# HEO 文献人工标注规范 v0.1

## 1. 标注原则

- 表征证据优先于作者笼统表述。
- XRD/Rietveld 优先于摘要、结论和催化性能描述。
- EDS mapping 只能支持元素分布均匀，不能单独证明单相。
- 无证据不推断；无法判定时标为 `unknown` 或 `unclear`。

## 2. 三层标签

### phase_outcome

- `single_phase`：XRD/Rietveld 或作者明确单相声明，且无明显 secondary phase。
- `multi_phase`：XRD、Rietveld、TEM/SAED 或正文显示 impurity phase、secondary phase、phase separation。
- `unknown`：缺少足够相证据。

### synthesis_success

- `success`：作者明确获得目标 HEO 相，或表征支持目标主相。
- `failed`：作者明确未形成目标相，或杂相/偏析主导。
- `unclear`：证据不足或描述矛盾。

### stability_context

- `stable_reported`：作者报告常规条件下稳定或测试后保持相。
- `metastable`：需淬火、非平衡工艺、窄窗口，或作者明确亚稳。
- `not_discussed`：未讨论稳定性。

## 3. Evidence Strength 0-4

- 0：无可定位证据，仅推断。不得进入 curated 层。
- 1：只有作者文字声明，无图表证据。
- 2：有 XRD 或等价 phase evidence，但无 refinement。
- 3：XRD + Rietveld，或 XRD + 多种互补表征。
- 4：XRD/Rietveld + 元素均匀性 + 稳定性/反应后证据。

## 4. 双人标注流程

- 首批 5-10 篇由两人独立标注，用于测试规范。
- 金标准集中至少 20%-30% 记录双人独立标注。
- 高风险字段 100% 双人复核：`reported_formula`、`phase_outcome`、`synthesis_success`、`evidence_strength_score`。
- 分歧由第三人仲裁，必须写入 `adjudication_notes`。

## 5. 一致性指标

至少报告一种：

- Cohen's kappa：两名标注者，分类标签。
- Krippendorff's alpha：多标注者或缺失标签。
- Gwet's AC1：类别极不平衡时备选。

## 6. 错误样本类型

- 公式抽取错误。
- 单位或温度抽取错误。
- phase label 与证据不匹配。
- 综述误入。
- EDS 被误用为单相证据。
- 同一材料重复记录未连接。
