# Machine reading of the weekly intake 2026-12-08

Status: PROPOSED. `reading_state: MACHINE_READ_NOT_REVIEWED`. Reader: Grok 4.7, Cursor cloud agent. Date: 2026-12-23.

This is not a person's reading, and it is not an owner decision. No `claim_support` or `number_support` is written. `intake.json`, `intake.md`, and `snapshots/` are unchanged.

Scope: each candidate abstract was read. Full texts were not opened.

Intake sha256: `7db9252060b4d1a5e51179f257ad55b8481d0047671dadf06f19acadc7b8c837`.

## Summary

- Candidates: 26
- RELEVANT: 0. No abstract states the touched field's defined quantity.
- PARTIAL: 13
- NOT_RELEVANT: 13
- Dispositions: {"REJECT": 19, "ACCEPT_FOR_LEDGER_CANDIDACY": 5, "NEEDS_FULL_TEXT_READER": 2}

## Per-candidate readings

| Work | Touches | What the abstract reports | Relevance | Disposition |
|---|---|---|---|---|
| 43101238: Amplicon-based microbiome profiling of honey bee drones and dandelions-the role  | BE.hexagonal_cell_efficiency | Drone and dandelion microbiomes and antimicrobial resistance. | NOT_RELEVANT: No comb geometry, wax mass, or honey volume. | REJECT |
| 43090504: Machine Learning Prediction of Oxalic Acid-Equivalent Residue on Honey Bees (&lt | BE.hexagonal_cell_efficiency | Oxalic-acid residue prediction on honey bees. | NOT_RELEVANT: Acaricide residue, not cell tessellation. | REJECT |
| 43112699: Integrated robotic agent for vibration-based interaction with honeybees. | BE.hexagonal_cell_efficiency | Robotic sensing and generation of vibrations on honeycombs. | PARTIAL: Uses honeycomb as a substrate for vibration. Does not measure wax mass or honey volume. | REJECT |
| 43093662: 3D-Printing Drug Delivery Systems for the Treatment of Infectious Diseases: Curr | BE.hexagonal_cell_efficiency | Review of 3D-printed drug delivery. | NOT_RELEVANT: Matched on printing/geometry language; not honeybee comb. | REJECT |
| 43081396: Antioxidants and Trace Elements in Honey: A Positive Balance for Honeybees and B | BE.hexagonal_cell_efficiency | Antioxidants and trace elements in honey. | NOT_RELEVANT: Honey composition, not wax economy or cell shape. | REJECT |
| 43082643: Effect of Criterion Dependence on the Selection of Biomimetic Crash Boxes: A Mul | BE.hexagonal_cell_efficiency | Finite-element crash boxes with biomimetic sections. | NOT_RELEVANT: Engineering absorber selection; no honeybee wax measurement. | REJECT |
| 43071390: Micro/Nanoplastics: Structural Transformations, Reactivity Migration, and Emergi | BE.hexagonal_cell_efficiency | Review of micro/nanoplastic aging and transport. | NOT_RELEVANT: No honeycomb or wax economy. | REJECT |
| 43090553: Eusociality Shapes Honeybee Breeding: Genetic, Environmental and Temporal Driver | BE.collective_thermoregulation | Narrative review of honeybee breeding and eusociality. | NOT_RELEVANT: Colony genetics and breeding; no brood-nest temperature series. | REJECT |
| 43119758: Social context buffers individual impairment to sustain collective behaviour. | BE.collective_thermoregulation | Honeybee social context and collective fanning after individual impairment (oxytetracycline). | PARTIAL: Collective thermoregulatory behaviour in Apis mellifera. The abstract does not report brood-nest temperature SD. | ACCEPT_FOR_LEDGER_CANDIDACY |
| 43092639: Air-Based Monitoring of Honey Bee Colony Diseases Using In-Hive Sensing and Mach | BE.collective_thermoregulation | In-hive sensing of VOCs, gases, temperature, humidity, and pressure for disease classification. | PARTIAL: Hive temperature is sensed, but the abstract reports a monitoring framework, not brood-nest temperature SD. | REJECT |
| 43082195: Effects of heat stress on honey bee physiology and gut microbiome under laborato | BE.collective_thermoregulation | Individual honey bees held at control, heat-stress, and heat-shock temperatures; physiology and gut microbiome. | PARTIAL: Heat acts on individual bees. The field is the SD of brood-nest temperature around 35 C across ambient -30 to +45 C. No such series is in the abstract. | NEEDS_FULL_TEXT_READER |
| 43104427: Environmental and system-level factors associated with emergency medical service | BE.collective_thermoregulation | EMS utilization and environmental factors in cardiopulmonary emergencies. | NOT_RELEVANT: Lexical match on temperature/humidity; not a honeybee colony. | REJECT |
| 43093206: From Nature to Nanotechnology: The Role of Selected Natural Compounds and Nanoma | BE.collective_thermoregulation | Review of natural compounds, including royal jelly, for wound care. | NOT_RELEVANT: Therapeutic use of bee products; no colony thermoregulation. | REJECT |
| 43130441: Arbuscular mycorrhizal regulation of phosphorus and nitrogen acquisition in wood | MY.phosphorus_transfer_efficiency | Review of AM regulation of P and N acquisition in woody plants. | PARTIAL: Mycorrhizal P acquisition. AM woody plants, not the stated ECM scope; no tracer fraction. | ACCEPT_FOR_LEDGER_CANDIDACY |
| 43092262: Ectomycorrhizal Fungi as Drivers of Forest Phosphorus Cycling: A Synthesis of Mi | MY.phosphorus_transfer_efficiency | Synthesis of how ectomycorrhizal fungi mobilize mineral P and transfer it to forest hosts. | PARTIAL: Same fungal group and P-transfer subject as the field. No radiotracer fraction and no 72 h window. | ACCEPT_FOR_LEDGER_CANDIDACY |
| 10.21203/rs.3.rs-11919329/v1: Carbon-budget dynamics of a closed ecological reactor model. II. Fungal organic- | MY.phosphorus_transfer_efficiency | Preprint model of fungal organic-matter decay and P remobilisation in a closed ecological reactor. | PARTIAL: Fungal P remobilisation in a model. Not a field mycorrhizal transfer fraction. Preprint. | NEEDS_FULL_TEXT_READER |
| 43138303: Depth-dependent root exudation strategy for bedrock phosphorus acquisition and u | MY.phosphorus_transfer_efficiency | Sagebrush deep-root exudation and bedrock P acquisition. | PARTIAL: Plant P acquisition from bedrock. No mycorrhizal transfer fraction. | REJECT |
| 43120938: Plant Microbiome Responses to Multi-Driver Climate Stress: Mechanisms, Cross-Kin | MY.phosphorus_transfer_efficiency | Review of plant microbiome responses to climate stress, including nutrient mobilization. | PARTIAL: Mentions microbiomes and nutrients. No mycorrhizal P transfer measurement. | REJECT |
| 43108921: Plant host identity shapes the taxonomic composition and functional potential of | MY.phosphorus_transfer_efficiency | Host identity shapes the hyphosphere microbiome of Rhizophagus irregularis and P mobilization. | PARTIAL: AM, not the field's ECM temperate-forest scope. No transfer fraction. | ACCEPT_FOR_LEDGER_CANDIDACY |
| 43145596: Root-hairless maize shows a larger and faster response of leaf water potential t | ROOT_NET.water_uptake_efficiency | Root-hairless maize (rth3) leaf water potential during soil drying versus wild type. | PARTIAL: Root hairs and soil drying bear on root water uptake. No extraction fraction per unit root length. | ACCEPT_FOR_LEDGER_CANDIDACY |
| 43075482: Cropland recovery after degradation: soil legacies, nutrient constraints and evi | ROOT_NET.water_uptake_efficiency | Mini-review of cropland recovery, hydraulic hysteresis, and root water and nutrient uptake. | PARTIAL: Names root water uptake. No measured extraction fraction. | REJECT |
| 43092223: From Water Status to Hydraulic Performance: Synthesizing Responses to Water Defi | ROOT_NET.water_uptake_efficiency | Review of soybean and bean water status and hydraulic performance under deficit. | NOT_RELEVANT: Tissue water status and embolism, not the defined root extraction fraction. | REJECT |
| 43107401: Daily ecohydrological responses of live fuel moisture across five live fuel type | ROOT_NET.water_uptake_efficiency | Live fuel moisture across five fuel types. | NOT_RELEVANT: Fuel moisture, not root water extraction. | REJECT |
| 43094667: Contrasting microbial and environmental associations link water availability to  | ROOT_NET.water_uptake_efficiency | Soil multifunctionality and water availability associations. | NOT_RELEVANT: Soil functions; no root uptake fraction. | REJECT |
| 43091688: From Setpoints to System Dynamics: Integrating Light, CO&lt;sub&gt;2&lt;/sub&gt; | ROOT_NET.water_uptake_efficiency | Controlled-environment setpoints for light, CO2, and fertigation. | NOT_RELEVANT: Growth-chamber control; no root water-uptake measurement. | REJECT |
| 43116183: Exploring viral diversity and functions in the deep-sea sediments of the Bay of  | BIOSPHERE.None | Viral diversity and functions in Bay of Bengal deep-sea sediments. | PARTIAL: Biosphere-scale microbial recycling context. BIOSPHERE has no numeric field; no waste-cycling quantity from the reference record is measured. | REJECT |

## Proposed entity notes

No numeric update is proposed. No abstract measured `BE.hexagonal_cell_efficiency`, the brood-nest temperature SD in `BE.collective_thermoregulation`, the 72-hour radiotracer fraction in `MY.phosphorus_transfer_efficiency`, or the root extraction fraction in `ROOT_NET.water_uptake_efficiency`.

Where disposition is ACCEPT_FOR_LEDGER_CANDIDACY, the abstract bears on the subject of the field and is worth an outside reader's ledger entry after the source is registered. Registration is left to the owner.

