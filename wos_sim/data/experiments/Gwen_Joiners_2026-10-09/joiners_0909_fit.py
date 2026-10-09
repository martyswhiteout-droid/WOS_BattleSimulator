"""Gwen_Joiners_2026-10-09 (G01-G08): model-free arithmetic on the 1033-turn instrument.

Observables per battle: turns T (Gatot S2 count), Aisling S3 kills K and firings F (= floor(T/3)).
  clock ratio   r = T_base / T            (kills per turn relative to baseline)
  burst ratio   q = (K/F) / (K_base/F_base)   (S3 kills per firing; the normal attack eats the shield first,
                                               so the burst's credit is not shield-reduced: q = burst multiplier)
Model of a turn: the Marksmen's event damage = base x E_t, E_t = 1 on a normal turn and 1 + 0.30 + 0.32 = 1.62 on a
burst turn (Aisling S2 + S3, every third turn); the attacker's Gatot shield absorbs a FLAT s (in base units) per turn;
kills per turn ∝ E_t x M_t - s, where M_t is the joiners' multiplier on that turn's event.
Average over 3 turns: avg = (2 (M_n - s) + (1.62 M_b - s)) / 3.   r = avg / avg_base.
Readings tested per flag: ALL (M_n = M_b = m), NORMAL-ONLY (M_b = 1), and for Sonya 'in the extra-damage pile'
(normal turns (1 + 0.04 + x)/1.04, burst turns (1 + 0.04 + 0.62 + x)/1.66 on the whole event, and the S3 credit
scaled by (1 + 0.04 + 0.30 + x)/(1 + 0.04 + 0.30)).  Aisling S1 (+4 %) is a constant in the baseline and only matters
where a reading adds into its pile.
"""
T = {"G01": 1033, "G02": 850, "G03": 671, "G04": 813, "G05": 659, "G06": 717, "G07": 903, "G08": 712}
K = {"G01": 206, "G02": 203, "G03": 200, "G04": 201, "G05": 195, "G06": 196, "G07": 178, "G08": 176}
F = {"G01": 344, "G02": 283, "G03": 223, "G04": 271, "G05": 219, "G06": 239, "G07": 301, "G08": 237}
r = {k: T["G01"] / T[k] for k in T}
q = {k: (K[k] / F[k]) / (K["G01"] / F["G01"]) for k in T}
print("observed:")
for k in T:
    print(f"  {k}: turns {T[k]:4d}  clock x{r[k]:.4f}   burst/firing x{q[k]:.4f}")

def avg(mn, mb, s):
    return (2 * (mn - s) + (1.62 * mb - s)) / 3

def clock_ratio(mn, mb, s):
    return avg(mn, mb, s) / avg(1.0, 1.0, s)

def solve_s(mn, mb, r_obs):
    # r (A - s) = (B - s) ... linear in s: avg(mn,mb,s) = r_obs * avg(1,1,s)
    # avg(mn,mb,s) = (2 mn + 1.62 mb)/3 - s ; avg(1,1,s) = 1.2067 - s
    A = (2 * mn + 1.62 * mb) / 3
    B = (2 + 1.62) / 3
    return (A - r_obs * B) / (1 - r_obs)

print("\n[1] shield fraction s from single-flag rows under the ALL reading at face value:")
s_gwen = solve_s(1.20, 1.20, r["G02"]); print(f"  G02 Gwen L4 +20 % all: s = {s_gwen:.4f}")
s_jas = solve_s(1.25, 1.25, r["G04"]); print(f"  G04 Jasser L5 +25 % all (undiluted): s = {s_jas:.4f}")
s_jas_d = solve_s(1.2404, 1.2404, r["G04"]); print(f"  G04 Jasser diluted by Aisling S1 (1.24/1.04): s = {s_jas_d:.4f}")
s_gwen_p = solve_s(1.24 / 1.04, 1.24 / 1.04, r["G02"]); print(f"  G02 Gwen in the damage-dealt pile (1.24/1.04): s = {s_gwen_p:.4f}")

