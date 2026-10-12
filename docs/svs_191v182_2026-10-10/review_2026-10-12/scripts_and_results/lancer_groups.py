"""Scratch, read-only: per-side table of the 25 SvS reports grouped by Lancer captain.  No fitting; every number is read
from the canonical CSVs / engine_replay.build() / features.json.  Diagnostics only."""
import csv, io, json, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"E:/WOS/Battle Simulator")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "docs" / "svs_191v182_2026-10-10"))
import engine_replay as E  # noqa

D = E.DATA
def rd(n):
    return list(csv.DictReader(io.open(D / n, encoding="utf-8-sig")))

tot = {(r["report_id"], r["side"]): r for r in rd("SIDE_TOTALS.csv")}
idx = {r["report_id"]: r for r in rd("REPORT_INDEX.csv")}
stats = defaultdict(dict)
for r in rd("STATS.csv"):
    stats[(r["report_id"], r["side"])][r["class"]] = {k: float(r[k]) for k in ("Attack", "Defense", "Lethality", "Health") if r[k]}
skills = defaultdict(dict)
for r in rd("SKILLS.csv"):
    skills[(r["report_id"], r["side"])][(r["hero"], r["slot"][-1])] = (r["triggers"], r["kills"])
spec = defaultdict(dict)
for r in rd("SPECIAL_BONUSES.csv"):
    spec[(r["report_id"], r["side"])][r["label"]] = r["value"]
tsc = defaultdict(dict)
for r in rd("TROOP_SKILL_COUNTERS.csv"):
    tsc[(r["report_id"], r["side"])][r["name"]] = (r["level"], r["triggers"], r["kills"])
pcr = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))  # start, survivors, kills
for r in rd("PARTICIPANT_CLASS_ROWS.csv"):
    vals = [r[k] for k in ("losses", "injured", "lightly_injured", "survivors")]
    if any(v in ("", None) for v in vals):
        continue
    s = sum(float(v) for v in vals)
    a = pcr[(r["report_id"], r["side"])][r["troop_type"]]
    a[0] += s; a[1] += float(r["survivors"]); a[2] += float(r["kills"] or 0)
feat = {r["id"]: r for r in json.load(io.open(ROOT / "docs/svs_191v182_2026-10-10/features.json", encoding="utf-8"))}
battles = {b["id"]: b for b in E.build()}
LANCERS = ("Karol", "Estrella", "Ursar", "Dominic", "Flora")

out = []
for bid in sorted(battles):
    b = battles[bid]
    for side, other in (("attacker", "defender"), ("defender", "attacker")):
        s = b["att" if side == "attacker" else "def"]
        t = tot[(bid, side)]; to = tot[(bid, other)]
        heroes = json.loads(idx[bid][f"{side}_heroes"])
        lan = s["lead_heroes"].get("Lancer")
        won = b["winner"] == side
        tr = int(t["troops"]); sv = int(t["survivors"] or 0)
        cas_enemy = sum(int(to[k] or 0) for k in ("losses", "injured", "lightly_injured"))
        kill_enemy = sum(int(to[k] or 0) for k in ("losses", "injured"))
        sp = spec.get((bid, side), {})
        pet = sp.get("Attack Bonus (Pet Skill)")
        wid = {k.replace(" Troops'", ""): sp.get(k) for k in ("Rally Troops' Attack", "Rally Troops' Lethality",
              "Defender Troops' Attack", "Defender Troops' Defense", "Defender Troops' Lethality") if k in sp}
        st = stats[(bid, side)]
        lan_ratio = {k: round((1 + st["Lancer"][k] / 100) / (1 + st["Infantry"][k] / 100), 3) for k in ("Attack", "Defense", "Lethality", "Health")} if st.get("Lancer") and st.get("Infantry") else None
        sk = skills[(bid, side)]
        lsk = {f"S{n}": sk.get((lan, n)) for n in "123"} if lan else {}
        f = feat[bid]
        edge_att = f["edge"]
        own_edge = edge_att if side == "attacker" else 1 / edge_att
        q = s["quality"]
        tier = sum(q[c]["tier"] * s["formation_counts"][c] for c in E.CLASSES) / max(1, sum(s["formation_counts"].values()))
        tc = tsc.get((bid, side), {})
        lrow = pcr.get((bid, side), {}).get("Lancer")
        allrows = pcr.get((bid, side), {})
        out.append({
            "id": bid, "side": side, "role": t["role"], "alliance": t["alliance"], "state": t["state"], "name": t["name"],
            "coords": t["coords"], "time": idx[bid]["battle_date"], "caps": "/".join(heroes), "lancer_cap": lan,
            "won": won, "troops": tr, "surv_pct": round(100 * sv / tr, 1), "enemy_cas": cas_enemy, "enemy_kills": kill_enemy,
            "form": "-".join(str(round(100 * s["formation"][c])) for c in E.CLASSES),
            "lancer_count": round(s["formation_counts"]["Lancer"]),
            "tier": round(tier, 2), "t12": "/".join(str(q[c]["t12_stack"]) for c in E.CLASSES),
            "pet_atk": pet, "widgets": wid, "own_edge": round(own_edge, 3),
            "panel_I": st.get("Infantry"), "panel_L": st.get("Lancer"), "panel_M": st.get("Marksman"),
            "lan_over_inf": lan_ratio, "lancer_skills": lsk,
            "all_skills": {f"{h}{n}": v for (h, n), v in sk.items()},
            "lancer_troop": {k: tc.get(k) for k in ("Ambusher", "Crystal Lance", "Meridian Phalanx")},
            "lancer_rows_visible": lrow, "visible_rows": {k: v for k, v in allrows.items()},
            "turns_aisling": f["turns"],
        })
json.dump(out, io.open(Path(__file__).with_name("lancer_groups.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for r in out:
    lr = r["lancer_rows_visible"]
    lsurv = f"{lr[1]/lr[0]*100:.0f}%" if lr and lr[0] else "-"
    print(r["id"], r["side"][:3], r["role"][:4], r["alliance"], r["coords"], r["time"][11:], r["caps"], "W" if r["won"] else "L",
          r["troops"], f"surv {r['surv_pct']}", "form", r["form"], "tier", r["tier"], "t12", r["t12"], "pet", r["pet_atk"],
          "wid", r["widgets"], "edge", r["own_edge"], "L/I", r["lan_over_inf"], "LS", r["lancer_skills"],
          "LT", r["lancer_troop"], "Lvis", lr and [round(x) for x in lr], lsurv, "turns", r["turns_aisling"])
