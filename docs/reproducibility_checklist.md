# 复现与数据审计 Checklist v0.1

## 1. 环境

- [x] 记录本机 PyTorch/CUDA/GPU：`torch 2.6.0+cu124`、CUDA `12.4`、`NVIDIA GeForce RTX 4060 Laptop GPU`。
- [x] 记录 CHGNet、pymatgen、ASE 版本：见 `docs/local_environment_status.md` 和 `runs/benchmark_100/single_point_results.jsonl`。
- [ ] 提供 `requirements.txt`、`environment.yml` 或 `Dockerfile`。
- [x] 固定随机种子：manifest 中每条 candidate 记录 `random_seed`。

## 2. 数据

- [x] 数据版本：`rocksalt_100_manifest` 和 `rocksalt_100_structures_manifest`。
- [x] schema 版本：`docs/schema_v0.1.md`。
- [ ] 数据 checksum。
- [ ] 第三方数据 source ID 和 access date。
- [x] 文献记录 DOI/URL：见 `data/processed/papers_v0.1_dry_run.jsonl`。
- [x] curated 层记录含 evidence 字段：见 `data/curated/curated_v0.1_draft.jsonl`。

## 3. 标注

- [ ] 30-50 篇金标准文献清单。
- [ ] 双人标注比例。
- [ ] 仲裁记录。
- [ ] Cohen's kappa、Krippendorff's alpha 或 Gwet's AC1。
- [x] evidence strength 0-4 字段已进入 dry-run 数据。

## 4. Benchmark

- [x] 100 structures benchmark 配置：`configs/benchmark_100.yaml`。
- [x] 100 个 rocksalt 结构已生成并通过结构验证。
- [x] tiny single-point success rate：5/5。
- [x] 100 structures single-point success rate：100/100。
- [ ] relaxation success rate。
- [x] tiny run GPU OOM 数量：0；100 structures single-point GPU OOM 数量：0。
- [x] tiny run 每个失败结构有 failure type 字段；本轮无失败。
- [x] wall time 和版本信息已记录到 `runs/benchmark_100/single_point_results.jsonl` 和 `runs/benchmark_100/single_point_100_results.jsonl`。
- [x] energy/force/wall time 诊断图已生成：`runs/benchmark_100/diagnostics/`。
- [x] short relaxation subset 选择策略已固定：每个 composition 选 1 个组内最低 single-point energy 构型。

## 5. 主终点

- [ ] 固定 `precision@k`。
- [ ] 固定 `enrichment factor@k`。
- [ ] 明确 held-out split。
- [ ] 明确时间外推 split。
- [ ] 明确 composition-family split。
- [ ] baselines 使用同一候选池、同一 split、同一指标。

## 6. 投稿前

- [ ] 匿名或受控评审仓库可访问。
- [ ] 主图可由脚本生成。
- [ ] Data Availability Statement 完整。
- [ ] Code Availability Statement 完整。
- [ ] AI Usage Statement 完整。
- [ ] Zenodo DOI 或等价长期仓库 DOI 准备完成。
