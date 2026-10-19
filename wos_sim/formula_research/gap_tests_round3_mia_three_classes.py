"""Gap tests round 3, topic: Mia S1 "Bad Luck Streak" level 3 with THREE friendly classes attacking (test 8D-R).

Reads the recorded reports (B00003 standard S0, B00024 = 8A Mia alone with two classes, B00032 = 8D-R Mia with a T1
Lancer added: three classes) and, for the 18 October 8D (not ingested; screenshots in
sources/chat_uploads_2026-10-18/, numbers typed in below from the task text and the participants screenshot), computes
what each candidate coverage predicts and how far the observation is from it.  Nothing is fitted; the one engine
number used (the lab engine's side-size pooling) is printed as a separate, labelled column.

Conventions (GAME_RULES 6v and the task):
  * turns = the defender Gatot's second-skill count (turn_inference.turns); one turn of rounding = +-0.5 turn
    (uniform, sd 0.289 turn) on each of the two clocks compared;
  * a Kills row counts INJURED troops only; the 5,000 attackers always split 1,750 injured / 3,250 lightly injured
    (checked below on every report), so troops removed = Kills / 0.35;
  * the clock factor F = (S0 turns) / (turns): the defenders never take damage, so their removal rate per turn is
    constant and F is the rate ratio.  Rate shares of S0 (troops removed): Infantry normal hits i0 = 29/1750, the ten
    Marksmen's normal hits m0 = (1721 - 237)/1750, Aisling's bursts b0 = 237/1750 (fires every 3rd turn, 3 b0 per
    firing turn);
  * "per firing" burst numbers are NOT independent of the turn count (kills share x 1750 / floor(turns / 3)); the
    turn count is the measurement.  The burst-over-normal SHARE is turn-free and is used for the Lancer estimate;
  * Mia L3: p = 0.5 per attack roll, +30 % damage taken (x = 0.30).  Noise of a coverage c over n turns:
    0.3 x sqrt(c (1 - c) / n) (printed as the task's "simple" sigma) and, for the z values, the EXACT per-turn variance
    of the modelled roll structure (bursts on every 3rd turn), plus the rounding sd of both clocks;
  * Lancer share u = the Lancer's normal damage as a fraction of S0's normal damage (Infantry + Marksmen), with no
    Mia; its share of the 8D-R normal hits is u / (1 + u).

Run:  py -m wos_sim.formula_research.gap_tests_round3_mia_three_classes   (from the repo root, PYTHONIOENCODING=utf-8)
The lab-engine part (sections 2a / 3d) is skipped with a note if the engine cannot be imported; it takes a few minutes.
"""
from __future__ import annotations

import copy
import glob
import importlib.util
import io
import itertools
import json
import math
import os
import random
import statistics
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments"))
GAPS = os.path.join(EXPERIMENTS, "Lab tests for the eight open gaps")
BUILD_CORPUS = os.path.join(EXPERIMENTS, "_corpus", "build_corpus.py")

KILL_SHARE = 0.35          # injured / removed, every wiped T1 army of this instrument
P = 0.5                    # Mia S1 chance per attack roll
X = 0.30                   # Mia S1 level 3: target takes +30 % damage
ROUND_SD = 0.5 / math.sqrt(3)   # sd of a +-0.5 turn uniform rounding

# 18 October 8D (14:54:35, minimart's mail; screens 8D_2 and 8D_5 in sources/chat_uploads_2026-10-18/): turns 171,
# Aisling S3 57 firings / 235 kills (task text); participants screen: minimart 11 troops 1,723 kills, TaMouThee 9,
# A A Ron 8, Mr Garvey 10 (Infantry total 27; 1,723 + 27 = 1,750).  Panel: S0's, +10 points on every Lethality row
# of both sides (state buff; screen 8D_2: Infantry 427.5, Lancer 452.5, Marksman 641.9 on Garvey's side).
OCT18 = {"turns": 171, "firings": 57, "burst_kills": 235, "inf_kills": 27, "minimart_kills": 1723}


# ----------------------------------------------------------------------------------------------------- the data
def load(bid: str) -> dict:
    return json.load(io.open(glob.glob(os.path.join(GAPS, f"*_{bid}.json"))[0], encoding="utf-8"))


def observe(bid: str) -> dict:
    """turns, firings, burst kills, Infantry kills, minimart-row kills (the Lancer's too in 8D-R: by subtraction)."""
    d = load(bid)
    de = d["defender"]
    att = d["attacker"]
    split = att["injured"] / (att["injured"] + att["lightly_injured"])
    s3 = next(h for h in de["hero_skills"] if h["hero"] == "Aisling" and h["slot"] == "Skill 3")
    parts = {str(p["player"]).replace("[RTS]", ""): p for p in de["participants"]}
    inf = sum(p["kills"] for k, p in parts.items() if k != "minimart")
    mm = parts["minimart"]["kills"] if "minimart" in parts else att["injured"] - inf
    return {"id": bid, "turns": d["turn_inference"]["turns"], "firings": s3["triggers"], "burst_kills": s3["kills"],
            "inf_kills": inf, "minimart_kills": mm, "injured_split": split, "troops": att["troops"],
            "minimart_by_subtraction": "minimart" not in parts, "role": de.get("role")}


