# M5 Short Relaxation Report

## Purpose

This report records the short CHGNet relaxation sanity check for the 20-structure subset selected from the 100-structure rocksalt HEO benchmark.

The selection policy remains balanced by composition: one lowest single-point-energy configuration per composition family. This is not a cross-composition stability ranking.

## Runner

Script: `scripts/run_chgnet_relaxation.py`

Default input: `runs/benchmark_100/relaxation_subset_20.jsonl`

Default behavior: `--limit 3`, so smoke testing happens unless a full subset run is explicitly requested.

## Required verification commands

```powershell
conda run -n torch2.5.1 python -m py_compile scripts/run_chgnet_relaxation.py
conda run -n torch2.5.1 python scripts/run_chgnet_relaxation.py --limit 3 --max-steps 20 --results-out runs/benchmark_100/relaxation_smoke_3_results.jsonl --results-csv-out runs/benchmark_100/relaxation_smoke_3_results.csv --summary-out runs/benchmark_100/relaxation_smoke_3_summary.json --relaxed-structure-dir runs/benchmark_100/relaxed_structures_smoke_3
conda run -n torch2.5.1 python scripts/run_chgnet_relaxation.py --limit 20 --max-steps 50 --results-out runs/benchmark_100/relaxation_subset_20_results.jsonl --results-csv-out runs/benchmark_100/relaxation_subset_20_results.csv --summary-out runs/benchmark_100/relaxation_subset_20_summary_run.json --relaxed-structure-dir runs/benchmark_100/relaxed_structures_20
```

## Reporting boundary

- Report relaxed energy, force, volume change, convergence, failure type, and wall time.
- Do not use relaxed absolute energies for cross-composition ranking.
- Do not call relaxed candidates experimentally validated or synthesized.

## Run status

Completed on 2026-05-13 with local GPU verification.

### Fresh verification evidence

```powershell
conda run -n torch2.5.1 python -m py_compile scripts/run_chgnet_relaxation.py
```

Exit code: 0.

```powershell
conda run -n torch2.5.1 python scripts/run_chgnet_relaxation.py --limit 3 --max-steps 20 --results-out runs/benchmark_100/relaxation_smoke_3_results.jsonl --results-csv-out runs/benchmark_100/relaxation_smoke_3_results.csv --summary-out runs/benchmark_100/relaxation_smoke_3_summary.json --relaxed-structure-dir runs/benchmark_100/relaxed_structures_smoke_3
```

Result: attempted 3, success 2, failure 1. The only failure type was `relax_not_converged`; no GPU OOM, IO failure, or structure collapse.

```powershell
conda run -n torch2.5.1 python scripts/run_chgnet_relaxation.py --limit 20 --max-steps 50 --results-out runs/benchmark_100/relaxation_subset_20_results.jsonl --results-csv-out runs/benchmark_100/relaxation_subset_20_results.csv --summary-out runs/benchmark_100/relaxation_subset_20_summary_run.json --relaxed-structure-dir runs/benchmark_100/relaxed_structures_20
```

Result: attempted 20, success 19, failure 1, success rate 0.95. The only failure was `RS-DRY-0023` with `relax_not_converged` and final max force 0.158677 eV/A.

### Output artifacts

- `runs/benchmark_100/relaxation_smoke_3_results.jsonl`
- `runs/benchmark_100/relaxation_smoke_3_results.csv`
- `runs/benchmark_100/relaxation_smoke_3_summary.json`
- `runs/benchmark_100/relaxation_subset_20_results.jsonl`
- `runs/benchmark_100/relaxation_subset_20_results.csv`
- `runs/benchmark_100/relaxation_subset_20_summary_run.json`
- `runs/benchmark_100/relaxed_structures_smoke_3/`
- `runs/benchmark_100/relaxed_structures_20/`

### Summary

- GPU: NVIDIA GeForce RTX 4060 Laptop GPU
- PyTorch: 2.6.0+cu124
- CUDA: 12.4
- CHGNet package: 0.4.2
- CHGNet model banner: v0.3.0
- ASE: 3.28.0
- 20-subset wall time: 90.766404 s total, 4.53832 s mean
- Volume change ratio: 0.0 for all fixed-cell runs
- Relax cell: false

### Interpretation boundary

The relaxation outputs are useful as a sanity check for candidate structures and local forces. They are not experimental validation, not proof of synthesizability, and not a basis for cross-composition absolute-energy ranking.
