# Machine reading of the weekly intake 2026-12-28

Status: PROPOSED. `reading_state: MACHINE_READ_NOT_REVIEWED`. Reader: Grok Bot, Cursor cloud agent. Model: unknown. Date: 2026-12-30.

This is not a person's reading, and it is not an owner decision. No `claim_support` or `number_support` is written. `intake.json`, `intake.md`, and `snapshots/` are unchanged.

Scope: the kept candidate abstract was read from Europe PMC and PubMed. Full text was not opened. Removed records were checked against the saved snapshots and against earlier `intake/weekly/*/intake.json` files on main.

Intake sha256: `80cacda226acb9d51c37f8fda37c4c26452f5ece8fe1b13b60b58dcb03612dd4`.
Intake branch: `intake/weekly-2026-12-28` at `5997c555799115521efacff2b797d6bf21d0b2bc`. Issue #61.

## Summary

- Candidates: 1
- RELEVANT: 0. The abstract does not state the touched field's defined quantity.
- PARTIAL: 1
- NOT_RELEVANT: 0
- Dispositions: {"REJECT": 1}
- Hypothesis stubs: HX1 FALSIFIER_MET; HX3 FALSIFIER_MET; HX4 FALSIFIER_NOT_MET
- Removed: 11. F1 holds for the two ingested records that had no abstract text. F4 holds for all nine works that were candidates in the 2026-12-21 intake.

## Field touched

`MY.phosphorus_transfer_efficiency` = 0.85.

`scope.definition` (from `ontology/plant/mycelium.json`): "Fraction of radiotracer-labeled phosphorus mobilized from mineral soil by mycorrhizal hyphae that reaches host plant roots within 72 hours, measured under field-comparable pot conditions."

`scope.dependencies`: `hyphal_density`, `soil_phosphorus_availability`, `host_root_morphology`.

`measurement_limits`: "Efficiency varies strongly by soil type, host species, and fungal genus. Measured values range 0.6-0.95 depending on conditions. 0.85 represents ectomycorrhizal networks in temperate forest soils."

## Candidate reading

Work: PMID 43238527. DOI 10.3390/jof12120959. PMC13907510.
Title: Phosphorus Supply and Mycorrhizal Inoculation Affect Selenium Accumulation and the Plant-to-Soil Selenium Ratio in Maize on a Calcareous Soil.
Authors as listed by Europe PMC: Shen C, Jia Q, Zhang H, Ma YY, Zhang B, Shi NN.
Journal: Journal of fungi (Basel, Switzerland). First publication date 2026-12-18. First index date 2026-12-25.

Sources read on 2026-12-30:

- Europe PMC REST core record `EXT_ID:43238527 AND SRC:MED`. Abstract sha256 `6743cc0968ca26ce5ed5954b66a599ac5a8f859bc2902f8467b688507a9e0bbd`, matching the intake `abstract_sha256` and the `my_phosphorus` snapshot.
- PubMed abstract page and NCBI EFetch XML for PMID 43238527. Same sentences; markup stripped.

Abstract, verbatim from Europe PMC (HTML tags kept as returned):

> Agronomic selenium (Se) biofortification is least efficient on calcareous soils, where selenite sorbs faster than roots absorb it. Phosphorus (P) supply and arbuscular mycorrhizal fungi (AMF) are proposed remedies, but whether they act on the same component is unresolved. Maize, with or without <i>Diversispora eburnea</i>, was grown for two months on an alkaline soil in a 2 × 2 × 2 design (P 0/50, Se 0/1 mg kg<sup>-1</sup>; <i>n</i> = 5), with the Se budget quantified against the input. The two levers affected Se acquisition and the plant-to-soil Se ratio differently, with the fungal effect being conditional on P. P governed acquisition, raising dry weight 3.7-fold and shoot Se content 4.2-fold. AMF altered the plant-to-soil Se ratio: whole-plant bioconcentration rose 18.1% (<i>p</i> = 0.005), whereas shoot Se concentration and root-to-shoot transfer did not. With P supplied, inoculated plants removed 18.4% less Se and had root P 27.5% lower, consistent with P dependence. Se shortened root length by 34.3% without detectable shoot biomass cost and shifted GRSP between operationally defined fractions. At harvest, 77.5-95.1% of Se input remained in soil and removal never exceeded 5.6% (recovery 92.0 ± 2.6%); here, adding the fungus did not make up for the absence of P supply.

What the abstract reports: a two-month maize pot experiment on alkaline/calcareous soil, with or without *Diversispora eburnea*, crossing P supply and Se supply. Measured quantities named in the abstract are Se acquisition, plant-to-soil Se ratio, dry weight, shoot Se content, whole-plant bioconcentration, shoot Se concentration, root-to-shoot Se transfer, Se removal, root P, root length, GRSP fractions, and Se recovery.

