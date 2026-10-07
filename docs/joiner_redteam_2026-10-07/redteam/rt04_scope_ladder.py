"""rt04: FROZEN predictions for the pooling-SCOPE ladder (R2.2), through the lab engine (no army-engine factor).

Attacker: hero-less, FC-free, T1 Infantry n_I + T1 Marksmen n_M (total 1000): rungs 1000/0, 900/100, 700/300, 500/500.
Defender: hero-less, FC-free city garrison of G T1 Infantry.  Deterministic (no T7+ troops, no FC, no heroes).
Readings: rule C pooled per dealer STACK (default) vs per SIDE (branch pool_C_side_scope); multi-class target =
hp_limited (per-class HP in absorption order) and the stage-5 default, printed for information.
Panels: reference = minimart's no-hero baseline on both sides (Inf 12/10/10/2, MM 12/10/10/4).  Re-run with the
captured panels BEFORE reading the results (edit PANELS below)."""
import sys
from wos_sim.formula_research.lab_engine import Options, simulate

PANELS = {
    "att_I": {"Attack": 12.0, "Defense": 10.0, "Lethality": 10.0, "Health": 2.0},
    "att_M": {"Attack": 12.0, "Defense": 10.0, "Lethality": 10.0, "Health": 4.0},
    "def_I": {"Attack": 12.0, "Defense": 10.0, "Lethality": 10.0, "Health": 2.0},
}
RUNGS = ((1000, 0), (900, 100), (700, 300), (500, 500))


def army_att(nI, nM, tier=1):
    a = []
    if nI:
        a.append({"cls": "Infantry", "tier": tier, "count": nI, "panel": PANELS["att_I"]})
    if nM:
        a.append({"cls": "Marksman", "tier": tier, "count": nM, "panel": PANELS["att_M"]})
    return a


def army_def(G, tier=1):
    return [{"cls": "Infantry", "tier": tier, "count": G, "panel": PANELS["def_I"]}]


def run(G, comp="hp_limited"):
    rows = []
    for nI, nM in RUNGS:
        out = []
        for scope in ("stack", "side"):
            r = simulate(army_att(nI, nM), army_def(G), None, None,
                         Options(composition=comp, pool_scope=scope))
            # per-class attacker deaths
            dI = sum(1 for _, c in r.att_deaths if c == "Infantry")
            dM = sum(1 for _, c in r.att_deaths if c == "Marksman")
            out.append((r.winner, r.turns, r.survivors["attacker"], r.survivors["defender"], dI, dM))
        rows.append(((nI, nM), out))
    return rows


if __name__ == "__main__":
    Gs = [int(x) for x in sys.argv[1:]] or [1000, 1200, 1400, 1600]
    for comp in ("hp_limited",):
        for G in Gs:
            print(f"--- garrison G = {G} T1 Infantry  [{comp}]")
            print("    rung (Inf/MM) | PER-STACK: winner turn att_surv def_surv (att Inf lost, MM lost) | PER-SIDE: same")
            for (nI, nM), out in run(G, comp):
                s, d = out
                print(f"    {nI:4d}/{nM:<4d} | {s[0]:9s} t={s[1]!s:>4} A={s[2]:4d} D={s[3]:4d} (I-{s[4]}, M-{s[5]}) | "
                      f"{d[0]:9s} t={d[1]!s:>4} A={d[2]:4d} D={d[3]:4d} (I-{d[4]}, M-{d[5]})")
