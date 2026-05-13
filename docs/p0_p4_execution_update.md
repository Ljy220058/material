# P0-P4 Execution Update

Date: 2026-05-13

## Team dispatch

Three team roles were used and their outputs were integrated:

- Literature/Data reviewer: checked P0-P1 claim boundary, Digital Discovery fit, and literature protocol gaps.
- Evidence/Annotation reviewer: checked P2-P3 curated-data and annotation-agreement risks.
- Compute/Model reviewer: checked the P4 short-relaxation runner interface, failure taxonomy, and verification gates.

## Phase status

- P0: claim boundary and primary endpoint config added in `docs/paper_claims.md`, `docs/claim_boundary_review.md`, and `configs/evaluation.yaml`.
- P1: v0.2 search protocol and 5-paper dry-run seed list added. The 30-50 paper gold literature gate remains open.
- P2: v0.2 seed schema, processed seed records, and curated seed records added. Records with `needs_pdf_review=true` are excluded from curated seed data.
- P3: annotation agreement readiness report added. Double annotation and kappa/AC1 remain open because the gold set is not complete.
- P4: CHGNet short relaxation runner added and verified. The 20-subset run attempted 20 structures, converged 19, and recorded 1 `relax_not_converged` failure.

P0-P3 are protocol/seed-complete, not final gold-data complete. P4 is complete for the current M5 20-subset sanity check.
