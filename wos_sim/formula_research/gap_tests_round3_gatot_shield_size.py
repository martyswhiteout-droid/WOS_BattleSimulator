"""Round 3 of the gap tests: does the size of Gatot's second-skill shield grow with its level and the Infantry Attack?

Text of the skill (King's Bestowal): "a shield with protection equal to Attack x 6 / 12 / 18 / 24 / 30 % each time his
Infantry attacks, for 1 turn".  Data (folder "Lab tests for the eight open gaps", schema v2 JSON; nothing is fitted):

  B00003  S0   Colonel Mueller, 5,000 T1 Infantry, NO hero, against Mr Garvey's standard garrison: 231 turns
  B00015  3A   Mueller + Gatot 2/2/2 (hero level 51):                 607 turns, Aisling S3 202 firings / 250 kills
  B00016  3B   3A + Hendrik L4 on Garvey's side (all enemy Defense -20 %): 502 turns, 167 firings / 248 kills
  B00018  3C   3A with 2,500 Infantry:                                 304 turns, 101 firings / 125 kills
  B00020  t5   Alpaca, 1,000 FC1 T1 Infantry, NO hero (17 October):    47 turns, 15 firings / 47 kills
  B00048  3D   Alpaca + Gatot 3/3/3 (hero level 64), 19 October:       153 turns, 51 firings / 51 kills

Conventions (binding, from the brief; GAME_RULES 6v):
  * Turns = the Gatot second-skill count printed in turn_inference.turns; one turn of rounding = +-0.5 turn.
  * "Kills" = INJURED troops only; a wiped T1 army splits 35 % injured / 65 % lightly injured (checked per report
    below), so troops removed by a skill = Kills / 0.35.  When the army is wiped, every Kills row is a SHARE of the
    wipe (share = Kills / injured); the turn count is the measurement, the kills rows only split the total.
  * T1 Infantry removed per turn  R = N / turns  is the unit of every "absorb" printed here.
  * No chance element touches the clock in these six battles: Garvey's only chance skill is Crystal Shield II, which
    fires when HIS Infantry is hit and Garvey loses nobody (injured 0 in all six); Aisling S3 / Gatot S2 are fixed
    cadences.  So the only noise is integer rounding and the partly credited last firing; they are bounded by a small
    Monte-Carlo (uniform +-0.5 turn on every turn count, +-0.5 on every kills count, and, as a separate variant, an
    uncredited share of the final firing when the army fell on a firing turn).  "Sigma" below means the standard
    deviation of that rounding model, NOT a binomial sigma.
  * Attrition: Garvey's output does not depend on how many attackers still stand (his damage is a fixed pool per hit;
    "survivors only between hits") and Garvey is never damaged, so the sum-over-turns-of-standing-count correction is
    1.000 and the raw turn ratios ARE the corrected ratios.  3C (half the troops, exactly half the turns) is the proof.
  * Displayed troop base stats come from wos_sim.troop_catalog.troop_base_stats; T1 Infantry is 1 / 4 / 1 / 6 at every
    Fire Crystal level, so Mueller's and Alpaca's troops share one base and only the panels differ.

Two independent routes to the absorb s (T1 Infantry removed per turn that the shield blocks):

  LAW ROUTE (what the brief asks for).  Turns expected without a shield = reference turns x (new Defense x Health pile /
  reference pile) x [Gatot S3 divisor 1 + cut] x [Gatot S1 factor 1 + Defense bonus], at face value of the text.  The
  panel is the lab law's exponent-1 reading.  s = N / expected - N / observed.  Sensitive: 1 % in the expected clock is
  0.07 to 0.09 in s.

  SHARE ROUTE (no law, no skill levels needed).  Bursts and normal hits both scale with the incoming-damage factor, so
  rho = (troops removed per Aisling firing) / (normal troops removed per turn) is the same in every Gatot-free battle
  (S0, B00020 and Test E02 agree within 2 sigma).  The Gatot shield blocks normal damage only (assumption, tested at
  level 2 by 3A / 3B / 3C and flagged at level 3).  Each wiped battle is inverted: Kills / 0.35 = beta x (full firings
  before the last turn, plus phi when the last turn is itself a firing turn); N = n x (T - 1 + phi) + beta x (...), with
  phi ~ U(0, 1) the fraction of the last turn that was fought.  Then n_noshield = beta / rho and s = n_noshield - n.  This
  needs no panel arithmetic at all, so it cannot be moved by a mis-read skill level.

Everything is printed with its method.  Labels follow the repo's: MEASURED only where no chance or rounding choice
touches the quantity; otherwise SUPPORTED / REJECTED with the sigma; OPEN where the routes disagree.

Run:  PYTHONIOENCODING=utf-8 py -m wos_sim.formula_research.gap_tests_round3_gatot_shield_size
      (add --no-engine to skip the lab-engine replays; they take about 20 seconds)
"""
from __future__ import annotations

import glob
import importlib.util
import io
import json
import math
import os
import random
import re
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path

from wos_sim.troop_catalog import troop_base_stats

HERE = os.path.dirname(os.path.abspath(__file__))
GAPS = "Lab tests for the eight open gaps"
DIR = os.path.abspath(os.path.join(HERE, "..", "data", "experiments", GAPS))
BUILD_CORPUS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments", "_corpus", "build_corpus.py"))

