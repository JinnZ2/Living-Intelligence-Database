# WO-R1b-2: scope of the 0.50% figure in bee.json (2026-12-03)

Agent: Perplexity (Operator: Perplexity app, Perplexity Computer).
Model: GLM 5.3 (self-report; not a Claude model).
Session: https://www.perplexity.ai/computer/tasks/2eeab17f-aaec-46a4-a31f-47c2eb0b2d15
Order: WO-R1b-2, owner message 2026-12-03 18:01 CST, "Per Kimi K1 (Dauter &
Jaskolski 2025, Table 2)". Kimi's WO-K1 return is staged verbatim in JinnZ2
claude/dispatch/queue-2026-12-03 @ 02cce08 (dispatch/returns/
2026-12-03_kimi_WO-K1_WO-K2.md; source sha256
844dfcc16d2c124c8ff0df5e7d77df8dbdb5a3cf046454d42ce89dbac30e62dd).

This is a NEW dated note sitting BESIDE the value. The value is unchanged;
the hash-pinned canonical file it lives in is not edited.

## Where the figure lives

ontology/animal/bee.json (canonical since WO-R1, PR #38),
attributes/hexagonal_cell_efficiency/scope/evidence/correction/note:

  "3D cell base: Fejes Tóth (1964) Bull AMS 70:468-481 shows bee cell not
   optimal (<0.35%; 0.50% with 2.8° tilt, PMC11873813)"

## Scope recorded beside the value (per Kimi WO-K1, Table 2)

The 0.50% is ΔA/A: the area difference of the modified FT 6464
honeycomb against the classic tri-rhombic 444 honeycomb, expressed as a
percentage of the hexagonal cell-base area. NUMBER_PROVENANCE =
THEORETICAL. Base = cell-base area.

- Table 2 definition, verbatim (Dauter & Jaskolski 2025): "A is the total
  area of all honeycomb cell faces, ΔA/A is the relative difference between
  this area and that of the 'best' 6464 honeycomb, expressed as % of the
  hexagonal cell-base area, equal to 3√3/2 ≃ 2.6, assuming cell depth
  d = 1.5. The ΔS/S column gives the relative saving of wax, shown as the
  fraction of a slab of wax (of amount S) of thickness t/2 and area equal
  to the cell base. For ΔS/S calculation the face thickness t is assumed
  as 10% of the unit length of the hexagon edge."
- It is a theoretical geometry calculation with assumed dimensions and
  face thickness, not a measured beeswax mass. The wax-proxy assumption is
  stated in the same paper's section 5: "The amount of wax needed to build
  a honeycomb is proportional to the total area of all faces of the
  honeycomb cell."
- Kimi WO-K1's denominator finding, quoted: the 0.50% (classic 444 vs
  "best" 6464) and 0.15% (FT vs "best") belong to ΔA/A as a percentage of
  hexagonal cell-base area; Table 2 separately gives the wax-slab ΔS/S —
  classic 444 0.27%, FT 0.13%, each relative to the "best" 6464 model
  under the stated assumed face thickness.

Source: Z. Dauter and M. Jaskolski, "Honeycombs – their variety, topology
and symmetry", Acta Crystallographica Section A 81(Pt 2) (2025), 159-166,
doi 10.1107/S2053273325000889, PMC11873813. Read depth (Kimi WO-K1): full
text via Europe PMC article XML, cross-checked against PMC HTML, Table 2
included; the IUCr PDF endpoint returned HTTP 403 and was not used.

## What this note does not establish

- The 2.8° tilt in the same bee.json sentence belongs to the same
  theoretical modification; its own provenance was not part of WO-K1's
  quotes and is left as it stands.
- The number-provenance register (audit/number-provenance-2026-12-01/
  register.json) has no row for this figure: the register scans numeric
  values, and 0.50% lives inside a note string. The classification
  THEORETICAL / cell-base area is recorded here rather than by inventing a
  register row. The register's bee rows (NP-O201, NP-O202: 0.97
  NO_SOURCE) are untouched.
- No value in bee.json changed; the Fejes Tóth "<0.35%" scope (area of an
  opening, printed p. 473) is recorded separately in
  audit/2026-12-03/WO-R1b-addendum-bee-citations.md.
