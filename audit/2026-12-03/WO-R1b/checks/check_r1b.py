#!/usr/bin/env python3
"""WO-R1b sidecar checks (PROPOSED, 2026-12-03). Stdlib only. Run from the repository root.

    python3 audit/2026-12-03/WO-R1b/checks/check_r1b.py

1. Targets unchanged: bee.json, provenance/BE.json, provenance/INDEX.json, registry/sources.json and the
   number-provenance register are byte-identical to #38's head 25dfac1 (append-only: notes sit beside them).
2. Every note's target exists: each JSON path resolves, the value there is the one named, the source id
   and step id exist, and the step 29bcd467 supersedes 36d6c752 while 36d6c752 stays.
3. The note texts contain the phrases WO-R1b requires.
Exit 1 if any check fails.
"""
import hashlib
import json
import re
import subprocess
import sys

BASE = "25dfac115efdae912a4d95263c663b72a66521ea"
NOTES = "audit/2026-12-03/WO-R1b/notes.json"
rows = []


def ok(name, cond):
    rows.append((bool(cond), name))


def blob(rev, path):
    return subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, check=True).stdout


def get(obj, path):
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        obj = obj[int(part[1:-1])] if part.startswith("[") else obj[part]
    return obj


for p in ["ontology/animal/bee.json", "provenance/BE.json", "provenance/INDEX.json",
          "registry/sources.json", "audit/number-provenance-2026-12-01/register.json"]:
    ok(f"unchanged vs {BASE[:7]}: {p}", open(p, "rb").read() == blob(BASE, p))

n = json.load(open(NOTES))
bee = json.load(open("ontology/animal/bee.json"))
src = open("registry/sources.json").read()
be = json.load(open("provenance/BE.json"))
steps = be["steps"] if isinstance(be, dict) else be
sid = {(s.get("step_id") or s.get("id")): s for s in steps}
reg = {r["id"]: r for r in json.load(open("audit/number-provenance-2026-12-01/register.json"))["rows"]}

for note in n["notes"]:
    for b in note["beside"]:
        if "json_path" in b:
            try:
                v = get(json.load(open(b["file"])), b["json_path"])
                ok(f"{note['id']}: {b['file']} {b['json_path']} resolves", True)
                if "value" in b:
                    ok(f"{note['id']}: {b['json_path']} == {b['value']} (value stays)", v == b["value"])
            except (KeyError, IndexError, TypeError):
                ok(f"{note['id']}: {b['file']} {b['json_path']} resolves", False)
        if "source_id" in b:
            ok(f"{note['id']}: sources.json has {b['source_id'][:8]}", b["source_id"] in src)
        if "step_id" in b:
            s = sid.get(b["step_id"])
            ok(f"{note['id']}: BE step {b['step_id'][:8]} present, value {b.get('value')}", s and s.get("value") == b.get("value"))
    for r in note.get("register_rows", []):
        ok(f"{note['id']}: register row {r} present and NO_SOURCE", r in reg and "NO_SOURCE" in (reg[r]["review_outcome"] or ""))

s29 = sid.get("29bcd4671a6661b3654ff92900676fd3b0745ec9704d61361473779f231e7def")
ok("29bcd467 supersedes 36d6c752", s29 and (s29.get("supersedes") or "").startswith("36d6c752"))
ok("superseded step 36d6c752 stays", any(k and k.startswith("36d6c752") for k in sid))

n1 = next(x for x in n["notes"] if x["id"] == "R1b-N1")
ok("R1b-N1 cited string matches bee.json evidence.source",
   n1["cited_as"] in get(bee, "attributes.hexagonal_cell_efficiency.scope.evidence.source"))
for phrase in ["WRONG_CITATION", "The Honeycomb Conjecture", "25:1-22 (2001)", "arXiv math/9906042", "2D perimeter only"]:
    ok(f"R1b-N1 note says: {phrase}", phrase in n1["note"])
for phrase in ["Bull. AMS 70:468-481, 1964", "less than 0.35% of the area of an opening", "per cell",
               "ideal geometry only", "quite illusory", "~18% Fejes Toth cells", "Apidologie 53:6"]:
    ok(f"R1b-N1 correction says: {phrase}", phrase in n1["correction_text"])
for x in n["notes"][1:]:
    ok(f"{x['id']} says NUMBER_PROVENANCE=NO_SOURCE (measured wax economy: NONE FOUND, WO-R5)",
       "NUMBER_PROVENANCE=NO_SOURCE (measured wax economy: NONE FOUND, WO-R5)" in x["note"])

for good, name in rows:
    print(("PASS  " if good else "FAIL  ") + name)
bad = sum(1 for g, _ in rows if not g)
print(f"\nchecks: {len(rows)}   failed: {bad}")
sys.exit(1 if bad else 0)
