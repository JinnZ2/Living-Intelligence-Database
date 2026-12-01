#!/usr/bin/env python3
"""numcheck.py - stdlib scan for numbers that may be AI fills from thin data.

Read-only. Emits candidate rows; a human/AI reader assigns the final class.
Classes (candidates, reuse repo vocabulary where it exists):
  UNSOURCED          numeric value, no source field anywhere on its object chain
  LABEL_WITHOUT_SOURCE  claims evidence_type measured/lab/field (or reproducibility)
                        but carries no source -> provenance label not backed
  SUM_MISMATCH       sibling weights/fractions/percents that should close and don't
  PRECISION_EXCESS   2+ decimals on a dimensionless score with no method field
  REPEATED_VALUE     same value reused across unrelated entities (template fill)
Usage: python3 -I numcheck.py REPO_DIR [--json OUT]
"""
import json, os, re, sys, collections

SCORE_KEY = re.compile(r"(factor|confidence|score|weight|probab|efficien|ratio|"
                       r"strength|certainty|likelihood|index|level|rate)$", re.I)
SOURCE_KEYS = {"source", "sources", "citation", "citations", "ref", "refs",
               "reference", "references", "doi", "url", "evidence_refs",
               "source_url", "provenance", "derived_from", "basis"}
MEASURED = re.compile(r"(lab|field|measure|empiric|observ)", re.I)
SKIP_DIRS = {".git", "node_modules", "__pycache__", "superseded"}


def has_source(obj):
    if not isinstance(obj, dict):
        return False
    for k, v in obj.items():
        if k.lower() in SOURCE_KEYS and v not in (None, "", [], {}):
            return True
    return False


def walk(node, path, chain, out):
    if isinstance(node, dict):
        chain2 = chain + [node]
        nums = {}
        for k, v in node.items():
            p = f"{path}.{k}" if path else k
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                out.append((p, k, v, chain2))
                if SCORE_KEY.search(k) and 0 <= v <= 1:
                    nums[k] = v
            else:
                walk(v, p, chain2, out)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            walk(v, f"{path}[{i}]", chain, out)


def sum_checks(node, path, rows, f):
    """sibling numeric children of a key named *weight*/*share*/*percent*/*fraction*"""
    if isinstance(node, dict):
        for k, v in node.items():
            p = f"{path}.{k}" if path else k
            if isinstance(v, dict) and re.search(r"(weight|share|percent|fraction|split|mix)", k, re.I):
                vals = [x for x in v.values() if isinstance(x, (int, float)) and not isinstance(x, bool)]
                if len(vals) >= 2:
                    s = sum(vals)
                    target = 100 if s > 1.5 else 1
                    if abs(s - target) > 0.011 * target:
                        rows.append(dict(file=f, path=p, value=round(s, 4),
                                         cls="SUM_MISMATCH", note=f"siblings sum {s:.4g}, expected {target}"))
            sum_checks(v, p, rows, f)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            sum_checks(v, f"{path}[{i}]", rows, f)


def scan(repo):
    rows, seen = [], collections.defaultdict(set)
    for root, dirs, files in os.walk(repo):
        dirs[:] = [d for d in dirs if not any(s in d for s in SKIP_DIRS)]
        for fn in files:
            if not fn.endswith(".json"):
                continue
            fp = os.path.join(root, fn)
            rel = os.path.relpath(fp, repo)
            try:
                data = json.load(open(fp, encoding="utf-8"))
            except Exception:
                continue
            found = []
            walk(data, "", [], found)
            for p, k, v, chain in found:
                if not (SCORE_KEY.search(k) and isinstance(v, float) and 0 <= v <= 1):
                    continue
                sourced = any(has_source(c) for c in chain)
                labels = [c.get("evidence_type") for c in chain if isinstance(c, dict) and c.get("evidence_type")]
                repro = any(isinstance(c, dict) and "reproducibility" in c for c in chain)
                seen[v].add(rel)
                if sourced:
                    continue
                cls = "UNSOURCED"
                note = ""
                if any(MEASURED.search(str(l)) for l in labels) or repro:
                    cls, note = "LABEL_WITHOUT_SOURCE", f"evidence_type={labels[-1] if labels else '-'}"
                dec = len(repr(v).split(".")[1]) if "." in repr(v) else 0
                has_method = any(isinstance(c, dict) and ("method" in c or "formula" in c) for c in chain)
                if dec >= 2 and not has_method:
                    note = (note + "; " if note else "") + "PRECISION_EXCESS"
                rows.append(dict(file=rel, path=p, value=v, cls=cls, note=note))
            sum_checks(data, "", rows, rel)
    for r in rows:
        if r["cls"] != "SUM_MISMATCH" and len(seen[r["value"]]) >= 5:
            r["note"] = (r["note"] + "; " if r["note"] else "") + f"REPEATED_VALUE x{len(seen[r['value']])} files"
    return rows


if __name__ == "__main__":
    repo = sys.argv[1]
    rows = scan(repo)
    c = collections.Counter(r["cls"] for r in rows)
    print("candidates:", dict(c), "| files:", len({r['file'] for r in rows}))
    if "--json" in sys.argv:
        json.dump(rows, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
