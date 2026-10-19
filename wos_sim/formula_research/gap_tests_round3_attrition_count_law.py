"""Gap tests, round 3 -- why the lab engine keeps 253 of Colonel Mueller's 1,000 T1 Infantry where the game kept 164
(B00012 / B00014, the role-swap pair), and what the mutual-attrition battles say about how damage scales with the troop count.

Run (from the repo root):   PYTHONIOENCODING=utf-8 py -m wos_sim.formula_research.gap_tests_round3_attrition_count_law

Nothing is fitted into the engine and no other file is touched.  Numbers marked "diagnostic" are solved FROM a
battle to see what a candidate reading would have to be; they are never carried anywhere (no-fudge rule).

CONVENTIONS (binding for the topic)
  * A report's "Kills" counts INJURED troops only; a wiped T1 army splits 35 % injured / 65 % lightly injured
    (checked per report below), so troops removed = injured + lightly injured.
  * "Turns" = the Gatot second-skill count of the side whose Gatot is named.  B00012 / B00014 have NO turn clock
    (turn_inference is null, flag no_turn_clock): the engine's 370 turns has no observation to meet, only the winner
    and the survivors are scored (the lab gate's turn test cannot apply to them).
  * Every row used for the count law (B00012, B00014, exp1, exp2, exp7, NanoMart N v 200 no-hero) is a Type-1 report
    (deterministic, no procs), so there is no binomial sigma: the only noise is rounding.  The bands printed are the
    +-0.5 troop on the survivors (and +-0.05 point on a panel) pushed through the formulas.  The one-way rows
    (test 5, S0) carry the Aisling cadence (deterministic) and +-0.5 turn on the Gatot count; no chance skill touches
    the quantities taken from them except where it is said.
  * Displayed base stats: wos_sim.troop_catalog.troop_base_stats(tier, fc, troop), order Attack, Defense, Lethality,
    Health.  Step ratios of the one-whale ladders are compared with BOTH "product" (Attack x Lethality) and "sum"
    (Attack + Lethality) readings of those bases, at FC10.
  * The lab law (GAME_RULES 6v; lab_engine/cells.py):  t_unit(d -> t) = K * D_t * H_t / (A_d * L_d) * G_w * G_l, with the
    effective stat = base x (1 + panel %), the panel read exactly as the report prints it.  For two same-tier, same-class
    stacks K, G_w and G_l cancel in the RATIO of the two directions:
        R = [A_w L_w / (D_l H_l)] / [A_l L_l / (D_w H_w)]            (the winner's per-troop strength over the loser's)
  * Count law: a side of n live troops deals  P(n) / t_unit  target-HP-pools a turn onto the enemy front troop; a troop
    dies when it has taken one pool (carry-over, HP mode: a partly damaged troop fires at full strength); both sides fire
    from the start-of-turn counts and casualties come off together.  The engine's own P (pooling.py, rule "C", beyond
    the measured range) is  P = sqrt(n * min(N_a0, N_b0)),  i.e. damage proportional to n**0.5.
  * Candidate P's compared here:   n**q (q = 0, 0.5, 0.75, 1; q = 1 is the Lanchester square law)   and
    min(n, F) (a "front line" of F troops).  The common normalising factor (N0**(1-q)) cancels in a mutual battle: it
    only rescales the clock, never the survivors.

For equal armies N and strength ratio R the stronger side keeps    N * (1 - 1/R) ** (1 / (q + 1))      (derived below
from the invariant  b A**(q+1) - a M**(q+1) = const);  for unequal armies    (M0**(q+1) - A0**(q+1) / R) ** (1/(q+1)).
"""
from __future__ import annotations

import glob
import importlib.util
import io
import json
import math
import os
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments"))
GAPS = "Lab tests for the eight open gaps"
DIR = os.path.join(EXPERIMENTS, GAPS)
CORPUS = os.path.join(EXPERIMENTS, "_corpus", "TYPE1_CORPUS.json")
BUILD_CORPUS = os.path.join(EXPERIMENTS, "_corpus", "build_corpus.py")

KILL_SHARE = 0.35
T1_BASE = {"A": 1.0, "D": 4.0, "L": 1.0, "H": 6.0}          # owner 2026-10-18: both accounts' T1 Infantry, standard bases


# ======================================================================================================== data access
def report(bid: str) -> dict:
    hits = glob.glob(os.path.join(DIR, f"*_{bid}.json"))
    assert len(hits) == 1, (bid, hits)
    return json.load(io.open(hits[0], encoding="utf-8"))


_CORPUS = None


def corpus_row(prefix: str) -> dict:
    """The one TYPE1_CORPUS.json row whose id starts with / ends with `prefix`."""
    global _CORPUS
    if _CORPUS is None:
        _CORPUS = json.load(io.open(CORPUS, encoding="utf-8"))["rows"]
    hits = [r for r in _CORPUS if r["id"].startswith(prefix) or r["id"].endswith(prefix)]
    assert len(hits) == 1, (prefix, [h["id"] for h in hits])
    return hits[0]


def eff(panel_pct: dict, base: dict = T1_BASE) -> dict:
    """Effective stat = base x (1 + panel %/100), the way the corpus builds `eff`."""
    return {"A": base["A"] * (1 + panel_pct["Attack"] / 100.0), "D": base["D"] * (1 + panel_pct["Defense"] / 100.0),
            "L": base["L"] * (1 + panel_pct["Lethality"] / 100.0), "H": base["H"] * (1 + panel_pct["Health"] / 100.0)}


def strength_ratio(w: dict, l: dict) -> float:
    """R = (A_w L_w / D_l H_l) / (A_l L_l / D_w H_w): the winner's per-troop strength over the loser's (K, G cancel)."""
    return (w["A"] * w["L"] / (l["D"] * l["H"])) / (l["A"] * l["L"] / (w["D"] * w["H"]))


def inf_panel(d: dict, side: str) -> dict:
    return d[side]["stats_pct"]["Infantry"]


# ======================================================================================================== numerics
def bisect(f, lo, hi, tol=1e-12, it=200):
    flo, fhi = f(lo), f(hi)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo * fhi > 0:
        return float("nan")
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)


def scan_root(f, lo, hi, steps=400):
    """First sign change of f on [lo, hi] (grid then bisection); nan when none."""
    prev_x, prev_f = lo, f(lo)
    for i in range(1, steps + 1):
        x = lo + (hi - lo) * i / steps
        fx = f(x)
        if prev_f == 0:
            return prev_x
        if prev_f * fx < 0:
            return bisect(f, prev_x, x)
        prev_x, prev_f = x, fx
    return float("nan")


