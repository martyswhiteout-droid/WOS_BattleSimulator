"""rv05: recheck of design v2 (frozen predictions, the x0.936 factor, R5 (a), M2 rebuttal).

1. M2 Marksman half with the SECOND documented Inf->MM instrument (stage6_tables.py:74-76:
   ENIF1b_R01/R04 77.15, ENIF2_R05 76.84 -- the same ENIF instrument that froze MM->Inf 90.11).
2. T5a(iii) candidate Lan->Inf values with both Inf->MM instruments.
3. T1' / T7 frozen predictions (continuum; whole troops), and T7 sensitivity to r.
4. T2 four readings, T6b deaths, T3 edge, F2 1.78x.
5. R5 acceptance (a): v9 casualty counts under C (E = 1.5) with the strength constant solved
   from ONE source rung (10k v 10k), homogeneous approximation.
"""
import math

print("1. Marksman factorisation check, f(MM) from MM->Inf (x1.1 passive or not) vs MM->MM")
KII, KMM = 12.524, 566.66
for kim in (73.16, 76.84, 77.15):
    for mi in (90.11, 91.159):
        a0, b = mi / KII, KMM / kim
        sp0 = (max(a0, b) / min(a0, b) - 1) * 100
        sp1 = (max(a0 * 1.1, b) / min(a0 * 1.1, b) - 1) * 100
        print(f"   Inf->MM {kim:6.2f}  MM->Inf {mi:6.2f}: no passive {sp0:4.1f}%   passive {sp1:4.1f}%")

print("\n2. T5a(iii) candidate K(Lan->Inf) = Lan->MM [x1.1] / Inf->MM x Inf->Inf")
for kim in (73.16, 77.15):
    for lm in (488.71, 516.32):
        print(f"   Inf->MM {kim:6.2f} Lan->MM {lm:6.2f}: no passive {lm / kim * KII:6.2f}   passive {lm * 1.1 / kim * KII:6.2f}")


def frac(A0, B0, r, p):
    lhs = A0 ** (1 + p) - r * B0 ** (1 + p)
    if lhs > 0:
        return "att", lhs ** (1 / (1 + p)) / A0
    return "def", (B0 ** (1 + p) - A0 ** (1 + p) / r) ** (1 / (1 + p)) / B0


S, F = 0.9416, 0.9357
print("\n3. T1' (Alpaca attacking Mueller, exp1 panels)")
for A0, B0 in ((2000, 2000), (3000, 2000), (2000, 3000)):
    out = []
    for lab, r, p in (("L", S, 1.0), ("Cx0.936", F * S, 0.5), ("C", S, 0.5)):
        w, f = frac(A0, B0, r, p)
        n = A0 if w == "att" else B0
        out.append(f"{lab} {w} {f:.3f} ({f * n:.0f})")
    print(f"   {A0} v {B0}: " + " | ".join(out))
print("   T7 (Mueller attacking Alpaca), r = beta/alpha with Alpaca defending, panel r0 = 1/S")
for k in (1.0, 0.9):
    for lab, r in (("account", 1 / (F * S)), ("role", F / S), ("none", 1 / S)):
        A0, B0 = 2000 * k, 2000
        w, f = frac(A0, B0, r, 0.5)
        # sensitivity: survivor change for a 1 % change in r
        w2, f2 = frac(A0, B0, r * 1.01, 0.5)
        print(f"     Mueller {A0:.0f} v Alpaca {B0}: {lab:8} r={r:.4f} -> {w} {f:.3f} ({f*(A0 if w=='att' else B0):.0f})"
              f"   r+1% -> {w2} {f2:.3f}")

print("\n4. T2 counts, T6b deaths, T3 edges, F2")
t = 63.68
for n in (1, 2, 4, 8, 16):
    s, l = math.ceil(t / math.sqrt(n)), math.ceil(t / n)
    print(f"   T2 N={n:2d}: sqrt/turn {s:3d} sqrt/troop {s*n:4d} lin/turn {l:3d} lin/troop {l*n:3d}")
print("   T6b deaths (t_solo 78, C = 2):", [math.ceil(k * 78 / math.sqrt(2)) for k in range(1, 6)])
print("   T3 pooled 2B under sqrt: N* in (4*21, 4*22] = (84, 88]; linear (42, 44]")
t1 = 90.11 * 23.168 * 12.522 / (30.382 * 27.492)
need = (1 / 147 - 1 / 1500) / (math.sqrt(22) - math.sqrt(21))
print(f"   F2: law t1 {t1:.2f}, needed <= {1/need:.2f}, ratio {t1*need:.3f} (G_w^MM(6) = 1.17 -> {1.17*t1*need:.2f})")

print("\n5. R5 (a): v9 casualties under C (E = 1.5), K solved from the 10k v 10k source rung only")
pts = [(4000, 3000, 244), (6000, 6000, 579), (10000, 10000, 966), (10000, 3000, 169), (10000, 6000, 447),
       (10000, 16000, 1835), (3000, 6000, 775), (16000, 6000, 343), (20000, 6000, 338)]
K = 1 - (1 - 966 / 10000) ** 1.5
print(f"   K = {K:.4f}")
bad = 0
for A, D, c in pts:
    pred = A - (A ** 1.5 - K * D ** 1.5) ** (1 / 1.5)
    dev = (pred / c - 1) * 100
    bad += abs(dev) > 5 and not (A == 10000 and D == 10000)
    print(f"   {A:6d} v {D:6d}: obs {c:5d}  pred {pred:7.1f}  {dev:+6.1f}%")
print(f"   non-source rows outside +-5 %: {bad} of 8 (the design counts 7 non-source rows; 6k v 6k appears in v9 and v9c)")

print("\n6. comparative criterion: L (E = 2) vs C (E = 1.5), each with K from the 10k v 10k source rung")
for E in (2.0, 1.5):
    K = 1 - (1 - 966 / 10000) ** E
    devs = []
    for A, D, c in pts:
        if (A, D) == (10000, 10000):
            continue
        pred = A - (A ** E - K * D ** E) ** (1 / E)
        devs.append(f"{A//1000}k/{D//1000}k {100*(pred/c-1):+.1f}%")
    print(f"   E={E}: " + "  ".join(devs))