Comparison with the field: the defined quantity is a 72-hour radiotracer phosphorus fraction reaching host roots. The abstract names no radiotracer, no 72-hour window, and no such fraction. "root-to-shoot transfer" is selenium. "root P 27.5% lower" is a root phosphorus contrast under inoculation with P supplied, not the defined fraction. The value 0.85 is scoped to ectomycorrhizal networks in temperate forest soils; this work is AMF (*Diversispora eburnea*) in maize.

Relevance: PARTIAL. AMF and phosphorus supply are experimental factors, and root P is named. The measured budget is selenium.

Disposition: REJECT for this field. The abstract does not measure `MY.phosphorus_transfer_efficiency`.

## Hypothesis stubs

| Rule | Stub | Verdict | Why |
|---|---|---|---|
| HX1 | The abstract gives numbers on a value-like scale; one may bear on MY.phosphorus_transfer_efficiency = 0.85. Falsifier: each number measures a different quantity from the field's scope.definition. | FALSIFIER_MET | Named numbers are Se and growth quantities, plus the design factors P 0/50 and Se 0/1 mg kg-1. None is the 72-hour radiotracer phosphorus fraction. |
| HX3 | The abstract states a ± spread; the field's own prose has no deviation candidate. Falsifier: the ± is for a different quantity than the field's value. | FALSIFIER_MET | The only ± is "recovery 92.0 ± 2.6%", which the sentence attaches to the Se budget at harvest. |
| HX4 | The abstract names biosphere-carried conditions (nutrient, soil) for MY, a BIOSPHERE dependency candidate. Falsifier: the condition is not one the entity depends on, or the dependency runs the other way. | FALSIFIER_NOT_MET | Phosphorus supply is named, and the abstract says "the fungal effect being conditional on P". `soil_phosphorus_availability` is a declared dependency of the touched field. The direction in the abstract is condition to plant/AMF outcome. |

HX4 does not, by itself, support a BIOSPHERE record edit. `ontology/relational/biosphere_reference.json` is a reference record, not a numeric field this abstract measures.

## Removed records

F1 NO_ABSTRACT is defined in `audit/2026-11-24/intake/weekly_intake.py` as "no abstract text in the record".

| Record as ingested | Snapshot | Abstract in snapshot | Live check 2026-12-30 | Removal |
|---|---|---|---|---|
| PMC13898831, source PMC, pmid null, doi null. Title: Functional hydrogel dressings for skin wound healing: from materials to clinical translation | `be_comb_geometry.json` | absent | Europe PMC title search also returns MED PMID 43237058, DOI 10.1093/burnst/tkag080, which does carry an abstract. That MED record is not the ingested hit. | F1 holds for the ingested PMC record. |
| PMC13898394, source PMC, pmid null, doi null. Title: How microbes could sustain life on the moon | `biosphere_recycling.json` | absent | Europe PMC title search also returns MED PMID 43236736, DOI 10.1093/femsml/uqag044, which does carry an abstract. That MED record is not the ingested hit. | F1 holds for the ingested PMC record. |

The two MED abstracts were read only to record that they exist. They are not added as candidates here.

F4 SEEN_IN_EARLIER_INTAKE: each of the nine works is a candidate in `intake/weekly/2026-12-21/intake.json` on main.

| Work | Earlier candidate id |
|---|---|
| PMID 43187701 | C:43187701:BE:collective_thermoregulation |
| DOI 10.64898/2026.12.15.774109 | candidate in 2026-12-21 `my_phosphorus` (pmid null) |
| PMID 43210313 | C:43210313:MY:phosphorus_transfer_efficiency |
| PMID 43201009 | C:43201009:MY:phosphorus_transfer_efficiency |
| PMID 43204913 | C:43204913:ROOT_NET:water_uptake_efficiency |
| PMID 43206679 | C:43206679:ROOT_NET:water_uptake_efficiency |
| PMID 43187994 | C:43187994:ROOT_NET:water_uptake_efficiency |
| PMID 43217083 | C:43217083:ROOT_NET:water_uptake_efficiency |
| PMID 43202190 | C:43202190:BIOSPHERE:- |

PMID 43238527 is not in any earlier `intake/weekly/*/intake.json` on main.

## Rejected candidate

PMID 43238527 is rejected for `MY.phosphorus_transfer_efficiency`. Reason: the abstract measures selenium biofortification on a calcareous soil. It does not report the field's 72-hour radiotracer phosphorus fraction.

## Proposed entity notes

No numeric update is proposed. No sourced addition to `ontology/plant/mycelium.json` is proposed. The abstract does not support a change to `phosphorus_transfer_efficiency` = 0.85, and it does not support writing a selenium field onto MY.

Registration of PMID 43238527 is left to the owner. This reading registers nothing.