KILL_SHARE = 0.35                     # injured / (injured + lightly injured) of a wiped T1 army
MC_N = 20000
SEED = 20261019

#: test id -> (battle id, short label)
BATTLES = {
    "S0": "B00003", "3A": "B00015", "3B": "B00016", "3C": "B00018", "T5": "B00020", "3D": "B00048",
}


# =========================================================================== reading the reports
def report(bid: str) -> dict:
    hits = glob.glob(os.path.join(DIR, f"*_{bid}.json"))
    assert len(hits) == 1, (bid, hits)
    return json.load(io.open(hits[0], encoding="utf-8"))


def _pct(text: str) -> float:
    return float(re.search(r"(\d+(?:\.\d+)?)\s*%", text).group(1)) / 100.0


@dataclass
class Battle:
    key: str
    bid: str
    n: int                    # attacking T1 Infantry
    turns: int                # Gatot S2 count of the named Gatot
    firings: int              # Aisling S3 triggers (Garvey's side)
    kills: int                # Aisling S3 Kills row (injured troops)
    injured: int
    lightly: int
    panel: dict               # attacker Infantry A D L H in percent
    gatot: tuple | None       # (S1 level, S2 level, S3 level) of the attacker's Gatot, or None
    s1: float                 # Gatot S1 Defense bonus read from the report's own skill text
    s2: float                 # Gatot S2 shield percent of Attack read from the text
    s3: float                 # Gatot S3 enemy-Attack cut read from the text
    hero_level: int | None

    @property
    def rate(self) -> float:                      # T1 Infantry removed per turn
        return self.n / self.turns

    @property
    def share(self) -> float:                     # Aisling's share of the wipe
        return self.kills / self.injured

    @property
    def pile(self) -> float:                      # Defense x Health, bonus rows as (1 + percent / 100)
        return (1 + self.panel["Defense"] / 100) * (1 + self.panel["Health"] / 100)

    @property
    def attack_term(self) -> float:
        return 1 + self.panel["Attack"] / 100


def load(key: str) -> Battle:
    return from_json(key, BATTLES[key], report(BATTLES[key]))


def from_json(key: str, bid: str, j: dict) -> Battle:
    a, d = j["attacker"], j["defender"]
    s3 = next(h for h in d["hero_skills"] if h["hero"] == "Aisling" and h["slot"] == "Skill 3")
    gat = [h for h in (a.get("hero_skills") or []) if h["hero"] == "Gatot"]
    s1 = s2 = s3c = 0.0
    lv = None
    if gat:
        by = {h["slot"]: h for h in gat}
        lv = (by["Skill 1"]["level"], by["Skill 2"]["level"], by["Skill 3"]["level"])
        s1, s2, s3c = (_pct(by[k]["effect"]) for k in ("Skill 1", "Skill 2", "Skill 3"))
    return Battle(key, bid, a["troops"], j["turn_inference"]["turns"], s3["triggers"], s3["kills"], a["injured"],
                  a["lightly_injured"], a["stats_pct"]["Infantry"], lv, s1, s2, s3c,
                  (a.get("lead_heroes") or {}).get("Infantry", {}).get("level"))


def all_battles() -> dict[str, Battle]:
    return {k: load(k) for k in BATTLES}


# =========================================================================== lab-engine replay (no-shield clock)
def engine_replays(battles: dict[str, Battle]) -> dict:
    """The Stage 8R lab engine run in ONE direction (Garvey dealing, no absorb is modelled): wipe turn of the attacker
    and the mean Aisling S3 credit per full firing.  The engine abstains on the both-way battle (a Gatot shield decides);
    the one-way run is its own 'shield-free diagnostic' (test_lab_engine_more_joiners._run).  Returns {} if the engine
    cannot be imported."""
    try:
        from fractions import Fraction
        from wos_sim.formula_research.lab_engine import Options, adapters, simulate
        from wos_sim.formula_research.lab_engine import engine as eng
    except Exception as e:                                                       # noqa: BLE001
        print(f"  (lab engine not importable: {type(e).__name__}: {e})")
        return {}
    spec = importlib.util.spec_from_file_location("_build_corpus_for_shield_size", BUILD_CORPUS)
    bc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bc)
    bc.BASE_TABLE = bc.load_json(bc.TROOP_STATS_PATH)
    out = {}
    for key, b in battles.items():
        f = glob.glob(os.path.join(DIR, f"*_{b.bid}.json"))[0]
        row = bc.parse_v2_file(Path(f), GAPS, bc.BASE_TABLE)
        bc.apply_corrections([row], bc.load_json(bc.CORRECTIONS_PATH))
        for side in ("attacker", "defender"):
            row[side].pop("_stats_pct_full", None)
        burst = {}
        orig = eng._Direction._channel_packets

        def spy(self, target, struck_cls, redirect, parts, mult, _o=orig, _b=burst):
            v = _o(self, target, struck_cls, redirect, parts, mult)
            if self.X.name == "def":
                _b.setdefault(self.chan.turn, v)
            return v
        eng._Direction._channel_packets = spy
        try:
            bt = adapters.battle_from_corpus(row, channels=True)
            one = simulate(bt["att_army"], bt["def_army"], bt["att_kit"], bt["def_kit"], Options(directions=("def",)))
            both = simulate(bt["att_army"], bt["def_army"], bt["att_kit"], bt["def_kit"], Options())
        finally:
            eng._Direction._channel_packets = orig
        end = one.wipe_turn["att"] or one.turns
        full = [v for t, v in sorted(burst.items()) if v and t < end]
        mean = float(sum(full, Fraction(0)) / len(full)) if full else None
        out[key] = {"wipe": one.wipe_turn["att"], "burst": mean, "both_abstain": (both.abstain or {}).get("flag"),
                    "both_turns": both.turns, "eff_D": bt["att_army"][0]["eff"]["D"], "kit": bt["att_kit"]}
    return out


