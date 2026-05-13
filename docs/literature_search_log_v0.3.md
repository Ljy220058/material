# Literature Search Log v0.3

Date: 2026-05-13

## Goal

Expand the P1 literature candidate pool for rocksalt high-entropy oxides while keeping the curated-data gate closed until PDF/SI evidence review.

## Sources Used

- Crossref Works API for DOI/title/year/journal metadata.
- DOI landing pages were recorded as stable URLs through `https://doi.org/...`.

## Search Strings

- `rock-salt high-entropy oxide`
- `high entropy oxide rocksalt synthesis single phase`
- `entropy stabilized oxide high entropy oxide rocksalt`
- `rocksalt high entropy oxide magnetic`
- `rocksalt high entropy oxide lithium`
- `high entropy oxide rocksalt electrocatalytic oxygen evolution`
- `rock-salt high entropy oxide nanoparticles photocatalytic hydrogen`
- `rock salt high entropy oxide thin films`
- `high entropy oxide phase formation rocksalt`
- `entropy-stabilized oxide co oxidation high entropy oxide`

## Output

Expanded candidate file:

- `data/processed/papers_gold_candidates_v0.3.jsonl`

Counts:

- Total records: 34
- Existing dry-run seed records: 5
- New records added in this search round: 29
- Records with `needs_pdf_review=true`: 31
- Records that should remain scope-review/borderline until checked: 7

## Important Boundary

This is not yet the final 30-50 paper gold literature set. It is a DOI-verified candidate pool. A record may enter curated only after:

1. PDF/SI evidence is reviewed.
2. Phase evidence is anchored to figure/table/page or a short compliant evidence phrase.
3. `needs_pdf_review=false`.
4. The paper is not merely a review, abstract, surface-layer-only study, or non-rocksalt system outside first-paper scope.

## Next Manual Review Priority

High priority for PDF/SI review:

- `LIT-011`: solution combustion synthesis of rock-salt `(Co0.2Cu0.2Mg0.2Ni0.2Zn0.2)O`.
- `LIT-014`: Ni-free high-entropy rock salt oxides with Li superionic conductivity.
- `LIT-018`: Mg-O role in solution combustion processed rocksalt HEO.
- `LIT-019`: Hume-Rothery rules and single-phase rocksalt HEO prediction.
- `LIT-020`: cation roles in rock salt high-entropy oxides.
- `LIT-028`: JACS rocksalt `(FeCoMnMgZn)O` HEO nanocrystals.

Scope-review/borderline priority:

- `LIT-023`: rocksalt-to-spinel transformation during OER study.
- `LIT-024`: spinel-rocksalt intergrown structure.
- `LIT-029`: CeO2/HEO composite.
- `LIT-031`: broad thermodynamics-inspired HEO synthesis.
- `LIT-032`: broad photoflash HEO nanoparticle synthesis.
- `LIT-033`: rocksalt-to-spinel transition.
- `LIT-034`: rock-salt/spinel heterostructure.
