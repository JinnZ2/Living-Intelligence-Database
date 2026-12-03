# Number provenance register — 2026-12-01 (PROPOSED)

Pilot of a cross-repo pass that marks numbers which may be pattern fills: values an AI produced from too little data, carried into the record as if measured. Requested by the originator (JinnZ2), 2026-12-01. Co-authored.

**Nothing in the database was edited.** This is a sidecar register (standing rule: mark, don't overwrite). Base commit: `89d4a8703eaea4de0b051e30e8c0a925df8274b0`.

## Files

- `numcheck.py`: stdlib scanner, read-only. Finds candidates; it does not decide.
- `register.json`: one row per candidate, with a summary block.

## Candidate classes

| Class | Meaning |
|---|---|
| `UNSOURCED` | Numeric value with no source anywhere on its object chain. Same word as `READING_PROTOCOL.md`. |
| `LABEL_WITHOUT_SOURCE` | Carries an evidence label (`lab_measurement`, `field_observation`, `cyclic_observation`, `mathematical_proof`) and no source. The label claims more than the record holds. |
| `SUM_MISMATCH` | Sibling fractions, weights or percentages that should close to 1 or 100 and don't. |
| `FALSE_POSITIVE` | Flagged by the scanner, cleared on reading, with the reason. |
| `SOURCE_DOES_NOT_SUPPORT` | A source field is present, so the scanner clears the value, but the cited source does not contain the number. Added 2026-12-03 (WO-R3 E, PROPOSED); a field check cannot find these, only reading the source can. |

Signals on a row (not classes): `PRECISION_EXCESS` (2+ decimals on a dimensionless score with no method), `REPEATED_VALUE xN files` (same value in many unrelated entities), `method=manual_entry`.

`suspected_origin: PATTERN_FILL_SUSPECTED` means the row fits the fill signature. It is not a finding of origin; origin is unresolved until a source is found or the value is voided.

## Pilot counts (OBSERVED, scanner output)

- 224 `UNSOURCED` values in entity files, 214 of them `efficiency_factor`.
- 214 provenance steps labelled `lab_measurement`, `field_observation`, `cyclic_observation` or `mathematical_proof`, all `method: manual_entry`, none with a source.
- 1 false positive (`examples/MANIFEST.json` `by_split`: counts, not fractions).

## Fill signature (DERIVED)

- `efficiency_factor`: n = 214, range 0.78–0.99, 94.4% at or above 0.85. No units, no reference condition, no method. "Efficiency" of ant pathfinding, relative to what, is undeclared.
- 132 `lab_measurement` steps take 23 distinct values, most between 0.91 and 0.96.
- A narrow, high band of dimensionless scores with no units is what a model produces when asked for a number it has no data for.

## Open slots on every row (VOID until filled)

`reference_condition`, `units`, `method`, `reviewer`, `review_outcome`. `fill_condition` says what would close the row: a source with method, reference condition and units, or an explicit VOID.

## Not covered by this pass

- Markdown prose numbers (percentages, counts in text).
- Numbers in `.py` constants and thresholds (the 2026-11-10 default sweep covered verdict cores in 28 repos).
- Superseded provenance folders (`v0_superseded`, `v1_superseded`), skipped on purpose.
- Whether any value is *correct*. A sourced value can still be wrong. This pass only marks missing support.

## Efficiency scope (added 2026-12-01, PROPOSED)

`efficiency = useful_out / total_in` means something only with every part named. Two slots added to every row, VOID until filled:

- `boundary`: where `total_in` is counted from and to. What sits outside it (waste heat, restarts, landfill, upkeep) is unregistered by the number.
- `environment_window`: the conditions the number holds in (temperature, season, load, range) and that the environment must stay within for it to apply.

Signal `EFFICIENCY_SCOPE_MISSING`: the key names an efficiency and `boundary`, `environment_window`, `units` and the goal ("useful to whom") are not stated. This repo: 242 rows.

## Added 2026-12-03 (WO-R3 item E, PROPOSED)

- `NP-O226`: `ontology/animal/bee.json` `attributes.hexagonal_cell_efficiency.value` = 0.97, class `SOURCE_DOES_NOT_SUPPORT`. No row existed: the attribute carries a source field (Hales), so `numcheck.py` cleared it.
- `NP-P226`: `provenance/BE.json` step `29bcd467...` (the WO-R1 adoption step) for the same field, same class.
- `NP-P012` (step `36d6c752...`, superseded by `29bcd467...`): `reviewer` and `review_outcome` slots filled with the same NO_SOURCE outcome.
- Correction to `audit/2026-12-03/WO-R1-bee-canonical-adoption.md` section 4: it says "No register row exists" for `hexagonal_cell_efficiency`. That holds for the ontology value. A provenance row did exist (`NP-P012`, reviewer empty). That file is not edited; this note sits beside it.
- `efficiency_factor` 0.97 (`NP-O201`, `NP-O202`) was already filled by WO-R1; not touched.
- The summary block counts are the 2026-12-01 pilot counts and are not recomputed.