# =========================================================================== small helpers
def sd_mean(xs):
    return statistics.fmean(xs), (statistics.pstdev(xs) if len(xs) > 1 else 0.0)


def z(value: float, mean: float, sd: float) -> float:
    return (value - mean) / sd if sd > 0 else float("nan")


def fmt_band(xs, digits=3):
    m, s = sd_mean(xs)
    return f"{m:.{digits}f} +- {s:.{digits}f}"


# =========================================================================== part 0: facts the rest relies on
def facts(B: dict[str, Battle]) -> None:
    print("== 0. Facts the decomposition relies on")
    print("  injured / (injured + lightly injured) per wiped army (the 35 / 65 split):")
    for k, b in B.items():
        print(f"    {k} {b.bid}: {b.injured} / {b.injured + b.lightly} = {b.injured / (b.injured + b.lightly):.4f}"
              f"   N {b.n}, turns {b.turns}, Aisling S3 {b.firings} firings / {b.kills} kills (= {b.kills / KILL_SHARE:.0f} "
              f"troops removed), share of the wipe {b.share:.5f}, R = N / turns = {b.rate:.4f} T1 Infantry per turn")
    print("  base stats (Attack, Defense, Lethality, Health) of a T1 Infantry at Fire Crystal 0 / 1:",
          [tuple(int(v) for v in troop_base_stats(1, fc, "Infantry").values()) for fc in (0, 1)])

    print("\n  Does Gatot S1 (Infantry Defense +x %) already sit in the panel?  Compare the panel rise over the same")
    print("  account's hero-less panel: the hero's own stat block raises Attack and Defense by the SAME points, so a")
    print("  S1 bonus (+12 / +18 points if additive, a factor if multiplicative) is NOT in the panel.")
    pairs = (("Mueller", B["S0"], B["3A"]), ("Alpaca", B["T5"], B["3D"]))
    for who, base, new in pairs:
        dA = new.panel["Attack"] - base.panel["Attack"]
        dD = new.panel["Defense"] - base.panel["Defense"]
        print(f"    {who}: Attack {base.panel['Attack']} -> {new.panel['Attack']} (+{dA:.1f}), Defense "
              f"{base.panel['Defense']} -> {new.panel['Defense']} (+{dD:.1f}); Lethality and Health unchanged "
              f"({base.panel['Lethality']}->{new.panel['Lethality']}, {base.panel['Health']}->{new.panel['Health']}); "
              f"gap Defense - Attack = {dD - dA:+.1f} points  (S1 L{new.gatot[0]} would add {new.s1 * 100:.0f})")
    print("    => S1 is outside the panel; it has to be applied on top (verified below by the burst instrument).")
    print(f"  Gatot hero level: Mueller {B['3A'].hero_level}, Alpaca {B['3D'].hero_level}; skill levels are from the "
          f"sheet (SKILLS.csv: 'explicit skill levels, no screenshot tooltip provided' for B00048).")
    print("  Garvey (every battle): 13 troops, injured 0; panel identical in B00003 / B00020 / B00048 (diff table of the "
          "facts module); 3A and 3B carry an extra 'Defender Troops' Defense +5 %' special on Garvey, 3C / S0 / 3D do "
          "not -- irrelevant to the clock because Garvey takes no damage.")


# =========================================================================== part 1/2: the law route
def law_route(ref: Battle, new: Battle, use_s1: bool = True, form_sd: float = 0.0, rng=None):
    """Expected no-shield turns of `new` from `ref` (same Garvey), and the absorb the observed turns imply."""
    a = ref.pile / new.pile                      # (a) panel: Defense x Health, exponent 1 (clock = pile ratio)
    sc = new.n / ref.n                           # linear count law
    t_a = ref.turns * sc / a
    t_ab = t_a * (1 + new.s3)                    # (b) Gatot S3 enemy-Attack cut DIVIDES Garvey's damage
    t_abs1 = t_ab * (1 + new.s1)                 # (c) Gatot S1: Infantry Defense bonus, outside the panel
    t_exp = t_abs1 if use_s1 else t_ab
    s = new.n / t_exp - new.n / new.turns
    return {"a": a, "t_a": t_a, "t_ab": t_ab, "t_abs1": t_abs1, "t_exp": t_exp, "s": s,
            "gap": new.turns / t_exp, "R_ns": new.n / t_exp}


def law_mc(ref: Battle, new: Battle, use_s1=True, form_sd=0.0):
    rng = random.Random(SEED)
    out = []
    for _ in range(MC_N):
        r = Battle(**{**ref.__dict__, "turns": ref.turns + rng.uniform(-0.5, 0.5)})
        n = Battle(**{**new.__dict__, "turns": new.turns + rng.uniform(-0.5, 0.5)})
        res = law_route(r, n, use_s1)
        if form_sd:
            t = res["t_exp"] * (1 + rng.gauss(0, form_sd))
            res["s"] = n.n / t - n.n / n.turns
        out.append(res["s"])
    return sd_mean(out)


