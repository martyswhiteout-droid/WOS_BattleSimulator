import json, sys
from collections import defaultdict
mode = sys.argv[1]
P = json.load(open("results_p3_proc.json" if mode == "proc" else "results_p3.json", encoding="utf-8"))
print("== sweeps")
for k, v in P["sweeps"].items():
    print(k, [(s, round(x, 3)) for s, x in v[:5]], "| named", [(s, round(x, 3)) for s, x in v[8:] if x is not None])
print("== 4-3-3")
for k, v in P["check_433"].items():
    print(k, round(v["robust_lnB_div"], 4), round(v["robust_lnB_signed"], 4), v.get("gain_div") and round(v["gain_div"], 4), [(r["slot"], r["replace_with"][:25], round(r["delta_div"], 4)) for r in v.get("better_swaps", [])[:3]])
print("== wind-down B1.5 (divisor): garrison left after rally1 / rally2, worst(max) over shape x scope")
agg = defaultdict(list)
for m in P["winddown_B1.5"]:
    agg[(m["set"], m["four"], m["reading"])].append(m)
for (s, f, rd), ms in agg.items():
    r1 = [x["seq"][0]["garr_rem"] for x in ms]
    r2 = [x["seq"][-1]["garr_rem"] if len(x["seq"]) > 1 else 0.0 for x in ms]
    wiped = sum(1 for x in ms if x["seq"][-1]["wiped"])
    per = {f"{x['garrison']}|{x['scope']}": round(x['seq'][-1]['garr_rem'], 3) for x in ms}
    print(s, f, rd, "r1 max/min", round(max(r1), 3), round(min(r1), 3), "r2 max/min", round(max(r2), 3), round(min(r2), 3), "wiped", wiped, "/6", per if rd == "divisor" else "")
print("== S3 survival B1.0")
agg = defaultdict(list)
for m in P["s3_survival_B1.0"]:
    agg[(m["four"], m["garrison_shape"], m["scope"], m["reading"])].append(m)
for k, ms in agg.items():
    if (k[1], k[2]) not in (("5-1-4", "stack"), ("4-0-6", "side")):
        continue
    cells = {f"{x['rally']}@{x['rally_shape']}": " / ".join(f"{y['garr_rem']:.3f}" for y in x["seq"]) + ("W" if x["seq"][-1]["wiped"] else "") for x in ms}
    print(k, cells)
print("== S4 then S1 B1.5: garrison left at end, worst(max)/best(min) over shapes x scopes; wiped count")
agg = defaultdict(list)
for m in P["s4_then_s1_B1.5"]:
    agg[(m["dominic"], m["label"], m["reading"])].append(m)
rows = []
for (d, lab, rd), ms in agg.items():
    rem = [x["seq"][-1]["garr_rem"] for x in ms]
    w = sum(1 for x in ms if x["seq"][-1]["wiped"])
    s4k = [x["seq"][0]["inf_killed"] for x in ms] if not lab.startswith("S1") else []
    rows.append((d, rd, lab, max(rem), min(rem), w, min(s4k) if s4k else None))
for d in (0.6, 0.0):
    for rd in ("divisor", "signed"):
        sel = [r for r in rows if r[0] == d and r[1] == rd]
        fixed = [r for r in sel if not ("Mia+" in r[2] or "->" in r[2])]
        print(f"-- dominic {d} {rd}")
        for r in fixed:
            print("  ", r[2], "max", round(r[3], 4), "min", round(r[4], 4), "wiped", r[5], "S4 inf kill min", r[6] and round(r[6], 4))
        if rd == "divisor":
            singles = sorted([r for r in sel if "Mia+" in r[2]], key=lambda r: r[3])
            print("   best singles (Mia+X): ", [(r[2].split("[")[0].replace("S4 Mia+", ""), round(r[3], 4)) for r in singles[:6]], "worst:", [(r[2].split("[")[0].replace("S4 Mia+", ""), round(r[3], 4)) for r in singles[-4:]])
            swaps = sorted([r for r in sel if "->" in r[2]], key=lambda r: r[3])
            print("   best swaps: ", [(r[2].replace("S4 final, ", "").split(" [")[0], round(r[3], 4)) for r in swaps[:6]], "worst:", [(r[2].replace("S4 final, ", "").split(" [")[0], round(r[3], 4)) for r in swaps[-3:]])
if "hank_s2_duty_0.4" in P:
    print("== hank duty", json.dumps(P["hank_s2_duty_0.4"], default=str)[:600])
if "attribution_line_c" in P:
    for k, v in P["attribution_line_c"].items():
        print("== attribution", k, [h for h, _ in v["four_vs_line_c"]], {kk: round(x, 3) for kk, x in v.items() if kk != "four_vs_line_c"})
