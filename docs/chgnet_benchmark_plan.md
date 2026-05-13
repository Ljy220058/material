# CHGNet 100 Structures Benchmark 计划 v0.1

## 1. 目标

验证 rocksalt HEO 虚拟结构生成、CHGNet 单点/少量弛豫、失败日志和吞吐统计是否可支撑后续 1000 pilot。

本阶段不是材料发现结果，不做性能结论，不发布 top-k 新材料宣称。

## 2. 输入范围

- 原型：rocksalt。
- 主阴离子：O。
- 阳离子子晶格：单一混合阳离子位点。
- 阳离子数量：>= 5。
- 单元素摩尔分数：5%-35%。
- 超胞范围：40-160 atoms。
- 每个组成生成 3-5 个随机或 SQS 近似构型。

## 3. 结构生成记录

每个结构必须记录：

- `candidate_id`
- `prototype`
- `composition`
- `cation_elements`
- `mole_fraction`
- `supercell_size`
- `configuration_method`
- `random_seed`
- `charge_neutrality_status`
- `oxygen_vacancy_flag`
- `mixed_valence_flag`

## 4. CHGNet 任务

- 对 100 个结构做 CHGNet single-point。
- 对其中最多 10-20 个结构做短弛豫，用于估计 `relax steps/hour`。
- 不使用跨组成 absolute energy 排名。
- 只记录同组成多构型相对能量、失败率、结构保持度。

## 5. 日志字段

- `wall_time_s`
- `gpu_name`
- `cuda_version`
- `chgnet_version`
- `pymatgen_version`
- `ase_version`
- `initial_energy_per_atom`
- `relaxed_energy_per_atom`
- `max_force`
- `mean_force`
- `stress`
- `volume_change_ratio`
- `rmsd_or_rdf_change`
- `coordination_change`
- `failure_type`
- `failure_message`

## 6. 失败类型

- `atom_too_close`
- `volume_outlier`
- `relax_not_converged`
- `structure_collapsed`
- `coordination_changed`
- `io_error`
- `gpu_oom`
- `unknown_error`

## 7. 通过门槛

100 structures benchmark 通过条件：

- single-point 完成率 >= 95%。
- 短弛豫完成率 >= 80%。
- GPU OOM 为 0。
- 所有失败结构有 `failure_type`。
- 每条记录有配置、随机种子、wall time 和版本信息。
- 至少能输出同组成多构型能量均值/标准差。

## 8. 进入 1000 pilot 条件

- 100 benchmark 达到通过门槛。
- 弛豫吞吐可估算，并明确 top fraction 或最大弛豫数量。
- 失败类型可解释，不出现大量无分类失败。
- 日志字段足以复现。
- primary endpoint、标签规则、baseline 评估协议已经冻结。