# ======================================================================================================== closed forms
def stronger_keeps(m0: float, a0: float, R: float, q: float) -> float:
    """Survivors of the stronger side M (N=m0) against A (a0) when damage per turn is proportional to n**q.
    Invariant: d/dt[ b A**(q+1) - a M**(q+1) ] = 0 with dA/dt = -a M**q, dM/dt = -b A**q, a/b = R.
    Returns 0 when the stronger side is the one wiped."""
    v = m0 ** (q + 1) - a0 ** (q + 1) / R
    return v ** (1.0 / (q + 1)) if v > 0 else 0.0


def front_line_equal(N: float, R: float, F: float) -> float:
    """Closed form for equal armies N, a front line of F troops (damage ~ min(n, F)), valid while the winner keeps
    more than F:  M_f = N (1 - 1/R) + F / (2R).  Derivation: phase 1 both sides fire F; the loser reaches F after
    (N - F)/(aF) turns, the winner then holds N - (N - F)/R; phase 2 the loser's output stays F but the winner's
    shrinks with the loser's count, costing it F / (2R) more."""
    return N * (1 - 1 / R) + F / (2 * R)


# ======================================================================================================== simulator
def pool_power(q: float, n0_ref: float):
    return lambda n: (n ** q) * (n0_ref ** (1 - q))


def pool_front(F: float):
    return lambda n: min(float(n), float(F))


def mutual(n_a: int, n_b: int, t_a: float, t_b: float, pool_a, pool_b=None, hp_output: bool = False, cap: int = 100000):
    """Whole-turn mutual attrition, the lab engine's turn loop in floats (HP mode, linear target count, carry-over):
    each turn A puts pool_a(n_a)/t_a target-HP-pools onto B's front troop and B puts pool_b(n_b)/t_b onto A's; a troop
    dies when its side has taken one more whole pool (floor of the running sum); both sides' deaths come off together.
    t_a = turns one A troop needs to kill one B troop.  `hp_output` feeds the live count minus the fraction of the front
    troop already used (a wounded troop contributes in proportion to its remaining HP) instead of whole troops.
    Returns (turns, survivors_a, survivors_b, sum over turns of standing_a, standing_b)."""
    pool_b = pool_b or pool_a
    cum_a = cum_b = 0.0                 # damage taken by A / B (in pools)
    na, nb = n_a, n_b
    sa = sb = 0
    turn = 0
    eps = 1e-9
    while na > 0 and nb > 0 and turn < cap:
        turn += 1
        ea = na - (cum_a - math.floor(cum_a + eps)) if hp_output else na
        eb = nb - (cum_b - math.floor(cum_b + eps)) if hp_output else nb
        sa += na
        sb += nb
        cum_b += pool_a(ea) / t_a
        cum_a += pool_b(eb) / t_b
        na = max(0, n_a - int(math.floor(cum_a + eps)))
        nb = max(0, n_b - int(math.floor(cum_b + eps)))
    return turn, na, nb, sa, sb


def clocks(att_eff: dict, def_eff: dict, K: float = 12.524):
    """(t_att, t_def): turns one attacker troop needs to kill one defender troop, and the reverse (lab law, same-tier)."""
    t_att = K * def_eff["D"] * def_eff["H"] / (att_eff["A"] * att_eff["L"])
    t_def = K * att_eff["D"] * att_eff["H"] / (def_eff["A"] * def_eff["L"])
    return t_att, t_def


# ======================================================================================================== sections
def section_1_engine_replay():
    print("=" * 110)
    print("(1) THE ENGINE'S 253: replay of B00012 / B00014 and its provenance")
    print("=" * 110)
    from wos_sim import lab_gate
    from wos_sim.formula_research.lab_engine import Options, adapters, pooling, run_battle
    out = {}
    for tag, suffix in (("B00012 (2-1, Alpaca attacks)", "B00012"), ("B00014 (2-2, Mueller attacks)", "B00014")):
        row = corpus_row(suffix)
        matchup, _ = lab_gate.row_matchup(row)
        b = adapters.battle_from_matchup(matchup)
        ans = run_battle(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], options=Options(),
                         unmodelled=b["unmodelled"])
        res, prov = ans["result"], ans["provenance"]
        print(f"{tag}: engine winner {res.winner}, {res.turns} turns, survivors {res.survivors}  "
              f"[method: run_battle on lab_gate.row_matchup -> adapters.battle_from_matchup, Options() default]")
        print(f"   observed: winner {row['outcome']['winner']}, survivors att/def "
              f"{row['attacker']['casualties']['survivors']}/{row['defender']['casualties']['survivors']}, "
              f"no turn clock (flags {row['flags']})")
        out[suffix] = (row, res, prov)
    row, res, prov = out["B00012"]
    print("   cells used (value, status, source):")
    for k, c in sorted(prov.cells.items()):
        print(f"     {k:18s} {c['value']:<8} {c['status']:10s} {c['source']}")
    print("   rules that touch this battle:")
    for k, r in prov.rules.items():
        if k.startswith(("pooling", "HP mode", "cap:")):
            print(f"     [{r['status']}] {k}")
    reg = pooling.classify(1000, 1000, 1000, gatot_gate=False, target_regime="linear")
    print(f"   pooling regime of one 1000-stack against a 1000-stack (pooling.classify): {reg!r} -> "
          f"P = sqrt(n * min(N_a0, N_b0)) = sqrt(1000 n): damage ~ n**0.5, normalised to be linear AT the starting count")
    print("   (the rule 'C': exponent SUPPORTED by the NanoMart N v 200 rows, normalisation ASSUMED; the real "
          "mutual-attrition rows it was built on are section 5.)")

    a_row = out["B00012"][0]
    A = eff(inf_panel(report("B00012"), "attacker"))
    M = eff(inf_panel(report("B00012"), "defender"))
    print("\n   effective stats (base x (1+panel)):  Alpaca A %.3f D %.3f L %.3f H %.3f | Mueller A %.3f D %.3f L %.3f H %.3f"
          % (A["A"], A["D"], A["L"], A["H"], M["A"], M["D"], M["L"], M["H"]))
    print("   (corpus eff agrees: %s / %s)" % (a_row["attacker"]["classes"][0]["eff"], a_row["defender"]["classes"][0]["eff"]))
    K = prov.cells["K Inf->Inf"]["value"]
    tA, tM = clocks(A, M, K)
    print(f"   per-unit clocks, K Inf->Inf {K}, G_w = G_l = 1 (T1): one Alpaca troop needs {tA:.2f} turns to kill one Mueller "
          f"troop; one Mueller troop needs {tM:.2f} turns for one Alpaca troop")
    print(f"   at 1000 troops a side the starting kill rates are 1000/{tA:.1f} = {1000/tA:.3f} (Alpaca) and 1000/{tM:.1f} = "
          f"{1000/tM:.3f} (Mueller) troops a turn")
    turns, sa, sm, suma, summ = mutual(1000, 1000, tA, tM, pool_power(0.5, 1000))
    print(f"   my float re-implementation of the turn loop with P = sqrt(1000 n): {turns} turns, survivors Alpaca {sa} / "
          f"Mueller {sm}  (engine: {res.turns} turns, {res.survivors['attacker']}/{res.survivors['defender']} -> same)")
    return {"A": A, "M": M, "tA": tA, "tM": tM, "K": K, "res": res}


