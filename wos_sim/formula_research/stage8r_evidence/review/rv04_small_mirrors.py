"""rv04: the clocked NanoMart N-v-N mirrors that the design's count table does not use.

  NanoMart_SetC_2v2_T1InfvT1Inf  : turns [318, 320]  (1v1 T1 Inf mirror, same kits: [264, 266])
  NanoMart_SetC_2v2_T1LanvT1Lan  : turns [36, 38]    (1v1 T1 Lan mirror, same kits: [30, 32])
  NanoMart_10v10 T6 Inf          : turns [402, 404]  (1v1 T6 Inf mirror, same kits: [264, 266])
stage6_validate only races their WINNER ("W6-raced: NanoMart count row, winner-only").

Discrete turn loop, simultaneous, focus fire on one front unit, per-target HP accumulator
(deaths when the accumulated damage reaches 1 pool, overflow carried), symmetric sides
(the kits roughly cancel in the 1v1 mirrors).  Per-side damage per turn = P(n) / t1, with
    linear  : P = n
    literal : P = sqrt(n)
    C       : P = sqrt(n * min(N_a0, N_b0))      (the design's constructed candidate)
Read-only, pure arithmetic.
"""
import math


def mirror(N, t1, law):
    a = b = N
    acc_a = acc_b = 0.0
    C = N
    t = 0
    while a > 0 and b > 0 and t < 100000:
        t += 1
        P = {"linear": lambda n: n, "literal": lambda n: math.sqrt(n),
             "C": lambda n: math.sqrt(n * C)}[law]
        da, db = P(b) / t1, P(a) / t1          # damage INTO a (from b) and into b (from a)
        acc_a += da
        acc_b += db
        ka, kb = min(a, int(acc_a + 1e-9)), min(b, int(acc_b + 1e-9))
        acc_a -= ka
        acc_b -= kb
        a -= ka
        b -= kb
    return t


cases = [("2v2 T1 Inf", 2, 265.0, (318, 320)),
         ("2v2 T1 Lan", 2, 31.0, (36, 38)),
         ("10v10 T6 Inf", 10, 265.0, (402, 404))]
print(f"{'battle':14} {'observed':>10} | {'linear':>7} {'literal sqrt':>12} {'C-normalised':>12}")
for name, N, t1, obs in cases:
    r = {law: mirror(N, t1, law) for law in ("linear", "literal", "C")}
    print(f"{name:14} {str(obs):>10} | {r['linear']:7d} {r['literal']:12d} {r['C']:12d}")
