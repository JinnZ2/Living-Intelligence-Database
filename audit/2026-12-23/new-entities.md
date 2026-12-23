# New entities, 2026-12-23

Status: PROPOSED. Reader: Grok 4.7.

Each record cites a source checked for this batch. No efficiency number was invented. Where a source was a book, the record uses the book for identification and does not copy unread numeric properties.

## Geology category

Geology is a new category, `ontology/geology/`, with `schemas/geology.schema.json`.

Crystal stays the lattice and mineral category. Its schema requires `"ontology": "crystal"`, and the manifest describes crystal as lattice resonance, piezoelectric behaviour, and structural logic. Soil, aquifers, karst, rivers, dunes, permafrost, and plate motion are Earth processes and bodies. Filing them as crystals would put them in the wrong category. The pipeline validates a directory only when `schemas/<directory>.schema.json` exists, so the new category has its own schema. `PIPELINE_GUIDE.md` keeps its earlier table and adds a dated note.

## Animal (11)

- NAKED_MOLE Naked mole-rat
- BEAVER Beaver
- MEERKAT Meerkat
- STARLING Starling flock
- SNAP_SHRIMP Snapping shrimp
- ARCHERFISH Archerfish
- MANTIS_SHRIMP Mantis shrimp
- ELECTRIC_EEL Electric eel
- HONEYGUIDE Greater honeyguide
- PRAIRIE_DOG Gunnison's prairie dog
- LYREBIRD Superb lyrebird

## Plant (12)

- KELP Kelp forest
- SEAGRASS Seagrass
- SAGUARO Saguaro and desert succulents
- BRISTLECONE Bristlecone pine
- CARNIV_PLANT Carnivorous plant
- DODDER Dodder
- RESURRECTION Resurrection plant
- SPHAGNUM Sphagnum
- ANT_ACACIA Ant-acacia
- PLANT_ION Plant membrane ion transport
- AQUAPORIN Plant aquaporin
- ECM Ectomycorrhiza

## AI (10)

- TRANSFORMER Transformer
- DIFFUSION Diffusion model
- CNN Convolutional network
- LSTM Long short-term memory
- RAG Retrieval-augmented generation
- ALPHAGO Policy-value tree search
- MOE Mixture of experts
- ECHO_STATE Echo state network
- BAYES_NET Bayesian network
- ACO Ant colony optimization

## Energy (6)

- ELECTROSTATIC Electrostatic field
- BIOELECTRIC Bioelectric field
- GEOMAGNETIC Geomagnetic recording in oceanic crust
- POROUS_FLOW Porous-media flow
- OSMOTIC Osmotic and membrane water gradient
- CHEM_GRAD Chemical gradient

## Crystal (12)

- CALCITE, HALITE, GYPSUM, MAGNETITE, ICE, GRAPHITE, FELDSPAR, MICA, PYRITE, OLIVINE, ZIRCON, APATITE

## Geology (7)

- PLATE Plate tectonics
- SOIL Soil
- AQUIFER Aquifer
- KARST Karst
- FLUVIAL Fluvial system
- DUNE Sand dune
- PERMAFROST Permafrost

## Counts

58 new entities. Animal is 11 and energy is 6 because further candidates were not given a source checked in this batch. No padding records were added.

## Validation

`./pipeline.sh`: 183 passed, 0 failed, 0 skipped. Index: 182 entities, 680 relations. Two known held links remain.
