Status: PROPOSED. WO-R1b record, 2026-12-03. Dated sidecar. No hash-pinned, adopted or verbatim file is edited.

Agent: Perplexity Computer. Model: Claude Opus 5.5 (self-report).
Order: WO-R1b, owner message 2026-12-03 17:19 CST, "moved from Manus; decided by evidence 2026-12-03".
Branch: #38's branch, manus/conflict/living-intelligence-database-25-20261202. Commits go on top of its head 25dfac1. #38 was already merged into main (fbeb6cc, 2026-12-03 17:33 UTC), so this goes to main as a new draft PR. Not merged.

Read first: #38 REVIEW.md (conflict-review/pr-25-2026-12-02/REVIEW.md); draft #44 RECEIPT.md (Claude's receipt for Kimi's WO-R5 return); the WO-R5 return itself on main (audit/2026-12-03/WO-R5_bee_sources.md, via #42).

# WO-R1b: bee canonical adoption, notes and gate

## What was already on main before this order

An earlier WO-R1 run did items 1, 4 (in part) and 5 today. It was done by Perplexity on GLM 5.3, a different session: see audit/2026-12-03/WO-R1-bee-canonical-adoption.md, commits 4012fe1 and 25dfac1, merged with #38. This order does not redo that work. It checks it, then adds what WO-R1b asks for that was missing:
- the WRONG_CITATION note in WO-R1b's exact wording;
- the correction text with the "area of an opening", ideal-only, "quite illusory" and Yang 2022 statements;
- the WO-R5 basis on the NO_SOURCE flags.

## Item 1: canonical adoption (checked, not redone)

- ontology/animal/bee.json is byte-identical to snapshots/original-head/ontology/animal/bee.json, sha256 d56b63acffadc1d04bab9efaa30b87b43cb3b7f6e74c45f7b79cbb136fcc04fb.
- provenance/BE.json is byte-identical to the original-head snapshot. It has 7 steps:
  - step 29bcd4671a6661b3654ff92900676fd3b0745ec9704d61361473779f231e7def is at index 6 (value 0.97, inputs 82b3eb83 and d7edcf68). It supersedes 36d6c752a8cd3b4b5028d0889311128673a3f7795f01ca78deea07fd70576bf2.
  - step 36d6c752 stays at index 0. Append-only holds.
- Logs: logs/item1_verify.log and logs/check_adoption.log. The second is the WO-R1 checker: 11 checks, exit 0.

## Item 2: WRONG_CITATION, beside main's citation

notes.json, note R1b-N1, sits beside two targets:
- ontology/animal/bee.json, attributes.hexagonal_cell_efficiency.scope.evidence.source;
- registry/sources.json, source id 82b3eb8372a3528ecd8d9a7727a15218d883dab31cc46bbd64ac73dbafe0123d.

Both hold the string "Hales (1999) 'Proof of the Honeycomb Conjecture', Discrete & Computational Geometry 36:5-69".

Note text:

    WRONG_CITATION -> Hales, "The Honeycomb Conjecture", Discrete Comput Geom 25:1-22 (2001), arXiv math/9906042, 2D perimeter only.

