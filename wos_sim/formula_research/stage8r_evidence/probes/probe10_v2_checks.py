"""probe10 (design v2): my own re-check of every review finding that changes a number.

A  clocked N-v-N mirrors (NanoMart SetC 2v2 Inf / Lan, 10v10 T6 Inf) under the three
   pooling readings, discrete turns, per-target HP accumulator, simultaneous removal,
   symmetric sides; t1 swept over the 1v1 band so the verdict is not a rounding artefact.
B  the deterministic v9 / v9b / v9c ladders (wos_sim/data/pvp_ladder_v9*.json):
   (i)  homogeneous survivor law A^E - A0^E = -K D0^E, K free: best E and fit at E = 2, 1.5
   (ii) durations: continuum race under L and C with K from (i), normalised at 10k v 10k
        = 16 turns, against the Bradley-S3 clock window [4p, 4p+3].
C  the sequential-tanking ladder (N hero-less T1 Inf vs the 2-unit duo) under C:
   per-death interval t_solo / sqrt(min(N, 2)).
D  T1' predictions: exp1's accounts and panels at 3:2 and 2:3 under L (r = S),
   C with exp1's factor (r = 0.9357 S) and C without it.
E  T2: four readings (sqrt / linear pooling  x  Gatot S2 counter per turn / per troop).
F  T3: two Gatot-led targets, knife-edge N* under pooling x shield readings.
G  the K factorisation under every choice of the three uncertain cells.
H  stage6_validate W6: coin-flip rows whose law winner disagrees with the observed one.
Read-only.
"""
import itertools
import json
import math
import os
import re

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))  # the repo root (path only; was a hard-coded checkout path)
DATA = os.path.join(REPO, "wos_sim", "data")
HERE = os.path.dirname(os.path.abspath(__file__))


def mirror(N, t1, law, edge=1.0):
    """symmetric N v N; side A's per-unit rate x edge. Returns (turns, winner, survivors)."""
    a = b = N
    acc_a = acc_b = 0.0
    C = N
    P = {"L": lambda n: n, "S": lambda n: math.sqrt(n), "C": lambda n: math.sqrt(n * C)}[law]
    t = 0
    while a > 0 and b > 0 and t < 200000:
        t += 1
        acc_b += edge * P(a) / t1
        acc_a += P(b) / t1
        ka, kb = min(a, int(acc_a + 1e-9)), min(b, int(acc_b + 1e-9))
        acc_a -= ka
        acc_b -= kb
        a -= ka
        b -= kb
    return t, ("A" if a > 0 else "B" if b > 0 else "mutual"), max(a, b)


def part_a():
    print("A  clocked N-v-N mirrors (turns); t1 swept over the 1v1 band, A's edge 1.00 and 1.02")
    cases = [("2v2 T1 Inf (SetC)", 2, (264, 266), (318, 320)),
             ("2v2 T1 Lan (SetC)", 2, (30, 32), (36, 38)),
             ("10v10 T6 Inf", 10, (264, 266), (402, 404))]
    for name, N, band, obs in cases:
        cells = []
        for law in ("L", "S", "C"):
            vals = sorted({mirror(N, t1, law, e)[0] for t1 in (band[0], (band[0] + band[1]) / 2, band[1])
                           for e in (1.0, 1.02)})
            cells.append(f"{law}: {vals[0]}-{vals[-1]}")
        print(f"   {name:18} obs {obs}   " + "   ".join(cells))


def load(n):
    return json.load(open(os.path.join(DATA, n), encoding="utf-8"))


def v9_points():
    v9, v9b, v9c = load("pvp_ladder_v9.json"), load("pvp_ladder_v9b.json"), load("pvp_ladder_v9c.json")
    pts = {}
    for r in v9["battles"]:
        A = r["att"]["inf"] + r["att"]["marks"]
        pts[(A, r["def_total"])] = (r["att_inf_incap"], r["bradley_s3_procs"])
    for r in v9b["rungs"]:
        pts[(10000, r["def_total"])] = (r["att_inf_incap"], r["bradley_s3_procs"])
    for r in v9c["rungs"]:
        pts[(r["att_total"], 6000)] = (r["att_inf_incap"], r["bradley_high_procs"])
    return pts


def fitK(pts, E):
    best = None
    for ki in range(1, 6001):
        K = ki / 20000
        err = 0.0
        for (A, D), (c, _) in pts.items():
            inside = A ** E - K * D ** E
            if inside <= 0:
                err += 1e3
                continue
            err += math.log((A - inside ** (1 / E)) / c) ** 2
        if best is None or err < best[0]:
            best = (err, K)
    return math.sqrt(best[0] / len(pts)), best[1]