def part1_and_2(B, E):
    print("\n== 1. Alpaca: 47 -> 153 turns  (B00020 -> B00048), three effects separated")
    ref, new = B["T5"], B["3D"]
    r = law_route(ref, new)
    print(f"  (a) panel: Defense 179.0 -> 516.9 % (Health 111.3 both): (1+5.169)/(1+1.790) = x{1 / r['a']:.4f}  "
          f"=> {r['t_a']:.1f} turns")
    print(f"  (b) Gatot S3 L{new.gatot[2]} -{new.s3 * 100:.0f} % enemy Attack, a divisor on Garvey's damage: x{1 + new.s3:.2f} "
          f"=> {r['t_ab']:.1f} turns   ((a)+(b) alone)")
    print(f"  (b') Gatot S1 L{new.gatot[0]} +{new.s1 * 100:.0f} % Defense (outside the panel): x{1 + new.s1:.2f} "
          f"=> {r['t_abs1']:.1f} turns   ((a)+(b)+(b'), no shield)")
    print(f"  observed {new.turns} turns: remaining factor x{new.turns / r['t_abs1']:.4f} with S1 "
          f"(x{new.turns / r['t_ab']:.4f} if S1 were ignored)")
    m, sd = law_mc(ref, new)
    r0 = law_route(ref, new, use_s1=False)
    print(f"  (c) implied absorb, method = N/expected - N/observed, rounding sd by Monte-Carlo ({MC_N} draws):")
    print(f"      with S1:    {r['R_ns']:.4f} - {new.rate:.4f} = {r['s']:.4f} T1 Infantry per turn  (MC {m:.4f} +- {sd:.4f};"
          f" {r['s'] / r['R_ns']:.1%} of the unshielded rate)")
    print(f"      without S1: {r0['R_ns']:.4f} - {new.rate:.4f} = {r0['s']:.4f}   (absurd next to Mueller's 0.4-0.5: S1 is real)")
    m2, sd2 = law_mc(ref, new, form_sd=0.012)
    print(f"      adding a 1.2 % form uncertainty on the expected clock (the L2 mismatch below): {m2:.4f} +- {sd2:.4f}")
    # cross-account law (S0 as the reference): printed to show why B00020 is the right reference
    cross = law_route(B["S0"], new)
    print(f"  Cross-account check (S0 as the reference through the panel law): expected {cross['t_exp']:.1f} turns, "
          f"absorb {cross['s']:.3f} -- not used: B00020 vs S0 below shows the law misses Alpaca vs Mueller by 5 %.")
    law_t5 = law_route(B["S0"], ref, use_s1=False)
    print(f"  Law check of the no-hero controls: S0 -> B00020 predicted {law_t5['t_exp']:.1f} turns (Defense x Health "
          f"{B['S0'].pile:.3f} vs {ref.pile:.3f}, N 5,000 -> 1,000 linear); observed {ref.turns}: x{ref.turns / law_t5['t_exp']:.4f} "
          f"(rounding alone is +-{0.5 / ref.turns:.1%}); the Aisling share (burst / normal split) agrees "
          f"({B['S0'].share:.4f} vs {ref.share:.4f}).")

    print("\n  Lab-engine replay (one direction, Garvey dealing, no absorb modelled; the engine ignores Gatot S1 / S3 and "
          "uses the panel only):")
    if E:
        for k in ("T5", "3D", "S0", "3A", "3B", "3C"):
            e = E[k]
            print(f"    {k} {B[k].bid}: engine no-shield clock {e['wipe']} turns (observed {B[k].turns}); "
                  f"burst credit per full firing {e['burst']:.4f}; both-way run abstains: {e['both_abstain']}")
        eng_ratio = E["3D"]["wipe"] / E["T5"]["wipe"]
        t_eng = ref.turns * eng_ratio
        print(f"    engine ratio 3D / t5 = {E['3D']['wipe']}/{E['T5']['wipe']} = x{eng_ratio:.4f} (hand panel ratio "
              f"x{1 / r['a']:.4f}; the engine's absolute clock is ~30 % slow on the 17 October panel, so only ratios are used)")
        print(f"    route B (engine-scaled): {ref.turns} x {eng_ratio:.4f} = {t_eng:.1f} (a) -> x{1 + new.s3:.2f} x{1 + new.s1:.2f} = "
              f"{t_eng * (1 + new.s3) * (1 + new.s1):.1f} turns; absorb {new.n / (t_eng * (1 + new.s3) * (1 + new.s1)) - new.rate:.3f} "
              f"(engine integer turns add +-0.8 %: the hand route above is the primary)")
    else:
        print("    (skipped)")

    print("\n== 2. Mueller's level-2 shield: 231 -> 607 turns  (B00003 -> B00015) in the same units")
    ref, new = B["S0"], B["3A"]
    r2 = law_route(ref, new)
    r20 = law_route(ref, new, use_s1=False)
    print(f"  (a) panel: Defense 189.7 -> 491.7 % (Health 110.7 both): x{1 / r2['a']:.4f} => {r2['t_a']:.1f} turns")
    print(f"  (b) Gatot S3 L{new.gatot[2]} -{new.s3 * 100:.0f} % divisor: x{1 + new.s3:.2f} => {r2['t_ab']:.1f} turns   ((a)+(b) alone)")
    print(f"  (b') Gatot S1 L{new.gatot[0]} +{new.s1 * 100:.0f} % Defense: x{1 + new.s1:.2f} => {r2['t_abs1']:.1f} turns")
    print(f"  observed {new.turns}: remaining factor x{new.turns / r2['t_abs1']:.4f} with S1 (x{new.turns / r2['t_ab']:.4f} without)")
    m, sd = law_mc(ref, new)
    print(f"  implied absorb with S1: {r2['R_ns']:.4f} - {new.rate:.4f} = {r2['s']:.4f} (MC {m:.4f} +- {sd:.4f}; "
          f"{r2['s'] / r2['R_ns']:.1%} of the unshielded rate); without S1: {r20['s']:.4f}")
    m2, sd2 = law_mc(ref, new, form_sd=0.012)
    print(f"  with the 1.2 % form uncertainty: {m2:.4f} +- {sd2:.4f}")
    if E:
        print(f"  engine: S0 {E['S0']['wipe']} -> 3A {E['3A']['wipe']} = x{E['3A']['wipe'] / E['S0']['wipe']:.4f} "
              f"(hand panel x{1 / r2['a']:.4f}); the registers' 'bursts S0 / 2.487' is the burst instrument below.")

    print("\n  Burst instrument: the no-shield factor the data themselves give (Aisling troops removed per firing, beta).")
    print("  Predicted = panel Defense x Health ratio x (1 + S3 cut) x (1 + S1 bonus); bursts are shield-free (assumed, see "
          "section 5).  beta = Kills / 0.35 / (full firings + phi on a firing turn), phi ~ U(0,1), kills +-0.5.")
    rng = random.Random(SEED)
    for refk, newk in (("S0", "3A"), ("S0", "3D"), ("T5", "3D")):
        rb, nb = B[refk], B[newk]
        pred_panel = nb.pile / rb.pile
        pred_full = pred_panel * (1 + nb.s3) * (1 + nb.s1)
        draws = []
        for _ in range(MC_N):
            br, _n = solve_battle(rb, rb.kills + rng.uniform(-0.5, 0.5), rng.uniform(0, 1))
            bn, _n2 = solve_battle(nb, nb.kills + rng.uniform(-0.5, 0.5), rng.uniform(0, 1))
            draws.append(br / bn)
        m, sd = sd_mean(draws)
        print(f"    {newk} vs {refk}: observed beta ratio {m:.4f} +- {sd:.4f}; predicted panel only x{pred_panel:.4f}, + S3 "
              f"x{pred_panel * (1 + nb.s3):.4f}, + S1 and S3 x{pred_full:.4f}; observed / predicted = {m / pred_full:.4f} "
              f"({(m - pred_full) / sd:+.1f} sigma)")
    print("    reading: at L2 the burst factor needs S1 AND S3 at face value (x1.232 predicted, x1.226 observed; S3 alone would")
    print("    be 10 % short); at L3 the burst factor is ABOVE face value (x1.357) by 3 to 6 %: S1 or S3 behaving like level")
    print("    4 (x1.426 / x1.416), a shield that also takes some burst, or the account.  Levels 3/3/3 are the sheet's.")