def shares(o: dict) -> dict:
    """Rate shares of the 1,750 injured (= 5,000 removed): Infantry normal, Marksmen (+Lancer) normal, bursts."""
    tot = o["inf_kills"] + o["minimart_kills"]
    assert tot == 1750, (o["id"], tot)
    return {"inf": o["inf_kills"] / tot, "mm": (o["minimart_kills"] - o["burst_kills"]) / tot,
            "burst": o["burst_kills"] / tot}


# ----------------------------------------------------------------------------------------------- roll structures
def hit_cover_class(order: list, mode: str) -> tuple[int, dict]:
    """(number of independent rolls, {class: [covering roll-index tuple per hit-block]}) of the class-level readings.
    One roll per class present, in the attack order; mode 'cross' = a class's hits are covered by every roll up to and
    including its own (the 8A-supported reading); 'own' = its own roll only."""
    cov = {}
    for k, c in enumerate(order):
        cov[c] = [tuple(range(k + 1)) if mode == "cross" else (k,)]
    return len(order), cov


def hit_cover_troops(order: list, counts: dict, variant: str) -> tuple[int, dict]:
    """Per-TROOP rolls: every troop of every class rolls once, in the attack order; troop j's hit is covered by the
    rolls of troops 1..j (own included).  Variants for the LAST class (the Marksmen), whose own troops are many:
      'seq'      each Marksman troop's hit is covered by the rolls up to and including its own troop (ten rolls);
      'one_roll' the Marksmen make ONE roll (class level) after all earlier troops;
      'earlier'  the Marksmen's hits are covered by the earlier classes' troop rolls only (own roll not counted:
                 the task's c = 0.9375 with 3 Infantry + 1 Lancer)."""
    cov, n, rolls_before = {}, 0, 0
    last = order[-1]
    for c in order:
        k = counts[c]
        if c != last or variant == "seq":
            cov[c] = [tuple(range(rolls_before + j + 1)) for j in range(k)]
            rolls_before += k
            n += k
        elif variant == "one_roll":
            cov[c] = [tuple(range(rolls_before + 1))]
            rolls_before += 1
            n += 1
        else:                                                           # 'earlier'
            cov[c] = [tuple(range(rolls_before))]
    return n, cov


def outcomes(n_rolls: int, cov: dict, stack: str = "once") -> list:
    """[(prob, {class: mean damage-taken factor over the class's hit-blocks})] of one turn.  stack: 'once' = a hit is
    cursed once, x (1 + X), if ANY covering roll succeeded; 'mult' = every success multiplies ((1 + X)^k);
    'add' = every success adds X (1 + k X)."""
    out = []
    for bits in itertools.product((0, 1), repeat=n_rolls):
        pr = 1.0
        for b in bits:
            pr *= P if b else 1 - P
        f = {}
        for c, blocks in cov.items():
            vals = []
            for idxs in blocks:
                k = sum(bits[i] for i in idxs)
                vals.append((1 + X) if (stack == "once" and k > 0) else
                            (1 + X) ** k if stack == "mult" else 1 + X * k if stack == "add" else 1.0)
            f[c] = sum(vals) / len(vals)
        out.append((pr, f))
    return out


def mean_cov(outs: list, c: str) -> float:
    """Mean coverage of class c in the 'once' stacking (mean factor = 1 + X c)."""
    return (sum(p * f[c] for p, f in outs) - 1) / X


# ------------------------------------------------------------------------------------- the clock-factor prediction
def predict(outs: list, sh: dict, u: float, turns: int) -> tuple[float, float]:
    """(F predicted, sd of F from the roll noise over `turns` turns) with weights from S0's shares and a Lancer of
    relative size u (0 = none; its normal damage is u x S0's normal damage and it is covered like class 'Lancer')."""
    wI, wM, wB = sh["inf"], sh["mm"], sh["burst"]
    wL = u * (wI + wM)
    has_l = "Lancer" in outs[0][1]
    e_n = e_b = e2_n = e2_b = 0.0
    for p, f in outs:
        a = wI * f["Infantry"] + wM * f["Marksman"] + (wL * f["Lancer"] if has_l else 0.0)
        b = a + 3 * wB * f["Marksman"]
        e_n += p * a
        e2_n += p * a * a
        e_b += p * b
        e2_b += p * b * b
    nb = turns // 3
    nn = turns - nb
    mean_rate = (nn * e_n + nb * e_b) / turns
    var_sum = nn * (e2_n - e_n ** 2) + nb * (e2_b - e_b ** 2)
    return mean_rate, math.sqrt(var_sum) / turns


def zscore(f_obs: float, f_pred: float, sd_roll: float, t_ref: float, t_obs: int) -> tuple[float, float]:
    """(z, total sd): roll noise + the rounding of both clocks."""
    sd_round = f_obs * math.sqrt((ROUND_SD / t_obs) ** 2 + (ROUND_SD / t_ref) ** 2)
    sd = math.sqrt(sd_roll ** 2 + sd_round ** 2)
    return (f_obs - f_pred) / sd, sd


