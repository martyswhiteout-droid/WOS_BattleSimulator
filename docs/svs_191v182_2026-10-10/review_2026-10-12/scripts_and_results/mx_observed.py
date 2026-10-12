"""OBSERVED (read from the reports, nothing modelled): per side, per class, visible start / survivors / kills; Aisling S2 / S3
and Viveca S2 trigger counts; turn window from Aisling S2 (every 3 turns: n triggers -> turns 3n .. 3n+2)."""
import csv, io, json
from collections import defaultdict
D = r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/"
IDS = ["B00009", "B00013", "B00014", "B00016", "B00022", "B00023", "B00024", "B00025", "B00026", "B00002", "B00005", "B00012", "B00021"]


def rows(n):
    return list(csv.DictReader(io.open(D + n, encoding="utf-8-sig")))


pc = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))       # (id, side) -> cls -> [start, surv, kills]
for r in rows("PARTICIPANT_CLASS_ROWS.csv"):
    if r["report_id"] not in IDS:
        continue
    vals = [r.get(k) or "0" for k in ("losses", "injured", "lightly_injured", "survivors", "kills")]
    lo, inj, li, sv, k = (float(x) for x in vals)
    a = pc[(r["report_id"], r["side"])][r["troop_type"]]
    a[0] += lo + inj + li + sv
    a[1] += sv
    a[2] += k
sk = defaultdict(dict)
for r in rows("SKILLS.csv"):
    if r["report_id"] in IDS and r["hero"] in ("Aisling", "Viveca", "Ursar", "Hank", "Dominic"):
        slot = r["slot"] if r["slot"].startswith("skill") else f"skill_{r['slot']}"
        sk[(r["report_id"], r["side"])][f"{r['hero']}:{slot}"] = (r["triggers"], r["kills"])
tot = {(r["report_id"], r["side"]): r for r in rows("SIDE_TOTALS.csv")}
idx = {r["report_id"]: r for r in rows("REPORT_INDEX.csv")}
out = {}
for i in IDS:
    w = idx[i]["winner"]
    print(f"== {i} winner {w} | att {idx[i]['attacker_heroes']} vs def {idx[i]['defender_heroes']}")
    o = {}
    for side in ("attacker", "defender"):
        t = tot[(i, side)]
        s = sk[(i, side)]
        line = f"   {side:8s} troops {int(t['troops']):>9,} survivors {int(t['survivors'] or 0):>9,} ({int(t['survivors'] or 0) / int(t['troops']):.0%})"
        cls = {}
        for c in ("Infantry", "Lancer", "Marksman"):
            st, sv, k = pc[(i, side)].get(c, [0, 0, 0])
            if st:
                cls[c] = {"start": st, "surv_frac": sv / st, "kills": k}
                line += f" | {c[:3]} vis {st:>8,.0f} kept {sv / st:5.1%} kills {k:>7,.0f}"
        print(line)
        ais2 = s.get("Aisling:skill_2")
        ais3 = s.get("Aisling:skill_3")
        viv2 = s.get("Viveca:skill_2")
        extra = ""
        if ais2:
            n2, n3 = int(ais2[0]), int(ais3[0])
            extra += f"Aisling S2 {n2} (turns {3 * n2}-{3 * n2 + 2}), S3 {n3} kills {ais3[1]}"
            if n3 < n2:
                extra += f"  -> S3 stopped: last S3 turn {3 * n3}, next due {3 * n3 + 3} (Marksmen gone by then?)"
        if viv2:
            extra += f" Viveca S2 {viv2[0]} kills {viv2[1]}"
        for kk in ("Ursar:skill_2", "Ursar:skill_3", "Hank:skill_2", "Hank:skill_3"):
            if kk in s:
                extra += f" {kk} {s[kk][0]}"
        print("        ", extra)
        o[side] = {"classes": cls, "skills": s}
    out[i] = o
json.dump(out, open(r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/mx_observed.json", "w"), indent=1)