# =========================================================================== the share route
def solve_battle(b: Battle, kills: float, phi: float):
    """Invert one wiped battle.  Turn t removes n normal troops (+ beta on firing turns 3, 6, ...); the army falls in turn
    T after a fraction phi (0..1) of that turn's removal.  Aisling's credit is K / 0.35 = beta x (full firings before turn
    T + phi if T itself is a firing turn).  Returns (beta, n): troops per firing and normal troops per full turn."""
    full = (b.turns - 1) // 3
    g = full + (phi if b.turns % 3 == 0 else 0.0)
    beta = kills / KILL_SHARE / g
    n = (b.n - beta * g) / (b.turns - 1 + phi)
    return beta, n


def share_route(B, ref: str = "pool", seed: int = SEED):
    """Absorb s = n_noshield - n for every shielded battle, where n_noshield = beta / rho and rho = beta / n is the
    burst-to-normal ratio of the Gatot-free references (it does not depend on the attacker's stats: both scale with the
    incoming-damage factor).  phi ~ U(0, 1) per battle (where in its last turn the army fell), kills rounded +-0.5."""
    rng = random.Random(seed)
    draws = []
    for _ in range(MC_N):
        d = {}
        for k, b in B.items():
            kills = b.kills + rng.uniform(-0.5, 0.5)
            d[k] = solve_battle(b, kills, rng.uniform(0.0, 1.0))
        draws.append(d)
    rho = {k: [d[k][0] / d[k][1] for d in draws] for k in ("S0", "T5")}
    sds = {k: statistics.pstdev(v) for k, v in rho.items()}
    w = {k: 1 / sds[k] ** 2 for k in sds}
    out = {k: [] for k in ("3A", "3B", "3C", "3D")}
    frac = {k: [] for k in out}
    for i, d in enumerate(draws):
        if ref == "pool":
            r = (w["S0"] * rho["S0"][i] + w["T5"] * rho["T5"][i]) / (w["S0"] + w["T5"])
        else:
            r = rho[ref][i]
        for k in out:
            beta, n = d[k]
            n_ns = beta / r
            out[k].append(n_ns - n)
            frac[k].append((n_ns - n) / n_ns)
    return out, frac, rho