Checked 2026-12-03 against the arXiv abstract page (https://arxiv.org/abs/math/9906042):
- Journal reference: "Discr. Comput. Geom. 25:1-22 (2001)".
- Abstract: "any partition of the plane into regions of equal area has perimeter at least that of the regular hexagonal honeycomb tiling".

## Item 3: correction text

R1b-N1 correction_text:

    Fejes Toth (Bull. AMS 70:468-481, 1964): his ideal cell (two hexagons and two rhombi) saves "less than 0.35% of the area of an opening" per cell (p. 473), in ideal geometry only; with real wall width he calls the saving "quite illusory" (p. 473). It is not 0.35% of total wax or of cell surface. Natural combs hold up to ~18% Fejes Toth cells (Yang et al. 2022, Apidologie 53:6, doi 10.1007/s13592-022-00915-8); the paper's own words: "an average of no more than 18% Fejes Toth cells on natural combs".

Checked 2026-12-03 against the primary sources, because the #44 receipt says the archived Fejes Toth PDF was a stub and the quotes were not re-read there:
- Fejes Toth 1964, AMS PDF (https://www.ams.org/journals/bull/1964-70-04/S0002-9904-1964-11155-1/S0002-9904-1964-11155-1.pdf), pages 468-481. Both quotes are on p. 473:
  - "By building such cells the bees would save per cell less than 0.35% of the area of an opening (and a much smaller percentage of the surface-area of a cell)."
  - "Under such conditions the above "saving" is quite illusory."
  - The PDF text was read through a fetch service. The local download of the PDF returned a non-PDF page, so no PDF hash is recorded.
- Yang et al. 2022, Springer (https://doi.org/10.1007/s13592-022-00915-8). Apidologie 53, article 6. Abstract: "Both Chinese bees and Italian bees built an average of no more than 18% Fejes Toth cells on natural combs."
  - Dated note: the order's "up to ~18%" is kept as worded. The paper's 18% is an upper bound on the colony average, not a stated per-comb maximum, so the paper's own words are placed beside it.
  - Per comb type, the paper reports 0.54% to 14.48% (worker, drone and mixed combs, both species).

Not edited: the correction object already inside bee.json, adopted verbatim in WO-R1, still says "(<0.35%; 0.50% with 2.8° tilt, PMC11873813)". It lacks the "area of an opening" base, the ideal-only scope, "quite illusory" and Yang 2022. It stays byte-identical because the adoption check pins bee.json's sha256 to the archived snapshot. Its "0.50% with 2.8° tilt, PMC11873813" was not checked here.

## Item 4: NUMBER_PROVENANCE=NO_SOURCE, values stay

The note text on all three values: "NUMBER_PROVENANCE=NO_SOURCE (measured wax economy: NONE FOUND, WO-R5). Value stays."
- R1b-N2: core_attributes.efficiency_factor 0.97 and patterns[0].efficiency_factor 0.97. Register rows NP-O201 and NP-O202 already read NO_SOURCE (WO-R1). They are not rewritten; the WO-R5 basis sits here.
- R1b-N3: attributes.hexagonal_cell_efficiency.value 0.97 and BE step 29bcd467 (value 0.97). Main has no register row. Open draft #40 proposes NP-O226 and NP-P226; it is not merged and was not touched.
- The basis is WO-R5 (Kimi, audit/2026-12-03/WO-R5_bee_sources.md, section 2): "NONE FOUND" for a measured volume-per-wax-mass comparison. Kimi defines that as the outcome of its searches only, not as proof that no measurement exists.
- All three values are still 0.97 (checks/check_r1b.py).

## Item 5: confidence-envelope / schema mismatch

This is already on its own branch: open draft #39, perplexity/confidence-envelope-projection-20261203, head f63a8ee.
- registry/confidence_records.json there is unchanged from main.
- The projection is added as a separate file (registry/projections/confidence_records.schema-v0.4.0.json).
- Both versions are kept. Nothing is repaired in place.
Not touched by this order.

## Item 6: gate

- Command: audit/2026-11-24/reference/run_all.py, run on the canonical tree.
- Environment: Python 3.14.8 in a venv with jsonschema 4.26.0. System Python has no jsonschema, so the six pin lines would report NOT_RUN.
- Before the sidecar (25dfac1): exit 0, 13 lines, 0 failing. v0.6 current: ERROR 0, INFO 7; stored findings reproduce. Log: logs/run_all-pre.log.
- After the sidecar (this commit): exit 0, 13 lines, 0 failing. v0.6 current: ERROR 0, INFO 7; stored findings reproduce. Log: logs/run_all.log.
- checks/check_r1b.py: target files unchanged against 25dfac1, every note target resolves, values stay 0.97, required phrases present. Log: logs/check_r1b.log.
- trace_check.py reads the repository's own bee.json, through its repo-relative path. No LID_BEE was set.

## What this does not establish

- It does not re-measure any bee cell or validate any 0.97 value. NO_SOURCE says only that no located source supports the number; it does not say the number is wrong.
- It does not show what "36:5-69" refers to.
- It does not show whether the PMC11873813 tilt figure in the adopted correction is right.
- run_all PASS shows trace reproducibility on these files, not that the science is true.
- The earlier WO-R1 was by Perplexity on GLM 5.3; this order was run by Perplexity on Claude Opus 5.5, and the #44 receipt was filed by Claude. Different models are involved, but none of this is an independent review of the bee claims.
