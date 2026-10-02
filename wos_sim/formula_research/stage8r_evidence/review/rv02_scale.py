"""rv02: the count law, re-checked with evidence the design did not use.

Part A  The v9 / v9b / v9c deterministic farm ladders (wos_sim/data/pvp_ladder_v9*.json):
        Alpaca (T10 Inf + T6 MM, Bradley) vs Mueller (T7 Inf + T6 MM), 50/50 both sides,
        3k-20k per side, no procs (6Kv6K x3 identical).  The SAME account pair as exp1/2/7.
        These are panel-free relative-count ladders: the strength ratio is a free constant,
        so they test the count exponent without trusting any panel.
        Attacker casualties are all Infantry while the attacker's Marksmen stand, so with the
        attacker nearly constant:  C ~ N_def^(1+p-q) * N_att^(q-p)  for kills/turn ~ A^p B^q.
        linear (p=1,q=0): exponents +2 / -1.  sqrt (p=1/2,q=0): +1.5 / -0.5.
        Also: duration ratios from the Bradley S3 clock (2 turns every 4) vs each law.
Part B  The homogeneous survivor law fit (E free) vs E fixed at 2 and 1.5, K free.
Part C  exp1 / exp7 / X2 / exp5 under each reading (what C-normalised predicts).
Read-only; data read from the repo JSON files.
"""
import json
import math
import os

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))  # the repo root (path only; was a hard-coded checkout path)
DATA = os.path.join(REPO, "wos_sim", "data")


def load(name):
    return json.load(open(os.path.join(DATA, name), encoding="utf-8"))


def slope(xs, ys):
    lx = [math.log(x) for x in xs]
    ly = [math.log(y) for y in ys]
    mx, my = sum(lx) / len(lx), sum(ly) / len(ly)
    return sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)


v9b = load("pvp_ladder_v9b.json")
v9c = load("pvp_ladder_v9c.json")
v9 = load("pvp_ladder_v9.json")

print("PART A  v9b: attacker FIXED 10k, defender 3k/6k/10k/16k")
xb = [r["def_total"] for r in v9b["rungs"]]
cb = [r["att_inf_incap"] for r in v9b["rungs"]]
tb = [r["turns_est"] for r in v9b["rungs"]]
print("   def:", xb, " att Inf casualties:", cb, " turns_est (Bradley x4):", tb)
print(f"   casualty slope d ln C / d ln N_def = {slope(xb, cb):.3f}   (linear 2.0, sqrt 1.5)")
print(f"   last-3 slope (6k-16k)               = {slope(xb[1:], cb[1:]):.3f}")
print("   duration ratios vs the 10k rung (16 t):")
for d, t in zip(xb, tb):
    lin = 16 * d / 10000                       # T ~ D0/A
    csq = 16 * (math.sqrt(d / 10000) if d <= 10000 else d / 10000)   # C: rate ~ sqrt(A*min(A0,D0))
    lit = 16 * d / 10000                       # literal sqrt with A fixed: T ~ D0/sqrt(A) -> ~ D0
    print(f"     def {d:6d}: obs {t:3d}   linear {lin:5.1f}   C-normalised {csq:5.1f}   literal-sqrt {lit:5.1f}")

print("\nPART A' v9c: defender FIXED 6k, attacker 3k/6k/10k/16k/20k")
xa = [r["att_total"] for r in v9c["rungs"]]
ca = [r["att_inf_incap"] for r in v9c["rungs"]]
pa = [r["bradley_high_procs"] for r in v9c["rungs"]]
print("   att:", xa, " att Inf casualties:", ca, " Bradley S3 procs:", pa,
      "-> turns in [4p, 4p+3]")
print(f"   casualty slope (6k-20k, attacker >= defender) = {slope(xa[1:], ca[1:]):.3f}   (linear -1.0, sqrt -0.5)")
print("   duration vs the 6k rung (16 t):")
for a, p in zip(xa, pa):
    if a < 6000:
        continue
    lin = 16 * 6000 / a
    csq = 16 * math.sqrt(6000 / a)
    print(f"     att {a:6d}: obs {4*p:3d}-{4*p+3:3d}   linear {lin:5.1f}   C-normalised / literal-sqrt {csq:5.1f}")

print("\nPART B  homogeneous survivor law  S = (A^E - K D^E)^(1/E), total troops, 8 unique points")
pts = []
for r in v9["battles"]:
    A = r["att"]["inf"] + r["att"]["marks"]
    D = r["def_total"]
    pts.append((A, D, A - r["att_inf_incap"]))
for r in v9b["rungs"]:
    pts.append((10000, r["def_total"], 10000 - r["att_inf_incap"]))
for r in v9c["rungs"]:
    pts.append((r["att_total"], 6000, r["att_total"] - r["att_inf_incap"]))
pts = sorted(set(pts))


def fit(E):
    best = None
    for ki in range(1, 4001):
        K = ki / 10000
        err = 0.0
        for A, D, S in pts:
            inside = A ** E - K * D ** E
            if inside <= 0:
                err += 1e3
                continue
            pred_c = A - inside ** (1 / E)
            obs_c = A - S
            err += math.log(pred_c / obs_c) ** 2
        if best is None or err < best[0]:
            best = (err, K)
    return math.sqrt(best[0] / len(pts)), best[1]


for E in (2.0, 1.5, 1.4291):
    rms, K = fit(E)
    print(f"   E = {E:6.4f}: best K = {K:.4f}, log-RMSE of casualties = {rms:.3f}")

print("\nPART C  equal-tier single-class army battles under each reading")
# S = panel ratio (beta/alpha); f = attacker survivor fraction; from probe03 part 2
cases = {"exp1": (0.9416, 0.2419), "exp7": (0.8910, 0.3021)}
for k, (S, f) in cases.items():
    print(f"   {k}: obs f {f:.4f} | p=1 (L) {math.sqrt(1 - S):.4f} | p=1/2 (C or literal) {(1 - S) ** (2 / 3):.4f}"
          f" | p=1/2 with exp1's 0.9357 factor {(1 - 0.9357 * S) ** (2 / 3):.4f}")
# X2 predicted from exp5's R under each reading
S_x2, f_x2 = 0.0313, 0.9841
for p, R in ((1.0, 1.0344), (0.5, 1.0257)):
    fx = (1 - R * S_x2) ** (1 / (1 + p))
    print(f"   X2 from exp5's R, p={p}: survivors {fx*10000:7.0f} of 10,000 (obs {f_x2*10000:.0f};"
          f" casualties pred {10000*(1-fx):.0f} vs obs 159)")
