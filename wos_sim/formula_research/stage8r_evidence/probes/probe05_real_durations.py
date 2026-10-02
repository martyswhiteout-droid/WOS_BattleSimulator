"""probe05: how long would the 13 real army battles last under the LAB law?

Hero-free, proc-free, T12-free, buff-free continuum race on the real compositions
and real (final) panels.  Per-unit clock d->t at equal tiers:
    t_unit = Tough(t)/Off(d) * [(1+pD_t)(1+pH_t)] / [(1+pA_d)(1+pL_d)] / 1.10^[d counters t]
with Tough/Off from the passive-corrected factorisation of the measured K cells
(probe04 part d) and the tier ratio m(tier_t)/m(tier_d) set to 1 (ASSUMED: both
armies sit at T10-T12 and m above T10 is unmeasured).
Targeting: every dealer class fires at the enemy FRONT class (absorption Inf->Lan->MM,
the lab's measured order).  Pooling variants:
    linear   kills/turn = N_d / t_unit                      (Lanchester square)
    sqrtN    kills/turn = sqrt(N_d) / t_unit                (lab law, literal, f(1)=1)
    sqrtNC   kills/turn = sqrt(N_d * C) / t_unit, C = min(side totals at start)
Observed clocks: STAGE7A_REPORT.md s4.1 (RAW_01..08, floor convention) and
anchor_eval.REALITY (A1 = T12_01, A2 = T12_02, A5 = T12_05).  T12_03 / T12_04 have
no clock recorded in the repo that I could map (left blank).
Read-only.
"""
import json
import math
import os

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))  # the repo root (path only; was a hard-coded checkout path)
NORM = os.path.join(REPO, "Scenarios", "normalized")
C3 = ("Infantry", "Lancer", "Marksman")
COUNTER = {("Infantry", "Lancer"), ("Lancer", "Marksman"), ("Marksman", "Infantry")}
TOUGH = {"Infantry": 300.58, "Lancer": 98.69, "Marksman": 73.16}   # probe04 (d)
OFF = {"Infantry": 1.000, "Lancer": 2.747, "Marksman": 3.832}       # probe04 (d)
OBS_TURNS = {"RAW_01": (28, 29), "RAW_02": (12, 14), "RAW_03": (18, 20), "RAW_04": (42, 43),
             "RAW_05": (45, 47), "RAW_06": (32, 35), "RAW_07": (40, 43), "RAW_08": (40, 43),
             "T12_01": (15, 17), "T12_02": (23, 27), "T12_05": (20, 45)}


def side(sc):
    counts = {c: float(sc.get("formation_counts", {}).get(c, 0.0)) for c in C3}
    pan = sc["panel"]
    mult = {c: {s: 1.0 + float(pan.get(f"{c}|{s}", 0.0)) for s in ("Attack", "Defense", "Lethality", "Health")}
            for c in C3}
    return counts, mult


def t_unit(d, t, md, mt):
    clock = TOUGH[t] / OFF[d] * (mt[t]["Defense"] * mt[t]["Health"]) / (md[d]["Attack"] * md[d]["Lethality"])
    if (d, t) in COUNTER:
        clock /= 1.10
    return clock


def race(a, d, mode, dt=0.02, tmax=200000):
    (na, ma), (nd, md) = a, d
    na, nd = dict(na), dict(nd)
    Cc = min(sum(na.values()), sum(nd.values()))
    t = 0.0
    while sum(na.values()) > 0.5 and sum(nd.values()) > 0.5 and t < tmax:
        fa = next((c for c in C3 if nd[c] > 0.5), None)   # A shoots D's front
        fd = next((c for c in C3 if na[c] > 0.5), None)
        ka = kd = 0.0
        for c in C3:
            if na[c] > 0.5:
                n = na[c] if mode == "linear" else math.sqrt(na[c] * (Cc if mode == "sqrtNC" else 1.0))
                ka += n / t_unit(c, fa, ma, md)
            if nd[c] > 0.5:
                n = nd[c] if mode == "linear" else math.sqrt(nd[c] * (Cc if mode == "sqrtNC" else 1.0))
                kd += n / t_unit(c, fd, md, ma)
        nd[fa] = max(0.0, nd[fa] - ka * dt)
        na[fd] = max(0.0, na[fd] - kd * dt)
        t += dt
    w = "A" if sum(na.values()) > sum(nd.values()) else "D"
    return w, t, sum(na.values()), sum(nd.values())


def main():
    print(f"{'battle':7} {'own role':8} {'N own':>9} {'N enemy':>9} {'real':>5} {'obs turns':>10} | "
          f"{'linear: win turns':>18} | {'sqrtNC: win turns':>18} | sqrtN: turns")
    for fn in sorted(os.listdir(NORM)):
        sc = json.load(open(os.path.join(NORM, fn), encoding="utf-8"))
        name = fn[:-5]
        own, en = side(sc["own"]), side(sc["enemy"])
        own_att = sc["own"].get("role") == "rally" or sc["_expected_real_outcome"].get("own_role") == "attacker"
        real = sc["_expected_real_outcome"]["real_winner"]
        res = {}
        for mode in ("linear", "sqrtNC"):
            w, t, sa, sd = race(own, en, mode)
            res[mode] = ("own" if w == "A" else "enemy", t)
        # sqrtN literal: coarse step, cap the clock (it is enormous)
        w, t, _, _ = race(own, en, "sqrtN", dt=500.0, tmax=5e7)
        obs = OBS_TURNS.get(name)
        print(f"{name:7} {sc['own'].get('role','?'):8} {sum(own[0].values()):9.0f} {sum(en[0].values()):9.0f} "
              f"{real:>5} {str(obs) if obs else '-':>10} | {res['linear'][0]:>6} {res['linear'][1]:8.1f}t | "
              f"{res['sqrtNC'][0]:>6} {res['sqrtNC'][1]:8.1f}t | {t:10.0f}t")
    # composition / panel summary
    print("\ncompositions (own | enemy) and Infantry panel multipliers (A, D, L, H):")
    for fn in sorted(os.listdir(NORM)):
        sc = json.load(open(os.path.join(NORM, fn), encoding="utf-8"))
        o, e = side(sc["own"]), side(sc["enemy"])
        f = lambda s: "/".join(f"{s[0][c]/1000:.0f}k" for c in C3)
        g = lambda s: ",".join(f"{s[1]['Infantry'][k]:.1f}" for k in ("Attack", "Defense", "Lethality", "Health"))
        print(f"  {fn[:-5]:7} own {f(o):>20} [{g(o)}]   enemy {f(e):>20} [{g(e)}]")


if __name__ == "__main__":
    main()
