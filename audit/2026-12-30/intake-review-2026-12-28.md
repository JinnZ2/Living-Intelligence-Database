# Weekly intake review, batch 2026-12-28

Status: PROPOSED. Machine reading, 2026-12-30. Reader: Grok Bot. Model: unknown.

Batch: 2026-12-28 (issue #61). Intake branch `intake/weekly-2026-12-28` at `5997c555799115521efacff2b797d6bf21d0b2bc`.
The intake files were copied from that branch unchanged. This review adds `intake/weekly/2026-12-28/machine_reading_2026-12-30/`.

Earlier batches 2026-12-01, 2026-12-08, 2026-12-15 and 2026-12-21 were reviewed in PR #57.

## What bears on the fields

The kept candidate abstract does not state or measure the defined quantity of the touched field. Strict relevance is 0.

PMID 43238527, Shen et al., DOI 10.3390/jof12120959. Phosphorus supply and *Diversispora eburnea* inoculation in maize on a calcareous soil, with selenium as the measured budget. Touches `MY.phosphorus_transfer_efficiency`. The abstract reports Se acquisition, plant-to-soil Se ratio, and a root P contrast. It does not report a 72-hour radiotracer phosphorus fraction.

## Hypothesis stubs

- HX1: FALSIFIER_MET. The numbers measure Se, growth, or design factors, not the field quantity.
- HX3: FALSIFIER_MET. The ± is Se recovery (`recovery 92.0 ± 2.6%`).
- HX4: FALSIFIER_NOT_MET. Phosphorus supply is named, and `soil_phosphorus_availability` is a declared dependency of the touched field. That does not support a BIOSPHERE record edit.

## Removed

F1 NO_ABSTRACT holds for the two ingested PMC records that had no abstract text (PMC13898831, PMC13898394). A live Europe PMC title search on 2026-12-30 finds MED records with abstracts for the same titles (PMID 43237058, PMID 43236736). Those MED records were not the ingested hits and are not added here.

F4 SEEN_IN_EARLIER_INTAKE holds for all nine works. Each was a candidate in `intake/weekly/2026-12-21/intake.json`.

## Rejected

PMID 43238527 is rejected for `MY.phosphorus_transfer_efficiency`. The abstract measures selenium biofortification. It does not measure the defined phosphorus-transfer fraction.

## Proposed ontology edits

None in this reading. Entity files are left as they are.