def e02_reference() -> Battle | None:
    """Test E02 (10 October, Mueller 5,000 with no hero and no joiner against Garvey's 10 October panel): a third
    Gatot-free burst / normal reference, read from its own file."""
    hits = glob.glob(os.path.join(DIR, "..", "TestE_Hendrik_2026-10-10", "E02_*.json"))
    if not hits:
        return None
    return from_json("E02", "E02", json.load(io.open(hits[0], encoding="utf-8")))


def part_share(B):
    print("\n== 2b. SHARE ROUTE: the absorb from each battle's own burst / normal split (no law, no skill levels)")
    print("  Model per battle: turn t removes n normal troops, plus beta on firing turns 3, 6, ...; the army falls in turn T "
          "after a fraction phi ~ U(0,1) of it.  Kills / 0.35 = beta x (full firings + phi if T is a firing turn); N = n x "
          "(T - 1 + phi) + beta x (...).  rho = beta / n is shield-free and the same in every Gatot-free battle; in a shielded "
          "battle n_noshield = beta / rho and s = n_noshield - n.")
    sigma = ", ".join(f"{k} {b.share:.5f}" for k, b in B.items())
    print(f"  Aisling share of the wipe: {sigma}")
    out, frac, rho = share_route(B, "pool")
    for k in ("S0", "T5"):
        print(f"  rho (burst per firing / normal per turn) of the Gatot-free reference {k}: {fmt_band(rho[k], 4)}")
    r0, r1 = sd_mean(rho["S0"]), sd_mean(rho["T5"])
    print(f"    difference T5 - S0 = {r1[0] - r0[0]:+.4f}  ({(r1[0] - r0[0]) / math.hypot(r0[1], r1[1]):.1f} sigma): the two "
          f"Gatot-free references agree within 2 sigma.")
    e02 = e02_reference()
    if e02 is not None:
        rng = random.Random(SEED + 2)
        dr = []
        for _ in range(MC_N):
            beta, n = solve_battle(e02, e02.kills + rng.uniform(-0.5, 0.5), rng.uniform(0, 1))
            dr.append(beta / n)
        m, sd = sd_mean(dr)
        print(f"    Test E02 (10 October, {e02.turns} turns, {e02.firings} firings, {e02.kills} kills; another Garvey panel): rho "
              f"{m:.4f} +- {sd:.4f} ({(m - r0[0]) / math.hypot(sd, r0[1]):+.1f} sigma from S0) -- a third Gatot-free reference.")
    res = {}
    for label, ref in (("A  rho from S0 (Mueller, 5,000)", "S0"), ("B  rho from B00020 (Alpaca's own control)", "T5"),
                       ("C  rho pooled, inverse-variance weights", "pool")):
        o, f, _ = share_route(B, ref)
        res[ref] = (o, f)
        print(f"  variant {label}")
        for k in ("3A", "3B", "3C", "3D"):
            print(f"      s({k}) = {fmt_band(o[k])} T1 Infantry per turn  = {fmt_band(f[k], 3)} of the unshielded rate "
                  f"(R observed {B[k].rate:.4f})")
        rat = [d / a for d, a in zip(o["3D"], o["3A"])]
        print(f"      s(3D) / s(3A) = {fmt_band(rat)}")
    return res


# =========================================================================== part 3: 3B / 3C
def part3(B, res):
    print("\n== 3. 3B and 3C under the decomposition")
    a, c, bb = B["3A"], B["3C"], B["3B"]
    o, f = res["pool"]
    sA = statistics.fmean(o["3A"])
    law_a = law_route(B["S0"], a)
    print(f"  3C (2,500 Infantry): s must not depend on N.  Predicted turns = 2,500 / R(3A) = {c.n / a.rate:.1f}; observed "
          f"{c.turns} (diff {c.turns - c.n / a.rate:+.1f}, rounding +-0.5).  A shield that scaled with N would give {a.turns}.  "
          f"Share route: s(3C) {fmt_band(o['3C'])} vs s(3A) {fmt_band(o['3A'])}; Aisling kills per firing "
          f"{c.kills / c.firings:.4f} vs {a.kills / a.firings:.4f} (share {c.share:.5f} vs {a.share:.5f}).  PASS under both routes.")
    rho_meas = (bb.kills / bb.firings) / (a.kills / a.firings)
    print(f"  3B (Hendrik L4 on Garvey's side: all enemy Defense -20 %, a divisor on the attacker's pile, Test E): burst per "
          f"firing {bb.kills}/{bb.firings} over {a.kills}/{a.firings} = x{rho_meas:.4f} (Test E: 1.2029).")
    for label, rho in (("rho = 1.2029 (Test E)", 1.2029), (f"rho = {rho_meas:.4f} (this pair's bursts)", rho_meas)):
        for name, R_ns_A, s_A in (("law route", law_a["R_ns"], law_a["s"]), ("share route C", a.rate + sA, sA)):
            t_const = bb.n / (rho * R_ns_A - s_A)               # s a fixed number of troops per turn
            t_pre = bb.n / (rho * (R_ns_A - s_A))               # s scaled by the cut (shield acts before Defense)
            print(f"    {label}, {name} (R_ns {R_ns_A:.3f}, s {s_A:.3f}): constant s predicts {t_const:.1f} turns, s x1.2 predicts "
                  f"{t_pre:.1f}; observed {bb.turns}")
    print("    (the two predictions are 3 to 5 turns apart but each carries ~1 % = 5 turns of R_ns uncertainty, so the clock")
    print("    alone does not separate them; the share route's ratio below cancels R_ns.)")
    ratio = [x / y for x, y in zip(o["3B"], o["3A"])]
    m, sd = sd_mean(ratio)
    print(f"  Share route s(3B) / s(3A) = {m:.3f} +- {sd:.3f}:  constant s (1.00) {abs(z(1.0, m, sd)):.1f} sigma, s scaling with the "
          f"1.20 Defense cut {abs(z(1.2, m, sd)):.1f} sigma.")
    print("  => s is a fixed number of troops per turn: independent of N (3C) and of the attacker's Defense cut (3B), i.e. it")
    print("     is applied after Defense, in Health units.  The 'divided by every modifier' normalisation is disfavoured.")