def simple_sigma(c: float, turns: int) -> float:
    return X * math.sqrt(c * (1 - c) / turns)


# --------------------------------------------------------------------------------------------- engine (optional)
def _rows(pattern: str) -> dict:
    spec = importlib.util.spec_from_file_location("_bc_mia3", BUILD_CORPUS)
    bc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bc)
    bc.BASE_TABLE = bc.load_json(bc.TROOP_STATS_PATH)
    f = sorted(glob.glob(os.path.join(GAPS, pattern)))[0]
    row = bc.parse_v2_file(Path(f), "Lab tests for the eight open gaps", bc.BASE_TABLE)
    bc.apply_corrections([row], bc.load_json(bc.CORRECTIONS_PATH))
    for k in ("attacker", "defender"):
        row[k].pop("_stats_pct_full", None)
    return row


def _mia(row: dict) -> dict:
    r = copy.deepcopy(row)
    r["defender"]["heroes"].append({"hero": "Mia", "slot": "Joiner TaMouThee Skill 1", "name": "Bad Luck Streak",
                                    "level": 3, "triggers": None, "kills": None})
    return r


def _no_lancer(row: dict) -> dict:
    r = copy.deepcopy(row)
    r["defender"]["classes"] = [c for c in r["defender"]["classes"] if c["cls"] != "Lancer"]
    return r


def _buff(row: dict, points: float = 10.0) -> dict:
    """The 18 October state buff as the stat screen shows it: +10 points on each defender Lethality row."""
    r = copy.deepcopy(row)
    for c in r["defender"]["classes"]:
        c["panel_pct"]["Lethality"] += points
        c["eff"]["L"] = c["base"]["L"] * (1 + c["panel_pct"]["Lethality"] / 100)
    return r


class Engine:
    """Thin wrapper over wos_sim.formula_research.lab_engine: the shield-free, one-direction run (the defender
    dealing, as test_lab_engine_mia_curse.py does) -> (wipe turn of the attacker, mean S3 credit per full firing,
    {class: rate at the first call})."""

    def __init__(self):
        from wos_sim.formula_research.lab_engine import Options, adapters, simulate
        from wos_sim.formula_research.lab_engine import engine as eng
        self.Options, self.adapters, self.simulate, self.eng = Options, adapters, simulate, eng

    def run(self, row: dict, seed: int = 0, **opts):
        eng = self.eng
        burst, first = {}, {}
        o_cp, o_ro = eng._Direction._channel_packets, eng._Direction.rate_onto

        def spy_cp(s, target, struck_cls, redirect, parts, mult):
            v = o_cp(s, target, struck_cls, redirect, parts, mult)
            if s.X.name == "def":
                burst.setdefault(s.chan.turn, v)
            return v

        def spy_ro(s, target, start=False):
            out = o_ro(s, target, start)
            if s.X.name == "def" and not first:
                first.update({st.cls: r for st, r in s.parts.get((s._counts(start), target.idx), [])})
            return out
        eng._Direction._channel_packets, eng._Direction.rate_onto = spy_cp, spy_ro
        try:
            b = self.adapters.battle_from_corpus(row, channels=True)
            res = self.simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"],
                                self.Options(directions=("def",), seed=seed, **opts))
        finally:
            eng._Direction._channel_packets, eng._Direction.rate_onto = o_cp, o_ro
        end = res.wipe_turn["att"] or res.turns
        full = [v for t, v in sorted(burst.items()) if v and t < end]
        credit = float(sum(full) / len(full)) if full else float("nan")
        return res.wipe_turn["att"], credit, {k: float(v) for k, v in first.items()}


def seeds_mean(eng: Engine, row: dict, n: int, **opts) -> tuple[float, float, float, float]:
    ts, cs = [], []
    for s in range(n):
        t, c, _ = eng.run(row, s, **opts)
        ts.append(t)
        cs.append(c)
    return (statistics.fmean(ts), statistics.pstdev(ts), statistics.fmean(cs), statistics.pstdev(cs))