def section_2_rates(ctx):
    print("\n" + "=" * 110)
    print("(2) BOTH DIRECTIONS' RATES AND THEIR RATIO (B00012 / B00014 panels, read exactly as printed)")
    print("=" * 110)
    A, M = ctx["A"], ctx["M"]
    a_rate = A["A"] * A["L"] / (M["D"] * M["H"])
    m_rate = M["A"] * M["L"] / (A["D"] * A["H"])
    R = m_rate / a_rate
    att = (M["A"] * M["L"]) / (A["A"] * A["L"])
    tou = (M["D"] * M["H"]) / (A["D"] * A["H"])
    print(f"   Alpaca's per-troop strength  A L / (D H of Mueller) = {a_rate:.6f}")
    print(f"   Mueller's per-troop strength A L / (D H of Alpaca)  = {m_rate:.6f}")
    print(f"   R = Mueller / Alpaca = {R:.4f}   = hitting part (A L ratio) {att:.4f}  x  toughness part (D H ratio) {tou:.4f}")
    print(f"   by stat: Attack x{M['A']/A['A']:.4f}, Lethality x{M['L']/A['L']:.4f}, Defense x{M['D']/A['D']:.4f}, "
          f"Health x{M['H']/A['H']:.4f}  (Mueller over Alpaca)")
    print("   observed removed: Alpaca 350 injured + 650 lightly = 1000 (35.0 %); Mueller 293 + 543 = 836 (injured share "
          f"{293/836:.4f}) -> survivors 164  [method: counts as recorded]")
    ctx["R"] = R
    ctx["hit"], ctx["tough"] = att, tou
    return R


S_OBS = 164 / 1000.0


def section_3_laws(ctx):
    print("\n" + "=" * 110)
    print("(3) COUNT-SCALING LAWS: which law and which R keep 164 of 1,000?")
    print("=" * 110)
    R = ctx["R"]
    tA, tM = ctx["tA"], ctx["tM"]
    N = 1000
    print(f"   panel R = {R:.4f}; observed survivors 164 (rounding band +-0.5 troop).  Continuous formula "
          f"N (1-1/R)^(1/(q+1)); the discrete loop is in the last column.")
    print(f"   {'law':34s}{'survivors @ panel R':>22s}{'R needed for 164':>20s}{'law parameter needed @ panel R':>34s}   discrete loop")
    rows = []
    for q in (0.0, 0.5, 0.75, 1.0):
        keep = stronger_keeps(N, N, R, q)
        need_R = 1.0 / (1.0 - S_OBS ** (q + 1))
        loop = mutual(N, N, tA, tM, pool_power(q, N))[1:3]          # (Alpaca, Mueller) survivors
        label = {0.0: "damage independent of count (q=0)", 0.5: "q = 0.5 = the engine's own rule (C)",
                 0.75: "q = 0.75", 1.0: "q = 1  Lanchester square law"}[q]
        rows.append((label, keep, need_R))
        print(f"   {label:34s}{keep:22.1f}{need_R:20.4f}{'-':>34s}   {loop[1]} (stronger side, Mueller)")
    q_need = bisect(lambda q: stronger_keeps(N, N, R, q) - 164, 0.0, 2.0)
    lo = bisect(lambda q: stronger_keeps(N, N, R, q) - 164.5, 0.0, 2.0)
    hi = bisect(lambda q: stronger_keeps(N, N, R, q) - 163.5, 0.0, 2.0)
    print(f"   exponent q that keeps 164 at the panel R: q = {q_need:.3f}  (rounding band {lo:.3f} .. {hi:.3f}); "
          f"i.e. damage almost independent of the standing count")
    print("   front-line law (damage ~ min(n, F)); the troops beyond the first F do not add:")
    F_need = bisect(lambda F: front_line_equal(N, R, F) - 164, 0.0, 500.0)
    for F in (1, 5, 10, 20, 50, F_need, 100, 200, 500, 1000):
        cf = front_line_equal(N, R, F) if F <= 164 else float("nan")
        keep = mutual(N, N, tA, tM, pool_front(F))[2]             # Mueller's survivors (Alpaca is side A, index 1)
        tag = "  <- reproduces 164" if abs(F - F_need) < 1e-9 else ""
        print(f"      F = {F:7.1f}: survivors {keep:4d} (closed form {cf:7.1f}{'' if F <= 164 else ' n/a, winner < F'}){tag}")
    print(f"   front line needed at the panel R: F = {F_need:.1f} troops (= {100*F_need/N:.1f} % of the army)")
    print("   'wounded keep fighting' (HP mode): engine output counts WHOLE live troops; the alternative 'output in "
          "proportion to remaining HP' (live count minus the front troop's used fraction):")
    k_whole = mutual(N, N, tA, tM, pool_power(0.5, N))[2]
    k_hp = mutual(N, N, tA, tM, pool_power(0.5, N), hp_output=True)[2]
    print(f"      q = 0.5: whole-troop output keeps {k_whole}, remaining-HP output keeps {k_hp}  -> a difference of "
          f"{abs(k_whole-k_hp)} troops at most, nowhere near 253 -> 164")
    # the sum over turns of the standing counts (attrition correction)
    turns, sa, sm, suma, summ = mutual(N, N, tA, tM, pool_power(0.5, N))
    print(f"   attrition sums under the engine's rule: over {turns} turns the standing counts sum to Alpaca {suma} and "
          f"Mueller {summ} troop-turns (mean standing {suma/turns:.0f} / {summ/turns:.0f}); the raw clock of one troop is "
          f"{tA:.1f} vs {tM:.1f} turns (x{tA/tM:.4f}); the ratio of the two sums, Mueller / Alpaca, is {summ/suma:.4f} "
          f"(the stronger side keeps more of its army standing, so its damage per turn falls less: its raw lead of "
          f"x{tA/tM:.4f} grows to x{summ/suma:.4f} in standing troops)")
    ctx["q_need"], ctx["F_need"] = q_need, F_need
    ctx["R_need_q05"] = 1.0 / (1.0 - S_OBS ** 1.5)
    ctx["R_need_q1"] = 1.0 / (1.0 - S_OBS ** 2)
    ctx["R_need_q075"] = 1.0 / (1.0 - S_OBS ** 1.75)
    print(f"   SUMMARY: with the panel R the engine's q = 0.5 keeps {stronger_keeps(N,N,R,0.5):.0f}; 164 needs "
          f"q = {q_need:.2f} (or a front line of {F_need:.0f}) -- OR, keeping q = 0.5, R = {ctx['R_need_q05']:.4f} "
          f"instead of {R:.4f} (x{R/ctx['R_need_q05']:.4f} on the stronger side's lead); Lanchester q = 1 would need "
          f"R = {ctx['R_need_q1']:.4f}.")


