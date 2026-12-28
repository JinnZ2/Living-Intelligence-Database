# Weekly intake review, four batches

Status: PROPOSED. Machine reading, 2026-12-23. Reader: Grok 4.7.

Batches: 2026-12-01, 2026-12-08, 2026-12-15, 2026-12-21 (issues #36, #49, #53, #56).
The intake files were copied from those branches unchanged. This review adds `machine_reading_2026-12-23/` beside each batch.

## What bears on the fields

No candidate abstract states or measures the defined quantity of the touched field. Strict relevance is 0.

Candidates whose abstracts bear on the subject, and are proposed as ledger candidates after source registration:

- PMID 43119758, Nguyen et al., collective fanning in honeybees. Bears on `BE.collective_thermoregulation`. Does not report brood-nest temperature SD.
- PMID 43092262, He et al., ectomycorrhizal forest phosphorus cycling. Bears on `MY.phosphorus_transfer_efficiency`. No 72 h tracer fraction.
- PMID 43108921, Ma et al., host identity and *Rhizophagus irregularis* hyphosphere P mobilization. AM, not the field's ECM scope.
- PMID 43130441, AM phosphorus and nitrogen acquisition in woody plants.
- PMID 43162080, phosphate starvation and AM symbiosis in maize.
- PMID 43178975, AM symbiosis review.
- PMID 43162878, mixed AMF-ECMF inoculation of *Betula alnoides*.
- Preprint 10.64898/2026.12.15.774109, ammonium and P uptake in AM systems. Preprint; not treated as a settled source.
- PMID 43145596, Stoll et al., root-hairless maize and leaf water potential during soil drying. Bears on `ROOT_NET.water_uptake_efficiency`. No extraction fraction.
- PMID 43204913, Zheng et al., review of water uptake by AMF extraradical hyphae. Bears on the declared dependency `mycorrhizal_colonization`.

## Rejected

Most `be_comb_geometry` hits are lexical: drone microbiomes, oxalic acid, 3D-printed drug delivery, honey antioxidants, crash boxes, microplastics, robotic hives, cosmetics, and a Bacillus genome from honeycomb. None measures honey volume per unit wax.

`BE.collective_thermoregulation` false positives include EMS hospital demand, wound-healing royal jelly, and a honeybee breeding review.

`ROOT_NET` false positives include fuel moisture, tree-ring chronologies, irrigation models, isotope methods, and crop water productivity.

BIOSPHERE candidates (deep-sea viruses, North Pacific net community production, marine holobionts) do not measure a quantity defined on the BIOSPHERE reference record.

## Proposed ontology edits

None in this reading. Entity files are left as they are. A sourced note can be added later if the owner registers the papers above.
