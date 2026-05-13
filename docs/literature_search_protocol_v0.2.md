# Literature Search Protocol v0.2

## Scope

First paper scope is limited to experimentally reported rocksalt high-entropy oxides. Spinel, perovskite, layered oxides, and fluorite systems are excluded from the first manuscript unless the rocksalt set proves too small after a formal search.

## Search strings

- `high-entropy oxide`
- `entropy-stabilized oxide`
- `rocksalt high entropy oxide`
- `rock salt high entropy oxide`
- `phase formation high entropy oxide`
- `synthesizability high entropy oxide`
- `multicomponent entropy stabilized oxide rocksalt`

## Sources

- Crossref and DOI pages for metadata.
- Publisher pages for article metadata and figures/tables when legally accessible.
- Google Scholar for discovery and citation chaining.
- Web of Science or Scopus as optional manual verification.
- Open supplementary information only when redistribution terms are acceptable.

## Inclusion rules

- Experimental synthesis is reported.
- Main material is an oxide with O as the principal anion.
- At least five principal cation elements, or the authors explicitly define the sample as high-entropy or entropy-stabilized.
- The record has phase or structure evidence such as XRD, Rietveld refinement, diffraction, microscopy, or spectroscopy.
- DOI or stable URL is available.

## Exclusion rules

- Review articles with no new sample-level data.
- Purely theoretical papers with no experimental synthesis.
- Low-concentration doped oxides rather than multicomponent HEOs.
- Non-oxide materials.
- Catalyst performance papers with no phase evidence.
- Records whose evidence is only EDS mapping without XRD or equivalent phase evidence.

## Required paper fields

- `paper_id`
- `doi`
- `title`
- `year`
- `journal`
- `url`
- `open_access_status`
- `license`
- `needs_pdf_review`
- `screening_status`
- `exclusion_reason`

## Gold literature target

Target: 30-50 papers.

Current state: 5 dry-run seed papers only. These are useful for schema and workflow testing but do not satisfy the gold literature gate.

## Search log template

Each formal search round must record:

- database
- search date
- exact search string
- returned count
- screened count
- included count
- excluded count
- main exclusion reasons

## P1 gate status

Status: open.

The protocol is written and dry-run seed papers are available. The 30-50 paper gold set, formal search logs, license audit, and PDF/SI evidence review are still pending.