def section_4_penalty_and_stats(ctx):
    print("\n" + "=" * 110)
    print("(4) RATE-SIDE EXPLANATIONS: stat exponents, the 'enemy penalty' points, the alliance tag")
    print("=" * 110)
    R, hit, tou = ctx["R"], ctx["hit"], ctx["tough"]
    Rn = ctx["R_need_q05"]
    # (a) toughness exponent under q = 0.5
    e_tough = math.log(Rn / hit) / math.log(tou)
    print(f"   (a) stat exponents, q = 0.5: hitting part x{hit:.4f} alone would give R = {hit:.4f} (survivors "
          f"{stronger_keeps(1000,1000,hit,0.5):.0f}); the toughness part's exponent needed for 164 is e = {e_tough:.3f} "
          f"(the lab law has e = 1, measured by the Defense / Health ladders) -> REJECTED as the cause")
    print(f"       near-miss worth naming: with NO toughness at all (e = 0) the engine's rule keeps "
          f"{stronger_keeps(1000,1000,hit,0.5):.1f} -- a coincidence, not a reading: it contradicts every Defense x Health ladder")
    # (b) the enemy-penalty points
    b12, b20 = report("B00012"), report("B00020")
    print("   (b) Alpaca's panel against Mueller (B00012 / B00014) against Garvey (B00020, 20 minutes earlier), points:")
    dpts = {}
    for cls in ("Infantry", "Lancer", "Marksman"):
        p12 = b12["attacker"]["stats_pct"][cls]
        p20 = b20["attacker"]["stats_pct"][cls]
        d = {k: round(p20[k] - p12[k], 1) for k in p12}
        dpts[cls] = d
        print(f"       {cls:9s} B00020 minus B00012:  Attack {d['Attack']:+.1f}  Defense {d['Defense']:+.1f}  "
              f"Lethality {d['Lethality']:+.1f}  Health {d['Health']:+.1f}")
    print(f"       CONTRADICTS the premise 'Health 2.0 on every class': Marksman Health differs by {dpts['Marksman']['Health']:+.1f} "
          f"(129.0 vs 134.0), Infantry and Lancer by {dpts['Infantry']['Health']:+.1f}; the Marksman row plays no part in an Infantry battle: "
          f"an OCR slip in one of the two Marksman Health readings, or a class-specific Marksman bonus; to be re-read.")
    # (b1) is there an enemy penalty from Mueller at all? the whale's undeployed classes
    print("   (b1) Does Colonel Mueller lower an ENEMY's stats?  The whale's Lancer and Marksman rows (classes he does not "
          "deploy, so the loadout cannot change them):")
    for bid, who in (("B00007", "vs Mueller"), ("B00009", "vs Mueller"), ("B00021", "vs Mueller"), ("B00010", "vs Garvey"),
                     ("B00011", "vs Garvey")):
        d = report(bid)
        st = d["attacker"]["stats_pct"]
        lan, mar = st["Lancer"], st["Marksman"]
        print(f"       {bid} {who:10s} Lancer {lan['Attack']}/{lan['Defense']}/{lan['Lethality']}/{lan['Health']}  "
              f"Marksman {mar['Attack']}/{mar['Defense']}/{mar['Lethality']}/{mar['Health']}")
    print("       -> identical against Mueller and against Garvey: Mueller lowers NOTHING of the whale's.  The premise "
          "'something on Mueller's side lowers an enemy's Defense, Lethality and Health' is REJECTED on the whale rows; "
          "and the one enemy penalty the panels do show (the whale's own 'Enemy Lethality Penalty (Expert Skill) -1.5', "
          "Mueller's Lethality 122.0 -> 118.7 in B00007-B00009 / B00021) is a divisor (1+L)/1.015 on every class, "
          "unlike Alpaca's constant -10 points.")
    # (b2) alliance tag
    print("   (b2) The alternative the data point to: Alpaca's ALLIANCE TAG.  Infantry panel of Alpaca in every report of the folder:")
    rows = []
    for f in sorted(glob.glob(os.path.join(DIR, "*.json"))):
        try:
            d = json.load(io.open(f, encoding="utf-8"))
        except Exception:                                               # noqa: BLE001
            continue
        if not isinstance(d, dict) or "attacker" not in d:
            continue
        bid = f.rsplit("_", 1)[-1][:-5]
        for s in ("attacker", "defender"):
            x = d[s]
            if "沃草泥" in (x.get("name") or ""):
                p = x["stats_pct"]["Infantry"]
                rows.append((d["battle_date"], bid, x.get("alliance"), x["troops"], p))
    for date, bid, ally, n, p in sorted(rows):
        print(f"       {date}  {bid}  [{ally}]  {n:5d} troops  Inf {p['Attack']}/{p['Defense']}/{p['Lethality']}/{p['Health']}")
    print("       [Lab] at 12:39 (test 5) and 19 Oct (3D): Defense +7 / Lethality +10 / Health +2 against [RTS] at 12:59 and "
          "13:00 (the two role-swap battles, where she had to leave Mueller's alliance to attack him).  The same "
          "[RTS]-like Lethality 109.7 / Health 109.3 stands in the 8 July exp1 / exp2 panels.  SUPPORTED, confounded for "
          "Alpaca alone (every Alpaca-vs-Mueller battle has her in [RTS], every Alpaca-in-[Lab] battle is against Garvey); "
          "decisive evidence = her Bonus Overview while in [RTS].  Either way the panel the engine reads is the one printed.")
    # (c) what R do the two panels give, and what fraction of the points does 164 need?
    A_rts = eff(inf_panel(b12, "attacker"))
    M = ctx["M"]
    lab_pct = dict(b20["attacker"]["stats_pct"]["Infantry"])

    def R_with_fraction(f):
        pct = {k: inf_panel(b12, "attacker")[k] + f * (lab_pct[k] - inf_panel(b12, "attacker")[k]) for k in lab_pct}
        return strength_ratio(M, eff(pct))
    R_lab = R_with_fraction(1.0)
    print(f"   (c) if the battle had run on Alpaca's full [Lab]-tag overview (186.2/179.0/119.7/111.3): R = {R_lab:.4f}; "
          f"engine rule q = 0.5 keeps {stronger_keeps(1000,1000,R_lab,0.5):.0f} (observed 164); q = 1 keeps "
          f"{stronger_keeps(1000,1000,R_lab,1.0):.0f}.  With the printed [RTS] panel: {stronger_keeps(1000,1000,R,0.5):.0f} / "
          f"{stronger_keeps(1000,1000,R,1.0):.0f}.")
    f_need = bisect(lambda f: stronger_keeps(1000, 1000, R_with_fraction(f), 0.5) - 164, 0.0, 1.5)
    print(f"       the fraction of the three point-differences that would have to apply for the engine's q = 0.5 to "
          f"keep 164: {f_need:.3f} -> neither panel reproduces 164; the printed one over-keeps (253), the full [Lab]-tag one "
          f"under-keeps ({stronger_keeps(1000,1000,R_lab,0.5):.0f}).  DIAGNOSTIC only.")
    ctx["R_lab"] = R_lab


