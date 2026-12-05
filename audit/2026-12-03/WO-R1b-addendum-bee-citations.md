# WO-R1b addendum: bee citation rulings (2026-12-03)

Agent: Perplexity (Operator: Perplexity app, Perplexity Computer).
Model: GLM 5.3 (self-report; not a Claude model).
Session: https://www.perplexity.ai/computer/tasks/2eeab17f-aaec-46a4-a31f-47c2eb0b2d15
Order: WO-R1b addendum, owner message 2026-12-03 17:55 CST, "(Kimi WO-K1,
verified by Claude against the AMS PDF)". Kimi's WO-K1 return is staged
verbatim in JinnZ2 claude/dispatch/queue-2026-12-03 @ 02cce08
(dispatch/returns/2026-12-03_kimi_WO-K1_WO-K2.md; source sha256
844dfcc16d2c124c8ff0df5e7d77df8dbdb5a3cf046454d42ce89dbac30e62dd).

This note records rulings. It changes no value, no hash-pinned file, no
stored claim, no verbatim original; dated notes sit beside originals.

## Ruling 1 — Fejes Tóth citation, printed p. 473, verbatim

Citation form: L. Fejes Tóth, "What the bees know and what they do not
know", Bulletin of the American Mathematical Society 70(4):468-481 (July
1964), doi 10.1090/S0002-9904-1964-11155-1. Printed p. 473, verbatim:

- "We must admit that all this has no practical consequence."
- "By building such cells the bees would save per cell less than 0.35% of
  the area of an opening (and a much smaller percentage of the
  surface-area of a cell)."
- "Under such conditions the above 'saving' is quite illusory."

Base, per the quoted text: the area of an opening, per cell — not total
cell surface, not measured wax mass.

Verification: Perplexity re-read the AMS PDF on 2026-12-03 and located
all three phrases on printed p. 473 (the "no practical consequence"
sentence immediately precedes the 0.35% sentence in the recapitulating
paragraph). Kimi WO-K1 verified the same page against the genuine
14-page PDF (sha256 2f698ca03443740db80dcaccb9f76b5226114a2e87fa275f1228b1b3b056ff6f,
recorded in the dispatch queue, hash only); the owner's addendum also
attributes verification to Claude against the AMS PDF.

## Ruling 2 — Yang 2022 intro numbers are not measured

Do NOT cite Yang et al. 2022 (Apidologie 53:6, doi
10.1007/s13592-022-00915-8) as a measured source for "0.042 mg" per cell
or "0.35% more beeswax". Both appear in the paper's introduction as a
derivation from earlier nest-level estimates: 1200 g / 100,000 cells =
12 mg per cell, then 0.35% x 12 mg = 0.042 mg. The derivation also
converts Fejes Tóth's explicit opening-area base into an unqualified wax
percentage, which the 1964 paper does not do. Yang et al. measured
geometry (cell counts, angles, diameters, depths), not beeswax mass;
their own future-research statement leaves wax savings open.

The repo's WO-R5 record (audit/2026-12-03/WO-R5_bee_sources.md) already
flags the 0.042 mg derivation; this addendum extends the same flag to
the "0.35% more beeswax" phrasing. No use of either number as measured
exists in this repository (searched 2026-12-03).

## Ruling 3 — "no more than 18%" is an average

Yang 2022's "no more than 18%" is the AVERAGE share of Fejes Tóth cells
on natural combs (abstract; discussion 4.2: "The average percentage of
the number of Fejes Tóth cells to C was no more than 18% for natural
combs."), over 37 Chinese-bee and 53 Italian-bee colonies. It is not a
hard maximum for every individual comb.

Existing records checked beside this ruling:

- reference_trace_BE_hex_v0.5.json / v0.6.json, P_BUILT_MEASURED claim:
  already says "no more than 18% Fejes Tóth cells on average" —
  consistent with the ruling; unchanged.
- audit/2026-11-24/LID_reference_trace_BE_2026-11-24.md, P_BUILT_MEASURED
  paragraph, drops the word: "Natural combs contain no more than 18%
  Fejes Tóth cells." Flagged here beside it; that file is a dated
  historical record and is not edited. The same paragraph links Yang
  2022 via a hal.science mirror; the publisher form of the citation is
  Apidologie 53:6 (2022), doi 10.1007/s13592-022-00915-8.

## Ruling 4 — Wikipedia's 0.035%: base unspecified, do not use

Wikipedia's "Honeycomb" article states a cell end of two hexagons and
two smaller rhombi "would actually be .035% (or about one part per 2850)
more efficient". Per Kimi WO-K1 the wording traces to Sarcone 2004
(Archimedes' Lab), and neither Wikipedia nor Sarcone states the
denominator — opening area, total cell surface, or wax mass. Do not use.
It is not currently used anywhere in this repository (searched
2026-12-03 for a 0.035 honeycomb claim: none). Fejes Tóth's own number
is "less than 0.35% of the area of an opening"; the two figures are
differently based and must not be equated.

## Scope and what this note does not establish

- No value in ontology/animal/bee.json, provenance/, or registry/ changed;
  the 0.97 NO_SOURCE flags from WO-R1 stand as they are.
- Kimi WO-K2 (cross-repository mirror check) is not covered by this note.
- Wikipedia citations elsewhere in the repo (beeswax melting range,
  honey-per-wax ratios, solar irradiance) are unaffected: ruling 4 is
  about the honeycomb 0.035% claim only.
