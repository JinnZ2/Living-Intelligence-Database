# WO-R1: bee canonical adoption record (2026-12-03)

Agent: Perplexity (Operator: Perplexity app, Perplexity Computer).
Model: GLM 5.3 (self-report; not a Claude model).
Session: https://www.perplexity.ai/computer/tasks/2eeab17f-aaec-46a4-a31f-47c2eb0b2d15
Order: WO-R1, owner message 2026-12-03 11:29 CST ("owner delegated to evidence
2026-12-03"). This note is a dated sidecar; no hash-pinned or verbatim original
text was edited.

## 1. Decision and what was adopted

The owner delegated the PR #25 / PR #38 canonical decision to evidence on
2026-12-03. Evidence check (below) confirmed the correction, so the
original-head versions archived in
conflict-review/pr-25-2026-12-02/snapshots/original-head/ were adopted as
canonical in commit 4012fe1 (branch of PR #38, on top of 9b6efd8):

- ontology/animal/bee.json — adopted verbatim from the snapshot
  (sha256 d56b63acffadc1d04bab9efaa30b87b43cb3b7f6e74c45f7b79cbb136fcc04fb;
  main's prior version was
  c7ab64502669fe038b07d541c7c0f6d4f0f5501b8f096eed308e7a952d37d2c9 and remains
  in git history and in the preservation snapshots).
- provenance/BE.json — appended step
  29bcd4671a6661b3654ff92900676fd3b0745ec9704d61361473779f231e7def
  (inputs 82b3eb83..., d7edcf68...; value 0.97; supersedes
  36d6c752a8cd3b4b5028d0889311128673a3f7795f01ca78deea07fd70576bf2, which
  stays in place — append-only per the registry revision rule).
- provenance/INDEX.json — adopted verbatim from the snapshot (BE steps 7,
  declared_pre_run 6bd80a940612b95554ef276e6e86a9854668b19b).

The archive copies under conflict-review/ stay untouched.

## 2. Evidence verified (2026-12-03)

- Hales, T. C. "The Honeycomb Conjecture", Discrete Comput Geom 25:1-22
  (2001). doi 10.1007/s004540010071, arXiv math/9906042. Verified against the
  Springer record and the arXiv abstract: the theorem is a 2D result about the
  perimeter of a plane partition into equal areas. No volume/wax ratio.
- Fejes Toth, L. "What the bees know and what they do not know", Bull. AMS 70
  (1964) 468-481. Verified against the AMS journal contents page
  (https://community.ams.org/journals/bull/1964-70-04/) and the article PDF
  (https://www.ams.org/journals/bull/1964-70-04/S0002-9904-1964-11155-1/):
  a more economical 3D cell than the bees build (two hexagons and two rhombi),
  i.e. the bee cell is not volume-optimal.

Scope: this record verifies the citations and their claims as stated. It does
not re-measure bee cell geometry, and it does not validate the 0.97 numbers
(see section 4).

## 3. WRONG_CITATION note (append; original text not edited)

The provenance step input registered in registry/sources.json as
82b3eb8372a3528ecd8d9a7727a15218d883dab31cc46bbd64ac73dbafe0123d is the
string:

    Hales (1999) 'Proof of the Honeycomb Conjecture', Discrete & Computational
    Geometry 36:5-69

Recorded as WRONG_CITATION. No such paper exists: Hales's honeycomb proof is
"The Honeycomb Conjecture", Discrete Comput Geom 25:1-22 (2001), doi
10.1007/s004540010071 (also as arXiv math/9906042, 1999 preprint — the 1999
date in the string matches the preprint year, not a journal issue). What, if
anything, the "36:5-69" page span refers to was not identified and is left
unresolved. The hash-pinned entry in registry/sources.json is unchanged; this
note sits beside it. The appended step 29bcd467 correctly carries both
82b3eb83... (the wrong citation, kept for the record) and d7edcf68... (Hales
2001, the correct source) as inputs.

## 4. NUMBER_PROVENANCE = NO_SOURCE flags (values stay, flags beside them)

The owner order: "Flag efficiency_factor 0.97 and hexagonal_cell_efficiency
0.97: NUMBER_PROVENANCE = NO_SOURCE (Hales has no volume/wax ratio). Value
stays, flag beside it."

- core_attributes.efficiency_factor = 0.97 (ontology/animal/bee.json).
  Register row NP-O201 in audit/number-provenance-2026-12-01/register.json:
  reviewer/review_outcome slots filled with NO_SOURCE.
- patterns[0].efficiency_factor = 0.97 (same file; the second instance of
  "efficiency_factor 0.97"). Register row NP-O202: same fill, same outcome.
- attributes.hexagonal_cell_efficiency.value = 0.97. No register row exists;
  it is flagged here. Step 29bcd467 supplies 0.97 for this attribute with
  inputs [82b3eb83... (wrong citation), d7edcf68... (Hales 2001)]: neither
  cited source supports the number. Hales 2001 supports at most a 2D
  cross-section perimeter claim; Fejes Toth 1964 shows the bee cell is not
  optimal but likewise supplies no 0.97.

What these flags do NOT establish: they are provenance flags, not corrections.
No value was changed anywhere, and the flags do not assert the 0.97 numbers
are wrong — only that no located source supports them.

## 5. Gates (raw logs in audit/2026-12-03/logs/)

- Baseline, before adoption (9b6efd8): run_all.py exit 1, one failing line
  ("trace FAIL v0.6 current: ERROR 1 INFO 7; stored findings reproduce: NO").
  Log: run_all-baseline-pre-adoption.log.
- After adoption (commit 4012fe1): run_all.py exit 0, 13 lines, 0 failing,
  "trace PASS v0.6 current: ERROR 0 INFO 7; exit 0; stored findings reproduce:
  yes". Log: run_all-after-adoption.log. Environment: python3 venv with
  jsonschema 4.26.0 (system python lacks jsonschema; the pin lines otherwise
  report NOT_RUN).
- provenance_chain.py stale: steps 304, stale 0, shape failures 0. Log:
  provenance_chain-stale-after-adoption.log.
- provenance_chain.py dups: exit 0 (candidate groups informational). Log:
  provenance_chain-dups-after-adoption.log.
- Adoption invariants: audit/2026-12-03/checks/check_adoption.py (exit 0). Log:
  check_adoption.log.

## 6. check_preservation.py, superseded check

conflict-review/pr-25-2026-12-02/check_preservation.py check 4 requires the
canonical bee.json to remain byte-identical to main (04e0a7d). After this
adoption that check fails by design; the owner order of 2026-12-03 supersedes
it. The checker itself is dated evidence tied to the 9b6efd8 draft MANIFEST
and was NOT edited. The adoption invariants it used to guard are re-checked
by audit/2026-12-03/checks/check_adoption.py (adopted bytes equal the archived
snapshot, append-only BE steps, superseded step retained, sources registry
hash-pinned text unchanged).

## 7. Not checked

- The bee cell geometry and the 0.97 numbers themselves (see section 4).
- What "Discrete & Computational Geometry 36:5-69" refers to (section 3).
- Confidence-envelope / schema mismatch: handled separately on its own branch
  (item 4 of the order; registry/confidence_records.json kept as-is there).
