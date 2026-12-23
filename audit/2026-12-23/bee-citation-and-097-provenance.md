# Bee citation and 0.97 provenance — verification note

Status: PROPOSED. Date: 2026-12-23. Reader: Grok 4.7.

This note appends a literature check. It does not edit `ontology/animal/bee.json`. The hash-pinned citation string on `main` is left as it is.

Related open work, left unchanged: PR #39 (confidence envelope), PR #40 (number-provenance rows NP-O226 and NP-P226), PR #43 / branch `todo/2026-12-03`, and `audit/2026-12-03/`.

## OBSERVED on main

`ontology/animal/bee.json` `attributes.hexagonal_cell_efficiency.scope.evidence.source` reads:

> Hales (1999) 'Proof of the Honeycomb Conjecture', Discrete & Computational Geometry 36:5-69; engineering measurements confirm wax economy vs. circular and square cells.

`attributes.hexagonal_cell_efficiency.value` is 0.97.
`core_attributes.efficiency_factor` is 0.97.

## Hales citation

WRONG_CITATION on `main`.

Checked record:

- Thomas C. Hales, "The Honeycomb Conjecture", *Discrete & Computational Geometry* 25(1):1–22 (2001). DOI 10.1007/s004540010071. arXiv:math/9906042.
- The theorem proved is the two-dimensional honeycomb conjecture: a hexagonal tiling minimises perimeter for a partition of the plane into equal-area cells.
- The result is 2D perimeter. It is not a measurement of wax mass, honey volume, or a 3D cell.

The string "Hales (1999) DCG 36:5-69" does not match that paper. Volume 36 and pages 5–69 were not found as the honeycomb-conjecture paper.

## Fejes Tóth, Bull. AMS 70 (1964)

Checked bibliographic record: L. Fejes Tóth, "What the bees know and what they do not know", *Bulletin of the American Mathematical Society* 70(4):468–481 (1964). DOI 10.1090/S0002-9904-1964-11155-1.

The AMS PDF returned HTTP 403 on 2026-12-23. The page range 468–481 and the DOI were confirmed from the AMS record and secondary bibliographic listings. The following sentences were read in quoted form from that paper, not from a full PDF opened here:

- A cell closed by two hexagons and two rhombi saves less than 0.35% of the area of an opening, relative to the rhombic-dodecahedron ending, for ideal geometry.
- With real wall thickness, that saving is described as "quite illusory".

DERIVED: the 3D bee cell is not shown to be volume-optimal. A 3D ending can beat the bees' ending on ideal wall area by less than 0.35% of an opening, and that margin does not survive real wall width. This does not supply the number 0.97.

## Wax-economy measurement

NONE FOUND.

Search on 2026-12-23 covered the Fejes Tóth page range, the 0.35% figure, and measured wax economy of hexagonal versus square or circular comb. No experimental study was found that weighs wax against honey volume for hexagonal cells versus another tessellation and reports a ratio of 0.97.

The clause on `main`, "engineering measurements confirm wax economy vs. circular and square cells", has no source located in this check.

## NUMBER_PROVENANCE

- `ontology/animal/bee.json` `core_attributes.efficiency_factor` = 0.97: NUMBER_PROVENANCE = NO_SOURCE.
- `ontology/animal/bee.json` `attributes.hexagonal_cell_efficiency.value` = 0.97: NUMBER_PROVENANCE = NO_SOURCE.

PR #40 already proposes register rows NP-O226 and NP-P226 for `hexagonal_cell_efficiency`. This note does not rewrite that register. NP-O201 already marks `core_attributes.efficiency_factor` 0.97 as UNSOURCED on the 2026-12-01 register. The values are left in place.

## Confidence envelope

Revalidated on 2026-12-23 against `schemas/translation_loss_blocks.schema.json`:

- `registry/confidence_records.json` fails with: Additional properties are not allowed (`counts`, `near_matches`, `patterns` were unexpected).
- Schema `additionalProperties` is false.
- Top-level keys present: record, version, date, status, note, counts, patterns, confidence_records, near_matches.

