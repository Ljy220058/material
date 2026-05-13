# HEO Digital Discovery C+ Project

本项目服务于 Digital Discovery 投稿方向：构建一个文献实验证据约束的高熵氧化物可合成性数据集与机器学习筛选工作流。

当前阶段是 P0 开工包，不进行大规模爬取、不直接跑 10000 个结构、不宣称发现新催化剂。

## 当前边界

- 第一阶段只做 rocksalt HEO。
- 主验证目标是 held-out 文献中的 `precision@k` 和 `enrichment factor@k`。
- 标签体系使用三层结构：`phase_outcome`、`synthesis_success`、`stability_context`。
- CHGNet 只作为筛选和相对稳定性证据之一，不使用跨组成 absolute energy 排名。

## P0 文件

- `论文TODO.md`：总 TODO。
- `docs/schema_v0.1.md`：文献证据库 schema 说明。
- `schema/heo_literature_schema.yaml`：结构化 schema。
- `docs/literature_protocol.md`：文献检索与纳入排除协议。
- `docs/annotation_guidelines.md`：人工标注规范。
- `docs/chgnet_benchmark_plan.md`：100 structures benchmark 计划。
- `configs/benchmark_100.yaml`：benchmark 配置。
- `docs/data_source_compliance.md`：数据源合规矩阵。
- `docs/reproducibility_checklist.md`：复现与数据审稿 checklist。
- `data/processed/records_v0.1_dry_run.jsonl`：M3 processed 记录草稿。
- `data/curated/curated_v0.1_draft.jsonl`：M3 curated 记录草稿。
- `scripts/generate_rocksalt_candidates.py`：M5 100 structures manifest 生成脚本。
- `scripts/run_chgnet_benchmark.py`：M5 benchmark plan 生成脚本。

## 最小复现命令占位

这些命令在脚本实现后启用：

```powershell
python scripts/prepare_data.py --config configs/data.yaml
python scripts/train_baselines.py --config configs/baselines.yaml
python scripts/screen_candidates.py --config configs/benchmark_100.yaml
python scripts/evaluate_primary_endpoint.py --config configs/evaluation.yaml
python scripts/reproduce_figures.py --config configs/figures.yaml
```

## 禁止提前做的事

- 不直接跑 10000 structures。
- 不先写大规模 Agent 抽取脚本。
- 不同时铺开 rocksalt、fluorite、perovskite、spinel、layered oxide。
- 不把 CHGNet absolute energy 当作跨组成稳定性排序。
- 不宣称实验发现、闭环发现或新催化剂已验证。
