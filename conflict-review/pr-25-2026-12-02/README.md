# PR #25 conflict review — claim (PROPOSED)

Original: https://github.com/JinnZ2/Living-Intelligence-Database/pull/25

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg

Frozen main: `04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb`; original head: `72e6831fcc5699e2e29e6659cdcf7d61c44e1863`; merge base: `ad2ae9b6c8e7bb685c07c989f11c9e528c9f323d`.

OBSERVED: `git merge-tree --write-tree <main> <original-head>` returned a content conflict in `registry/DECLARED.json` only. Both sides append six distinct amendments to the ten shared amendments. `registry/sources.json` changes on both sides but auto-merges. Main does not carry the original's 31 added files or the bee correction; this is not SUPERSEDED.

PROPOSED: archive exact base/main/original versions of every modified original path, with blob IDs, SHA-256 and frozen GitHub URLs. Integrate absent, non-conflicting new files. Append both declaration/source contributions without editing old statements. Preserve main's bee entity, stored provenance steps and historical summary unchanged; keep the original-head alternatives under `snapshots/original-head/` because changing a hash-referenced specimen is not authorized here. Any executable integration retains the exact prior source alongside it.

OPEN: the canonical bee correction and associated provenance update require an explicit choice. The draft will distinguish reproducibility against the named alternative from canonical semantic validation; a successful Git merge is not semantic resolution. Original PR/branch remain unchanged. No merges.

DERIVED: both-side preservation is possible at Git level, but the hash-referenced entity boundary prevents claiming full canonical semantic resolution.

FALSIFIER: missing original/main statements, any mismatch against a frozen snapshot hash, an unexpected conflicting path, or canonical checks incorrectly reported as passing.

Not-checked: source-paper accuracy, missing reviewer readings, external repository dependencies, whole-repository behavior, GitHub CI pending.
