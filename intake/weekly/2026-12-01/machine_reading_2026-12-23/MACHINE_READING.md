# Machine reading of the weekly intake 2026-12-01

Status: PROPOSED. `reading_state: MACHINE_READ_NOT_REVIEWED`. Reader: Grok 4.7, Cursor cloud agent. Date: 2026-12-23.

This is not a person's reading, and it is not an owner decision. No `claim_support` or `number_support` is written. `intake.json`, `intake.md`, and `snapshots/` are unchanged.

Scope: each candidate abstract was read. Full texts were not opened.

Intake sha256: `ed57e6c16e3fc1e84cb161b5ee92b4892d79e504ede07ebd5716c93324683c98`.

## Summary

- Candidates: 17
- RELEVANT: 0. No abstract states the touched field's defined quantity.
- PARTIAL: 6
- NOT_RELEVANT: 11
- Dispositions: {"REJECT": 13, "NEEDS_FULL_TEXT_READER": 2, "ACCEPT_FOR_LEDGER_CANDIDACY": 2}

## Per-candidate readings

| Work | Touches | What the abstract reports | Relevance | Disposition |
|---|---|---|---|---|
| 43101238: Amplicon-based microbiome profiling of honey bee drones and dandelions-the role  | BE.hexagonal_cell_efficiency | Drone and dandelion microbiomes and antimicrobial resistance. | NOT_RELEVANT: No comb geometry, wax mass, or honey volume. | REJECT |
| 43090504: Machine Learning Prediction of Oxalic Acid-Equivalent Residue on Honey Bees (&lt | BE.hexagonal_cell_efficiency | Oxalic-acid residue prediction on honey bees. | NOT_RELEVANT: Acaricide residue, not cell tessellation. | REJECT |
| 43093662: 3D-Printing Drug Delivery Systems for the Treatment of Infectious Diseases: Curr | BE.hexagonal_cell_efficiency | Review of 3D-printed drug delivery. | NOT_RELEVANT: Matched on printing/geometry language; not honeybee comb. | REJECT |
| 43081396: Antioxidants and Trace Elements in Honey: A Positive Balance for Honeybees and B | BE.hexagonal_cell_efficiency | Antioxidants and trace elements in honey. | NOT_RELEVANT: Honey composition, not wax economy or cell shape. | REJECT |
| 43082643: Effect of Criterion Dependence on the Selection of Biomimetic Crash Boxes: A Mul | BE.hexagonal_cell_efficiency | Finite-element crash boxes with biomimetic sections. | NOT_RELEVANT: Engineering absorber selection; no honeybee wax measurement. | REJECT |
| 43071390: Micro/Nanoplastics: Structural Transformations, Reactivity Migration, and Emergi | BE.hexagonal_cell_efficiency | Review of micro/nanoplastic aging and transport. | NOT_RELEVANT: No honeycomb or wax economy. | REJECT |
| 43090553: Eusociality Shapes Honeybee Breeding: Genetic, Environmental and Temporal Driver | BE.collective_thermoregulation | Narrative review of honeybee breeding and eusociality. | NOT_RELEVANT: Colony genetics and breeding; no brood-nest temperature series. | REJECT |
| 43082195: Effects of heat stress on honey bee physiology and gut microbiome under laborato | BE.collective_thermoregulation | Individual honey bees held at control, heat-stress, and heat-shock temperatures; physiology and gut microbiome. | PARTIAL: Heat acts on individual bees. The field is the SD of brood-nest temperature around 35 C across ambient -30 to +45 C. No such series is in the abstract. | NEEDS_FULL_TEXT_READER |
| 43092639: Air-Based Monitoring of Honey Bee Colony Diseases Using In-Hive Sensing and Mach | BE.collective_thermoregulation | In-hive sensing of VOCs, gases, temperature, humidity, and pressure for disease classification. | PARTIAL: Hive temperature is sensed, but the abstract reports a monitoring framework, not brood-nest temperature SD. | REJECT |
| 43104427: Environmental and system-level factors associated with emergency medical service | BE.collective_thermoregulation | EMS utilization and environmental factors in cardiopulmonary emergencies. | NOT_RELEVANT: Lexical match on temperature/humidity; not a honeybee colony. | REJECT |
| 43093206: From Nature to Nanotechnology: The Role of Selected Natural Compounds and Nanoma | BE.collective_thermoregulation | Review of natural compounds, including royal jelly, for wound care. | NOT_RELEVANT: Therapeutic use of bee products; no colony thermoregulation. | REJECT |
| 43092262: Ectomycorrhizal Fungi as Drivers of Forest Phosphorus Cycling: A Synthesis of Mi | MY.phosphorus_transfer_efficiency | Synthesis of how ectomycorrhizal fungi mobilize mineral P and transfer it to forest hosts. | PARTIAL: Same fungal group and P-transfer subject as the field. No radiotracer fraction and no 72 h window. | ACCEPT_FOR_LEDGER_CANDIDACY |
| 43108921: Plant host identity shapes the taxonomic composition and functional potential of | MY.phosphorus_transfer_efficiency | Host identity shapes the hyphosphere microbiome of Rhizophagus irregularis and P mobilization. | PARTIAL: AM, not the field's ECM temperate-forest scope. No transfer fraction. | ACCEPT_FOR_LEDGER_CANDIDACY |
| 43069007: Combined Rhizophagus irregularis and Bacillus megaterium inoculation enhances ro | ROOT_NET.water_uptake_efficiency | Maize inoculated with R. irregularis and B. megaterium under K deficiency and drought; root hydraulics. | PARTIAL: Root hydraulics and mycorrhizal colonization are named. No fraction of available soil water per unit root length. | NEEDS_FULL_TEXT_READER |
| 43075482: Cropland recovery after degradation: soil legacies, nutrient constraints and evi | ROOT_NET.water_uptake_efficiency | Mini-review of cropland recovery, hydraulic hysteresis, and root water and nutrient uptake. | PARTIAL: Names root water uptake. No measured extraction fraction. | REJECT |
| 43092223: From Water Status to Hydraulic Performance: Synthesizing Responses to Water Defi | ROOT_NET.water_uptake_efficiency | Review of soybean and bean water status and hydraulic performance under deficit. | NOT_RELEVANT: Tissue water status and embolism, not the defined root extraction fraction. | REJECT |
| 43091688: From Setpoints to System Dynamics: Integrating Light, CO&lt;sub&gt;2&lt;/sub&gt; | ROOT_NET.water_uptake_efficiency | Controlled-environment setpoints for light, CO2, and fertigation. | NOT_RELEVANT: Growth-chamber control; no root water-uptake measurement. | REJECT |

## Proposed entity notes

No numeric update is proposed. No abstract measured `BE.hexagonal_cell_efficiency`, the brood-nest temperature SD in `BE.collective_thermoregulation`, the 72-hour radiotracer fraction in `MY.phosphorus_transfer_efficiency`, or the root extraction fraction in `ROOT_NET.water_uptake_efficiency`.

Where disposition is ACCEPT_FOR_LEDGER_CANDIDACY, the abstract bears on the subject of the field and is worth an outside reader's ledger entry after the source is registered. Registration is left to the owner.

