# Annotation Agreement Readiness Report v0.2

## Status

This is a dry-run readiness report, not a completed inter-annotator agreement result.

The current data has 5 seed papers, 7 processed records, and 4 curated draft records. It is enough to test schema and label rules, but not enough to claim a gold-standard literature dataset.

## Required labels

- `phase_outcome`: `single_phase`, `multi_phase`, `unknown`
- `synthesis_success`: `success`, `failed`, `unclear`
- `stability_context`: `stable_reported`, `metastable`, `not_discussed`
- `evidence_strength_score`: integer 0-4

## Double annotation plan

- At least 20-30% of gold records must be independently annotated by two annotators.
- High-risk fields require 100% double review:
  - `reported_formula`
  - `phase_outcome`
  - `synthesis_success`
  - `evidence_strength_score`
- Disagreements must be resolved by an adjudicator and written into `adjudication_notes`.

## Metrics to report after annotation

- Cohen's kappa for categorical labels when two annotators are used.
- Gwet's AC1 when class imbalance makes kappa unstable.
- Field-level agreement for formula, temperature, phase outcome, and evidence strength.

## Current dry-run risk cases

- `REC-DRY-02A`: keep in processed only; PDF/SI figure review is still needed.
- `REC-DRY-03A`: keep in processed only; route-specific XRD evidence has not been checked.
- `REC-DRY-04B`: policy decision needed because this is a four-cation medium-entropy failed control.

## P3 gate status

Status: open.

Annotation rules are ready for pilot use. Double annotation, kappa/AC1 calculation, and adjudicated gold labels are not yet complete.
