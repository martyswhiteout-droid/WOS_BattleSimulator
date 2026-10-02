"""probe02: dump every corpus row with >= 10 units on a side, plus the legacy
folder, with panels and casualty blocks (read-only)."""
import json
import os

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))  # the repo root (path only; was a hard-coded checkout path)
CORPUS = os.path.join(REPO, "wos_sim", "data", "experiments", "_corpus", "TYPE1_CORPUS.json")


def side_n(s):
    return sum(c["count"] for c in s["classes"])


def main():
    rows = json.load(open(CORPUS, encoding="utf-8"))["rows"]
    for r in rows:
        if r["folder"] == "legacy" or max(side_n(r["attacker"]), side_n(r["defender"])) >= 10:
            print("=" * 100)
            print(r["id"], "|", r["folder"], "|", r["determinism"], "|", r.get("flags"))
            print("  source:", r["source_path"])
            for sd in ("attacker", "defender"):
                s = r[sd]
                print(f"  {sd}: {s.get('name')} heroes={[ (h['hero'], (h.get('slot') or '?')[-1], h.get('level'), h.get('triggers')) for h in (s.get('heroes') or [])]}")
                for c in s["classes"]:
                    print(f"     {c['count']} x {c['cls']} T{c['tier']} fc={c.get('fc')} base={c.get('base')} panel={c.get('panel_pct')} eff={c.get('eff')}")
                print(f"     casualties={s.get('casualties')}")
            print("  outcome:", r["outcome"])
            print("  notes:", (r.get("notes_excerpt") or "")[:300])


if __name__ == "__main__":
    main()