print("\n[2] G03 Gwen + Jasser: product vs one pile, with s from G02 (own-factor Gwen) and from the pile reading:")
for label, mn, s in [("product 1.20 x 1.25", 1.5, s_gwen), ("product 1.20 x 1.2404", 1.2 * 1.2404, s_gwen),
                     ("one pile (1.04+0.20+0.25)/1.04", 1.49 / 1.04, s_gwen_p)]:
    print(f"  {label:34s} s={s:.4f} -> clock x{clock_ratio(mn, mn, s):.4f} (obs {r['G03']:.4f}); burst x{mn:.4f} (obs {q['G03']:.4f})")

s = s_gwen
print(f"\n[3] with s = {s:.4f} (own-factor Gwen), implied total multiplier m = r(1.2067 - s) + s per row and burst q:")
for k in ["G02", "G03", "G04", "G05", "G06", "G07", "G08"]:
    m = r[k] * (1.2067 - s) + s
    print(f"  {k}: implied event-average multiplier {m:.4f}   burst x{q[k]:.4f}")

print("\n[4] Sonya (G06 with Hendrik, G05 with Jasser) and Wayne (G07, G08):")
for hend, hl in [(1.20, "Hendrik divisor 1.20"), (1.2174, "Hendrik signed (1.12-0.20)/1.12 = 1.2174")]:
    # Sonya readings: ALL 1.20 ; NORMAL-ONLY ; in the extra-damage pile
    for sl, mn, mb, qb in [("Sonya ALL 1.20", 1.20, 1.20, 1.20),
                           ("Sonya NORMAL-ONLY", 1.20, 1.0, 1.0),
                           ("Sonya in extra-damage pile", 1.24 / 1.04, 1.86 / 1.66, 1.54 / 1.34)]:
        pr = clock_ratio(mn * hend, mb * hend, s); pq = qb * hend
        print(f"  G06 {hl:40s} + {sl:28s}: clock x{pr:.4f} (obs {r['G06']:.4f})  burst x{pq:.4f} (obs {q['G06']:.4f})")
for sl, mn, mb, qb in [("Sonya ALL 1.20", 1.20, 1.20, 1.20), ("Sonya NORMAL-ONLY", 1.20, 1.0, 1.0),
                       ("Sonya in extra-damage pile", 1.24 / 1.04, 1.86 / 1.66, 1.54 / 1.34)]:
    pr = clock_ratio(mn * 1.25, mb * 1.25, s); pq = qb * 1.25
    print(f"  G05 Jasser 1.25 + {sl:28s}: clock x{pr:.4f} (obs {r['G05']:.4f}, 14 defenders)  burst x{pq:.4f} (obs {q['G05']:.4f})")
# Wayne: an extra attack every 4 turns dealing 60 % of a normal attack (first fire turn 4): +0.15 of a normal event per
# turn on average, on top of the normal turn's damage; bursts untouched.  Two sub-readings: the extra attack carries the
# burst on burst turns (1/3 of its firings) or not.
for wl, extra in [("Wayne: 0.6 x normal event every 4 turns", 0.15), ("Wayne: 0.6 x (event incl. bursts) every 4 turns", 0.15 * (1.2067))]:
    # add the extra damage as a flat +extra per turn on average (shield already paid by the normal attack)
    base = avg(1, 1, s); pr = (base + extra) / base
    print(f"  G07 {wl:48s}: clock x{pr:.4f} (obs {r['G07']:.4f})  burst x1.0000 (obs {q['G07']:.4f})")
    base = avg(1.25, 1.25, s); pr = (base + extra * 1.25) / avg(1, 1, s)
    print(f"  G08 Jasser 1.25 + {wl:40s}: clock x{pr:.4f} (obs {r['G08']:.4f})  burst x1.25 (obs {q['G08']:.4f})")
