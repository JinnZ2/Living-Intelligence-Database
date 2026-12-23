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
