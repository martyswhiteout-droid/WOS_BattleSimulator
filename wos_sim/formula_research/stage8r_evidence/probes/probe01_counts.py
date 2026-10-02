"""probe01: count structure of the Type-1 corpus (read-only).

Prints: largest per-side count, every row with >1 unit on any side, grouped by
folder, with winner/turns/heroes, so the count ladders can be read off.
Run:  set PYTHONPATH=<repo>;  py probe01_counts.py
"""
import json
import os
from collections import Counter, defaultdict

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))  # the repo root (path only; was a hard-coded checkout path)
CORPUS = os.path.join(REPO, "wos_sim", "data", "experiments", "_corpus", "TYPE1_CORPUS.json")


def side_desc(s):
    return "+".join(f"{c['count']}x{c['cls'][:3]}T{c['tier']}" + (f"FC{c['fc']}" if c.get('fc') else "")
                    for c in s["classes"])


def side_n(s):
    return sum(c["count"] for c in s["classes"])


def heroes(s):
    return ",".join(sorted({h["hero"] for h in s.get("heroes") or []})) or "-"


def main():
    rows = json.load(open(CORPUS, encoding="utf-8"))["rows"]
    print("rows:", len(rows))
    mx = max(rows, key=lambda r: max(side_n(r["attacker"]), side_n(r["defender"])))
    print("largest side count:", max(side_n(mx["attacker"]), side_n(mx["defender"])), mx["id"])
    dist = Counter()
    for r in rows:
        dist[(side_n(r["attacker"]), side_n(r["defender"]))] += 1
    print("(attN, defN) -> rows:")
    for k, v in sorted(dist.items()):
        print("  ", k, v)
    by = defaultdict(list)
    for r in rows:
        if side_n(r["attacker"]) > 1 or side_n(r["defender"]) > 1:
            by[r["folder"]].append(r)
    for f, rs in by.items():
        print(f"\n== {f} ({len(rs)} multi-unit rows)")
        for r in rs:
            o = r["outcome"]
            print(f"  {side_desc(r['attacker']):>22} [{heroes(r['attacker'])[:22]:22}] vs "
                  f"{side_desc(r['defender']):>22} [{heroes(r['defender'])[:22]:22}] "
                  f"win={o['winner'][:3]} t={o['turns']} rng={o.get('turns_range')} "
                  f"det={r['determinism'][:6]} id={r['id'][:60]}")


if __name__ == "__main__":
    main()