def section_5_cross_rows(ctx):
    print("\n" + "=" * 110)
    print("(5) THE SAME QUESTION ON EVERY OTHER NO-HERO MUTUAL-ATTRITION ROW: what does each row say about q and R?")
    print("=" * 110)
    print("   Every row: same tier, same class, no heroes, Type 1.  R from the printed panels.  'q at panel R' = the "
          "exponent that reproduces the survivors with the panel R exactly; 'R at q = 0.5' = the strength ratio the "
          "engine's own rule would need.")
    rows_def = [
        ("exp1  20000 v 20000, 8 Jul (Alpaca att, Mueller enc)", "exp1_"),
        ("exp2   2000 v  2000, 8 Jul (same stats as exp1)", "exp2_"),
        ("exp7  20000 v 20000, 8 Jul (alliance garrison)", "exp7_"),
        ("B00012/14 1000 v 1000, 17 Oct (role swap)", "B00012"),
        ("NanoMart 100 v 200 no hero", "NanoMart_100_NoHero"),
        ("NanoMart 200 v 200 no hero", "NanoMart_200_NoHero"),
        ("NanoMart 250 v 200 no hero", "NanoMart_250_NoHero"),
        ("NanoMart 300 v 200 no hero", "NanoMart_300_NoHero"),
    ]
    table = {}
    print(f"   {'row':54s}{'R panel':>9s}{'obs keep':>10s}{'q @ panel R':>13s}{'R @ q=.5':>10s}{'R @ q=1':>9s}{'engine q=.5':>13s}")
    for label, prefix in rows_def:
        row = corpus_row(prefix)
        a, d = row["attacker"], row["defender"]
        ca, cd = a["classes"][0], d["classes"][0]
        na, nd = ca["count"], cd["count"]
        sa, sd = a["casualties"]["survivors"], d["casualties"]["survivors"]
        ea, ed = ca["eff"], cd["eff"]
        if sa > 0:                               # attacker is the survivor (the stronger side)
            w_n, l_n, w_s, w_eff, l_eff, who = na, nd, sa, ea, ed, "att"
        else:
            w_n, l_n, w_s, w_eff, l_eff, who = nd, na, sd, ed, ea, "def"
        R = strength_ratio(w_eff, l_eff)
        q_at = scan_root(lambda q: stronger_keeps(w_n, l_n, R, q) - w_s, 0.02, 2.5)
        if l_n == w_n:
            R5 = 1.0 / (1.0 - (w_s / w_n) ** 1.5)
            R1 = 1.0 / (1.0 - (w_s / w_n) ** 2.0)
        else:
            R5 = l_n ** 1.5 / (w_n ** 1.5 - w_s ** 1.5)
            R1 = l_n ** 2.0 / (w_n ** 2.0 - w_s ** 2.0)
        eng = stronger_keeps(w_n, l_n, R, 0.5)
        table[prefix] = {"R": R, "q": q_at, "R5": R5, "R1": R1, "keep": w_s, "who": who, "w_n": w_n, "l_n": l_n}
        print(f"   {label:54s}{R:9.4f}{w_s:10d}{q_at:13.3f}{R5:10.4f}{R1:9.4f}{eng:13.1f}")
    print("   Reading the table:")
    print("   * NanoMart (T6 Infantry, 100 / 250 / 300 against 200: UNEQUAL armies, so R and q are separable): q = 0.50 to "
          "two decimals on three rows with the panel R unchanged -- the engine's exponent is MEASURED there (it was fitted "
          "to these rows; they are its source, not an independent test).  The 200 v 200 row has R = 1.004, so its q is "
          "ill-conditioned (4 survivors).")
    print("   * Alpaca v Mueller, 8 July (exp1, exp2, exp7) and 17 October (B00012/14): all EQUAL armies.  One equation "
          "(survivors) in two unknowns (q, R): they cannot name q by themselves.  What they can do is check whether ONE "
          "(q, R-correction) reconciles them.")
    # non-monotone proof
    r1, r2, r12 = table["exp1_"], table["exp7_"], table["B00012"]
    print(f"   * NO count law can reconcile the panels' R with these survivors: a stronger side's survivors rise with R "
          f"under any law, yet exp1 R {r1['R']:.3f} keeps {r1['keep']/r1['w_n']:.3f}, exp7 R {r2['R']:.3f} keeps "
          f"{r2['keep']/r2['w_n']:.3f}, B00012 R {r12['R']:.3f} keeps {r12['keep']/r12['w_n']:.3f} -- the order of R "
          f"(exp1 < exp7 < B00012) is not the order of survivors (B00012 < exp1 < exp7).  At least one of 'the panel is the "
          f"effective stat' and 'the same law applies to all three' fails; with the panel R the implied exponent is "
          f"{r1['q']:.2f} (exp1), {table['exp2_']['q']:.2f} (exp2), {r2['q']:.2f} (exp7) but {r12['q']:.2f} (B00012).")
    # constant factor
    print("   * Under ONE law, what constant does each Alpaca-v-Mueller battle need on Alpaca's side of R?  "
          "(factor > 1 = Alpaca stronger than its panel says relative to Mueller; July: Alpaca wins, October: Alpaca loses):")
    print(f"       {'q':>5s}{'exp1':>9s}{'exp2':>9s}{'exp7':>9s}{'B00012/14':>11s}")
    for q in (0.0, 0.25, 0.4, 0.5, 0.6, 0.75, 1.0):
        vals = []
        for p in ("exp1_", "exp2_", "exp7_"):
            t = table[p]
            Rn = 1.0 / (1.0 - (t["keep"] / t["w_n"]) ** (q + 1)) if t["l_n"] == t["w_n"] else float("nan")
            vals.append(Rn / t["R"])                             # July: Alpaca is the winner
        t = table["B00012"]
        Rn = 1.0 / (1.0 - (t["keep"] / t["w_n"]) ** (q + 1))
        vals.append(t["R"] / Rn)                                  # October: Alpaca is the loser
        print(f"       {q:5.2f}{vals[0]:9.4f}{vals[1]:9.4f}{vals[2]:9.4f}{vals[3]:11.4f}")

    def gap(q):
        t = table["exp1_"]
        fj = (1.0 / (1.0 - (t["keep"] / t["w_n"]) ** (q + 1))) / t["R"]
        t2 = table["B00012"]
        fo = t2["R"] * (1.0 - (t2["keep"] / t2["w_n"]) ** (q + 1))
        return fj - fo
    q_star = scan_root(gap, 0.0, 1.5)
    fj = (1.0 / (1.0 - (table["exp1_"]["keep"] / table["exp1_"]["w_n"]) ** (q_star + 1))) / table["exp1_"]["R"]
    print(f"   * The exponent at which the July and the October battles need the SAME correction: q = {q_star:.3f} "
          f"(factor {fj:.4f}).  It lands on the engine's 0.5, which the NanoMart unequal-count rows measured on their own.")
    f_vals = {}
    for p in ("exp1_", "exp2_", "exp7_"):
        t = table[p]
        f_vals[p] = (1.0 / (1.0 - (t["keep"] / t["w_n"]) ** 1.5)) / t["R"]
    t = table["B00012"]
    f_vals["B00012"] = t["R"] * (1.0 - (t["keep"] / t["w_n"]) ** 1.5)
    spread = max(f_vals.values()) - min(f_vals.values())
    print("   * At q = 0.5 the needed constant is: " + ", ".join(f"{k} {v:.4f}" for k, v in f_vals.items())
          + f"  (spread {spread:.4f}; rounding of the survivors alone moves each by < 0.001, of the panels by ~0.001).")
    # fixed front line vs the 2,000 / 20,000 invariance
    t1, t2 = table["exp1_"], table["exp2_"]
    print("   * A FIXED front line (F troops, whatever the army) against exp1 / exp2 (identical stats, 10x apart in size; "
          "observed keep fraction %.5f and %.5f): choose R so that the 2,000-troop row is met, predict the 20,000-troop row:" %
          (t1["keep"] / t1["w_n"], t2["keep"] / t2["w_n"]))
    for F in (20, 50, 83, 150):
        Rf = bisect(lambda R: front_line_equal(2000, R, F) - t2["keep"], 1.0001, 3.0)
        pred = front_line_equal(20000, Rf, F) / 20000
        print(f"       F = {F:3d}: R = {Rf:.4f}; predicted keep fraction at 20,000 = {pred:.5f}  (observed {t1['keep']/t1['w_n']:.5f}; "
              f"off by {100*(pred/(t1['keep']/t1['w_n'])-1):+.1f} %)")
    print("       -> a fixed front line of 20 troops or more is REJECTED as a general law by the pair (1.4 % to 11 % off against a rounding of 0.1 %); a front line that GROWS with the army "
          "(a fixed fraction) is the scale-free family and cannot be told from a power law by this pair.")
    # engine on those rows
    from wos_sim import lab_gate
    from wos_sim.formula_research.lab_engine import Options, adapters, run_battle
    print("   * The lab engine on the same rows (gate path, default Options) -- observed survivors of the winner:")
    for label, prefix in rows_def[:4]:
        row = corpus_row(prefix)
        matchup, _ = lab_gate.row_matchup(row)
        b = adapters.battle_from_matchup(matchup)
        res = run_battle(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], options=Options(),
                         unmodelled=b["unmodelled"])["result"]
        print(f"       {label:54s} engine {res.winner[:3]} keeps {max(res.survivors.values()):5d}   observed "
              f"{table[prefix]['keep']:5d}   (engine / observed {max(res.survivors.values())/table[prefix]['keep']:.3f})")
    print("     The engine UNDER-keeps Alpaca in July (the winner) and OVER-keeps Mueller in October: three of three "
          "same-account rows err in the same direction, Alpaca stronger than its panels. The 253 is one of a family, "
          "not an isolated miss, and none of these rows is in the ratchet (lab_baseline.json).")
    ctx["table"], ctx["q_star"], ctx["f_const"] = table, q_star, f_vals


