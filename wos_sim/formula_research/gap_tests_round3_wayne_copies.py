"""How several copies of Wayne's first skill combine (gap 8; tests 8B, 8C, 8E of 17 / 19 October and M08 / M09 of 9 October).

Skill text: "all troops launch an extra attack every 4 turns, dealing 20 / 40 / 60 / 80 / 100 % damage" at levels 1-5, so
against a level-4 copy the other levels weigh 0.25 / 0.50 / 0.75 / 1.00 / 1.25.

Conventions used (binding for this module)
  * Turns = the Gatot second-skill count of the defender (turn_inference.turns); one count is +-0.5 turn of rounding
    (the last turn is partial).  Nothing here is fitted to a chance quantity: the defender takes no damage
    (injured 0, losses 0 in every battle used), so its damage per turn does not depend on the dying army's standing
    count (no attrition correction is needed here: the correction is 1) and no chance skill touches the clock.  The
    only noise on a turn count is therefore the rounding, modelled as uniform +-0.5 and propagated by a seeded Monte
    Carlo (sigma below = that propagation, nothing else).
  * Added fraction a_n = turns_reference / turns_n - 1; the reference is the 17 October standard battle B00003 (231
    turns) for the 17 / 19 October battles and M04 (1,027 turns) for the 9 October ones.
  * The effective number of level-4 copies W (the "weight sum"): copies add -> a_n = a_1 x W.  1 L4 copy = 1.00,
    L3 = 0.75, L5 = 1.25 (60 / 80 / 100 % over 80 %).
  * JayKwalynn's added T1 Infantry (8E only) lifts the defender's damage by its own share of the kills.  Primary
    correction: the three standard Infantry made 29 of the 1,750 kills in B00003, so one more adds 29 / 3 / 1750 =
    0.552 % (and the 8E participant rows agree: the original three made 13 + 8 + 8 = 29, the new one 10 = the 9.67
    expected; 39 against 38.7 expected for four).  Sensitivity: FC8 like Mr Garvey's own (13 / 1750) and the observed
    10 / 1740.
  * Kills = injured troops only; the T1 wipe splits 35 / 65 injured / lightly injured; every Kills row of a wipe is a
    SHARE of the wipe, so Aisling S3 totals are read per turn (turns are the measurement), see part 3.
  * Labels: MEASURED only where no chance element and no unread skill level touches the quantity; SUPPORTED /
    REJECTED with the sigma otherwise.  The LEVEL hypothesis is never fitted: it is a discrete grid {L1..L5} on the two
    unread copies, and it is settled only by the two skill-page screenshots (TaMouThee's Wayne, JayKwalynn's Wayne).

Run (from the repo root):  PYTHONIOENCODING=utf-8 py -m wos_sim.formula_research.gap_tests_round3_wayne_copies
"""
from __future__ import annotations

import glob
import io
import itertools
import json
import math
import os

import numpy as np

HERE = os.path.dirname(__file__)
DIR = os.path.join(HERE, "..", "data", "experiments", "Lab tests for the eight open gaps")
M_DIR = os.path.join(HERE, "..", "data", "experiments", "More_Joiner_Tests_2026-10-09")

LEVEL_WEIGHT = {1: 0.25, 2: 0.50, 3: 0.75, 4: 1.00, 5: 1.25}     # damage 20 / 40 / 60 / 80 / 100 % over 80 %
SKILL_DAMAGE_L4 = 0.80                                              # 80 % per extra attack at level 4
CADENCE = 4                                                         # every 4 turns
N_MC = 40000
SEED = 20261019


# --------------------------------------------------------------------------------------------------- data


def _load(folder: str, pattern: str) -> dict:
    hits = glob.glob(os.path.join(folder, pattern))
    assert len(hits) == 1, (pattern, hits)
    return json.load(io.open(hits[0], encoding="utf-8"))


def lab(bid: str) -> dict:
    return _load(DIR, f"*_{bid}.json")


def m_report(mid: str) -> dict:
    return _load(M_DIR, f"{mid}_*.json")


def aisling_s3(d: dict) -> tuple[int, int]:
    """(firings, kills) of Aisling's third skill on the defender side."""
    for s in d["defender"]["hero_skills"]:
        if s["hero"] == "Aisling" and s["slot"] == "Skill 3":
            return int(s["triggers"]), int(s["kills"])
    raise KeyError("Aisling S3")


def participant_kills(d: dict) -> dict:
    return {p["player"]: p["kills"] for p in d["defender"]["participants"]}


def data() -> dict:
    """Every number used, read from the JSON; keys are battle ids."""
    out = {}
    for key, rep, kind in (("S0", lab("B00003"), "lab"), ("8B", lab("B00025"), "lab"), ("8C", lab("B00026"), "lab"),
                           ("8E", lab("B00049"), "lab"), ("M04", m_report("M04"), "m"), ("M09", m_report("M09"), "m"),
                           ("M08", m_report("M08"), "m")):
        f, k = aisling_s3(rep)
        out[key] = {"turns": rep["turn_inference"]["turns"], "s3_firings": f, "s3_kills": k,
                    "wipe_kills": rep["attacker"]["injured"], "kind": kind, "participants": participant_kills(rep)}
    return out