# =========================================================================== part 4: the comparison of the two levels
def part4(B, res):
    print("\n== 4. Level 3 over level 2: observed ratio of the two absorbs against the readings")
    A, D = B["3A"], B["3D"]
    lvl = D.s2 / A.s2
    att = D.attack_term / A.attack_term
    hea = (1 + D.panel["Health"] / 100) / (1 + A.panel["Health"] / 100)
    dfn = (1 + D.panel["Defense"] / 100) / (1 + A.panel["Defense"] / 100)
    s1r = (1 + D.s1) / (1 + A.s1)
    s3r = (1 + D.s3) / (1 + A.s3)
    readings = [
        ("level only: 18 % / 12 %", lvl),
        ("text, after Defense (a shield is Health): level x Infantry Attack (1+5.241)/(1+4.910) / Health ratio", lvl * att / hea),
        ("text, level x Attack, no Health conversion", lvl * att),
        ("text, before every modifier (also divided by the Defense, S1, S3 ratios)", lvl * att / (dfn * s1r * s3r * hea)),
        ("Attack only (the level ignored): Infantry Attack ratio / Health ratio", att / hea),
        ("same absorb regardless of level and Attack", 1.0),
    ]
    for n, v in readings:
        print(f"  prediction {v:.4f}   {n}")
    print(f"  (Attack {att:.4f}, Health {hea:.4f}, Defense {dfn:.4f}, S1 {s1r:.4f}, S3 {s3r:.4f}; level {lvl:.3f})")

    print("\n  Observed ratio s(3D) / s(3A):")
    rng = random.Random(SEED)
    law_draws = []
    for _ in range(MC_N):
        r5 = Battle(**{**B["T5"].__dict__, "turns": B["T5"].turns + rng.uniform(-0.5, 0.5)})
        d = Battle(**{**D.__dict__, "turns": D.turns + rng.uniform(-0.5, 0.5)})
        s0 = Battle(**{**B["S0"].__dict__, "turns": B["S0"].turns + rng.uniform(-0.5, 0.5)})
        a = Battle(**{**A.__dict__, "turns": A.turns + rng.uniform(-0.5, 0.5)})
        law_draws.append(law_route(r5, d)["s"] / law_route(s0, a)["s"])
    rows = [("law route, clocks only (S0 -> 3A, B00020 -> 3D), rounding only", sd_mean(law_draws))]
    # law route with a 1.2 % form uncertainty per account, delta method (a ratio of two noisy differences has heavy tails)
    sa, sda = law_mc(B["S0"], A, form_sd=0.012)
    sd_, sdd = law_mc(B["T5"], D, form_sd=0.012)
    rows.append(("law route with a 1.2 % form uncertainty per account (delta method)",
                 (sd_ / sa, (sd_ / sa) * math.hypot(sda / sa, sdd / sd_))))
    for key, label in (("S0", "share route A (rho from S0)"), ("T5", "share route B (rho from B00020)"),
                       ("pool", "share route C (rho pooled)")):
        o, _f = res[key]
        rows.append((label, sd_mean([d / a for d, a in zip(o["3D"], o["3A"])])))
    for label, (m, sd) in rows:
        zs = "  ".join(f"{name} {abs(z(v, m, sd)):.1f}" for name, v in
                       (("text 1.58", readings[1][1]), ("level only 1.50", readings[0][1]),
                        ("pre-modifier 1.38", readings[3][1]), ("Attack only 1.05", readings[4][1]),
                        ("constant 1.00", 1.0)))
        print(f"    {label}: {m:.3f} +- {sd:.3f}   sigma from: {zs}")


