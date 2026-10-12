import json, statistics
res = json.load(open("mx_merged6.json"))
by = {(r["id"], r["variant"]): r for r in res}
RALLY = ["B00009", "B00013", "B00014", "B00016", "B00022", "B00023", "B00024", "B00025", "B00026"]
CTRL = ["B00002", "B00005", "B00012", "B00021"]
NAMES = [
 ("default", "default (composition front)"), ("comp_front_hp", "composition front_hp"), ("comp_hp_limited", "composition hp_limited"),
 ("comp_stage5", "composition stage5 (3 runs)"), ("pool_side", "pool_scope side"), ("pool_stack", "pool_scope stack"),
 ("pool_L_diag", "pooling_branch L (refuted diagnostic)"), ("amb_redirect", "ambusher redirect"), ("no_troop_skills", "troop_skills False"),
 ("no_kits", "apply_kits False"), ("D1_all_tiers_T10", "D1 every tier read as T10"), ("D3_all_tiers_T12", "D3 every tier read as T12"),
 ("D4_hold_GlMM_T6", "D4 g_l_hold Marksman"), ("D5_hold_Gl_all", "D5 g_l_hold all classes"), ("D2_no_joiners", "D2 no joiners either side"),
 ("W7_no_passive_stat_rows", "W7 no hero stat rows"), ("W14_no_stat_increases", "W14 no hero stat increases"), ("W15_no_stat_cuts", "W15 no hero stat cuts"),
 ("W5_no_ambusher_damage", "W5 Ambusher deals nothing"),
 ("W1_ae_spread_count", "W1 bursts split by live count"), ("W2_ae_spread_equal", "W2 bursts split equally per class"),
 ("W3_ae_full_each_class", "W3 bursts hit every class in full"), ("W6_W1_plus_no_amb", "W6 = W1 + W5"), ("W11_W1_plus_hold_GlMM", "W11 = W1 + D4"),
 ("W12_W2_plus_hold_GlMM", "W12 = W2 + D4"), ("W13_W3_plus_hold_GlMM", "W13 = W3 + D4"), ("W8_W1_plus_no_stat_rows", "W8 = W1 + W7"),
 ("W16_W13_plus_no_stat_rows", "W16 = W13 + W7"), ("W17_W13_plus_no_stat_increases", "W17 = W13 + W14"), ("W18_W13_plus_no_stat_cuts", "W18 = W13 + W15"),
 ("W4_all_spread_count", "W4 all damage split by live count"), ("W10_W4_plus_hold_GlMM", "W10 = W4 + D4"), ("W9_W4_plus_no_stat_rows", "W9 = W4 + W7"),
 ("W19_all_spread_equal", "W19 all damage split equally per class"), ("W20_W19_plus_hold_GlMM", "W20 = W19 + D4"),
]
def k(b, v):
    r = by.get((b, v));  ok = [x for x in r["runs"] if "error" not in x]
    return sum(x["winner"] == r["real_winner"] for x in ok), len(ok)
print("| Reading | " + " | ".join(RALLY) + " | rally total (of 240) | " + " | ".join(CTRL) + " | control total (of 120) |")
print("|" + "---|" * (len(RALLY) + len(CTRL) + 3))
for v, name in NAMES:
    cells = []; rs = 0; rn = 0; cs = 0; cn = 0
    for b in RALLY:
        a, n = k(b, v); cells.append(str(a))
        if b != "B00013": rs += a; rn += n
    cc = []
    for b in CTRL:
        a, n = k(b, v); cc.append(str(a)); cs += a; cn += n
    tot_r = f"{rs}" if rn == 240 else f"{rs} (of {rn})"
    tot_c = f"{cs}" if cn == 120 else f"{cs} (of {cn})"
    print(f"| {name} | " + " | ".join(cells) + f" | {tot_r} | " + " | ".join(cc) + f" | {tot_c} |")
print()
print("| Reading | " + " | ".join(RALLY + CTRL) + " |")
print("|" + "---|" * (len(RALLY) + len(CTRL) + 1))
print("| REPORT (turn window) | 66-68 | 66-68 | 45-47 | 40-41 (Ursar S2) | 42-44 | 60-62 | 48-50 | 60-62 | 69-71 | 12-14 | 15-17 | 18-20 | 21-23 |")
for v, name in NAMES:
    cells = []
    for b in RALLY + CTRL:
        r = by[(b, v)]; t = [x["turns"] for x in r["runs"] if "error" not in x]
        cells.append(f"{statistics.median(t):g}")
    print(f"| {name} | " + " | ".join(cells) + " |")