# --------------------------------------------------------------------------------------------------- helpers


def pct(x: float) -> str:
    return f"{100 * x:.2f} %"


def mc_stats(fn, n: int = N_MC, seed: int = SEED) -> tuple[float, float]:
    """Mean and sd of fn(u) over uniform +-0.5 rounding draws; fn receives a rng and returns an array."""
    rng = np.random.default_rng(seed)
    v = fn(rng, n)
    return float(np.mean(v)), float(np.std(v))


def jit(rng, n: int, turns: float) -> np.ndarray:
    return turns + rng.uniform(-0.5, 0.5, n)


def delta_infantry(kind: str, D: dict) -> float:
    """Extra-Infantry lift of the kills (a fraction of the wipe)."""
    if kind == "ref":                      # three standard Infantry's 29 kills in B00003, one more of them
        return 29 / 3 / D["S0"]["wipe_kills"]
    if kind == "fc8":                      # one more FC8 Infantry like Mr Garvey's (13 kills in B00003 and in 8E)
        return 13 / D["S0"]["wipe_kills"]
    if kind == "own":                      # the new Infantry's own 10 kills in 8E out of the 1,750
        return 10 / (D["8E"]["wipe_kills"] - 10)
    if kind == "none":
        return 0.0
    raise ValueError(kind)


# --------------------------------------------------------------------------------------------------- part 1


def part1(D: dict) -> dict:
    print("=" * 100)
    print("PART 1  added fraction a_n = turns_reference / turns_n - 1   (method: ratio of recorded Gatot S2 counts;"
          " sigma = +-0.5 turn rounding, Monte Carlo)")
    print("=" * 100)
    s0, t1, t2, t3 = (D[k]["turns"] for k in ("S0", "8B", "8C", "8E"))
    m4, m9, m8 = (D[k]["turns"] for k in ("M04", "M09", "M08"))
    dl = delta_infantry("ref", D)
    print(f"  17 / 19 Oct turns: S0 {s0}, 8B {t1}, 8C {t2}, 8E {t3}  |  9 Oct: M04 {m4}, M09 {m9}, M08 {m8}")
    print(f"  Infantry correction for 8E (one more T1 Infantry): delta = 29 / 3 / 1750 = {pct(dl)} "
          f"-> 8E turns without it = {t3 * (1 + dl):.2f}")
    print(f"    sensitivity: FC8-like {pct(delta_infantry('fc8', D))} -> {t3 * (1 + delta_infantry('fc8', D)):.2f};"
          f" observed own 10 kills {pct(delta_infantry('own', D))} -> {t3 * (1 + delta_infantry('own', D)):.2f}")
    inf_orig = sum(v for k, v in D["8E"]["participants"].items() if k in ("[RTS]Mr Garvey", "[RTS]TaMouThee", "[RTS]A A Ron"))
    inf_new = D["8E"]["participants"]["[RTS]JayKwalynn"]
    print(f"    check: 8E original three Infantry made {inf_orig} kills (S0: 29), JayKwalynn's {inf_new} "
          f"(expected 29 / 3 = 9.7)")

    def a_vals(rng, n):
        T0, T1, T2, T3 = (jit(rng, n, x) for x in (s0, t1, t2, t3))
        M4, M9, M8 = (jit(rng, n, x) for x in (m4, m9, m8))
        a1, a2, a3, a3u = T0 / T1 - 1, T0 / T2 - 1, T0 / (T3 * (1 + dl)) - 1, T0 / T3 - 1
        b1, b2 = M4 / M9 - 1, M4 / M8 - 1
        return np.stack([a1, a2, a3, a3u, b1, b2,
                         a2 / a1 - 1,                       # second copy as a fraction of the first
                         (a3 - a2) / a1,                    # third copy's increment as a fraction of the first
                         b2 / b1 - 1, a3 / a1, a2 / a1, b2 / b1], axis=1)

    rng = np.random.default_rng(SEED)
    A = a_vals(rng, N_MC)
    mu, sd = A.mean(axis=0), A.std(axis=0)
    names = ["a1 (8B, one copy)", "a2 (8C, two)", "a3 (8E, three, Infantry-corrected)", "a3 (8E, uncorrected)",
             "a1 (M09, one, 9 Oct)", "a2 (M08, two, 9 Oct)", "second copy / first (17 Oct)",
             "third copy's increment / first (8E)", "second copy / first (9 Oct)", "W3 = a3 / a1", "W2 = a2 / a1 (17 Oct)",
             "W2 = a2 / a1 (9 Oct)"]
    for i, nm in enumerate(names):
        print(f"  {nm:42s} {mu[i]:8.4f}  +- {sd[i]:.4f}")
    print("  increments in units of the first copy (17 / 19 Oct): copy 1 = 1.000, copy 2 = "
          f"{mu[6]:.3f}, copy 3 = {mu[7]:.3f}")
    z_third = (mu[7] - 1.0) / sd[7]
    z_third_vs_second = (mu[7] - mu[6]) / math.hypot(sd[7], sd[6])
    print(f"  the third copy adds MORE than the first: {mu[7]:.3f} against 1.000 = {z_third:+.1f} sigma;"
          f" more than the second: {z_third_vs_second:+.1f} sigma")
    print("  (9 Oct had no three-copy battle; 9 Oct second copy / first = "
          f"{mu[8]:.3f} +- {sd[8]:.3f}; 17 Oct {mu[6]:.3f} +- {sd[6]:.3f}; the two agree within "
          f"{abs(mu[8] - mu[6]) / math.hypot(sd[8], sd[6]):.1f} sigma)")
    return {"a1": mu[0], "a2": mu[1], "a3": mu[2], "b1": mu[4], "b2": mu[5], "r17": mu[6], "r9": mu[8],
            "w3": mu[9], "w2_17": mu[10], "w2_9": mu[11], "sd_w3": sd[9], "sd_w2_17": sd[10], "sd_w2_9": sd[11]}


