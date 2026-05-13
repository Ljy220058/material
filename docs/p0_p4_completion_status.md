# P0-P4 Completion Status

Date: 2026-05-13

## Summary

The project has been advanced through P4 as a publishable-workflow skeleton plus the first executable CHGNet short-relaxation runner.

P0-P3 are completed only as seed/protocol deliverables because the current public literature dataset is still a 5-paper dry run. P4 is the first phase that can be closed by local computation after smoke and 20-subset relaxation verification.

## Phase status

| Phase | Status | Evidence |
|---|---|---|
| P0 claim boundary | Ready for execution | `docs/paper_claims.md`, `docs/claim_boundary_review.md`, `configs/evaluation.yaml` |
| P1 literature protocol | Protocol ready, gold set open | `docs/literature_search_protocol_v0.2.md`, `data/processed/papers_gold_candidates.jsonl` |
| P2 evidence dataset | Seed v0.2 ready, curated gate open | `schema/heo_literature_schema_v0.2.yaml`, `data/processed/records_v0.2_seed.jsonl`, `data/curated/curated_v0.2_seed.jsonl` |
| P3 annotation agreement | Readiness report ready, agreement open | `docs/annotation_agreement_report.md` |
| P4 short relaxation | Closed for 100-structure M5 subset | `scripts/run_chgnet_relaxation.py`, `runs/benchmark_100/relaxation_subset_20_results.jsonl`, `runs/benchmark_100/relaxation_subset_20_summary_run.json`, `docs/m5_relaxation_report.md` |

## Honest gates

- P1 is not fully closed until 30-50 gold candidate papers are collected and license/PDF review is finished.
- P2 is not fully closed until every curated record conforms to schema v0.2 with human-verified evidence.
- P3 is not fully closed until independent double annotation and kappa/AC1 reporting are finished.
- P4 is closed for the current M5 subset: `--limit 3` smoke and `--limit 20` runs were parsed and summarized. One non-converged structure remains as a recorded failure, not removed.