def section_6_one_way(ctx):
    print("\n" + "=" * 110)
    print("(6) ONE-WAY FIXED POINTS: test 5 (B00020), S0 (B00003) and the 1C whale battles")
    print("=" * 110)
    b20, b03 = report("B00020"), report("B00003")
    out = {}
    for name, d, victim in (("test 5  Alpaca 1000 (FC1, [Lab])", b20, "attacker"), ("S0     Mueller 5000", b03, "attacker")):
        v = d[victim]
        removed = v["injured"] + v["lightly_injured"]
        inj_share = v["injured"] / removed
        turns = d["turn_inference"]["turns"]
        garv = d["defender"]
        s3 = [h for h in garv["hero_skills"] if h["hero"] == "Aisling" and h["slot"] == "Skill 3"][0]
        burst_removed = s3["kills"] / KILL_SHARE
        normal = removed - burst_removed
        print(f"   {name}: removed {removed} (injured share {inj_share:.3f}) in {turns} turns = {removed/turns:.3f} a turn; "
              f"Aisling S3 fired {s3['triggers']} x (floor(turns/3) = {turns//3}), kills {s3['kills']} -> "
              f"{burst_removed:.0f} troops by bursts ({100*burst_removed/removed:.1f} %), {normal:.0f} by normal hits = "
              f"{normal/turns:.3f} a turn")
        out[name[:6]] = {"removed": removed, "turns": turns, "rate": removed / turns, "normal": normal / turns}
    r5, r0 = out["test 5"], out["S0    "]
    obs = r5["rate"] / r0["rate"]
    obs_n = r5["normal"] / r0["normal"]
    print(f"   observed rate ratio test 5 / S0: total {obs:.4f}  (normal hits only {obs_n:.4f});  +-0.5 turn on the 47-turn "
          f"count is +-{100*0.5/47:.1f} %")
    # panel ratio
    A5 = eff(inf_panel(b20, "attacker"))
    M0 = eff(inf_panel(b03, "attacker"))
    tough = (M0["D"] * M0["H"]) / (A5["D"] * A5["H"])
    print(f"   the panels say: Alpaca (test 5 panel 179.0 / 111.3) is {100*(1-1/tough):.1f} % LESS tough than Mueller (D H "
          f"{A5['D']*A5['H']:.2f} vs {M0['D']*M0['H']:.2f}), so the same killers should clear her {tough:.4f} x faster")
    # engine one-way
    eng = engine_one_way()
    if eng:
        e5, e0 = eng["test5"], eng["S0"]
        print(f"   the lab engine, defender dealing only (no Gatot shield to guess at): test 5 wipes in {e5} turns "
              f"({1000/e5:.2f} a turn), S0 in {e0} ({5000/e0:.2f} a turn) against observed 47 and 231.  The engine "
              f"under-credits Mr Garvey's garrison by x{(1000/47)/(1000/e5):.3f} (test 5) and x{(5000/231)/(5000/e0):.3f} "
              f"(S0) in absolute terms (Aisling's channel and the Marksmen's cells; not this topic).")
        ratio_engine = (1000 / e5) / (5000 / e0)
        print(f"   RELATIVE, which is what matters here: engine rate ratio test 5 / S0 = {ratio_engine:.4f}; observed "
              f"{obs:.4f}; observed over engine = {obs/ratio_engine:.4f} -> Alpaca's troops die {ratio_engine/obs:.4f} x "
              f"slower than the panels (and 1000-against-5000 targets) predict, +-{100*0.5/47:.1f} % from the turn count.")
        tough_gap = ratio_engine / obs
        ctx["tough_gap"] = tough_gap
        f_mut = ctx["f_const"]["B00012"]
        print(f"   split of the mutual-battle factor ({f_mut:.4f} at q = 0.5): toughness {tough_gap:.4f} (this paragraph) "
              f"x hitting {f_mut/tough_gap:.4f} (the remainder) -- DIAGNOSTIC, the remainder carries the +-1.1 % of the 47 turns; "
              f"the one-way row also folds in any dependence of damage on the TARGET's count (1,000 against 5,000 targets).")
    # whales
    print("   1C: one FC10 Infantry (Gatot) against Mueller's 5,000 T1 Infantry; Mueller's reply is fully absorbed (his Kills 0), "
          "so these are pure one-dealer rates (the dealer count is 1: no count law can enter):")
    wh = {}
    for bid, tier in (("B00007", 10), ("B00008", 11), ("B00009", 12)):
        d = report(bid)
        de = d["defender"]
        removed = de["injured"] + de["lightly_injured"]
        turns = d["turn_inference"]["turns"]
        wh[tier] = (removed, turns, removed / turns, de["survivors"])
        print(f"     T{tier} (Gatot S2 count {turns}): Mueller removed {removed}, survivors {de['survivors']} -> "
              f"{removed/turns:.4f} troops a turn on average")
    d21, d22 = report("B00021"), report("B00022")
    r21 = d21["defender"]["injured"] + d21["defender"]["lightly_injured"]
    r22 = d22["defender"]["injured"] + d22["defender"]["lightly_injured"]
    print(f"     T10 with NO Gatot (B00021, first hit, stopped at the 1,500-turn cap per register row 28): {r21} removed "
          f"= {r21/1500:.4f} a turn; the second hit B00022 (turn count unrecorded) wiped the remaining {r22}: at the same "
          f"rate it would take {r22/(r21/1500):.0f} turns, inside the cap, consistent")
    from wos_sim.troop_catalog import troop_base_stats

    def base(t):
        a, dd, l, h = troop_base_stats(t, 10, "Infantry").values()
        return a, dd, l, h
    for lo, hi in ((10, 11), (11, 12)):
        al, ah = base(lo), base(hi)
        prod = (ah[0] * ah[2]) / (al[0] * al[2])
        summ = (ah[0] + ah[2]) / (al[0] + al[2])
        meas = wh[hi][2] / wh[lo][2]
        print(f"     T{hi}/T{lo} hitting ratio: measured {meas:.4f}; product (Attack x Lethality) {prod:.4f}; sum (Attack + "
              f"Lethality) {summ:.4f}")
    print("     (T12 over T11 matches neither reading, T11 over T10 fits the product reading within 1.3 %: row 25 of the findings "
          "register, not this topic; they matter here only as the one-dealer clocks.)")
    # target-count dependence p from T11 vs T10 averages
    p_vals = {}
    for stat_ratio in (1.1875 * 0.97, 1.1875, 1.1875 * 1.03):
        meas = wh[11][2] / wh[10][2]
        f = lambda p: (5000 * (1 - (wh[10][3] / 5000) ** (1 - p)) / wh[10][0]) * stat_ratio - meas   # noqa: E731
        p_vals[stat_ratio] = scan_root(f, -0.5, 0.9, 200)
    print("     target-count dependence p in 'one dealer's rate ~ (targets standing)**p' (T10 averaged over 5000 -> 504, T11 over "
          "5000 -> 0): " + ", ".join(f"stat ratio {k:.4f}: p = {v:+.3f}" for k, v in p_vals.items())
          + "  -> p = 0 within the +-3 % that the K cell and the base stats allow; target-count independence "
          "SUPPORTED, not measured tighter than about +-0.2.")
    ctx["whale"] = wh


