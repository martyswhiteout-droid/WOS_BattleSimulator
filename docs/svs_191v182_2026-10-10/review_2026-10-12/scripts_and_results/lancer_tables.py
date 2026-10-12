"""Scratch, read-only: compact per-group tables (markdown) from lancer_groups.json.  Duplicates B00013 / B00017 marked."""
import io, json
from pathlib import Path

rows = json.load(io.open(Path(__file__).with_name("lancer_groups.json"), encoding="utf-8"))
by = {(r["id"], r["side"]): r for r in rows}
DUP = {"B00013": "dup of B00009", "B00017": "dup of B00011"}
ACC = {"X:598 Y:592": "Solchani", "X:604 Y:580": "0821 city", "X:600 Y:592": "Hero Boy", "X:592 Y:600": "choppie",
       "X:592 Y:604": "NSR", "X:592 Y:596": "Marty", "X:592 Y:602": "JAMac8", "X:602 Y:606": "Zeus666", "X:600 Y:606": "Mari",
       "X:598 Y:606": "Cafe", "X:606 Y:600": "Hachuling", "X:596 Y:592": "Ajeossi", "X:606 Y:596": "Kuhmuk Jin",
       "X:592 Y:598": "DeDe"}
groups = {}
for r in rows:
    groups.setdefault((r["lancer_cap"], r["role"]), []).append(r)
def pet(v):
    return "unread" if v in (None, "") else ("on" if float(v) > 0 else "off")
for (cap, role), rs in sorted(groups.items()):
    print(f"\n### {cap} as {role} captain ({len(rs)} report sides)\n")
    print("| Battle | Account | Opp. Lancer capt. | Result | Survivors own / opp % | Troops own / opp M | Tier own / opp | T12 own / opp (IW/MP/SF) | Pets own / opp | Own panel edge | Own formation I-L-M | Lancer capt. counters S1 / S2 / S3 (triggers, kills) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rs:
        o = by[(r["id"], "defender" if r["side"] == "attacker" else "attacker")]
        ls = r["lancer_skills"]
        cnt = " / ".join(f"{v[0]}, {v[1]}" for v in (ls["S1"], ls["S2"], ls["S3"]))
        print(f"| {r['id']}{' (' + DUP[r['id']] + ')' if r['id'] in DUP else ''} | {r['alliance']} {ACC.get(r['coords'], r['coords'])} | {o['lancer_cap']} | {'won' if r['won'] else 'lost'} | "
              f"{r['surv_pct']:.0f} / {o['surv_pct']:.0f} | {r['troops']/1e6:.2f} / {o['troops']/1e6:.2f} | {r['tier']:.2f} / {o['tier']:.2f} | "
              f"{r['t12']} / {o['t12']} | {pet(r['pet_atk'])} / {pet(o['pet_atk'])} | {r['own_edge']:.2f} | {r['form']} | {cnt} |")
