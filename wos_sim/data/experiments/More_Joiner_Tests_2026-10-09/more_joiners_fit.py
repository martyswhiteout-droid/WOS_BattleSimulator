"""More_Joiner_Tests_2026-10-09 (M01-M11): model-free arithmetic on the 1027-turn Mr Garvey instrument (same reading
as ../Gwen_Joiners_2026-10-09/joiners_0909_fit.py).

Per battle: clock ratio r = T_base / T (kills per turn relative to M04) and burst ratio q = (K/F) / (K_base/F_base)
(Aisling S3 kills per firing; the normal attack pays the attacker's Gatot shield first, so q is a shield-free reading).
Turn model: event damage = base x E_t (E_t = 1, or 1.62 on a burst turn: S2 +30 % and S3 +32 % every third turn); a flat
absorb s per turn (the attacker's Gatot shield, in base units); avg kills ∝ (2 (M_n - s) + (1.62 M_b - s)) / 3.
"""
T = {"M04": 1027, "M01": 894, "M02": 845, "M03": 831, "M05": 378, "M06": 702, "M07": 696, "M08": 768, "M09": 861, "M10": 680, "M11": 666}
F = {"M04": 342, "M01": 298, "M02": 281, "M03": 277, "M05": 126, "M06": 234, "M07": 232, "M08": 256, "M09": 287, "M10": 226, "M11": 222}
K = {"M04": 206, "M01": 207, "M02": 203, "M03": 197, "M05": 189, "M06": 200, "M07": 165, "M08": 155, "M09": 172, "M10": 169, "M11": 200}
LABEL = {"M01": "Sonya L4 (+16 % Damage)", "M02": "Hendrik L4 (-20 % enemy Defense)", "M03": "Dominic L5 (+20 % damage dealt), 14 troops",
         "M05": "NO attacker Gatot (panel changes)", "M06": "Gwen L4 + Mia L3", "M07": "Wayne L4 + Mia L3", "M08": "2 x Wayne L4",
         "M09": "Wayne L4", "M10": "Wayne L4 + Rufus L5", "M11": "2 x Rufus L5 (+50 % Attack)"}
base_pf = K["M04"] / F["M04"]
r = {k: T["M04"] / T[k] for k in T}
q = {k: (K[k] / F[k]) / base_pf for k in T}
print("observed (vs M04):")
for k in ["M01", "M02", "M03", "M05", "M06", "M07", "M08", "M09", "M10", "M11"]:
    print(f"  {k} {LABEL[k]:42s} clock x{r[k]:.4f}  burst/firing x{q[k]:.4f}")

E_B = 1.62
def avg(mn, mb, s, extra=0.0):
    return (2 * (mn - s) + (E_B * mb - s)) / 3 + extra
def clock(mn, mb, s, extra=0.0):
    return avg(mn, mb, s, extra) / avg(1, 1, s)
def solve_s(mn, mb, r_obs):
    A = (2 * mn + E_B * mb) / 3; B = (2 + E_B) / 3
    return (A - r_obs * B) / (1 - r_obs)

s = solve_s(1.20, 1.20, r["M02"])
print(f"\n[1] Hendrik L4 as x1.20 everywhere (divisor reading): s = {s:.4f} (the Gwen L4 row of the previous batch gave 0.0857); burst x{q['M02']:.4f} (1.20 predicted)")
print(f"    signed reading x1.2174 would give clock x{clock(1.2174, 1.2174, 0.0857):.4f}")

print("\n[2] Sonya L4 (+16 %), M01: clock / burst under three readings (s from Hendrik):")
for lab, mn, mb, qb in [("all-damage multiplier 1.16", 1.16, 1.16, 1.16),
                        ("damage-dealt pile beside Aisling S1: (1.04+0.16)/1.04", 1.20 / 1.04, 1.20 / 1.04, 1.20 / 1.04),
                        ("extra-damage pile beside S2 (credit (1.30+0.16)/1.30)", 1.16, 1.46 / 1.30, 1.46 / 1.30)]:
    print(f"    {lab:58s} clock x{clock(mn, mb, s):.4f} (obs {r['M01']:.4f})  burst x{qb:.4f} (obs {q['M01']:.4f})")

