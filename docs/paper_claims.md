# P0 Paper Claims v0.2

## One-sentence claim

This paper presents a literature-evidence-informed, reproducible machine-learning workflow for screening and prioritizing synthesizable rocksalt high-entropy oxide candidates from public evidence and generated structures.

## Target venue fit

Target journal: Digital Discovery.

The work should be framed as a data-first chemistry/materials ML workflow: literature evidence curation, transparent label rules, reproducible candidate generation, CHGNet-assisted screening signals, baseline comparisons, and auditable code/data artifacts.

## Contributions

1. A rocksalt HEO literature evidence protocol with three-layer labels: `phase_outcome`, `synthesis_success`, and `stability_context`.
2. A reproducible rocksalt HEO candidate generation and CHGNet screening workflow with explicit limits on cross-composition interpretation.
3. A benchmark plan for top-k prioritization against rule-based, descriptor-based, CHGNet-only, and database-similarity baselines.

## Fixed boundary

- First paper scope: rocksalt HEO only.
- No wet-lab experiment is claimed in this manuscript version.
- Generated candidates are `screened`, `prioritized`, or `predicted`, not experimentally discovered.
- CHGNet single-point and short relaxation outputs are screening signals, not proof of synthesizability or phase stability.
- CHGNet absolute energy is not used for cross-composition ranking.

## Allowed wording

- `screened`
- `prioritized`
- `predicted`
- `candidate list`
- `workflow benchmark`
- `short relaxation sanity check`

## Forbidden wording

- `discovered`
- `confirmed`
- `experimentally validated`
- `synthesized new HEO`
- `proved synthesizable`
- `CHGNet-confirmed stable`

## P0 gate status

Status: partially closed.

Closed: claim boundary, target endpoint, allowed wording, forbidden wording, and rocksalt-only scope are fixed.

Still open: abstract, Figure 1 caption, conclusion, and final manuscript text must be audited again before submission.