# ----------------------------------------------------------------------------------------------------- the report
def hand_lancer_estimates(s0_inf_normal: float) -> dict:
    """Hand estimates of the Lancer's normal damage u (fraction of S0's normal damage) from Mr Garvey's panel rows and
    the troop base stats (displayed effective A x L; the clock's per-unit rate is A x L / K with the K cells of
    stage6_tables: K(Lancer->Inf) 90.38 edge-implied, K(Inf->Inf) 12.524, K(Marksman->Inf) 90.11 measured)."""
    from wos_sim.formula_research import stage6_tables as t6
    from wos_sim.troop_catalog import troop_base_stats

    def eff(tier, fc, cls, pct_a, pct_l):
        a, _d, l, _h = troop_base_stats(tier, fc, cls).values()
        return a * (1 + pct_a / 100), l * (1 + pct_l / 100), (a, l)

    la, ll, lb = eff(1, 0, "Lancer", 640.7, 442.5)
    ia, il, ib = eff(1, 0, "Infantry", 1243.0, 417.5)
    ma, ml, mb = eff(5, 0, "Marksman", 1699.0, 631.9)
    k_lan, k_inf, k_mm = t6.K("Lancer", "Infantry")[0], t6.K("Infantry", "Infantry")[0], t6.K("Marksman", "Infantry")[0]
    out = {"bases": {"Lancer T1": lb, "Infantry T1": ib, "Marksman T5 (FC0 catalog)": mb},
           "eff_AxL": {"Lancer": la * ll, "Infantry": ia * il, "Marksman": ma * ml},
           "K": {"Lan->Inf": k_lan, "Inf->Inf": k_inf, "MM->Inf": k_mm}}
    r_lan = la * ll / k_lan                      # per-unit rate of the Lancer (T1: no tier factor)
    r_inf = ia * il / k_inf
    r_mm = ma * ml / k_mm                        # raw, before the (hidden) tier factor of T5
    mm_total_normal = 1 - s0_inf_normal          # the Marksmen's share of S0's normal hits (measured)
    out["u_raw_panel"] = r_lan / (10 * r_mm) * mm_total_normal
    r_mm2 = 10 * (1 + 1699.0 / 100) * 11 * (1 + 631.9 / 100) / k_mm       # corpus base 10/6/11/6 (FC1 table)
    out["u_raw_panel_corpus_base"] = r_lan / (10 * r_mm2) * mm_total_normal
    ratio = r_lan / r_inf                        # Lancer per troop over Infantry per troop (both T1)
    out["lancer_over_infantry_per_troop"] = ratio
    out["u_inf_anchor_linear"] = ratio / 3 * s0_inf_normal
    out["u_inf_anchor_sqrt"] = ratio / math.sqrt(3) * s0_inf_normal
    ratio_k = (la * ll / k_inf) / r_inf
    out["u_extreme_K_as_infantry_linear"] = ratio_k / 3 * s0_inf_normal
    return out


