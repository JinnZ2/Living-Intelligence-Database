# WO-C1 — Living-Intelligence-Database #25 conflict preservation

**Outcome: RESOLUTION_DRAFT_WITH_OPEN_CHOICES. HOLD for canonical semantics.** New draft: [#38](https://github.com/JinnZ2/Living-Intelligence-Database/pull/38). Original [#25](https://github.com/JinnZ2/Living-Intelligence-Database/pull/25) and its branch remain unchanged and open. Nothing was merged.

## Frozen inputs and provenance

| Item | SHA / reference |
|---|---|
| Current default `main` at initial sync and resync | [`04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb`](https://github.com/JinnZ2/Living-Intelligence-Database/commit/04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb) |
| Original head `process-form-kimi-schemas` | [`72e6831fcc5699e2e29e6659cdcf7d61c44e1863`](https://github.com/JinnZ2/Living-Intelligence-Database/commit/72e6831fcc5699e2e29e6659cdcf7d61c44e1863) |
| Computed merge base | [`ad2ae9b6c8e7bb685c07c989f11c9e528c9f323d`](https://github.com/JinnZ2/Living-Intelligence-Database/commit/ad2ae9b6c8e7bb685c07c989f11c9e528c9f323d) |
| Original PR's `gh pr view` reported `baseRefOid` | `ad2ae9b6c8e7bb685c07c989f11c9e528c9f323d` — not used as current main; `gh api .../commits/main` and fetched main agree on `04e0a7d...` |
| New branch | `manus/conflict/living-intelligence-database-25-20261202` |
| First claim commit, immediately pushed and draft opened | `b117f4b534384dd6862ac678172b8f4862ac33b9` |
| Declaration/archive commit, before integrated checks | `7e9d0843090184b8817bbe100439ce44f0fda147` |
| Tested integration commit | `97840e4f473b0c000dad7be9f02dc68cc4d8a01a` |
| Carrying commit for SUPERSEDED | VOID — original intended change is not fully on main |

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg. Author and committer: `Manus <dev-agent@manus.ai>` per command. No invented co-authors. Every new commit has Agent, Model, Session, Based-on, Scope and Not-checked trailers; copied source commits additionally identify actual relayed GitHub text. Original model/author statements inside verbatim snapshots are historical source text, not this writer's identity.

Rules read before editing: supplied triage register, then `AGENT_ROUTINE.md`; target `CLAUDE.md` at main and original head, `READING_PROTOCOL.md`, `READ_ME_THIS_WAY.md`, scoped `audit/2026-11-24/README.md`, declaration/revision rules and `docs/provenance_chain.md`. No `AGENTS.md`, `CONTRIBUTING*`, nested `CLAUDE.md`, `.claude`, `.cursor` or `.agents` rules were present in either frozen tree. No repository preflight was present; the supplied fallback was read and run against this clone. GitHub reads used the preconfigured authenticated `gh`, without login, browser or global configuration changes.

## Actual conflict, not a mergeable-label inference

`git merge-tree --write-tree 04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb 72e6831fcc5699e2e29e6659cdcf7d61c44e1863` returned exit 1 and **one actual conflicting path: `registry/DECLARED.json`**. Evidence is [merge-tree.txt](evidence/merge-tree.txt). The diagnostic tree `a58b5c0ad8f3c145c5ea331b4397ca1e190974e7` was not checked out or committed.

| Conflict stage | Exact blob |
|---|---|
| Base | `73223460f88cb1efe2d9e06614e9c1a6f1ddccf2` |
| Main | `8d91717ba268d28e17f9ce92d59d3a615c66ce00` |
| Original head | `7518c3e8d314c3439e7eec1c2723c3e658ae7401` |

**Main side since merge base:** appends six amendments: weekly intake; owner's recorded PR #34 machine-reading/full-text/registration decisions; my_phosphorus title/abstract query; overlapping intake window/F4; HX4 field-dependency filter; HX1 skipping CONDITIONAL_CHANGE. These govern the already-carried intake work and include references to the 11th amendment.

**Original side since merge base:** appends six different amendments: process form + Kimi schemas; being_tense/phase_now/carried_from_phase addendum; checker severities/status_history/reviewer slots/pilot; v0.4 severity assignment/schema pins/pilot rebuild; schemas 0.2.0/0.4.0, divergence and bee provenance correction; close-out label 0.1.0+status_history, identity-based divergence, historical mode, schema 0.5.0 and v0.6.

Both append after the same ten shared amendments. Canonical integration preserves all sixteen main entries in their original positions and exact bytes, then appends the six original-head entries verbatim. This avoids breaking main's 11th-amendment references. Their original dates, `after` clauses, PROPOSED labels, earlier mistakes and supersession statements are kept, not reinterpreted as fresh owner decisions. This is record preservation, not a new ratification of experimental rules.

Both complete diffs and all changed-path inventories are retained in `evidence/base-to-main.patch`, `evidence/base-to-original.patch` and their `.paths` files. Each command uses the frozen merge-base/head pair, not a comparison that would delete main-only additions.

## Other original differences and their dispositions

| Path(s) | Main since base | Original since base | Disposition |
|---|---|---|---|
| `registry/sources.json` | Adds exact Yang and Zuffi citation strings/IDs for registered sources from the intake work | Adds exact Hales (2001) string/ID `d7edcf682f167b9c7b1fea102fd52c821ee78d80ab366078dfef9628f4c12dec` | Git auto-merged; every entry from both source registries preserved unchanged; no ID collision or edited source string |
| `audit/2026-11-24/reference/trace_check.py` | Unchanged from base | Fixes `os`/empty-cycle crashes; selftests; ERROR/INFO exits; edge objects; identity-based divergence and historical mode | Exact original executable integrated; exact base/main executable archived beside it |
| `scripts/provenance_chain.py` | Unchanged from base | Adds correction source to inputs and correction scope/note to params, without changing uncorrected fields | Exact original executable integrated; exact base/main executable archived |
| `ontology/animal/bee.json` | Unchanged from base | Adds `scope.evidence.correction` beside the unchanged original evidence source: Hales (2001), 2D perimeter, Fejes Tóth note | **Canonical main bytes unchanged.** Exact original alternative at `snapshots/original-head/ontology/animal/bee.json` |
| `provenance/BE.json` | Unchanged from base | Appends step `29bcd4671a6661b3654ff92900676fd3b0745ec9704d61361473779f231e7def`, superseding `36d6c752a8cd3b4b5028d0889311128673a3f7795f01ca78deea07fd70576bf2`; old steps kept | **Canonical main bytes unchanged.** Exact original alternative at `snapshots/original-head/provenance/BE.json` |
| `provenance/INDEX.json` | Unchanged from base | Changes declaring SHA and BE step count 6 to 7 | **Canonical historical summary unchanged.** Exact original alternative at `snapshots/original-head/provenance/INDEX.json` |
| 31 added files listed in `DISPOSITION.json` | Absent | Trace v0.4–v0.6, builders/checks/pins/results; reading/confidence/cycle/process-form records; adopted/pinned schema copies; cycle/extraction/phase/process/pilot scripts | Added at canonical paths byte-for-byte from original head |

The original changes have **not** been fully carried by main: all 31 added paths were absent and the bee correction was absent. There is no carrying commit to report as SUPERSEDED. Main's separate Kimi rev1/rev2/rev3 audit schemas, dated review/ledger corrections, instrument repairs, relational entities, owner intake decisions, workflow and indexes remain unchanged. No clone-refspec/CLAUDE change belongs to #25; TAF #88 is outside this exact unit and was not inspected.

## Frozen archive and hash boundary

[MANIFEST.json](MANIFEST.json) records exact source SHAs, Git blob IDs, SHA-256, source URLs and local paths. There are **52 present snapshots**: every original changed file (38), and base/main versions of the seven modified original files (14). The 31 absent base/main paths have explicit ABSENT/VOID entries, not fabricated files or deletion instructions. Snapshots and original pinned schemas are not regenerated, normalized or edited.

Main bee bytes have SHA-256 `c7ab64502669fe038b07d541c7c0f6d4f0f5501b8f096eed308e7a952d37d2c9`, referenced by its six stored provenance steps. Original bee bytes have SHA-256 `d56b63acffadc1d04bab9efaa30b87b43cb3b7f6e74c45f7b79cbb136fcc04fb`, referenced by the proposed seventh step. The documentation calls `entity_file_sha256` historical context rather than part of the step ID; nevertheless, the work order prohibits overwriting hash-pinned/verbatim records. This draft therefore conservatively leaves the canonical entity, hashed step file and summary alone, and preserves the complete alternative by name. No archived alternative is silently substituted at runtime.

## Checks and HOLD

Python dependencies were installed only in the assigned item-local virtual environment (`jsonschema==4.26.0`); the initial missing-jsonschema failures are retained. All source-affecting checks are read-only or write temporary/assigned evidence outputs. No builder or provenance `build` was run on canonical or frozen files.

| Check | Measured result |
|---|---|
| `check_preservation.py` | 10 checks, 0 failed: 52 snapshot hashes/blob identities; 31 exact new files; both declaration/source contributions; unchanged pinned main and main-side contributions; no executable markers; 12 Python files parse |
| `reference/run_all.py`, canonical entity | **FAIL**, exit 1: six pins pass; five historical traces reproduce; current v0.6 has ERROR 1, INFO 7, `ENTITY_TRACE_DIVERGENCE / G2D_HALES / NO_CORRECTION`; 13 lines, 1 failing |
| Same runner with explicitly named original-head bee (`LID_ENTITY_FILE` and `LID_BEE`) | PASS, exit 0: 13 lines, 0 failing; current v0.6 ERROR 0, INFO 7; stored findings reproduce |
| Same runner in isolated frozen-original-head sandbox | PASS, exit 0: 13 lines, 0 failing |
| `trace_check.py --selftest` | 20 checks, 0 failed |
| Cycle check / selftest | 0 violations / 12 checks, 0 failed |
| Phase check / selftest | 0 violations / 13 checks, 0 failed |
| Process form / selftest | 1 PROCESS_FORM, 238 LEGACY_SCALAR of 239 / 4 checks, 0 failed |
| Pilot `--check`; extraction `--check` / selftest | Stored pilot and confidence extraction reproduce / 7 selftests, 0 failed |
| Provenance `stale` / selftest | Canonical main chain: 303 steps, 0 stale, 0 shape failures / 49 selftests, 0 failed |
| Seven adopted/pinned schema structures; complete reading registry | PASS |
| Complete `registry/confidence_records.json` versus translation-loss schema | **Inherited FAIL on canonical and frozen original**: top-level `counts`, `near_matches`, `patterns` are not allowed. Permitted-envelope projection passes, but is **not** full-file validation. Specimen and pinned schemas left unchanged |
| Fallback preflight at integration | PASS; overlapping original PR/branches named below. This checks topology/provenance, not semantic correctness |
| GitHub PR CI | No checks reported at review. The sole existing workflow triggers schedule/manual dispatch, not pull requests. No workflow was added, altered or dispatched |
| `git diff --check` | Canonical/non-archive diff PASS. Whole-diff warnings occur only inside the two exact preserved `.patch` evidence files; their whitespace was not normalized |

**Exact HOLD reasons:** (1) canonical v0.6 lacks the correction and fails; adopting the archived bee/provenance alternative would cross the preserved hash boundary and needs explicit authorization; (2) original confidence-record envelope does not validate against its declared adopted schema and is preserved rather than silently repaired. Other inherited open items remain open: missing reviewer-reading source for ten “agree” slots; legacy scalars; pilot `being_tense: null`; Fejes Tóth paper/issue not checked; correction detection uses `_MISMATCH` text. Alternate PASS demonstrates reproducibility only, not canonical adoption or source truth.

## Overlaps and final sync

The only other open PR is original #25. Its original branch and local fetched `origin/pr-25-head` alias are the same preserved source. Preflight also names these branches touching declaration/source paths:

- `intake/weekly-2026-11-10` at `711d64e7c22a9ec80d89bc7a6214672df70c4596`.
- `review/intake-weekly-2026-11-24-machine-reading` at `04c56e376b9daa85d3b84086f430bf20bbda9276`.

Their scoped declaration/source blobs match the corresponding current-main versions; this draft keeps those main contributions and adds, not replaces, the PR #25 contributions. They are not new work items, were not changed, and no PR/branch was closed. Evidence includes frozen gh ref URLs and scoped diffs. Overlapping PRs remain subject to PR-number ordering if any future merge is authorized.

A full-ref fetch and fresh `gh` reads at resync showed main and original head unchanged; the changed-scoped-file reread list was empty. Final external report records the last submitted head and fresh preflight/CI state after the documentation commit.

## Reasoning slots

**OBSERVED:** frozen gh heads, actual merge-tree conflict stages, both diffs, absent original added files, hash-referenced entity variants, preservation checks, canonical failure and named-alternative success, inherited envelope mismatch.

**DERIVED:** the conflict is two appends, so declaration/source statement preservation is compatible. Main is not a full supersession. Canonical correction semantics are not resolved by a Git-level preservation branch.

**PROPOSED:** this draft retains both source lineages and integrates safe additions; it does not select an owner correction/schema policy or decide that the experiment is complete.

**OPEN:** canonical bee/provenance adoption; inherited confidence-envelope/schema incompatibility; source/reviewer verification and original open items above.

**FALSIFIER:** any missing or changed source statement/snapshot hash, discarded main-side contribution, conflicting ID, executable conflict marker, or a claim of canonical PASS contradicted by `NO_CORRECTION`.

**Not-checked:** scientific/citation truth, missing reviewer text, external repositories, original Kimi hard-coded `/tmp/audit/lid_audit/` suite, trace-builder regeneration, full ontology-index regeneration, exhaustive repository behavior, future CI or subsequent branch changes. Failed setup/check harness attempts remain in assigned local evidence; their corrected invocations and the actual inherited failures are distinguished. No merge readiness is claimed.
