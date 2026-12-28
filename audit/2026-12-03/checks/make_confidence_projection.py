#!/usr/bin/env python3
"""WO-R1 item 4: schema-valid projection of registry/confidence_records.json.

The canonical file registry/confidence_records.json carries three top-level
keys (counts, patterns, near_matches) that schemas/translation_loss_blocks.schema.json
v0.4.0 does not allow (additionalProperties: false). Per the owner order of
2026-12-03 the file is kept as-is and a schema-valid projection is provided
beside it; nothing is repaired in place.

This script derives the projection deterministically: it copies the source
JSON, dropping exactly the three keys the schema disallows, preserving the
order and content of every retained key. Output is written to
registry/projections/confidence_records.schema-v0.4.0.json.

Usage: python3 audit/2026-12-03/checks/make_confidence_projection.py [--check]
  --check: verify the committed projection matches a fresh derivation (exit 1
  if not), instead of writing it.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "registry" / "confidence_records.json"
OUT = ROOT / "registry" / "projections" / "confidence_records.schema-v0.4.0.json"
DROPPED = ["counts", "patterns", "near_matches"]  # not allowed by schema v0.4.0


def project(src: dict) -> dict:
    out = {}
    for k, v in src.items():
        if k not in DROPPED:
            out[k] = v
    return out


def render(obj: dict) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    src = json.loads(SRC.read_text())
    dropped = [k for k in DROPPED if k in src]
    missing = [k for k in DROPPED if k not in src]
    projection = render(project(src))
    if "--check" in sys.argv[1:]:
        current = OUT.read_text() if OUT.exists() else ""
        if current == projection:
            print(f"PASS  committed projection matches fresh derivation (dropped: {dropped})")
            return 0
        print("FAIL  committed projection differs from fresh derivation")
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(projection)
    print(f"wrote {OUT.relative_to(ROOT)} (dropped: {dropped}; absent from source: {missing})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