# --------------------------------------------------------------------------------------------------- part 2


def predict_turns(ref: float, a1: float, W: float, delta: float = 0.0) -> float:
    return ref / ((1 + a1 * W) * (1 + delta))


def level_W(n: int) -> float:
    """A A Ron L4, TaMouThee L3, JayKwalynn L5, added in that order."""
    return [1.0, 1.75, 3.0][n - 1]


def hyp_W(h: str, n: int, r: float) -> float:
    """Effective number of level-4 copies for n copies; r = a measured second-copy ratio (second adds r of the first)."""
    if n == 1:
        return 1.0
    return {"add": float(n),
            "same_increment": 1.0 + (n - 1) * r,              # second adds r of the first, each further the same
            "geometric": sum(r ** k for k in range(n)),       # each further copy shrinks by the ratio r
            "shared": 1.0,                                    # one shared status
            "levels": level_W(n)}[h]


def part2(D: dict, P1: dict) -> None:
    print()
    print("=" * 100)
    print("PART 2  hypotheses: predicted turns, observed turns, residual (observed - predicted, turns) and sigma")
    print("        prediction = reference / ((1 + a1 x W) x (1 + delta)); a1 from 8B (17 / 19 Oct) or M09 (9 Oct);"
          " r = the second-copy ratio measured on the day named; sigma = rounding Monte Carlo (draws shared across the pieces)")
    print("=" * 100)
    s0, t1, t2, t3 = (D[k]["turns"] for k in ("S0", "8B", "8C", "8E"))
    m4, m9, m8 = (D[k]["turns"] for k in ("M04", "M09", "M08"))
    dl = delta_infantry("ref", D)
    rng = np.random.default_rng(SEED)
    S0, T1, T2, T3, M4, M9, M8 = (jit(rng, N_MC, x) for x in (s0, t1, t2, t3, m4, m9, m8))
    A17, A9 = S0 / T1 - 1, M4 / M9 - 1
    R17, R9 = (S0 / T2 - 1) / A17 - 1, (M4 / M8 - 1) / A9 - 1          # second-copy ratios, sampled
    # battle: (name, copies, reference sample, a1 sample, observed int, observed sample, delta, day)
    battles = [("8B  one copy   (17 Oct)", 1, S0, A17, t1, T1, 0.0, 17), ("8C  two copies  (17 Oct)", 2, S0, A17, t2, T2, 0.0, 17),
               ("8E  three      (19 Oct)", 3, S0, A17, t3, T3, dl, 17), ("M09 one copy   (9 Oct) ", 1, M4, A9, m9, M9, 0.0, 9),
               ("M08 two copies (9 Oct) ", 2, M4, A9, m8, M8, 0.0, 9)]
    cases = [("copies add (a_n = n x a1), equal levels", "add", None),
             ("second copy adds r of the first, each further the same; r from 8C", "same_increment", 17),
             ("each further copy shrinks by r; r from 8C", "geometric", 17),
             ("second copy adds r of the first, each further the same; r from M08", "same_increment", 9),
             ("each further copy shrinks by r; r from M08", "geometric", 9),
             ("one shared status (more copies change nothing)", "shared", None),
             ("LEVELS: A A Ron L4, TaMouThee L3, JayKwalynn L5 (weights 1.00 / 0.75 / 1.25)", "levels", None)]
    for label, h, rday in cases:
        print("\n  [" + label + "]")
        for name, n, ref_s, a1_s, tobs, tobs_s, d, day in battles:
            if rday is None:
                r_s, r_c = 0.0, 0.0
            else:
                r_s, r_c = (R17, P1["r17"]) if rday == 17 else (R9, P1["r9"])
            W_s = 1.0 if n == 1 else {"add": float(n), "same_increment": 1 + (n - 1) * r_s,
                                      "geometric": sum(r_s ** k for k in range(n)), "shared": 1.0,
                                      "levels": level_W(n)}[h]
            pred_s = ref_s / ((1 + a1_s * W_s) * (1 + d))
            diff = tobs_s - pred_s
            mu, sd = float(diff.mean()), float(diff.std())
            ref_c = s0 if day == 17 else m4
            a1_c = ref_c / (t1 if day == 17 else m9) - 1
            pred_c = predict_turns(ref_c, a1_c, hyp_W(h, n, r_c), d)
            by_construction = (n == 1) or (rday == day and n == 2)
            if by_construction:
                tag = "  (zero by construction)"
            elif abs(tobs - pred_c) <= 1.0:
                tag = "  -> within 1 turn"
            elif abs(mu / sd) <= 2.0:
                tag = "  -> within 2 sigma (the ratio r came from the other day; its own error is in the sd)"
            else:
                tag = "  -> MISS"
            print(f"    {name}: observed {tobs:5d}  predicted {pred_c:7.1f}  residual {tobs - pred_c:+6.1f} turns"
                  f"  ({mu / sd:+6.1f} sigma, sd {sd:.2f}){tag}")