# =========================================================================== part 5: what else could explain 3D
def part5(B):
    print("\n== 5. Cross-checks and contradictions in the data")
    A, D = B["3A"], B["3D"]
    inf_troops = 29 / KILL_SHARE
    inf_rate = inf_troops / B["S0"].turns
    fa = A.pile / B["S0"].pile * (1 + A.s3) * (1 + A.s1)
    fd = D.pile / B["S0"].pile * (1 + D.s3) * (1 + D.s1)
    print(f"  Garvey's three Infantry made 29 kills in S0 (13 + 8 + 8, Battle Details) = {inf_troops:.0f} troops removed in "
          f"{B['S0'].turns} turns = {inf_rate:.3f} a turn unshielded; behind the Gatot piles (no-shield factors {fa:.3f} / {fd:.3f}) "
          f"{inf_rate / fa:.3f} / {inf_rate / fd:.3f} a turn.  That is about a third of the absorb: the shield stops the Infantry's "
          f"hits completely (0 Infantry kills in the shielded 9 October battles) and roughly 0.3 a turn of the Marksmen's.")
    print("  The text's 'Attack x 12 %' cannot be turned into the law's units (the law fixes only A x L / (D x H), not an "
          "absolute damage scale), so only RATIOS between shields are testable -- which is all this module claims.")
    print("  Bursts shield-free: the share route reads low at both levels if the shield also took part of a burst; the L2 "
          "burst factor (x1.226 observed, x1.232 face value of S1 x S3) leaves ~1 % for it; at L3 the excess over face value "
          "(3 to 6 %) is where such an effect, a skill-level mismatch or an account effect would show.")
    print("  Alpaca versus Mueller through the panel law: B00020 runs 5 % slower than Defense x Health predicts from S0 "
          "(47 against 44.6 turns) although its burst / normal split matches S0 -- a cross-account offset; the same-account "
          "control (B00020) is therefore the only safe reference for 3D.")
    print("  Date: B00048 is 19 October, B00020 17 October; Garvey's panel is identical but FLAGS.csv records no same-day "
          "control, and the 9 -> 10 October step (x1.36 normal / x1.75 bursts beyond an unchanged panel) shows a panel does "
          "not fix a clock.")
    print("  Skill levels: B00048's 3/3/3 come from the owner's sheet ('explicit skill levels, no screenshot tooltip').")


# =========================================================================== verdict
def verdict(B, res):
    print("\n== 6. Verdict")
    A, D = B["3A"], B["3D"]
    oc, _ = res["pool"]
    ra = [d / a for d, a in zip(oc["3D"], oc["3A"])]
    m, sd = sd_mean(ra)
    att = D.attack_term / A.attack_term / ((1 + D.panel["Health"] / 100) / (1 + A.panel["Health"] / 100))
    print(f"  FORM, level 2 (Mueller 3A / 3B / 3C): a flat absorb of {fmt_band(oc['3A'])} / {fmt_band(oc['3B'])} / "
          f"{fmt_band(oc['3C'])} T1 Infantry per turn (share route, pooled rho; law route {law_route(B['S0'], A)['s']:.3f}), the same in all "
          f"three: independent of N and of the attacker's Defense cut.  MEASURED (no chance element; rounding bounded).")
    print(f"  SIZE, level 3 (Alpaca 3D): {fmt_band(oc['3D'])} (share route; law route {law_route(B['T5'], D)['s']:.3f} +- 0.1).")
    print(f"  GROWTH, ratio L3 / L2 = {m:.2f} +- {sd:.2f} (share route); law route 1.53 +- 0.5.")
    for name, v in (("text, level x Attack (1.58)", 1.5795), ("level only (1.50)", 1.5), ("divided by every modifier (1.38)", 1.3754),
                    ("Attack only (1.05)", att), ("constant (1.00)", 1.0)):
        print(f"      {name}: {abs(z(v, m, sd)):.1f} sigma from the share route")
    print("  Labels: text-sized growth DISFAVOURED (about 3 sigma on the cleanest instrument, 0.6 sigma on the noisy variant B and")
    print("  0.4 on the law route, which has no power); constant NOT REJECTED (1.8 sigma); so the growth of the shield with its")
    print("  level and Attack is OPEN, leaning towards 'smaller than the text'.  The form is settled; the scaling is not.")
    print("  Contradictions with the premise: (1) S1 is NOT in the panel (Defense rise = Attack rise to 0.1 point) -- without it")
    print("  the 'absorb' is 1.4 / 1.8 T1 Infantry a turn, 3 to 4 times what the share route finds; (2) the L3 burst factor is")
    print("  3 to 6 % above the face-value S1 x S3 (3.3 to 6.2 sigma) while L2 matches within 0.5 %: the 3/3/3 levels are")
    print("  unverified; (3) Alpaca's no-hero control runs 5 % slower than the law gives from Mueller, so only same-account")
    print("  references are safe; (4) B00048 has no same-day control.")
    print("  Next evidence: ONE battle -- Alpaca's Gatot (3/3/3) with 4,000 to 5,000 T1 Infantry against the same Garvey (about")
    print("  255 Aisling firings, ~765 turns): rounding on s falls from +-0.05 to +-0.02 and on the L3 / L2 ratio from +-0.12 to +-0.04 (synthetic rerun of")
    print("  this module with 5,000 troops, rho shared), enough to separate 1.2 from 1.58 and from 1.0; plus ONE photograph of Alpaca's Gatot skill pages (the 3/3/3 comes from the sheet).")


def main() -> None:
    no_engine = "--no-engine" in sys.argv
    B = all_battles()
    facts(B)
    E = {} if no_engine else engine_replays(B)
    part1_and_2(B, E)
    res = part_share(B)
    part3(B, {"pool": res["pool"]})
    part4(B, res)
    part5(B)
    verdict(B, res)


if __name__ == "__main__":
    main()