print("\n[3] Dominic L5 (+20 % damage dealt), M03 with FOUR defender Infantry: with and without the rule-C extra-troop factor sqrt(14/13) = 1.038:")
for tf, tl in [(1.0, "no troop factor"), ((14 / 13) ** 0.5, "troop factor 1.038")]:
    for lab, mn, mb, qb in [("damage-dealt pile beside S1 (1.24/1.04)", 1.24 / 1.04, 1.24 / 1.04, 1.24 / 1.04),
                            ("extra-damage pile (Sonya-type)", 1.20, 1.50 / 1.30, 1.50 / 1.30)]:
        print(f"    {tl:18s} {lab:44s} clock x{clock(mn, mb, s) * tf:.4f} (obs {r['M03']:.4f})  burst x{qb * tf:.4f} (obs {q['M03']:.4f})")

print("\n[4] Wayne L4 (extra attack 80 % every 4 turns): extra per turn = 0.8/4 x (1 + 0.30/3) if the extra attack carries S2's +30 % on burst turns")
ex1 = 0.8 / 4 * (1 + 0.30 / 3)
print(f"    M09 one Wayne: clock x{clock(1, 1, s, ex1):.4f} (obs {r['M09']:.4f}); without S2 carry x{clock(1, 1, s, 0.20):.4f}; burst x1 (obs {q['M09']:.4f})")
print(f"    implied extra per turn from M09: {(r['M09'] - 1) * avg(1, 1, s):.4f} base units (0.20 face, 0.22 with S2 carry)")
ex_obs1 = (r["M09"] - 1) * avg(1, 1, s)
ex_obs2 = (r["M08"] - 1) * avg(1, 1, s)
print(f"    M08 two Waynes: implied extra {ex_obs2:.4f} = {ex_obs2 / ex_obs1:.3f} x one Wayne (additive would be 2.000, one status 1.000); burst x{q['M08']:.4f}")
print(f"    G07 one Wayne L3 (previous batch, 1033-turn base, obs clock 1.1440): implied extra {(1.1440 - 1) * avg(1, 1, 0.0857):.4f} vs 0.6/4 x 1.10 = {0.6 / 4 * 1.10:.4f}")

print("\n[5] Rufus L5 (+25 % Attack): M11 two Rufus = +50 %: clock x{:.4f} (obs {:.4f}) burst x1.50 (obs {:.4f})".format(clock(1.5, 1.5, s), r["M11"], q["M11"]))
print("    M10 Wayne L4 + Rufus: clock x{:.4f} (obs {:.4f}) if the extra attack carries the Attack buff; burst x1.25 (obs {:.4f})".format(clock(1.25, 1.25, s, ex1 * 1.25), r["M10"], q["M10"]))

print("\n[6] Mia L3 (50 % chance per attack, target damage taken +30 %; face EV x1.15):")
mia_b6 = q["M06"] / 1.20; mia_b7 = q["M07"]
print(f"    burst factor from M06 (Gwen x Mia, Gwen = 1.20 own factor): x{mia_b6:.4f}; from M07 (Wayne does not touch the burst): x{mia_b7:.4f}")
print(f"    same-pile-as-Gwen reading for M06 would give burst x{1.20 * (1 + 0.20 + 0.15) / 1.20 / 1.0:.4f} -> rejected; Gwen and Mia multiply")
m6 = (r["M06"] * avg(1, 1, s) + s) / 1.2067 / 1.20
print(f"    clock factor of Mia from M06 (all-damage, product with Gwen): x{m6:.4f}")
for mia in (1.15, 1.18, 1.19):
    print(f"    M07 Wayne + Mia with Mia x{mia:.2f} multiplying the extra attack too: clock x{clock(mia, mia, s, ex1 * mia):.4f} (obs {r['M07']:.4f})")

print("\n[7] M05, the attacker without Gatot (panel Defense 491.7 -> 189.7 %, Golden Guard +12 % gone, Royal Legion -10 % enemy Attack gone, shield gone):")
d_fac = (1 + 4.917) / (1 + 1.897) * 1.12 * 1.10
print(f"    damage factor from the panel and the two stat rows: {(1 + 4.917) / (1 + 1.897):.4f} x 1.12 x 1.10 = {d_fac:.4f}; burst observed x{q['M05']:.4f}")
print(f"    clock observed x{r['M05']:.4f} = burst x {r['M05'] / q['M05']:.4f}; the flat-shield model predicts the shield's removal adds x{avg(1, 1, 0) / avg(1, 1, s):.4f}")
print(f"    an exponent reading (clock = burst^1.09) predicts x{q['M05'] ** 1.09:.4f}: both fit; a flag on the Gatot-free attacker separates them")