# ------------------------------------------------------------------------------------------ part 2b: level grid


def part2b_levels(D: dict, P1: dict) -> None:
    print()
    print("=" * 100)
    print("PART 2b  LEVEL hypothesis: which level pairs for TaMouThee's and JayKwalynn's Wayne reproduce 8C, 8E and M08"
          " within one turn each?")
    print("         A A Ron = L4 (owner-stated, weight 1.00); the other two take any level L1..L5 (weights 0.25..1.25);"
          " a1 from 8B (and from M09 for M08)")
    print("=" * 100)
    s0, t1, t2, t3 = (D[k]["turns"] for k in ("S0", "8B", "8C", "8E"))
    m4, m9, m8 = (D[k]["turns"] for k in ("M04", "M09", "M08"))
    dl = delta_infantry("ref", D)
    a1 = s0 / t1 - 1
    a1m = m4 / m9 - 1
    rows = []
    for l2, l3 in itertools.product(range(1, 6), repeat=2):
        w2, w3 = LEVEL_WEIGHT[l2], LEVEL_WEIGHT[l3]
        p8c = predict_turns(s0, a1, 1 + w2)
        pm8 = predict_turns(m4, a1m, 1 + w2)
        p8e = predict_turns(s0, a1, 1 + w2 + w3, dl)
        res = (t2 - p8c, m8 - pm8, t3 - p8e)
        rows.append((l2, l3, p8c, pm8, p8e, res, all(abs(x) <= 1.0 for x in res)))
    print("   TaMouThee  JayKwalynn |  8C pred (obs 178)  M08 pred (obs 768)  8E pred (obs 152) | residuals (turns)    | all within 1 turn")
    for l2, l3, p8c, pm8, p8e, res, ok in rows:
        if ok or (l2, l3) in ((4, 4), (3, 4), (4, 5), (3, 3), (4, 3)):
            print(f"     L{l2}         L{l3}      |  {p8c:7.1f}            {pm8:7.1f}             {p8e:7.1f}"
                  f"           | {res[0]:+5.1f} {res[1]:+5.1f} {res[2]:+5.1f} | {'YES' if ok else 'no'}")
    passing = [(l2, l3) for l2, l3, *_, ok in rows if ok]
    print(f"  pairs (of 25) that pass: {passing}")

    # relax A A Ron's own level too (owner states L4): ratios w2/w1 and w3/w1 are what the data fix
    ratio_pass = []
    for l1, l2, l3 in itertools.product(range(1, 6), repeat=3):
        w1, w2, w3 = LEVEL_WEIGHT[l1], LEVEL_WEIGHT[l2], LEVEL_WEIGHT[l3]
        a_unit = a1 / w1
        ok = (abs(t2 - predict_turns(s0, a_unit, w1 + w2)) <= 1.0 and abs(t3 - predict_turns(s0, a_unit, w1 + w2 + w3, dl)) <= 1.0
              and abs(m8 - predict_turns(m4, a1m / w1, w1 + w2)) <= 1.0)
        if ok:
            ratio_pass.append((l1, l2, l3))
    print(f"  triples (A A Ron, TaMouThee, JayKwalynn; 125 tried, A A Ron's level NOT assumed) that pass: {ratio_pass}"
          "  -> the data alone also say A A Ron's is the middle level of the three")

    # continuous reading with sigma: the weight of each unread copy, in level-4 copies
    rng = np.random.default_rng(SEED)
    S0, T1, T2, T3 = (jit(rng, N_MC, x) for x in (s0, t1, t2, t3))
    M4, M9, M8 = (jit(rng, N_MC, x) for x in (m4, m9, m8))
    A1 = S0 / T1 - 1
    w2_17 = (S0 / T2 - 1) / A1 - 1
    w2_9 = (M4 / M8 - 1) / (M4 / M9 - 1) - 1
    w23 = (S0 / (T3 * (1 + dl)) - 1) / A1 - 1                 # w2 + w3
    w3_17 = w23 - w2_17
    w3_75 = w23 - 0.75
    for nm, v in (("TaMouThee's weight, 8C (17 Oct)", w2_17), ("TaMouThee's weight, M08 (9 Oct)", w2_9),
                  ("JayKwalynn's weight, 8E - 8C reading", w3_17), ("JayKwalynn's weight if TaMouThee = 0.75", w3_75)):
        print(f"  {nm:44s} {v.mean():.3f} +- {v.std():.3f}   (L3 = 0.75, L4 = 1.00, L5 = 1.25)")
    print(f"  JayKwalynn's weight: distance to L4 {(w3_17.mean() - 1.0) / w3_17.std():+.1f} sigma, to L5 "
          f"{(w3_17.mean() - 1.25) / w3_17.std():+.1f} sigma; TaMouThee's: to L4 {(w2_17.mean() - 1.0) / w2_17.std():+.1f} sigma, to L3 "
          f"{(w2_17.mean() - 0.75) / w2_17.std():+.1f} sigma")
    # how likely is it that two uniformly placed values both land this close to a grid point of spacing 0.25?
    dist2 = abs(w2_17.mean() - 0.75)
    dist3 = abs(w3_17.mean() - 1.25)
    p2 = min(1.0, 2 * (dist2 + 0.02) / 0.25)
    p3 = min(1.0, 2 * (dist3 + 0.02) / 0.25)
    print(f"  coincidence check (rough): chance that a random weight sits as close to some grid point as TaMouThee's"
          f" ({dist2:.3f}) and JayKwalynn's ({dist3:.3f}) do = about {p2:.2f} x {p3:.2f} = {p2 * p3:.2f}.  "
          "Suggestive, not proof.")