def engine_one_way():
    """Defender-only (one direction) engine wipe turns of test 5 and S0, built from the folder's JSON by the corpus parser
    (as test_lab_engine_mia_curse does).  None when the folder / parser is unavailable."""
    try:
        from wos_sim.formula_research.lab_engine import Options, adapters, simulate
        spec = importlib.util.spec_from_file_location("_bc_round3_attrition", BUILD_CORPUS)
        bc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bc)
        bc.BASE_TABLE = bc.load_json(bc.TROOP_STATS_PATH)
        res = {}
        for key, pat in (("test5", "5_Alpaca*B00020.json"), ("S0", "S0-1_*B00003.json")):
            f = sorted(glob.glob(os.path.join(DIR, pat)))[0]
            r = bc.parse_v2_file(Path(f), GAPS, bc.BASE_TABLE)
            bc.apply_corrections([r], bc.load_json(bc.CORRECTIONS_PATH))
            b = adapters.battle_from_corpus(r, channels=True)
            out = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(directions=("def",)))
            res[key] = out.wipe_turn["att"]
        return res
    except Exception as e:                                              # noqa: BLE001
        print(f"   (engine one-way replay unavailable: {type(e).__name__}: {e})")
        return None


def section_7_next_battle(ctx):
    print("\n" + "=" * 110)
    print("(7) WHICH SINGLE LAB BATTLE SEPARATES THE CANDIDATES?  (all candidates are calibrated to keep 164 at 1000 v 1000)")
    print("=" * 110)
    R = ctx["R"]
    cands = [
        ("A  engine q = 0.5 + constant on Alpaca (R %.4f)" % ctx["R_need_q05"], pool_power, 0.5, ctx["R_need_q05"]),
        ("B  Lanchester q = 1 + constant (R %.4f)" % ctx["R_need_q1"], pool_power, 1.0, ctx["R_need_q1"]),
        ("C  q = 0.75 + constant (R %.4f)" % ctx["R_need_q075"], pool_power, 0.75, ctx["R_need_q075"]),
        ("D  panel R %.4f, free exponent q = %.3f" % (R, ctx["q_need"]), pool_power, ctx["q_need"], R),
        ("E  panel R, FIXED front line F = %.0f troops" % ctx["F_need"], "front_fixed", ctx["F_need"], R),
        ("F  panel R, front line = %.1f %% of the smaller army" % (100 * ctx["F_need"] / 1000), "front_frac",
         ctx["F_need"] / 1000, R),
    ]
    battles = [("Mueller 1000 v Alpaca 1000 (done: 164)", 1000, 1000), ("Mueller 500 v Alpaca 500", 500, 500),
               ("Mueller 1000 v Alpaca 500", 1000, 500), ("Mueller 2000 v Alpaca 1000", 2000, 1000),
               ("Mueller 5000 v Alpaca 1000", 5000, 1000), ("Mueller 500 v Alpaca 1000", 500, 1000)]
    # unit clocks in these runs: Alpaca 300 turns, Mueller 300/R (the stronger one): the survivors do not depend on the scale
    print("   Cells: Mueller's survivors / Alpaca's survivors (one of the two is 0).  Same T1 Infantry, no heroes, Alpaca in [RTS].")
    header = f"   {'candidate':58s}" + "".join(f"{b[0][:22]:>24s}" for b in battles[1:])
    print(header)
    spread = {}
    for label, kind, par, Rc in cands:
        line = f"   {label:58s}"
        for bl, nm, na in battles[1:]:
            nref = min(nm, na)
            if kind is pool_power:
                pf = pool_power(par, nref)
            elif kind == "front_fixed":
                pf = pool_front(par)
            else:
                pf = pool_front(par * nref)
            t_a, t_m = 300.0, 300.0 / Rc
            turns, s_m, s_a, _, _ = mutual(nm, na, t_m, t_a, pf)
            line += f"{(str(s_m) + ' / ' + str(s_a)):>24s}"
            spread.setdefault(bl, []).append(s_m - s_a)
        print(line)
    print("   (check: every row reproduces 164 at 1000 v 1000 by construction.)")
    for bl, v in spread.items():
        v = sorted(v)
        gaps = [b - a for a, b in zip(v, v[1:])]
        print(f"   {bl:56s} (Mueller minus Alpaca survivors) spread {v[0]} .. {v[-1]}; smallest gap between neighbouring candidates {min(gaps)}")
    print("   -> Mueller 1000 v Alpaca 500 (no heroes, both T1 Infantry, Alpaca again in [RTS]) spreads the six candidates over "
          "287 troops (582 .. 869) with the rounding at +-0.5; only the two front-line readings (600 / 582) sit close, and "
          "Mueller 500 v Alpaca 500 then separates those (100 against 82).  Mueller 5,000 v Alpaca 1,000 also separates "
          "(4,164 .. 4,900) but its two front-line readings coincide (the smaller army is Alpaca's 1,000 either way) and it "
          "spends Alpaca's whole force; 2,000 v 1,000 is the same shape at double size and adds nothing.")


