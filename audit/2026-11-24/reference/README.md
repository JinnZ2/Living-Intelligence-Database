# reference/ — the BE hexagonal-cell trace and its checks

This folder holds the reference dependency trace for the bee
hexagonal-cell attribute (`reference_trace_BE_hex*`, v0.1 to v0.6), the
checkers (`trace_check.py`, `validate_pins.py`, `run_all.py`), the stored
results files (`trace_check_results*`), and the builders.

## How to rerun

    python3 audit/2026-11-24/reference/run_all.py

`run_all.py` prints one line per check and exits 1 if any line fails.
It must be run with a Python that has `jsonschema` installed: the pin
leg (`validate_pins.py`) needs it, and it is not in the standard
library. Without it the pin legs read `NOT_RUN` (not a failure —
recorded, not hidden). Everything else is stdlib only.

## Files

- `schema_pins.json` — which trace is pinned to which schema version,
  and which stored results file each trace leg compares against.
- `trace_check_results_v0.6.json` — the stored v0.6 results. It was
  generated from the ORIGINAL-HEAD bytes of the repository files it
  reads (`ontology/animal/bee.json` via the path in
  `summary.repo_bindings.checked_against`, `ontology_index.json`,
  `registry/sources.json`).
- `trace_check_results_v0.6_regen-2026-12-03.json` — REGENERATED after
  the canonical bee adoption (PR #38, 2026-12-03) from the then-current
  canonical bytes. Its findings list is byte-equal to the stored one;
  the only difference is `summary.repo_bindings.checked_against`, the
  absolute path of the clone it ran in. The stored file is kept as is.
- Logs for the post-adoption rerun: `../2026-12-03/logs/`
  (`run_all-v06-reproduce-2026-12-03.log`: 13 lines, failing 0, exit 0,
  v0.6 current "stored findings reproduce: yes";
  `trace_check-v06-regen-2026-12-03.log`).

## What the v0.6 check reads at run time

`trace_check.py` reads, relative to the repository root: the bee
entity file (path in `summary.repo_bindings.checked_against`), the
ontology index, and the registry source list. So a results file records
the state of those files when it was made; two results files with equal
findings were made over equal-or-equivalent repository states.

Nothing here interprets the findings.