# ------------------------------------------------------------------------------- part 2c: event-count robustness


def solve_turn(D_need: float, u: float, W: float, delta: float = 0.0) -> int:
    """Smallest whole turn T with (T + u x W x floor(T / 4)) x (1 + delta) >= D_need."""
    t = 1
    while (t + u * W * (t // CADENCE)) * (1 + delta) < D_need:
        t += 1
    return t


def part2c(D: dict) -> None:
    print()
    print("=" * 100)
    print("PART 2c  robustness: whole-turn event-count model (the extra attack lands on turns 4, 8, 12, ...: floor(T/4) times)")
    print("         damage needed D (turn-equivalents) = 230.0 / 230.5 / 231.0; u (one L4 copy's extra per landing) calibrated"
          " on 8B alone; no other fitting")
    print("=" * 100)
    s0, t1, t2, t3 = (D[k]["turns"] for k in ("S0", "8B", "8C", "8E"))
    m4, m9, m8 = (D[k]["turns"] for k in ("M04", "M09", "M08"))
    dl = delta_infantry("ref", D)
    for Dn in (230.0, 230.5, 231.0):
        # u from 8B: the smallest u (scan) with solve_turn(...) == t1
        us = [u / 10000 for u in range(3000, 10000) if solve_turn(Dn, u / 10000, 1.0) == t1]
        u = float(np.mean(us))
        out = {}
        out["8C add"] = solve_turn(Dn, u, 2.0)
        out["8C levels"] = solve_turn(Dn, u, 1.75)
        out["8E add / levels"] = solve_turn(Dn, u, 3.0, dl)
        out["8E same-incr(r=.725)"] = solve_turn(Dn, u, 1 + 2 * 0.725, dl)
        out["8E geometric(r=.725)"] = solve_turn(Dn, u, 1 + 0.725 + 0.725 ** 2, dl)
        # 9 October on its own scale
        Dm = 1027 - 0.5 if Dn == 230.5 else (1026.0 if Dn == 230.0 else 1027.0)
        um = float(np.mean([x / 10000 for x in range(3000, 40000) if solve_turn(Dm, x / 10000, 1.0) == m9]))
        out["M08 add"] = solve_turn(Dm, um, 2.0)
        out["M08 levels"] = solve_turn(Dm, um, 1.75)
        print(f"  D = {Dn}: u = {u:.4f} (8B), 9-Oct u = {um:.4f}; " + ";  ".join(f"{k} {v}" for k, v in out.items())
              + f"   | observed 8C {t2}, 8E {t3}, M08 {m8}")


# ----------------------------------------------------------------------------- part 2d: face value, nothing fitted


def part2d(D: dict) -> None:
    print()
    print("=" * 100)
    print("PART 2d  face-value check with NO fitting: one L4 copy adds 0.8 / 4 = 0.20 of a normal-damage turn, and only the"
          " non-burst share of the kills (the extra attack never fires Aisling S3)")
    print("=" * 100)
    for day, ref, one, label in (("17 Oct", "S0", "8B", "S0 / 8B"), ("9 Oct", "M04", "M09", "M04 / M09")):
        ref_k = D[ref]["s3_kills"] / D[ref]["wipe_kills"]
        af = (SKILL_DAMAGE_L4 / CADENCE) * (1 - ref_k)
        pred = D[ref]["turns"] / (1 + af)
        a_obs = D[ref]["turns"] / D[one]["turns"] - 1
        print(f"  {day}: burst share of the wipe {pct(ref_k)} -> face a1 = 0.20 x (1 - share) = {af:.4f}; observed a1 = "
              f"{a_obs:.4f} (x{a_obs / af:.3f}); predicted one-copy turns {pred:.1f} against {D[one]['turns']}")
    af17 = 0.2 * (1 - D["S0"]["s3_kills"] / D["S0"]["wipe_kills"])
    s0 = D["S0"]["turns"]
    dl = delta_infantry("ref", D)
    print("  17 Oct, level weights straight from the skill text (A A Ron L4 = 1, TaMouThee L3 = 0.75, JayKwalynn L5 = 1.25):")
    for nm, W, key, d in (("8B", 1.0, "8B", 0.0), ("8C", 1.75, "8C", 0.0), ("8E", 3.0, "8E", dl)):
        p = predict_turns(s0, af17, W, d)
        print(f"    {nm}: predicted {p:6.1f}  observed {D[key]['turns']:4d}  residual {D[key]['turns'] - p:+5.1f} turns")
    print("  same with every copy L4 (W = n): 8C "
          f"{predict_turns(s0, af17, 2.0):.1f} (obs {D['8C']['turns']}), 8E {predict_turns(s0, af17, 3.0, dl):.1f}"
          f" (obs {D['8E']['turns']})  [= identical to the level triple at 8E, because 1 + 0.75 + 1.25 = 3]")
    print("  A A Ron at L3 or L5 instead of L4 (face value): one copy would give "
          f"{predict_turns(s0, af17, 0.75):.1f} or {predict_turns(s0, af17, 1.25):.1f} turns against 197 -> L4 confirmed for A A Ron")
    af9 = 0.2 * (1 - D["M04"]["s3_kills"] / D["M04"]["wipe_kills"])
    print(f"  9 Oct: observed one-copy fraction is x{(D['M04']['turns'] / D['M09']['turns'] - 1) / af9:.3f} of the face value"
          " (17 Oct: x" f"{(s0 / D['8B']['turns'] - 1) / af17:.3f}); the 9 Oct run had an attacker Gatot shield that absorbed about"
          " 63 % of the damage (M05 without it: 378 turns), which is the likely reason; the ratios between copies are not"
          " affected by it.  OPEN, does not touch the copy question.")


# --------------------------------------------------------------------------------------------------- part 3


def part3(D: dict, P1: dict) -> None:
    print()
    print("=" * 100)
    print("PART 3  Aisling S3 (Forest Fury) per firing and the expected dilution of its share of the wipe")
    print("=" * 100)
    s0 = D["S0"]
    b = s0["s3_kills"] / s0["turns"]                         # S3 kills per turn in the standard battle
    print(f"  S3 kills per turn in S0: {s0['s3_kills']} / {s0['turns']} = {b:.4f};  share of the wipe {pct(s0['s3_kills'] / s0['wipe_kills'])}")
    print("  An extra attack never fires S3 and the wipe is a fixed 1,750, so S3 kills = b x turns: the share of the wipe is"
          " diluted by exactly the clock ratio, and kills PER FIRING move only by turns / (3 x floor(turns / 3)).")
    print(f"  {'battle':8s}{'turns':>6s}{'firings':>8s}{'S3 kills':>9s}{'per firing':>11s}{'per turn':>10s}"
          f"{'x S0 per turn':>15s}{'share':>9s}{'rounding term T/(3F)':>22s}{'expected per firing':>21s}")
    first = None
    for k in ("S0", "8B", "8C", "8E"):
        r = D[k]
        pf = r["s3_kills"] / r["s3_firings"]
        pt = r["s3_kills"] / r["turns"]
        rt = r["turns"] / (3 * (r["turns"] // 3))
        exp_pf = (s0["s3_kills"] / s0["s3_firings"]) * rt
        print(f"  {k:8s}{r['turns']:6d}{r['s3_firings']:8d}{r['s3_kills']:9d}{pf:11.3f}{pt:10.4f}{pt / b:15.4f}"
              f"{pct(r['s3_kills'] / r['wipe_kills']):>9s}{rt:22.4f}{exp_pf:21.3f}")
    print("  9 Oct (attacker Gatot shield instrument):")
    for k in ("M04", "M09", "M08"):
        r = D[k]
        print(f"    {k}: turns {r['turns']}, firings {r['s3_firings']}, S3 kills {r['s3_kills']}, per firing "
              f"{r['s3_kills'] / r['s3_firings']:.3f}, per turn {r['s3_kills'] / r['turns']:.4f} "
              f"(x{(r['s3_kills'] / r['turns']) / (D['M04']['s3_kills'] / D['M04']['turns']):.3f} of M04)")

    # predicted S3 kills per hypothesis: b x predicted turns; noise: assumed binomial 3-or-4 kills per firing
    p4 = (s0["s3_kills"] / s0["s3_firings"]) % 1.0
    print(f"\n  Expected S3 kills for each hypothesis = b x predicted turns (noise ASSUMED: each firing kills 3 or 4 troops with"
          f" 4 at probability {p4:.3f}, so sd = sqrt(F p (1-p)); S0's own 237 carries sd {math.sqrt(s0['s3_firings'] * p4 * (1 - p4)):.2f})")
    a1 = D["S0"]["turns"] / D["8B"]["turns"] - 1
    dl = delta_infantry("ref", D)
    r17 = P1["r17"]
    hyps = (("copies add (equal levels)", {"8B": 1.0, "8C": 2.0, "8E": 3.0}),
            ("second adds r, each further the same", {"8B": 1.0, "8C": 1 + r17, "8E": 1 + 2 * r17}),
            ("shrink by r each time", {"8B": 1.0, "8C": 1 + r17, "8E": 1 + r17 + r17 ** 2}),
            ("levels L4 / L3 / L5", {"8B": 1.0, "8C": 1.75, "8E": 3.0}))
    for nm, Ws in hyps:
        line = []
        for k in ("8B", "8C", "8E"):
            T = predict_turns(D["S0"]["turns"], a1, Ws[k], dl if k == "8E" else 0.0)
            F = D[k]["s3_firings"]
            pred_kills = b * T
            sd = math.sqrt(F * p4 * (1 - p4) + (math.sqrt(s0["s3_firings"] * p4 * (1 - p4)) * T / s0["turns"]) ** 2)
            line.append(f"{k}: {pred_kills:6.1f} vs {D[k]['s3_kills']} ({(D[k]['s3_kills'] - pred_kills) / sd:+.1f} sigma)")
        print(f"    {nm:40s} " + " | ".join(line))
    r8 = D["8E"]
    pf_obs = r8["s3_kills"] / r8["s3_firings"]
    print(f"  8E per firing {pf_obs:.3f} against the rounding-adjusted expectation "
          f"{(s0['s3_kills'] / s0['s3_firings']) * r8['turns'] / (3 * (r8['turns'] // 3)):.3f}: "
          f"x{pf_obs / ((s0['s3_kills'] / s0['s3_firings']) * r8['turns'] / (3 * (r8['turns'] // 3))):.3f}")
    print("  Reading: S3 kills equal b x turns, so they are not independent of the clock and carry no separate verdict on"
          " the copy rule.  Per turn the burst is x0.995 (8B), x1.008 (8C) of the standard's, and on 9 October x0.996 / x1.006"
          " of M04 (M09 / M08): the extra attacks do not fire S3 and do not dilute it per turn -- the expected dilution of its"
          " SHARE of the wipe is just the clock ratio, which each hypothesis already predicts.")
    print("  8E is the one outlier: 162 kills is 6 above its own clock (x1.039 per turn, +2.7 sigma against the level reading,"
          " -1.4 sigma for 'same increment', +2.7 for 'add'; the noise law is ASSUMED), while 8C leans the other way"
          " (+2.9 sigma against 'add').  OPEN: it may be a base that moved between 17 and 19 October (8E has no same-day"
          " standard, FLAGS.csv B00049), which would also move the absolute turns of 8E.")


# --------------------------------------------------------------------------------------------------- main


def main() -> None:
    D = data()
    print("WAYNE COPIES -- gap tests round 3 (B00003 / B00025 / B00026 / B00049 and the 9 October M04 / M08 / M09)")
    print("Method for every number: ratios of recorded Gatot S2 counts (turns), +-0.5 turn rounding propagated by Monte Carlo"
          f" ({N_MC} draws, seed {SEED}); nothing is fitted.\n")
    P1 = part1(D)
    part2(D, P1)
    part2b_levels(D, P1)
    part2c(D)
    part2d(D)
    part3(D, P1)
    conclusion()


CONCLUSION = [
    "REJECTED (equal levels): copies simply add -- 8C runs 6.3 turns slower than 2 x a1 predicts (11 sigma on the rounding),"
    " M08 26.8 turns slower; but the same rule fits 8E (+0.6), which is why 8E alone looks like 'the engine is right'.",
    "REJECTED: second copy adds ~0.725, each further the same -- 8E predicted 161.4, observed 152 (-9.4 turns); with 9 October's"
    " 0.749: 160.5 (-8.5).",
    "REJECTED: each further copy shrinks by the same ratio -- 8E predicted 165.4 (-13.4 turns); 164.2 with the 9 October ratio.",
    "REJECTED: one shared status -- 8C would be 197 (-19 turns), M08 861 (-93).",
    "SUPPORTED (not MEASURED): copies ADD but are different levels -- A A Ron L4 (1.00), TaMouThee L3 (0.75), JayKwalynn L5"
    " (1.25).  Residuals 8C +0.6, M08 +0.1, 8E +0.6 turns; the only pair on the 5 x 5 grid inside one turn on all three (and the"
    " only triple of 125 when A A Ron's level is not assumed); weights read 0.725 +- 0.022 / 0.749 +- 0.005 (TaMouThee, 17 / 9 Oct)"
    " and 1.238 +- 0.026 (JayKwalynn); the third copy adds 1.24 of the first copy (9 sigma above 1.00) -- no diminishing-returns"
    " rule at equal levels can add more with the third copy than with the first.  Coincidence of landing on two grid points: ~9 %.",
    "Face value, nothing fitted: 0.80 / 4 x the non-burst share of the kills (86.5 %) = 0.1729 against the observed 0.1726 for"
    " A A Ron's copy (17 Oct) -- so A A Ron's L4 and 'the extra attack carries only the normal-hit share' both hold; with the level"
    " triple it gives 8C 177.3, 8E 151.3 (observed 178, 152).",
    "NOT excluded (OPEN): a timing / phase rule (extra attacks landing on the same turn partly discounted, copies 1 and 2 colliding,"
    " copy 3 not) with equal levels; no reading here separates it from the level triple.  Also OPEN: 8E's absolute base (no same-day"
    " standard; its S3 is x1.039 per turn) -- a move of the standard of about 0.7 % (one turn at 8E) would use up the one-turn margin of the level reading; the"
    " rejections (8 turns or more, 5 % and over) do not depend on it.",
    "SETTLED ONLY BY the two skill-page screenshots: TaMouThee's Wayne and JayKwalynn's Wayne (Thunder Strike level, shown on the"
    " hero's skill page).  Never by this fit: the project rule is that a fit never picks a skill level the owner can read.  If both"
    " pages read L4 the level hypothesis is REJECTED and the phase / base alternatives are what remain.",
]

PREMISE_CHECKS = [
    "Levels: JOINERS.csv records TaMouThee's and JayKwalynn's (and A A Ron's) Wayne level 4 as 'visible_icon_and_sheet_level'"
    " -- the number comes from the test sheet, not from a skill page; and the '80 %' tooltip text on every Wayne row is the"
    " level-4 text carried onto the row, not a reading.  Nothing in the folder reads a Wayne level.",
    "8E's reference is B00003 of 17 October, two days earlier; FLAGS.csv B00049 says no same-day standard was fought.  Mr Garvey's"
    " panel is identical (no differing row), Müller's differs only by Marksman Health +1.0 (124.6 against 123.6), which cannot act:"
    " Müller deploys 5,000 Infantry and no Marksmen.",
    "The sheet's 8E expectation (161 / 165 / 151) matches the observation (152) only for 'copies simply add', the rule 8C and M08"
    " reject at equal levels -- the 8E reading alone would wrongly retire the finding that the second copy adds less.",
    "Attrition: nothing to correct.  The dying army is Müller's 5,000 and it deals nothing that matters (the defender's injured, losses"
    " and lightly injured are 0 in every battle here), so the defender's damage per turn is constant; the clock is plain 1,750 /"
    " (kill rate).  The attrition correction would apply to a whale battle (Müller dealing), not here.",
    "JayKwalynn's Infantry: owner-confirmed FC8 (TROOP_GROUPS.csv), yet it made 10 kills against Mr Garvey's FC8 13 in the same battle;"
    " the correction is the three-Infantry average (0.55 %), which the data back (original three: 29 = S0's 29; the new one 10 vs 9.7);"
    " FC8-matched would move 8E by +0.3 turn only.",
    "9 October is a different instrument (the attacker's Gatot absorbs ~63 % of the damage): its one-copy fraction is x1.093 of"
    " the face value against x0.998 on 17 October; only the ratios between copies are compared across the two days (0.749 and 0.725,"
    " 1.1 sigma apart).",
]


def conclusion() -> None:
    print()
    print("=" * 100)
    print("PART 4  conclusion and premise checks")
    print("=" * 100)
    for line in CONCLUSION:
        print("  * " + line)
    print()
    print("  Data against the premise:")
    for line in PREMISE_CHECKS:
        print("  - " + line)
    print()
    print("  Evidence that would settle the open points: (1) two screenshots, TaMouThee's Wayne skill page and JayKwalynn's"
          " Wayne skill page (the level of Thunder Strike); (2) a same-day (19 Oct) standard battle S0 for 8E's base and the"
          " S3 +3.9 %; (3) only if both pages read L4: TaMouThee + JayKwalynn without A A Ron (two copies, other pairing) to"
          " separate a phase rule from the level reading.")


if __name__ == "__main__":
    main()
