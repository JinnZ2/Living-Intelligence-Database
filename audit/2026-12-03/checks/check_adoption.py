#!/usr/bin/env python3
"""Adoption invariants for WO-R1 (2026-12-03).

Re-checks, after the canonical adoption, the invariants that
conflict-review/pr-25-2026-12-02/check_preservation.py guarded for the
9b6efd8 draft. That checker's requirement that the canonical bee.json stay
byte-identical to main is superseded by the owner order of 2026-12-03
(WO-R1); this script does not edit it.

Exit 0 = all invariants hold.
"""
import hashlib
import json
import subprocess
import sys

BASE = "conflict-review/pr-25-2026-12-02/snapshots/original-head"
MAIN = "04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb"

FAIL = []


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        FAIL.append(name)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def git_bytes(rev, path):
    return subprocess.run(
        ["git", "show", f"{rev}:{path}"], capture_output=True, check=True
    ).stdout


# 1. adopted canonical bee.json is byte-identical to the archived original-head snapshot
check(
    "canonical bee.json == original-head snapshot (adopted verbatim)",
    open("ontology/animal/bee.json", "rb").read()
    == open(f"{BASE}/ontology/animal/bee.json", "rb").read(),
)
check(
    "canonical bee.json sha256 == d56b63ac... (PR #38 MANIFEST)",
    sha("ontology/animal/bee.json")
    == "d56b63acffadc1d04bab9efaa30b87b43cb3b7f6e74c45f7b79cbb136fcc04fb",
)

# 2. adoption is append-only: canonical bee/BE/INDEX prefixes from main are preserved
check(
    "BE.json: main's 6 steps unchanged as prefix of adopted 7",
    json.loads(git_bytes(MAIN, "provenance/BE.json"))["steps"]
    == json.load(open("provenance/BE.json"))["steps"][:6],
)

# 3. the appended step and its supersedes chain
be = json.load(open("provenance/BE.json"))
steps = {s["id"]: s for s in be["steps"]}
new_id = "29bcd4671a6661b3654ff92900676fd3b0745ec9704d61361473779f231e7def"
old_id = "36d6c752a8cd3b4b5028d0889311128673a3f7795f01ca78deea07fd70576bf2"
check("BE.json: step 29bcd467 present", new_id in steps)
check("BE.json: superseded step 36d6c752 stays", old_id in steps)
check("BE.json: 29bcd467 supersedes 36d6c752", steps.get(new_id, {}).get("supersedes") == old_id)
check(
    "BE.json: 29bcd467 inputs carry wrong citation + Hales 2001",
    steps.get(new_id, {}).get("inputs")
    == [
        "82b3eb8372a3528ecd8d9a7727a15218d883dab31cc46bbd64ac73dbafe0123d",
        "d7edcf682f167b9c7b1fea102fd52c821ee78d80ab366078dfef9628f4c12dec",
    ],
)
check(
    "BE.json: snapshot original-head adopted verbatim",
    open("provenance/BE.json", "rb").read()
    == open(f"{BASE}/provenance/BE.json", "rb").read(),
)

# 4. INDEX.json adopted verbatim
check(
    "INDEX.json == original-head snapshot",
    open("provenance/INDEX.json", "rb").read()
    == open(f"{BASE}/provenance/INDEX.json", "rb").read(),
)

# 5. hash-pinned original text untouched: every source entry present in main's
#    registry is unchanged in the adopted state (the PR branch also registers
#    new sources, which is allowed; existing entries may not change)
_main_src = json.loads(git_bytes(MAIN, "registry/sources.json"))
_cur_src = json.load(open("registry/sources.json"))
_main_ids = {e["id"]: e for e in _main_src["sources"]}
_cur_ids = {e["id"]: e for e in _cur_src["sources"]}
check(
    "registry/sources.json: main's entries are an unchanged subset (hash-pinned text untouched)",
    all(i in _cur_ids and _cur_ids[i] == e for i, e in _main_ids.items()),
)

# 6. the reference gate passes on the adopted canonical state
r = subprocess.run(
    [sys.executable, "audit/2026-11-24/reference/run_all.py"],
    capture_output=True,
    text=True,
)
check(
    "reference/run_all.py exit 0, 0 failing lines",
    r.returncode == 0 and "failing: 0" in r.stdout,
)

print(f"\nlines: {7 + 6}   failing: {len(FAIL)}")
sys.exit(1 if FAIL else 0)