PR #39 keeps both the live file and `registry/projections/confidence_records.schema-v0.4.0.json`. This note does not repair either file in place.

## OPEN

- Owner adoption of the corrected citation remains a separate decision. The pinned string is unchanged here.
- Full AMS PDF of Fejes Tóth 1964 was not opened (HTTP 403). The 0.35% and "quite illusory" wording is recorded from quoted text located in search, not from a PDF hash.

## FALSIFIER

- A located Hales paper matching "DCG 36:5-69" (1999) that proves the honeycomb conjecture.
- A measured wax-economy study that reports the ratio 0.97 for hexagonal cells.

## LIDFIX1 additions, 2026-12-23

`ontology/animal/bee.json` is still untouched. This section confirms records already on `main`.

### Work already on main

`attributes.hexagonal_cell_efficiency.scope.evidence.correction.source` on `main` reads `Hales (2001) Discrete Comput Geom 25:1-22`. The correction scope is `2D cross-section perimeter`.

`audit/2026-12-03/WO-R1b/notes.json` records:

- R1b-N1: `WRONG_CITATION` for `Hales (1999) 'Proof of the Honeycomb Conjecture', Discrete & Computational Geometry 36:5-69`, corrected to Hales, "The Honeycomb Conjecture", Discrete Comput Geom 25:1-22 (2001), arXiv math/9906042, 2D perimeter only.
- R1b-N2: `NUMBER_PROVENANCE=NO_SOURCE` for `core_attributes.efficiency_factor` and `patterns[0].efficiency_factor`, register rows NP-O201 and NP-O202.
- R1b-N3: `NUMBER_PROVENANCE` for `attributes.hexagonal_cell_efficiency.value`.

This note confirms those records. It does not replace them.

### Four places 0.97 sits in bee.json

Read on `main`:

- `core_attributes.efficiency_factor` = 0.97
- `attributes.hexagonal_cell_efficiency.value` = 0.97
- `patterns[0].efficiency_factor` = 0.97 (`patterns[0].name` is `hexagonal_tessellation`; register row NP-O202)
- `attributes.hexagonal_tessellation.value` = 0.97

The tessellation source line reads: `Hales (1999) 'The honeycomb conjecture', Discrete and Computational Geometry 25:1-22`. Volume and pages match the 2001 paper. The year 1999 is wrong; the paper was published in 2001.

### Register outcomes

NP-O201 `candidate_class` is `UNSOURCED`. Its `review_outcome` reads: `NUMBER_PROVENANCE = NO_SOURCE.`

NP-O202 `candidate_class` is `UNSOURCED`. Its `review_outcome` reads: `NUMBER_PROVENANCE = NO_SOURCE.`

### Fejes Tóth 1964

The AMS PDF again returned HTTP 403 in this pass, so the printed page was not re-opened here.

`audit/2026-12-03/WO-R5_bee_sources.md` on `main` records read depth `Full text` and quotes page 473:

> By building such cells the bees would save per cell less than 0.35% of the area of an opening (and a much smaller percentage of the surface-area of a cell).

> Under such conditions the above 'saving' is quite illusory.

The open item in the earlier section of this note is closed by that file. This pass did not re-read the AMS scan.

### Where 0.97 entered

`git show` on these commits. The git author is the pusher, not proof of who wrote the number.

- `2231bc8`, 2025-10-14, `Create bee.json`: adds `core_attributes.efficiency_factor` 0.97. The commit names no source and no model.
- `2b6e769`, 2026-03-31: adds `patterns[0]` `hexagonal_tessellation` with `efficiency_factor` 0.97. Git author Claude.
- `8946f8f`, 2026-07-02: adds `attributes.hexagonal_cell_efficiency` with value 0.97 and the source string `Hales (1999) 'Proof of the Honeycomb Conjecture', Discrete & Computational Geometry 36:5-69`. Git author Claude.
- `a061a5b`, 2026-07-03: adds `attributes.hexagonal_tessellation` with value 0.97 and the source string `Hales (1999) 'The honeycomb conjecture', Discrete and Computational Geometry 25:1-22`. Git author Claude.
