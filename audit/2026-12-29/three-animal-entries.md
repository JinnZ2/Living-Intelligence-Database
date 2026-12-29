# Three animal entries, 2026-12-29

Status: OBSERVED where a source is named as read, DERIVED where marked. Reader: Claude, for the owner. Base: main `1c53368`. Not yet reviewed by a second family.

| entry | before | now |
|---|---|---|
| `WOOD_FROG` | not in the repo | new |
| `MANTIS_SHRIMP` | one sentence on the eye, added 2026-12-23 | 8 channels, contest gate, strike order, 12 measured values |
| `SNAP_SHRIMP` | one sentence on the bubble, added 2026-12-23 | 5 channels, goby pairing, snap order, 10 measured values |

The earlier descriptions are kept in `metadata.replaced_text`. Links on the two older entries are unchanged.

## Shape of each record

- `gate_sensing`: what limit is sensed, by what early signal, how far ahead, and what the animal does.
- `metadata.measured_values`: each number with unit, conditions, species where given, and source.
- `metadata.void`: each slot looked for and not found, with the reason. Nothing is dropped silently.
- Depth of reading is in every citation. Five papers were read in full; the rest are abstracts.

## Wood frog: three common readings checked

| reading | result |
|---|---|
| The skin senses the cold early | Partly. The skin is where it starts, but the trigger is ice already forming, not a forecast. A frog as cold without ice makes no extra glucose |
| The core is protected while the outer layer takes the damage | Not as stated. The core is delayed and thaws first, but it freezes too and the heart stops. No source read shows the outside taking damage on the core's behalf. Dying skin was seen in frogs cooled too fast, and some of those died |
| Shape is held, so restart is a resume | Partly. Structure mostly holds. Function returns in stages over hours, the thaw releases as much CO2 as the freeze did, and endurance is still 40% down at 96 h |

## How complete the restart is

- Found: heart within 1 h, nerve about 5 h, righting 14 h, mating 16 to 24 h, normal behaviour 24 h, endurance not back at 96 h.
- VOID: memory after thaw, when endurance returns, performance after many cycles or winters, cost in joules.
- Survival depends on how cold, how fast, how long and which population, so no single survival figure is given.

## Wood frog, not a toad

The American toad was killed by 24 h of freezing in the study where the wood frog and three other frogs survived (Storey 1986, PMID 2870854).

## Disagreements kept

- Frog calf muscle after thaw: no loss of force (PMID 1858939) against reduced function (PMID 18084769).
- Cooling rate: deaths at -0.30 C per hour and faster in the lab (PMID 1939737) against survival at -0.35 to -1.6 C per hour in Alaska after several cycles (PMID 27327184).
- Snapping shrimp jet: 6.5 m/s mean of maxima against about 17 m/s used for scaling, both in PMID 24244273.
- Mantis shrimp colour: recognition only (PMID 24458639) against some comparison as well (PMID 39670570).

## Anchor point

Not settled by evidence: `lead_time` for the frog is entered as 20 h, ice onset to heart stop. It could be read as null, since the lead ahead of tissue damage is unmeasured. Entered because it is measured and it is the time the animal has to finish the work. Circle back if a source gives time to damage.

## Provenance chain

`scripts/provenance_chain.py build` was not run for these entries. On this base it also appends steps for other entities, which is separate work.
