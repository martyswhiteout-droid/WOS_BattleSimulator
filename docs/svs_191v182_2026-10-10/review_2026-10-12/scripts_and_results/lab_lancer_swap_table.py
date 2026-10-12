"""Merge the per-worker JSONs of lab_lancer_swap.py / lab_lancer_swap_diag.py into one table (report only)."""
import glob
import io
import json
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
main, diag = {}, {}
for f in glob.glob(str(HERE / "lab_lancer_swap_results_30_*.json")):
    main.update(json.load(io.open(f, encoding="utf-8")))
for f in glob.glob(str(HERE / "lab_lancer_swap_diag_30_*.json")):
    diag.update(json.load(io.open(f, encoding="utf-8")))
ORDER = ["B00002", "B00003", "B00005", "B00006", "B00007", "B00008", "B00009", "B00010", "B00018", "B00019", "B00020",
         "B00021", "B00014", "B00022", "B00023", "B00024", "B00025", "B00026"]
HEROES = ["Karol", "Dominic", "Ursar", "Estrella", "Flora"]
out = {"rows": [], "summary": {}}
for bid in ORDER:
    if bid not in main:
        continue
    r = main[bid]
    k = r["variants"]["Karol"]
    lan = r["krs_formation"]["Lancer"]
    row = {"id": bid, "krs": "garrison" if r["krs_role"] == "def" else "rally", "real_winner": r["winner"],
           "krs_lancer_share": round(lan, 3), "joiners": r["krs_joiners"], "enemy_leads": r["enemy_leads"],
           "karol": {"win": k["win_share"], "turns": k["median_turns"], "killed": round(k["enemy_killed_mean"]),
                     "lost": round(k["krs_lost_mean"]), "enemy_start": k["enemy_start"], "krs_start": k["krs_start"]}}
    for h in HEROES[1:]:
        v = r["variants"].get(h)
        if not v:
            continue
        row[h] = {"win": v["win_share"], "d_win": round(v["win_share"] - k["win_share"], 3),
                  "turns": v["median_turns"], "d_turns": (v["median_turns"] - k["median_turns"])
                  if v["median_turns"] is not None and k["median_turns"] is not None else None,
                  "killed_rel": round(v["enemy_killed_mean"] / k["enemy_killed_mean"], 4),
                  "lost_rel": round(v["krs_lost_mean"] / k["krs_lost_mean"], 4) if k["krs_lost_mean"] else None,
                  "triggers": v["triggers_mean"]}
    d = diag.get(bid, {})
    for name, v in d.items():
        row[name] = {"win": v["win_share"], "turns": v["median_turns"],
                     "killed_rel": round(v["enemy_killed_mean"] / k["enemy_killed_mean"], 4),
                     "lost_rel": round(v["krs_lost_mean"] / k["krs_lost_mean"], 4) if k["krs_lost_mean"] else None}
    out["rows"].append(row)
    print(bid, row["krs"], f"Lan {lan:.3f}", "Karol", row["karol"])
    for h in HEROES[1:] + ["NONE", "KAROL_S2CAT"]:
        if h in row:
            print("    ", h, {kk: vv for kk, vv in row[h].items() if kk != "triggers"}, row[h].get("triggers", ""))
for group in ("garrison", "rally"):
    rows = [r for r in out["rows"] if r["krs"] == group]
    for h in HEROES[1:] + ["NONE", "KAROL_S2CAT"]:
        xs = [r[h] for r in rows if h in r]
        if not xs:
            continue
        s = {"n": len(xs), "mean_win": round(statistics.mean(x["win"] for x in xs), 3),
             "karol_mean_win": round(statistics.mean(r["karol"]["win"] for r in rows if h in r), 3),
             "median_killed_rel": round(statistics.median(x["killed_rel"] for x in xs), 4),
             "median_lost_rel": round(statistics.median(x["lost_rel"] for x in xs if x["lost_rel"]), 4),
             "battles_killed_up": sum(x["killed_rel"] > 1.0005 for x in xs),
             "battles_lost_down": sum(x["lost_rel"] is not None and x["lost_rel"] < 0.9995 for x in xs)}
        if "d_turns" in xs[0]:
            s["median_d_turns"] = statistics.median(x["d_turns"] for x in xs if x["d_turns"] is not None)
        out["summary"][f"{group} {h}"] = s
        print(group, h, s)
json.dump(out, io.open(HERE / "lab_lancer_swap_table.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
