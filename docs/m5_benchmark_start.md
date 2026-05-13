# M5 100 Structures Benchmark 启动说明

日期：2026-05-12  
状态：已完成 100 个 rocksalt HEO 真实结构文件生成；本机 5 个结构 tiny CHGNet single-point 烟测通过；本机 100 structures CHGNet single-point 已完成。当前阶段仍然是 screening workflow，不是实验发现。

## 1. 本阶段目标

- 生成 100 条 rocksalt HEO candidate manifest。
- 将 manifest 中的 placeholder 转换为可被 pymatgen/CHGNet 读取的 CIF/JSON 结构文件。
- 在本机 `torch2.5.1` 环境先跑 tiny single-point，确认结构读取、CHGNet 加载、GPU 调用和结果记录链路通。
- 不做 1000 pilot，不做 10000 screening。
- 不做 relaxation，不用 CHGNet absolute energy 做跨组成稳定性排序。

## 2. 当前文件

- `scripts/generate_rocksalt_candidates.py`：生成 100 条候选组成/构型 manifest。
- `scripts/build_rocksalt_structures.py`：生成 rocksalt 超胞 CIF/JSON、site assignment 审计文件和结构验证表。
- `scripts/run_chgnet_benchmark.py`：默认生成 benchmark plan；显式加 `--run-single-point` 才跑 tiny CHGNet single-point。
- `configs/benchmark_100.yaml`：100 structures benchmark 配置。
- `data/candidates/rocksalt_100_structures_manifest.jsonl`：带 `structure_path` 的结构 manifest。
- `data/structures/rocksalt_100/validation.jsonl`：结构验证记录。
- `runs/benchmark_100/single_point_results.jsonl`：本机 5 个结构 single-point 结果。
- `runs/benchmark_100/single_point_summary.json`：本机 tiny run 汇总。
- `runs/benchmark_100/single_point_100_results.jsonl`：本机 100 个结构 single-point 结果。
- `runs/benchmark_100/single_point_100_summary.json`：本机 100 structures single-point 汇总。
- `runs/benchmark_100/single_point_100_ranked_within_composition.csv`：同一组成内部的构型排序，不用于跨组成排序。
- `runs/benchmark_100/single_point_100_composition_summary.csv`：每个 composition 的成功数、能量范围和力统计。
- `runs/benchmark_100/diagnostics/`：energy/force/wall time/组内能量离散度图。
- `runs/benchmark_100/relaxation_subset_20.csv`：短弛豫候选子集，每个 composition 选 1 个组内最低 single-point energy 构型。

## 3. 本地复现命令

```powershell
conda run -n torch2.5.1 python scripts/generate_rocksalt_candidates.py --target-structures 100
conda run -n torch2.5.1 python scripts/build_rocksalt_structures.py --candidates data/candidates/rocksalt_100_manifest.jsonl
conda run -n torch2.5.1 python scripts/run_chgnet_benchmark.py --candidates data/candidates/rocksalt_100_structures_manifest.jsonl
conda run -n torch2.5.1 python scripts/run_chgnet_benchmark.py --candidates data/candidates/rocksalt_100_structures_manifest.jsonl --run-single-point --limit 5
conda run -n torch2.5.1 python scripts/run_chgnet_benchmark.py --candidates data/candidates/rocksalt_100_structures_manifest.jsonl --run-single-point --limit 100 --results-out runs/benchmark_100/single_point_100_results.jsonl --results-csv-out runs/benchmark_100/single_point_100_results.csv --summary-out runs/benchmark_100/single_point_100_summary.json
conda run -n torch2.5.1 python scripts/summarize_chgnet_results.py --results runs/benchmark_100/single_point_100_results.jsonl
conda run -n torch2.5.1 python scripts/plot_chgnet_diagnostics.py --results runs/benchmark_100/single_point_100_results.jsonl --composition-summary runs/benchmark_100/single_point_100_composition_summary.csv
conda run -n torch2.5.1 python scripts/select_relaxation_subset.py --ranked runs/benchmark_100/single_point_100_ranked_within_composition.csv
```

## 4. 当前结果快照

- 结构生成：100 个结构。
- 超胞：`2x2x5` rocksalt conventional cells，160 atoms，80 个阳离子位点和 80 个 O 位点。
- 等摩尔 5 元构型：每种阳离子 16 个位点，实际摩尔分数误差为 0。
- 结构验证失败数：0。
- tiny CHGNet single-point：尝试 5 个，失败 0 个。
- 100 structures CHGNet single-point：尝试 100 个，失败 0 个。
- 100 structures wall time：记录见 `runs/benchmark_100/single_point_100_summary.json`。
- 诊断图：已生成 energy、force、wall time 和 within-composition energy spread 图，见 `runs/benchmark_100/diagnostics/`。
- short relaxation subset：已生成 20 个候选，每个 composition 1 个，选择策略为 `best_single_point_within_each_composition`。
- 本机 GPU：`NVIDIA GeForce RTX 4060 Laptop GPU`，CUDA `12.4`。

## 5. 写论文时的边界

- 可以说：generated rocksalt HEO candidate structures、CHGNet single-point screening、prioritized/screened candidates。
- 不能说：实验发现、实验证明可合成、CHGNet 证明单相稳定、跨组成绝对能量排名可靠。
- 当前本机 single-point 只证明结构生成和 CHGNet 单点筛选链路可运行，不代表 A100 吞吐、不代表 relaxation 结果、不代表实验可合成。

## 6. 下一步

1. 实现 short relaxation runner，并先对 2-3 个结构做烟测。
2. 只在 2-3 个结构弛豫稳定后，再跑 20 个 subset。
3. 在 A100 上复跑 100 structures single-point，记录服务器环境、wall time 和 GPU 信息。
4. 将结果与文献证据标签、规则过滤和后续 ML ranking 汇合，形成 Digital Discovery 论文的 screening workflow。
