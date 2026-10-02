"""rv03: re-check the frozen predictions of T1 and T2, their robustness, and a sharper
alternative for the count-law conflict.

T1  attacker survivor fraction at 3:2 under p=1 and p=1/2; how far r must be off for one
    law to land on the other's prediction (or the midpoint).
T1' the SAME pair as exp1 (Alpaca vs Mueller, Lv1 Infantry, hero-free, encampment, exp1
    panels) at 3:2 and 2:3.  Both readings are pinned by exp1 itself:
      p=1    : r = S = 0.9416 (zero constants, exp1 fits to 0.01 %)
      p=1/2  : r = 0.9357*S = 0.8811 (the factor exp1/exp2/exp7 all need)
    so the prediction needs no new panel and no free constant.
T2  N Gatot-led T6 Infantry vs one T1 Infantry: turns under sqrt / linear pooling, and
    the Gatot S2 trigger COUNT the report would show if the counter ticks once per
    attacking troop rather than once per class attack event (unverified for N > 1).
"""
import math


def frac(A0, B0, r, p):
    """(winner, survivor fraction of the winner)."""
    lhs = A0 ** (1 + p) - r * B0 ** (1 + p)
    if lhs > 0:
        return "A", lhs ** (1 / (1 + p)) / A0
    return "D", (B0 ** (1 + p) - A0 ** (1 + p) / r) ** (1 / (1 + p)) / B0


print("T1  3:2, attacker survivor fraction")
for r in (0.90, 0.95, 0.997, 1.0, 1.05, 1.10):
    print(f"   r={r:5.3f}: p=1 {frac(3, 2, r, 1)[1]:.4f}   p=1/2 {frac(3, 2, r, 0.5)[1]:.4f}")
# r needed for p=1 to mimic p=1/2 at r=1, and for each to reach the midpoint
f_sq, f_lin = frac(3, 2, 1.0, 0.5)[1], frac(3, 2, 1.0, 1)[1]
mid = (f_sq + f_lin) / 2
r_mimic = (1 - f_sq ** 2) * 9 / 4
r_mid_lin = (1 - mid ** 2) * 9 / 4
r_mid_sq = (1 - mid ** 1.5) * 1.5 ** 1.5
print(f"   p=1 reproduces the p=1/2 value only at r={r_mimic:.3f}; midpoint {mid:.3f} needs "
      f"r={r_mid_lin:.3f} (p=1) or r={r_mid_sq:.3f} (p=1/2)")

print("\nT1' exp1 pair (Alpaca attacker vs Mueller), Lv1 Inf, hero-free, exp1 panels")
S = 0.9416
for (A0, B0) in ((3, 2), (2, 3), (1, 1)):
    w1, f1 = frac(A0, B0, S, 1)
    w5, f5 = frac(A0, B0, 0.9357 * S, 0.5)
    w5n, f5n = frac(A0, B0, S, 0.5)
    print(f"   {A0}:{B0}: p=1 {w1} {f1:.3f} | p=1/2 + exp1 factor {w5} {f5:.3f} | p=1/2 no factor {w5n} {f5n:.3f}")

print("\nT2  N Gatot-led T6 Inf vs 1 T1 Inf (t_unit 63.68 from the stage6 law)")
t = 63.68
print(f"   {'N':>3} | {'turns sqrt':>10} {'turns lin':>9} | {'S2 count/troop sqrt':>19} {'S2 count/troop lin':>18}")
for n in (1, 2, 4, 8, 16, 32):
    ts, tl = math.ceil(t / math.sqrt(n)), math.ceil(t / n)
    print(f"   {n:3d} | {ts:10d} {tl:9d} | {ts * n:19d} {tl * n:18d}")
print("   with G_w(6) = 12.7-13.0 (the cross-instrument tension) the N=1 rung reads ~75 instead of 64;"
      " ratios t(N)/t(1) are unaffected")
