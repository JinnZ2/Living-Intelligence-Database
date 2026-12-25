# WO-R1 item 4: confidence-envelope / schema mismatch (2026-12-03)

Agent: Perplexity (Operator: Perplexity app, Perplexity Computer).
Model: GLM 5.3 (self-report; not a Claude model).
Session: https://www.perplexity.ai/computer/tasks/2eeab17f-aaec-46a4-a31f-47c2eb0b2d15
Order: WO-R1 item 4, owner message 2026-12-03 11:29 CST — "separate branch,
keep both (file as-is + schema-valid projection); do not repair in place."

## The mismatch

registry/confidence_records.json (record CONFIDENCE_RECORDS_EXTRACTED,
version 0.1, 2026-11-24, PROPOSED; transcribed from scope.measurement_limits
by scripts/extract_deviation.py) carries top-level keys:

    record, version, date, status, note, counts, patterns,
    confidence_records (81 entries), near_matches

schemas/translation_loss_blocks.schema.json v0.4.0 allows only:

    record, version, date, status, note, regime_blocks, coupling_records,
    dependency_records, confidence_records, reciprocity_records,
    process_forms, phase_records

with additionalProperties: false and required [record, version, date,
status]. Validating the original against the schema fails with exactly:
"Additional properties are not allowed ('counts', 'near_matches', 'patterns'
were unexpected)".

## What was done (separate branch, both kept)

Branch: perplexity/confidence-envelope-projection-20261203 (off the PR #38
head after the WO-R1 adoption commits).

- registry/confidence_records.json: kept as-is (byte-identical). Not repaired
  in place.
- registry/projections/confidence_records.schema-v0.4.0.json: schema-valid
  projection. Derived deterministically by
  audit/2026-12-03/checks/make_confidence_projection.py, which copies the
  source and drops exactly the three keys the schema disallows (counts,
  patterns, near_matches), preserving the order and content of every
  retained key. The projection is a derived view, not a new canonical
  record: its authority is exactly the source file's.
- Raw validation log (original INVALID with the single error above;
  projection VALID, 0 errors): audit/2026-12-03/logs/confidence-schema-validation.log.
- Reproducibility: make_confidence_projection.py --check verifies the
  committed projection matches a fresh derivation.

Filed as a draft PR and left unmerged: the order does not authorize merging
this branch. Which of the two shapes becomes authoritative (schema widened to
admit counts/patterns/near_matches, or the extraction pipeline changed to emit
schema-valid output) is the owner's decision, not taken here.

## Not checked / out of scope

- No opinion recorded on whether the three keys should exist; both shapes
  are preserved as-is.
- The 81 confidence_records entries themselves were not individually
  audited here.
