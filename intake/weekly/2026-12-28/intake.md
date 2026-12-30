# Weekly intake 2026-12-14 to 2026-12-28

Status: PROPOSED. Machine output; nothing in this file has been read or judged by a person.

Queries file sha256 `6800a68886ded85dd5f224acb80971e134ca68f61d5d0327136ba85c974f3f9c`. Source: Europe PMC REST.

| Query | State | Hits | Snapshot sha256 |
|---|---|---|---|
| be_comb_geometry | SAVED | 1 | e1914a4fcbf2f0f13b8ed1ac313c10ad944ae7f1ba5b8fd8d0ee10387e1a5efa |
| be_thermoregulation | SAVED | 1 | f2aa0d1b7bf618d91ce4ee08d00c286941c3d7da2dd3e5881d439d1a98e9f7d4 |
| my_phosphorus | SAVED | 4 | 46a8d821aa707e8108c073f8453d8f562670ec6f63c8613a7d6e67917f50abfd |
| root_water_uptake | SAVED | 4 | c2b1aaa0b706b3bf3a84f96aa123a8f909e93c686c2a96eee57afcc8362b2062 |
| biosphere_recycling | SAVED | 2 | 315777908eaa5ec2e3495f8d2dccf54df2bdc9c357a52b9c8db0c0656d938515 |

Kept 1, removed 11 {"F1 NO_ABSTRACT": 2, "F4 SEEN_IN_EARLIER_INTAKE": 9}, candidates 1, hypotheses 3 {"HX1": 1, "HX2": 0, "HX3": 1, "HX4": 1}

## Candidates awaiting a reader

| Work | Flags | Touches | Value | First quote candidate |
|---|---|---|---|---|
| PMID 43238527: Phosphorus Supply and Mycorrhizal Inoculation Affect Selenium Accumulation and the Plant-t | - | MY.phosphorus_transfer_efficiency | 0.85 | Phosphorus (P) supply and arbuscular mycorrhizal fungi (AMF) are proposed remedies, but whether they act on the same component is unresolved. |

## Hypothesis stubs (rule-generated, PROPOSED)

| Rule | Touches | Statement | Falsifier |
|---|---|---|---|
| HX1 | MY.phosphorus_transfer_efficiency | The abstract gives numbers on a value-like scale; one may bear on MY.phosphorus_transfer_efficiency = 0.85. | A reader finds each number measures a different quantity from the field's scope.definition. |
| HX3 | MY.phosphorus_transfer_efficiency | The abstract states a ± spread; the field's own prose has no deviation candidate. | A reader finds the ± is for a different quantity than the field's value. |
| HX4 | MY.phosphorus_transfer_efficiency | The abstract names biosphere-carried conditions (nutrient, soil) for MY, a BIOSPHERE dependency candidate. | A reader finds the condition is not one the entity depends on, or the dependency runs the other way. |