def main() -> None:
    s0, a8, d8 = observe("B00003"), observe("B00024"), observe("B00032")
    sh0, sh8, shd = shares(s0), shares(a8), shares(d8)
    T0 = s0["turns"]
    wI, wM, wB = sh0["inf"], sh0["mm"], sh0["burst"]

    print("== 0. The data (injured split checked; Kills / 0.35 = troops removed)")
    for o in (s0, a8, d8):
        sub = " (by subtraction: 1,750 - Infantry; the Lancer's kills are inside)" if o["minimart_by_subtraction"] else ""
        print(f"  {o['id']}: turns {o['turns']}, S3 {o['firings']} firings / {o['burst_kills']} kills, Infantry kills "
              f"{o['inf_kills']}, minimart row {o['minimart_kills']}{sub}, injured split {o['injured_split']:.4f}, "
              f"role label '{o['role']}'")
    print(f"  18 Oct 8D (screens, not ingested): turns {OCT18['turns']}, S3 {OCT18['firings']} / {OCT18['burst_kills']}, "
          f"Infantry kills {OCT18['inf_kills']}, minimart row {OCT18['minimart_kills']}")
    print("  all three Garvey defences were fought in the RTS headquarters (owner, 2026-10-18); the JSON role labels "
          "differ ('encampment' on B00003 / B00024, 'garrison' on B00032): a label, not a difference of fact")
    print(f"  S0 rate shares (of 5,000 removed): Infantry normal {wI:.5f}, Marksmen normal {wM:.5f}, bursts {wB:.5f}; "
          f"Infantry share of the normal hits {wI / (wI + wM):.4f}")
    print(f"  burst share of the wipe: S0 {wB:.5f}  8A {sh8['burst']:.5f}  8D-R {shd['burst']:.5f}  "
          f"18 Oct {OCT18['burst_kills'] / 1750:.5f}")
    print("  one stat row differs between S0 and 8D-R: Muller's Marksman Health 123.6 -> 124.6; Muller fields only "
          "Infantry, so it cannot touch the clock")

    # ------------------------------------------------------------------------------------------------ 1. factors
    print("\n== 1. Turn factors against S0 (231 turns; F = 231 / turns; rounding +-0.5 turn each side)")
    refs = {}
    for name, t in (("8A (two classes)", a8["turns"]), ("8D-R (three classes)", d8["turns"])):
        f = T0 / t
        lo, hi = (T0 - 0.5) / (t + 0.5), (T0 + 0.5) / (t - 0.5)
        print(f"  {name}: {T0} / {t} = x{f:.4f}  (rounding range {lo:.4f} .. {hi:.4f})")
        refs[name] = f
    buff_a = wI * (1 + 4.275) / (1 + 4.175) + (wM + wB) * (1 + 6.419) / (1 + 6.319)
    print("  18 Oct 8D (171 turns; S0 panel +10 points Lethality on every row of both sides):")
    refs18 = {}
    for key, label, g in (("A", "A: the buff acts as the screen shows (+10 points inside the row: Marksman (1 + 6.419) "
                                "/ (1 + 6.319), Infantry (1 + 4.275) / (1 + 4.175))", buff_a),
                          ("B", "B: the buff multiplies the whole Lethality stat x1.10 (as the 10 percent item did, "
                                "gap 4)", 1.10),
                          ("C", "C: the buff does nothing to the damage", 1.0)):
        ref = T0 / g
        f = ref / OCT18["turns"]
        refs18[key] = (ref, f)
        print(f"    reading {label}\n      reference clock {ref:.2f} turns -> F = {ref:.2f} / 171 = x{f:.4f} "
              f"(unrescaled 231 / 171 = x{T0 / 171:.4f})")
    sd_turn = 0.3 * math.sqrt(0.875 * 0.125 / 174) / 1.3 * 174
    print(f"  the two 8D samples compared directly (same set-up, 174 vs 171 turns): ratio {174 / 171:.4f}; reading A "
          f"predicts {buff_a:.4f}, B 1.1000, C 1.0000.  Roll noise of one 8D clock under c = 0.875: about "
          f"{sd_turn:.1f} turn, of a difference {sd_turn * math.sqrt(2):.1f} turns")
    for lab, pred in (("A", 174 / buff_a), ("B", 174 / 1.10), ("C", 174.0)):
        print(f"    reading {lab}: 8D-R's 174 turns would be {pred:.1f} under the buff; observed 171: gap "
              f"{171 - pred:+.1f} turns = {(171 - pred) / (sd_turn * math.sqrt(2)):+.1f} sd")
    print("  the task's simple binomial sigma of the mean coverage, 0.3 x sqrt(c (1 - c) / turns):")
    for c in (0.75, 0.875, 0.9375, 0.96875, 0.99376):
        print(f"    c = {c:.5f}: 8D-R (174) {simple_sigma(c, 174):.4f}   18 Oct (171) {simple_sigma(c, 171):.4f}   "
              f"8A (186) {simple_sigma(c, 186):.4f}")

    # ------------------------------------------------------------------------------------ 2. the Lancer's share
    print("\n== 2. The Lancer's own share of the normal damage (u = Lancer / S0 normal damage; share = u / (1 + u))")
    inf_norm = wI / (wI + wM)
    U = {"none (premise)": 0.0}
    try:
        h = hand_lancer_estimates(inf_norm)
        print(f"  displayed bases (A, L): {h['bases']}")
        print(f"  panel effective A x L per troop: {h['eff_AxL']}   K cells: {h['K']}")
        print(f"  (2b-1) raw panels only, one Lancer against ten Marksmen, no tier factor: u = {h['u_raw_panel']:.4f} "
              f"(catalog T5 base 9/5/10/5) or {h['u_raw_panel_corpus_base']:.4f} (corpus row base 10/6/11/6: the "
              f"corpus row reads the FC0 Marksmen at the FC1 table)")
        print(f"  (2b-2) anchored on the Infantry: the three T1 Infantry made {wI:.5f} of the wipe = {inf_norm:.4f} of "
              f"the normal hits; Lancer / Infantry per troop (A x L / K) = {h['lancer_over_infantry_per_troop']:.3f}")
        print(f"         linear count: u = {h['u_inf_anchor_linear']:.4f}; sqrt count (the engine's pooling of 3 vs "
              f"1): u = {h['u_inf_anchor_sqrt']:.4f}; if the Lancer's K were the Infantry's 12.524 (extreme, "
              f"against the edge-implied cell): u = {h['u_extreme_K_as_infantry_linear']:.4f}")
        U.update({"hand raw panels": h["u_raw_panel"], "hand Infantry anchor, linear": h["u_inf_anchor_linear"],
                  "hand Infantry anchor, sqrt": h["u_inf_anchor_sqrt"],
                  "extreme, K = Infantry's": h["u_extreme_K_as_infantry_linear"]})
    except Exception as exc:                                                    # pragma: no cover
        print(f"  hand estimates unavailable: {exc!r}")

    eng = None
    eng_numbers = {}
    s0_row = a8_row = d8_row = None
    try:
        eng = Engine()
        s0_row, a8_row, d8_row = _rows("S0-1_*.json"), _rows("8A_*.json"), _rows("8D-R_*.json")
    except Exception as exc:                                                    # pragma: no cover
        eng = None
        print(f"  lab engine unavailable ({exc!r}): sections 2a / 3d skipped")
    if eng is not None:
        print("  (2a) lab engine, shield-free, defender dealing, Mia removed, with / without the Lancer (clock in the "
              "engine's own units: its S0 is 306 turns, not 231, so only ratios are read):")
        for br in ("C", "sqrt", "L"):
            t_no, c_no, _p_no = eng.run(_no_lancer(d8_row), 0, pooling_branch=br)
            t_l, c_l, p_l = eng.run(d8_row, 0, pooling_branch=br)
            direct = p_l["Lancer"] / sum(p_l.values())
            u_eng = p_l["Lancer"] / (p_l["Infantry"] + p_l["Marksman"])
            print(f"      pooling {br:4s}: the Lancer's direct share of the normal rate {direct:.4f} (u {u_eng:.4f}); "
                  f"clock {t_no} -> {t_l} turns = x{t_no / t_l:.4f}; the Marksmen's burst credit x{c_l / c_no:.4f}; "
                  f"rates {{{', '.join(f'{k[:3]} {v:.3f}' for k, v in p_l.items())}}}")
            eng_numbers[br] = (direct, u_eng, t_no / t_l, c_l / c_no)
        print("      default branch C pools a stack as sqrt(n x min(N_a0, N_b0)), N = the side's STARTING total (14 "
              "with the Lancer, 13 without): every class's rate rises by sqrt(14 / 13) = "
              f"{math.sqrt(14 / 13):.4f} when one troop of any class joins -- an ASSUMED normalisation "
              "(lab_engine/pooling.py: 'no in-corpus row tests it')")
        U["engine direct (branch sqrt)"] = eng_numbers["sqrt"][1]

    # ---------------------------------------------------------------------------------- 3. the candidate models
    f8a, f8d, f18a = refs["8A (two classes)"], refs["8D-R (three classes)"], refs18["A"][1]
    print(f"\n== 3. Candidate coverages against 8A (two classes, observed x{f8a:.4f}), 8D-R (three classes, observed "
          f"x{f8d:.4f}) and the 18 Oct 8D (reading A, x{f18a:.4f})")
    cnt3 = {"Infantry": 3, "Lancer": 1, "Marksman": 10}
    cnt2 = {"Infantry": 3, "Marksman": 10}
    order3, order2 = ["Infantry", "Lancer", "Marksman"], ["Infantry", "Marksman"]
    order3b = ["Infantry", "Marksman", "Lancer"]
    models = []

    def add(name, c2, c3, stack="once"):
        models.append((name, outcomes(*c2, stack), outcomes(*c3, stack)))

    add("own-class roll only (rejected by 8A in round 2)", hit_cover_class(order2, "own"), hit_cover_class(order3, "own"))
    add("A  per-class rolls, order Inf-Lan-MM, cross-class (c_MM 0.75 / 0.875)", hit_cover_class(order2, "cross"),
        hit_cover_class(order3, "cross"))
    add("B  per-class rolls, Lancer after the Marksmen (c_MM 0.75 / 0.75)", hit_cover_class(order2, "cross"),
        hit_cover_class(order3b, "cross"))
    add("C1 per-troop rolls, MM covered by earlier troops only (c_MM 0.875 / 0.9375)",
        hit_cover_troops(order2, cnt2, "earlier"), hit_cover_troops(order3, cnt3, "earlier"))
    add("C2 per-troop rolls + one Marksman class roll (c_MM 0.9375 / 0.96875)",
        hit_cover_troops(order2, cnt2, "one_roll"), hit_cover_troops(order3, cnt3, "one_roll"))
    add("C3 per-troop rolls, ten Marksmen in sequence (c_MM 0.9875 / 0.9938)",
        hit_cover_troops(order2, cnt2, "seq"), hit_cover_troops(order3, cnt3, "seq"))
    add("D  per-class cross-class, curses stack multiplicatively (x1.69 for two)", hit_cover_class(order2, "cross"),
        hit_cover_class(order3, "cross"), "mult")
    add("E  per-class cross-class, curses stack additively (x1.60 for two)", hit_cover_class(order2, "cross"),
        hit_cover_class(order3, "cross"), "add")
    full2 = [(1.0, {"Infantry": 1 + X, "Marksman": 1 + X})]
    full3 = [(1.0, {"Infantry": 1 + X, "Lancer": 1 + X, "Marksman": 1 + X})]
    models.append(("F  full coverage (every hit cursed, c = 1)", full2, full3))

    side = math.sqrt(14 / 13)
    zres = {}
    for u_name in ("none (premise)", "hand Infantry anchor, linear", "engine direct (branch sqrt)",
                   "extreme, K = Infantry's"):
        if u_name not in U:
            continue
        u = U[u_name]
        print(f"\n  -- Lancer u = {u:.4f} ({u_name}); z = (observed - predicted) / sqrt(roll sd^2 + rounding sd^2); "
              f"last column = 8D-R prediction x the engine's side-size term {side:.4f}")
        print(f"     {'model':76s} {'8A pred':>8s} {'z':>6s} | {'8D-R pred':>9s} {'z':>6s} | {'18Oct(A)':>8s} {'z':>6s} "
              f"| {'x side':>7s} {'z':>6s}")
        for name, o2, o3 in models:
            p2, s2 = predict(o2, sh0, 0.0, a8["turns"])
            z2, _ = zscore(f8a, p2, s2, T0, a8["turns"])
            p3, s3 = predict(o3, sh0, u, d8["turns"])
            z3, _ = zscore(f8d, p3, s3, T0, d8["turns"])
            p3b, s3b = predict(o3, sh0, u, OCT18["turns"])
            z3b, _ = zscore(f18a, p3b, s3b, refs18["A"][0], OCT18["turns"])
            z3s, _ = zscore(f8d, p3 * side, s3 * side, T0, d8["turns"])
            z3bs, _ = zscore(f18a, p3b * side, s3b * side, refs18["A"][0], OCT18["turns"])
            print(f"     {name:76s} {p2:8.4f} {z2:+6.1f} | {p3:9.4f} {z3:+6.1f} | {p3b:8.4f} {z3b:+6.1f} | "
                  f"{p3 * side:7.4f} {z3s:+6.1f}")
            zres[(u_name, name)] = (z2, z3, z3b, z3s, z3bs)
    print("\n  Mean coverage each class-roll structure gives (mean damage-taken factor = 1 + 0.3 c):")
    for name, o2, o3 in models:
        if name.startswith(("D", "E", "F")):
            continue
        print(f"    {name[:66]:66s} 2 classes: Inf {mean_cov(o2, 'Infantry'):.4f} MM {mean_cov(o2, 'Marksman'):.4f}"
              f" | 3 classes: Inf {mean_cov(o3, 'Infantry'):.4f} Lan {mean_cov(o3, 'Lancer'):.4f} "
              f"MM {mean_cov(o3, 'Marksman'):.4f}")

    # --------------------------------------------------------- 3a. what the data themselves ask for
    print("\n== 3a. What coverage / Lancer share the observations ask for (the Infantry at their own 0.5)")
    f_i = 1 + X * 0.5
    c8a = ((f8a - wI * f_i) / (wM + wB) - 1) / X
    sd_c8a = math.sqrt(0.75 * 0.25 / 186)
    print(f"  8A: the Marksmen's mean coverage must be {c8a:.4f} (model 0.75; binomial sd of a coverage mean at 0.75 "
          f"over 186 turns {sd_c8a:.4f}, i.e. {(c8a - 0.75) / sd_c8a:+.1f} sd)")
    for u_name in ("none (premise)", "hand Infantry anchor, linear", "engine direct (branch sqrt)"):
        if u_name not in U:
            continue
        u = U[u_name]
        w_l = u * (wI + wM)
        for nm, fobs, t in (("8D-R", f8d, d8["turns"]), ("18 Oct 8D (reading A)", f18a, OCT18["turns"])):
            for fl_name, fl in (("Lancer covered 0.75", 1 + X * 0.75), ("Lancer fully covered", 1 + X)):
                cm = ((fobs - wI * f_i - w_l * fl) / (wM + wB) - 1) / X
                note = "ABOVE 1.0: more than every hit cursed" if cm > 1 else "within 0..1"
                print(f"  {nm}, u = {u:.4f} ({u_name}), {fl_name}: the Marksmen's coverage must be {cm:.4f} ({note}); "
                      f"against the model's 0.875: {(cm - 0.875) / math.sqrt(0.875 * 0.125 / t):+.1f} sd")
    print("  Lancer size u that would reach the observation exactly:")
    for nm, fobs in (("8D-R", f8d), ("18 Oct 8D (A)", f18a)):
        for cname, cm, fl, fi in (("reading A, c_MM 0.875, Lancer 0.75", 0.875, 1 + X * 0.75, f_i),
                                  ("full coverage, c = 1", 1.0, 1 + X, 1 + X)):
            u_need = (fobs - wI * fi - (wM + wB) * (1 + X * cm)) / ((wI + wM) * fl)
            print(f"    {nm}, {cname}: u = {u_need:.4f} (Lancer share of the normal hits {u_need / (1 + u_need):.4f})")
    print(f"  full coverage of every class with NO Lancer gives x1.300; the 8D-R clock x{f8d:.4f} (rounding range "
          f"{(T0 - 0.5) / (d8['turns'] + 0.5):.4f}..{(T0 + 0.5) / (d8['turns'] - 0.5):.4f}) and the 18 Oct 8D "
          f"x{f18a:.4f} (reading A) lie above it before any Lancer is removed")

    # --------------------------------------------------------------- the burst-over-normal share (turn-free)
    print("\n== 3c. Burst share of the wipe (turn-free): what it says about the Lancer (reading A, Monte Carlo of "
          "the rolls)")
    rng = random.Random(20261019)

    def sim_share(u: float, turns: int, three: bool, reps: int = 2000) -> tuple[float, float]:
        vals = []
        for _ in range(reps):
            nrm = brs = 0.0
            for t in range(1, turns + 1):
                ri = rng.random() < P
                rl = (rng.random() < P) if three else False
                rm = rng.random() < P
                fi = 1 + X * ri
                fl = 1 + X * (ri or rl)
                fm = 1 + X * (ri or rl or rm)
                nrm += wI * fi + wM * fm + (u * (wI + wM) * fl if three else 0.0)
                if t % 3 == 0:
                    brs += 3 * wB * fm
            vals.append(brs / (nrm + brs))
        return statistics.fmean(vals), statistics.pstdev(vals)
    obs_sh = shd["burst"]
    pts = []
    for u in (0.0, 0.01, 0.02, 0.04, 0.06):
        m, sd = sim_share(u, d8["turns"], True)
        pts.append((u, m, sd))
        print(f"    8D-R, u = {u:.2f}: predicted burst share {m:.5f} (sd {sd:.5f}); observed {obs_sh:.5f}")
    slope = (pts[-1][1] - pts[0][1]) / (pts[-1][0] - pts[0][0])
    u_hat = pts[0][0] + (obs_sh - pts[0][1]) / slope
    sd_u = pts[2][2] / abs(slope)
    print(f"    linear inversion: u = {u_hat:.4f} +- {sd_u:.4f} (1 sd, roll noise only).  The estimate does not use "
          "the turn count and a common coverage level cancels, but it moves with the Infantry's coverage")
    m8a, sd8a = sim_share(0.0, a8["turns"], False)
    print(f"    8A check (no Lancer): predicted {m8a:.5f} (sd {sd8a:.5f}); observed {sh8['burst']:.5f} "
          f"({(sh8['burst'] - m8a) / sd8a:+.1f} sd)")

    # ---------------------------------------------------------------- engine with Mia
    if eng is not None:
        print("\n== 3d. Lab engine with Mia (CRN seeds 0-29; ratios against the engine's own S0 of the same pooling)")
        base_t, base_c, _ = eng.run(s0_row, 0)
        base_sq_t, base_sq_c, _ = eng.run(_no_lancer(d8_row), 0, pooling_branch="sqrt")
        runs = (("8A, cross-class (default)", _mia(a8_row), {}, "8A", (base_t, base_c)),
                ("8A, own-class branch", _mia(a8_row), {"curse_coverage": "own_class"}, "8A", (base_t, base_c)),
                ("8D-R, cross-class, default pooling C", _mia(d8_row), {}, "8D", (base_t, base_c)),
                ("8D-R, cross-class, pooling sqrt (no side-size term)", _mia(d8_row), {"pooling_branch": "sqrt"}, "8D",
                 (base_sq_t, base_sq_c)),
                ("8D-R without the Lancer, cross-class", _mia(_no_lancer(d8_row)), {}, "8A", (base_t, base_c)),
                ("18 Oct 8D (+10 points Lethality), default pooling C", _mia(_buff(d8_row)), {}, "18",
                 (base_t, base_c)))
        obs = {"8A": f8a, "8D": f8d, "18": f18a}
        for name, row, kw, key, (bt, bc_) in runs:
            tm, tsd, cm, _csd = seeds_mean(eng, row, 30, **kw)
            ratio = bt / tm
            sd_e = ratio * tsd / tm
            z = (obs[key] - ratio) / math.sqrt(sd_e ** 2 + (obs[key] * 0.0028 / 1.33) ** 2)
            tag = "  [observed = the 18 Oct clock over the reference rescaled by the buff, reading A]" if key == "18" else ""
            print(f"    {name:58s} clock x{ratio:.4f} (seed sd {sd_e:.4f}), burst credit x{cm / bc_:.4f}; observed "
                  f"x{obs[key]:.4f} ({z:+.1f} sd incl. rounding){tag}")

    # ------------------------------------------------------------------------------------------ 4. verdict
    print("\n== 4. Which models survive BOTH 8A and the three-class battles (|z| <= 3 on 8A, 8D-R and the 18 Oct 8D, at "
          "least one of the hand / engine Lancer sizes u = 0.0102, 0.0172)")
    for name, _o2, _o3 in models:
        rows = [zres[(un, name)] for un in ("hand Infantry anchor, linear", "engine direct (branch sqrt)")
                if (un, name) in zres]
        if not rows:
            continue
        plain = any(abs(r[0]) <= 3 and abs(r[1]) <= 3 and abs(r[2]) <= 3 for r in rows)
        sided = any(abs(r[0]) <= 3 and abs(r[3]) <= 3 and abs(r[4]) <= 3 for r in rows)
        worst = min(rows, key=lambda r: max(abs(r[0]), abs(r[1]), abs(r[2])))
        sw = min(rows, key=lambda r: max(abs(r[0]), abs(r[3]), abs(r[4])))
        print(f"    {name:78s} as it stands: {'SURVIVES' if plain else 'REJECTED':8s} (best z: 8A {worst[0]:+.1f}, "
              f"8D-R {worst[1]:+.1f}, 18 Oct {worst[2]:+.1f});  with the engine's side-size term: "
              f"{'SURVIVES' if sided else 'REJECTED':8s} (best z: 8A {sw[0]:+.1f}, 8D-R {sw[3]:+.1f}, 18 Oct {sw[4]:+.1f})")

    # ------------------------------------------------------------------------ 5. the Infantry's share
    print("\n== 5. What the Infantry's own 1.9 percent does to the turn factor (c_Inf = 0.5 against the Marksmen's c)")
    for cm in (0.75, 0.875, 0.9375):
        f_all = 1 + X * cm
        d = wI * (f_all - (1 + X * 0.5))
        print(f"    c_MM {cm}: if the Infantry were covered like the Marksmen F would be x{f_all:.4f}; at their own 0.5 "
              f"x{f_all - d:.4f} (F lower by {d:.4f} = {d / f_all * 100:.2f} percent = {T0 / (f_all - d) - T0 / f_all:.2f} "
              f"turns at the S0 clock divided by F)")
    print(f"    Infantry kills observed: S0 {s0['inf_kills']}, 8A {a8['inf_kills']}, 8D-R {d8['inf_kills']}, 18 Oct "
          f"{OCT18['inf_kills']} (Poisson sd about 5).  Expected if only their own roll covers them (reading A):")
    for nm, fm, kills in (("8A", 1.225, a8["inf_kills"]), ("8D-R", 1.2625, d8["inf_kills"])):
        tot = wI * 1.15 + (wM + wB) * fm
        print(f"      {nm}: {1750 * wI * 1.15 / tot:.1f} expected, {kills} observed (S0: {s0['inf_kills']})")
    print("\nDone.")


if __name__ == "__main__":
    main()