def race_time(A0, D0, K, law, dt=0.001):
    """continuum time for A to wipe D. Units: A kills D at P(A)/1, D kills A at K' P(D)
    with K' chosen so the survivor law matches K (rates in the ratio K)."""
    C = min(A0, D0)
    p = 1.0 if law == "L" else 0.5
    P = (lambda n: n) if law == "L" else (lambda n: math.sqrt(n * C))
    A, D, t = float(A0), float(D0), 0.0
    while D > 0 and A > 0:
        dA = K * P(D) * dt
        dD = P(A) * dt
        A -= dA
        D -= dD
        t += dt
    return t


def part_b():
    pts = v9_points()
    print("\nB  v9 / v9b / v9c deterministic ladders: 8 unique (N_att, N_def) points")
    best = min((fitK(pts, E / 1000)[0], E / 1000) for E in range(1300, 2101, 10))
    for E in (2.0, 1.5, best[1]):
        rms, K = fitK(pts, E)
        print(f"   survivor law E = {E:.3f}: K = {K:.4f}, casualty log-RMSE {rms:.3f}")
    print("   durations (continuum, K from the matching E, normalised at 10k v 10k = 16 t) vs Bradley window [4p, 4p+3]:")
    rmsL, KL = fitK(pts, 2.0)
    rmsC, KC = fitK(pts, 1.5)
    refL = race_time(10000, 10000, KL, "L")
    refC = race_time(10000, 10000, KC, "C")
    hitL = hitC = 0
    for (A, D), (c, procs) in sorted(pts.items()):
        tl = 16 * race_time(A, D, KL, "L") / refL
        tc = 16 * race_time(A, D, KC, "C") / refC
        lo, hi = 4 * procs, 4 * procs + 3
        okL, okC = lo - 0.5 <= tl <= hi + 0.5, lo - 0.5 <= tc <= hi + 0.5
        hitL += okL
        hitC += okC
        print(f"     {A:6d} v {D:6d}: window [{lo:2d},{hi:2d}]   L {tl:5.1f} {'ok' if okL else '--'}   C {tc:5.1f} {'ok' if okC else '--'}")
    print(f"   inside the window: L {hitL}/{len(pts)}, C {hitC}/{len(pts)}")


def part_c():
    print("\nC  sequential-tanking ladder vs the duo (t_solo 78): C predicts the per-death interval 78/sqrt(min(N,2))")
    print(f"   N >= 2: 78/sqrt(2) = {78 / math.sqrt(2):.1f} turns per death;  measured middle 54, last 57, first 33")


def frac(A0, B0, r, p):
    lhs = A0 ** (1 + p) - r * B0 ** (1 + p)
    if lhs > 0:
        return "att", lhs ** (1 / (1 + p)) / A0
    return "def", (B0 ** (1 + p) - A0 ** (1 + p) / r) ** (1 / (1 + p)) / B0


def part_d():
    print("\nD  T1' (exp1 accounts and panels, S = 0.9416), winner and winner's survivor fraction")
    S = 0.9416
    for A0, B0 in ((2000, 2000), (3000, 2000), (2000, 3000)):
        L = frac(A0, B0, S, 1.0)
        Cf = frac(A0, B0, 0.9357 * S, 0.5)
        Cn = frac(A0, B0, S, 0.5)
        print(f"   {A0} v {B0}: L {L[0]} {L[1]:.3f} ({L[1]*max(A0,B0) if L[0]=='x' else L[1]*(A0 if L[0]=='att' else B0):.0f})"
              f" | C x0.936 {Cf[0]} {Cf[1]:.3f} ({Cf[1]*(A0 if Cf[0]=='att' else B0):.0f})"
              f" | C no factor {Cn[0]} {Cn[1]:.3f} ({Cn[1]*(A0 if Cn[0]=='att' else B0):.0f})")
    print("   roles swapped (T7), 2000 v 2000, Mueller attacking: role term -> Mueller's side gets x(1/0.936);"
          " account term -> Alpaca keeps it; none -> L/C-no-factor values")
    for label, r in (("account term (Alpaca keeps x0.936)", 1 / (0.9357 * S)), ("role term (attacker gets it)", 0.9357 / S),
                     ("no term, C", 1 / S)):
        w, f = frac(2000, 2000, r, 0.5)
        print(f"     {label:38}: winner {w} (attacker = Mueller), survivor fraction {f:.3f}")


def part_e():
    print("\nE  T2: N Gatot-led T6 Inf vs ONE T1 Inf (t_unit 63.68): Gatot S2 trigger count the report shows")
    t = 63.68
    print(f"   {'N':>3}  sqrt/per-turn  sqrt/per-troop  linear/per-turn  linear/per-troop")
    for n in (1, 2, 4, 8, 16):
        ts, tl = math.ceil(t / math.sqrt(n)), math.ceil(t / n)
        print(f"   {n:3d}  {ts:13d}  {ts*n:14d}  {tl:15d}  {tl*n:16d}")


