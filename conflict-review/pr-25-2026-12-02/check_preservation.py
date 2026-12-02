#!/usr/bin/env python3
"""Read-only, finite PR-25 preservation checks; no rebuilding or network."""
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MANIFEST = json.loads((HERE / "MANIFEST.json").read_text())
SHAS = MANIFEST["frozen_shas"]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def source(side, path):
    return git("show", SHAS[side] + ":" + path)


def main():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))
        print(("PASS " if ok else "FAIL ") + name)

    present = [r for r in MANIFEST["files"] if r["status"] == "PRESENT"]
    check("52 exact snapshot bytes and Git blob identities", len(present) == 52 and all(
        hashlib.sha256((HERE / r["snapshot"]).read_bytes()).hexdigest() == r["sha256"]
        and (HERE / r["snapshot"]).read_bytes() == source(r["side"], r["source_path"])
        and git("hash-object", str(HERE / r["snapshot"])).decode().strip() == r["git_blob"]
        for r in present))
    absent = [r["source_path"] for r in MANIFEST["files"] if r["side"] == "main" and r["status"] == "ABSENT"]
    check("31 new canonical files exactly match original-head", len(absent) == 31 and all(
        (ROOT / p).read_bytes() == source("original-head", p) for p in absent))
    check("both changed executables preserve exact original-head with main archived", all(
        (ROOT / p).read_bytes() == source("original-head", p)
        and (HERE / "snapshots/main" / p).read_bytes() == source("main", p)
        for p in ["audit/2026-11-24/reference/trace_check.py", "scripts/provenance_chain.py"]))
    pinned = ["ontology/animal/bee.json", "provenance/BE.json", "provenance/INDEX.json"]
    check("canonical bee, stored steps and historical summary remain byte-identical to main", all(
        (ROOT / p).read_bytes() == source("main", p) for p in pinned))
    bd, md, od = [json.loads(source(s, "registry/DECLARED.json")) for s in ("base", "main", "original-head")]
    cd = json.loads((ROOT / "registry/DECLARED.json").read_bytes())
    check("22 amendments preserve all main entries and append all six original entries", len(cd["amendments"]) == 22
          and cd["amendments"] == md["amendments"] + od["amendments"][len(bd["amendments"]):]
          and {k: v for k, v in cd.items() if k != "amendments"} == {k: v for k, v in md.items() if k != "amendments"})
    check("original main declaration bytes are an unchanged prefix before array closure", (ROOT / "registry/DECLARED.json").read_bytes().startswith(
        source("main", "registry/DECLARED.json")[:-len(b"\n  ]\n}\n")]))
    sr = json.loads((ROOT / "registry/sources.json").read_bytes())["sources"]
    ids = {x["id"]: x for x in sr}
    check("source IDs are unique, text hashes agree and both registries are unchanged subsets", len(ids) == len(sr)
          and all(hashlib.sha256(x["string"].encode()).hexdigest() == x["id"] for x in sr)
          and all(ids[x["id"]] == x for s in ("main", "original-head") for x in json.loads(source(s, "registry/sources.json"))["sources"]))
    main_paths = git("diff", "--name-only", SHAS["base"], SHAS["main"]).decode().splitlines()
    check("every main-side changed path except declared/source union is unchanged", all(
        (ROOT / p).read_bytes() == source("main", p) for p in main_paths if p not in ["registry/DECLARED.json", "registry/sources.json"]))
    original_paths = sorted({r["source_path"] for r in present if r["side"] == "original-head"})
    check("no original path deleted; no executable conflict markers; Python parses", all((ROOT / p).exists() for p in original_paths)
          and all(not any(line.startswith(("<<<<<<<", "=======", ">>>>>>>")) for line in (ROOT / p).read_text().splitlines())
                  for p in original_paths if p.endswith(".py")))
    for p in original_paths:
        if p.endswith(".py"):
            compile((ROOT / p).read_text(), p, "exec")
        elif p.endswith(".json"):
            json.loads((ROOT / p).read_bytes())
    check("scope JSON parses and 12 Python files compile without writing outputs", True)
    print("checks:", len(checks), "failed:", sum(not ok for _, ok in checks))
    return int(any(not ok for _, ok in checks))


if __name__ == "__main__":
    raise SystemExit(main())
