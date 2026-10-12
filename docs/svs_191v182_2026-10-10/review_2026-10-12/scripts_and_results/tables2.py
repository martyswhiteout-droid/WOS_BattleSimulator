import io, json
from pathlib import Path
rows = json.load(io.open(Path(__file__).with_name("lancer_groups.json"), encoding="utf-8"))
by = {(r["id"], r["side"]): r for r in rows}
ACC = {"X:598 Y:592": "Solchani", "X:604 Y:580": "0821 city (Solchani panel)", "X:600 Y:592": "Hero Boy", "X:592 Y:600": "choppie city",
       "X:592 Y:604": "NSR", "X:592 Y:596": "Marty", "X:592 Y:602": "JAMac8", "X:602 Y:606": "Zeus666", "X:600 Y:606": "Mari",
       "X:598 Y:606": "Cafe", "X:606 Y:600": "Hachuling", "X:596 Y:592": "Ajeossi", "X:606 Y:596": "Kuhmuk Jin", "X:592 Y:598": "DeDe"}
def pet(v):
    return "unread" if v in (None, "") else ("on" if float(v) > 0 else "off")
groups = {}
for r in rows:
    if r["id"] in ("B00013", "B00017"):
        continue
    groups.setdefault((r["lancer_cap"], r["role"]), []).append(r)
order = [("Karol", "garrison"), ("Karol", "rally"), ("Estrella", "garrison"), ("Estrella", "rally"), ("Ursar", "rally"), ("Ursar", "garrison"), ("Dominic", "rally")]
for key in order:
    rs = groups[key]
    urs = key[0] == "Ursar"
    print(f"\nTable: {key[0]} as {key[1]} captain ({len(rs)} unique battles)\n")
    h = ["Battle", "State, account", "Other two captains", "Opponent Lancer captain", "Result", "Own survivors %", "Opponent survivors %", "Own troops M", "Opponent troops M", "Own tier", "Opponent tier", "Own IW", "Own MP", "Own SF", "Opponent SF", "Own pets", "Opponent pets", "Own panel edge", "Own Infantry %", "Own Lancer %", "Own Marksman %"]
    if urs:
        h += ["Ursar S2 firings", "Ursar S3 firings", "Ursar S3 kills"]
    print("| " + " | ".join(h) + " |"); print("|" + "---|" * len(h))
    for r in rs:
        o = by[(r["id"], "defender" if r["side"] == "attacker" else "attacker")]
        caps = r["caps"].split("/"); others = "/".join(c for c in caps if c != r["lancer_cap"])
        t = r["t12"].split("/"); to = o["t12"].split("/")
        f = r["form"].split("-")
        v = [r["id"], f"{r['state']} {ACC.get(r['coords'], r['coords'])}", others, o["lancer_cap"], "won" if r["won"] else "lost",
             f"{r['surv_pct']:.0f}", f"{o['surv_pct']:.0f}", f"{r['troops']/1e6:.2f}", f"{o['troops']/1e6:.2f}", f"{r['tier']:.2f}", f"{o['tier']:.2f}",
             t[0], t[1], t[2], to[2], pet(r["pet_atk"]), pet(o["pet_atk"]), f"{r['own_edge']:.2f}", f[0], f[1], f[2]]
        if urs:
            ls = r["lancer_skills"]; v += [ls["S2"][0], ls["S3"][0], ls["S3"][1]]
        print("| " + " | ".join(v) + " |")