def part_f():
    print("\nF  T3: two Gatot-led T1 Inf targets vs N T6 FC1 Marksmen; 1-target edge is 21 (capped) / 22 (kill)")
    print("   sqrt pooling:  per-troop shields -> edge stays 21/22;  pooled shields (2B) -> N* in (84, 88]")
    print("   linear pooling: per-troop shields -> 21/22;           pooled shields (2B) -> N* in (42, 44]")


def part_f2():
    print("\nF2 the 21/22 Marksman knife-edge against Mueller's Gatot under sqrt(N) pooling with a flat budget")
    # target: Mueller's aura'd Gatot T1 Inf eff D 23.168, H 12.522; dealer T6 FC1 MM eff A 30.382, L 27.492
    t1 = 90.11 * 23.168 * 12.522 / (30.382 * 27.492) * 1.0 * 1.0      # K(MM->Inf) * DH/AL * G_w^MM(6)=1 * G_l(1)=1
    need = (1 / 147 - 1 / 1500) / (math.sqrt(22) - math.sqrt(21))      # r1/P lower bound
    print(f"   law clock of one Marksman t1 = {t1:.1f} turns; the knife-edge needs t1 <= {1/need:.1f} "
          f"(a Marksman {t1*need:.2f}x stronger than the law)")


def part_t4_t6b():
    print("\nT4 (N > 1 rung) and T6b predictions under C")
    print("   T4: packet pooling like the attack -> the skill share of damage is the same at N = 1 and N = 4;"
          " a per-hero packet (not pooled) -> its share falls by 1/sqrt(4) = 0.5 at N = 4")
    t = 78.0
    print(f"   T6b (N hero-less T1 Inf vs a hero-less Inf + MM duo, t_solo measured in the same session):")
    for n in (1, 2, 3, 4, 5):
        c = min(n, 2)
        deaths = [math.ceil(k * t / math.sqrt(c)) for k in range(1, n + 1)]
        print(f"     N={n}: C predicts deaths at {deaths} (t_solo=78 scale); measured vs the Gatot/Vulcanus duo:"
              f" {[78] if n == 1 else [33] + [33 + 54 * j for j in range(1, n - 1)] + [33 + 54 * (n - 2) + 57]}")


def part_g():
    print("\nG  factorisation spread with the passive, per choice of the uncertain cells")
    KII, KIL, KIM, KMM = 12.524, 22.43, 73.16, 566.66
    for lm, mi, li in itertools.product((488.71, 516.32), (90.11, 91.159), (90.38, 111.29)):
        g = {"Inf": KII, "Lan": KIL * 1.1, "MM": KIM}
        fl = (lm * 1.1 / g["MM"], li / g["Inf"])
        fm = (mi * 1.1 / g["Inf"], KMM / g["MM"])
        fl0 = (lm / KIM, li / KII)
        fm0 = (mi / KII, KMM / KIM)
        sp = lambda a: (max(a) / min(a) - 1) * 100
        print(f"   Lan->MM {lm:6.1f} MM->Inf {mi:6.2f} Lan->Inf {li:6.2f}: Lancer check {sp(fl0):5.1f}% -> {sp(fl):5.1f}%"
              f"   Marksman check {sp(fm0):4.1f}% -> {sp(fm):4.1f}%")


def part_t5a_iii():
    print("\nT5a (iii) candidate K(Lan->Inf) values a clean inert-Gatot cell would discriminate")
    for lm in (488.71, 516.32):
        print(f"   factorised from Lan->MM {lm}: no passive {lm / 73.16 * 12.524:6.2f}   "
              f"with passive {lm * 1.1 / 73.16 * 12.524:6.2f}")
    print("   budget-gate cell 90.38 (linear pooling vs Gatot); T3 ordinary edge 111.29")


def part_h():
    print("\nH  stage6_validate W6 coin-flip rows whose law winner differs from the observed winner")
    txt = open(os.path.join(HERE, "stage6_validate.out.txt"), encoding="utf-8").read()
    block = txt.split("  COIN_FLIP  16")[1].split("  ABSTAIN  ")[0]
    rows = re.findall(r"obs=(\w+)\s+law_pred=(\w+)", block)
    print(f"   coin-flip rows {len(rows)}, law winner wrong {sum(1 for o, p in rows if o != p)}")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    part_f()
    part_f2()
    part_t4_t6b()
    part_g()
    part_t5a_iii()
    part_h()
