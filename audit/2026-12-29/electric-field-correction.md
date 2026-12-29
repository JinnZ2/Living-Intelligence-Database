# Electric field entry: correction, 2026-12-29

Status: OBSERVED where a source is named as read, DERIVED where marked. Reader: Claude, for the owner. Base: main `1c53368`.

## What stood on main

`ontology/energy/electric_field.json` named the field a charge gradient in three places.

| slot | text on main |
|---|---|
| `symbolic_code` | `[ELEC_FIELD_CHARGE_GRADIENT]` |
| `description` | "Charge-gradient intelligence mediating force between charged bodies. Governs signal propagation, potential difference, and electromagnetic coupling." |
| `core_attributes.pattern` | "charge gradient, field line propagation, potential difference" |

## What replaces it

- Statics: E = -grad(phi). Charge density is the source: div E = rho/eps0.
- Changing fields: E = -grad(phi) - dA/dt.
- The replaced words are kept in `metadata.replaced_text`, each with its reason.
- This now agrees with `ELECTROSTATIC`, merged 2026-12-23.

## The number block, `coulomb_force_precision`

| line | reading | basis |
|---|---|---|
| value 0.99, confidence 0.99 | SOURCE_DOES_NOT_SUPPORT | Unsourced. The two cited sources, Cavendish 1773 and Williams et al. 1971, were checked as reported in the 2004 review; neither original was opened. As reported there neither gives 0.99: about 3 x 10^-2 and (2.7 +/- 3.1) x 10^-16, as departures of the exponent from 2 |
| 15 orders of magnitude in separation | UNSOURCED | The review read lists about 24 orders, each at its own precision |
| 1 part in 10^16 | SUPPORTED | As a bound on the exponent, in one laboratory geometry |
| photon mass < 10^-54 kg, galactic field, explains exactness | SOURCE_DOES_NOT_SUPPORT | Listed limit is about 1.8 x 10^-54 kg, from the solar wind. A limit explains nothing |
| gravity to 1 part in 10^4 at human scales | not checked | VOID |
| hydrogen spectrum to 10^-12 from Coulomb's law | CONTRADICTED | The 1S Lamb shift alone is about 2.5 x 10^-6 of the binding energy |
| falsified above 1 part in 10^6 at any accessible scale | CONTRADICTED | Vacuum polarization already does this at short range |
| quantum corrections below 10^-15 m | CONTRADICTED | They are measured in the hydrogen atom |

The old value and the old lines stay in place, with `evidence.correction` beside them, as in the 2026-12-03 bee correction.

## Sources

- Jackson (1998), section 1.5: as recorded in the merged ELECTROSTATIC entry. Book not reopened.
- Feynman, Leighton, Sands, vol. II, ch. 15, Table 15-1: read online.
- Spavieri, Gillies, Rodriguez (2004) Metrologia 41:S159-S170, doi:10.1088/0026-1394/41/5/S06: read.
- Williams, Faller, Hill (1971) Phys Rev Lett 26:721-724: NOT OPENED. Result read as quoted in the 2004 review.
- Particle Data Group photon mass listing: read. Ryutov (2007): NOT OPENED.
- arXiv:2211.05411, hydrogen 1S Lamb shift contributions: read.

## Provenance chain

- One step appended for `ELECTRIC_FIELD`, written by `scripts/provenance_chain.py build`; the prior step stays and is superseded.
- The same build also wanted to append steps for other entities. Those are not part of this correction and were left out. Stale count is 5 before and 5 after, the same five.
- Register row `NP-P057`: `reviewer` and `review_outcome` filled.

## Not updated here

`blind/package/lid_reference.jsonl` and `reference/lid_reference.jsonl` are exports and still carry the old text. Their own checks already failed on main before this change.

## Anchor point

Not settled by evidence: whether 0.99 should be kept and marked or set to null. Kept, because the repo rule is to mark and not overwrite. Circle back if a script is found reading the value as a measurement.