def main():
    ctx = section_1_engine_replay()
    section_2_rates(ctx)
    section_3_laws(ctx)
    section_4_penalty_and_stats(ctx)
    section_5_cross_rows(ctx)
    section_6_one_way(ctx)
    section_7_next_battle(ctx)
    print("\n" + "=" * 110)
    print("LABELS (this topic)")
    print("=" * 110)
    print(f"   MEASURED  : the engine's 253 (rule C, q = 0.5, K Inf->Inf 12.524, G = 1, R = {ctx['R']:.4f}); no role term "
          f"(both roles identical); the 164 survivors; q = 0.50 on the three NanoMart unequal-count rows with the panel R.")
    print(f"   REJECTED  : 'Mueller's side lowers an enemy's Defense, Lethality, Health' (the whale's undeployed-class rows are identical "
          f"against Mueller and Garvey); a toughness exponent (needs e = {math.log(ctx['R_need_q05']/ctx['hit'])/math.log(ctx['tough']):.2f}); "
          f"Lanchester q = 1 with the panel R (keeps {stronger_keeps(1000,1000,ctx['R'],1.0):.0f}); a fixed front line as a "
          f"general law (exp1 / exp2 keep the same fraction at 2,000 and 20,000).")
    print(f"   SUPPORTED : the count law is NOT the cause -- the engine's exponent 0.5 reconciles July and October with one constant "
          f"(q* = {ctx['q_star']:.2f}); an account-level constant of about {ctx['f_const']['B00012']:.3f} on Alpaca's side of R "
          f"(July {ctx['f_const']['exp1_']:.3f} / {ctx['f_const']['exp7_']:.3f}, October {ctx['f_const']['B00012']:.3f}); Alpaca's alliance tag "
          f"([Lab] vs [RTS]) as the origin of the panel difference of 17 October; one-dealer rates independent of the target count (p ~ 0).")
    print("   OPEN      : the mechanism of the 1.07 constant (not a panel stat; not the Lab-tag points either: 1.085 if all three, "
          "1.075 for Defense + Lethality); whether q = 0.5 holds at T1 with 1,000+ troops (the only unequal-count rows are T6 "
          "100-300); the Marksman Health reading (129.0 vs 134.0).")


if __name__ == "__main__":
    main()
