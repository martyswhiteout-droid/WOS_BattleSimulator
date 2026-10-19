"""Round 3 of the gap tests, topic VICTIM TIERS: how much harder are T11 and T12 troops to kill than T10?

Data (folder "Lab tests for the eight open gaps", schema v2 JSON + TROOP_SKILL_COUNTERS.csv; ingested 2026-10-19):
  1E  whale's one FC10 Marksman, no hero, against Colonel Mueller's 5,000 T1 Infantry with Gatot 2/2/2:
      B00033 (T10, 251 turns), B00035 (T11, 301)                                     [19 October panel]
  1D  the same against the same, 18 October, under the president's Lethality buff:
      B00028 (T11, 284), B00029 (T12, 374)                                           [18 October panel]
  1I  the whale's one FC10 Lancer: B00045 (T10, 311), B00046 (T11, 364), B00047 (T12, 438)
  1G  the whale's one FC10 Infantry, no hero, against Mr Garvey's RTS headquarters garrison (13 troops, no losses):
      B00039 (T10, 122), B00040 (T11, 144), B00041 (T12, 169)
  1A  A A Ron's five FC7 Marksmen against Mueller (17 October): B00002 (T10, 67), B00027 (T11, 79)

Conventions (binding, GAME_RULES 6v):
  * turns = the Gatot second-skill count of the side whose Gatot is named (turn_inference.turns); one turn of rounding
    is +-0.5 turn (uniform, sigma 0.289 turn).
  * a report's Kills count INJURED troops only; a wiped T1 army splits 35 / 65 injured / lightly injured, so troops
    removed by a skill = Kills / 0.35 (the split is checked on every report below).
  * every report is Type 2 (chance skills present): nothing is fitted; each reading's prediction, the observation and
    the gap in sigma are printed, and a quantity is called MEASURED only when no chance element touches it.
  * ATTRITION: Mueller's 5,000 lose troops during the battle and deal less; ladders are compared through the SUM over
    turns of Mueller's standing count raised to the dealer exponent gamma, losses spread evenly unless a reason says
    otherwise.  gamma = 1 is the convention of the brief (linear standing count; the lab's pooling.py diagnostic "L").
    gamma = 0.5 is the lab engine's own primary dealer pooling (pooling.py rule C: P = sqrt(n) against a side that
    starts with one unit); both are printed everywhere, because they give different answers (see main()).
  * Displayed base stats: wos_sim.troop_catalog.troop_base_stats(tier, fc, class), order Attack, Defense, Lethality,
    Health; T12 = T11 + 3 on every stat.  Readings of a step: "product" Defense x Health, "sum" Defense + Health,
    Health alone, Defense alone, at the troop's actual Fire Crystal level (FC10; FC7 for 1A).

Run (from the repo root):   PYTHONIOENCODING=utf-8 py -m wos_sim.formula_research.gap_tests_round3_victim_tiers
Nothing here edits any other file or reaches the app; the lab-engine replay at the end is read-only (it patches the
troop catalog in memory and restores it).
"""
from __future__ import annotations

import csv
import dataclasses
import glob
import importlib.util
import io
import json
import math
import os
from pathlib import Path

from wos_sim.models import TroopType
from wos_sim.troop_catalog import troop_base_stats

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "wos_sim" / "data" / "experiments" / "Lab tests for the eight open gaps"
KILL_SHARE = 0.35                      # injured share of a wiped T1 army (GAME_RULES 6v)
SIGMA_ROUND = 0.5 / math.sqrt(3.0)     # uniform +-0.5 turn
STARFIRE_PER_TICK = 0.015              # level 3: +1.5 % every 5 turns (wos_sim/t12.py: ticks = (turn - 1) // 5 + 1)
MUELLER = 5000
FLAT_ABSORB = 0.47                     # Mueller's Gatot L2 flat absorb, T1 Infantry a turn (register row 10, 17 Oct)
CLS = {"Infantry": TroopType.INFANTRY, "Lancer": TroopType.LANCER, "Marksman": TroopType.MARKSMAN}


# ======================================================================================================== data access
def report(bid: str) -> dict:
    hits = glob.glob(str(DIR / f"*_{bid}.json"))
    assert len(hits) == 1, (bid, hits)
    return json.load(io.open(hits[0], encoding="utf-8"))


def counters() -> dict:
    """{(report_id, role, name): (triggers, kills)}; role is the CSV's attacker / defender."""
    out = {}
    with io.open(DIR / "TROOP_SKILL_COUNTERS.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            out[(r["report_id"], r["role"], r["name"])] = (int(r["triggers"] or 0), int(r["kills"] or 0))
    return out


def side(d: dict, part: str) -> dict:
    return d["attacker"] if part in d["attacker"]["name"] else d["defender"]


def turns_of(bid: str) -> int:
    return report(bid)["turn_inference"]["turns"]


def removed_of(bid: str) -> int:
    s = side(report(bid), "ller")
    return s["injured"] + s["lightly_injured"] + s["losses"]


def injured_share(bid: str) -> float:
    s = side(report(bid), "ller")
    return s["injured"] / (s["injured"] + s["lightly_injured"])


def proc(c: dict, bid: str, role: str, name: str) -> int:
    return c[(bid, role, name)][0]


def kills_row(c: dict, bid: str, role: str, name: str) -> int:
    return c[(bid, role, name)][1]


# ============================================================================================ base-stat readings
def base(tier: int, fc: int, cls: str) -> dict:
    s = list(troop_base_stats(tier, fc, CLS[cls]).values())          # catalog order: Attack, Defense, Lethality, Health
    return {"A": s[0], "D": s[1], "L": s[2], "H": s[3]}


def readings(cls: str, fc: int, lo: int, hi: int) -> dict:
    """The displayed-base predictions for the victim step lo -> hi."""
    a, b = base(lo, fc, cls), base(hi, fc, cls)
    return {"Defense x Health": b["D"] * b["H"] / (a["D"] * a["H"]),
            "Defense + Health": (b["D"] + b["H"]) / (a["D"] + a["H"]),
            "Health alone": b["H"] / a["H"],
            "Defense alone": b["D"] / a["D"]}


# ===================================================================================================== attrition sums
def starfire_w(t: int) -> float:
    return 1.0 + STARFIRE_PER_TICK * ((t - 1) // 5 + 1)


def standing_sum(turns: int, removed: float, gamma: float = 1.0, shape=None, absorb: float = 0.0) -> float:
    """Sum over turns t = 1..turns of (Mueller's standing count at the start of turn t) ** gamma, when `removed`
    troops go in total at a per-turn rate g * shape(t) - absorb (rate floored at 0; g solved so that they add up)."""
    w = [1.0 if shape is None else shape(t) for t in range(1, turns + 1)]
    g = (removed + absorb * turns) / sum(w)
    acc = tot = 0.0
    for wt in w:
        tot += (MUELLER - acc) ** gamma
        acc += max(0.0, g * wt - absorb)
    return tot


def flat(t):
    return 1.0


def decline(turns: int, n: int, gamma: float):
    """1A: n dying dealers fall one after another at evenly spaced times; their output is n_alive ** gamma."""
    def f(t):
        alive = max(1, n - int((t - 1) * n / turns))
        return alive ** gamma
    return f


# =============================================================================================== the ladders (steps)
@dataclasses.dataclass
class Step:
    name: str
    cls: str
    fc: int
    lo: int
    hi: int
    t_lo: int
    t_hi: int
    raw: float
    lin: float          # corrected, gamma = 1 (central variant)
    sq: float           # corrected, gamma = 0.5 (central variant)
    lin_rng: tuple      # (min, max) over the shape variants, gamma = 1
    sq_rng: tuple
    sig_round: float
    note: str = ""


def sig_round(t_lo: int, t_hi: int) -> float:
    return SIGMA_ROUND * math.hypot(1.0 / t_lo, 1.0 / t_hi)


def _s(bid, gamma, kind="flat", n_dealers=None):
    T, r = turns_of(bid), removed_of(bid)
    if kind == "flat":
        return standing_sum(T, r, gamma)
    if kind == "starfire":
        return standing_sum(T, r, gamma, shape=starfire_w)
    if kind == "starfire_absorb":
        return standing_sum(T, r, gamma, shape=starfire_w, absorb=FLAT_ABSORB)
    if kind == "decline":
        return standing_sum(T, r, gamma, shape=decline(T, n_dealers, gamma))
    raise ValueError(kind)


def marksman_steps() -> list:
    out = []
    # 1E (19 October): both batteries flat
    t_lo, t_hi = turns_of("B00033"), turns_of("B00035")
    lin = _s("B00035", 1.0) / _s("B00033", 1.0)
    sq = _s("B00035", 0.5) / _s("B00033", 0.5)
    out.append(Step("1E Marksman FC10 (19 Oct)", "Marksman", 10, 10, 11, t_lo, t_hi, t_hi / t_lo, lin, sq,
                    (lin, lin), (sq, sq), sig_round(t_lo, t_hi)))
    # 1A (FC7): even loss rate vs the five dealers falling one by one
    t_lo, t_hi = turns_of("B00002"), turns_of("B00027")
    lin = _s("B00027", 1.0) / _s("B00002", 1.0)
    sq = _s("B00027", 0.5) / _s("B00002", 0.5)
    lin_d = _s("B00027", 1.0, "decline", 5) / _s("B00002", 1.0, "decline", 5)
    sq_d = _s("B00027", 0.5, "decline", 5) / _s("B00002", 0.5, "decline", 5)
    out.append(Step("1A Marksman FC7 (5 troops)", "Marksman", 7, 10, 11, t_lo, t_hi, t_hi / t_lo, lin, sq,
                    (min(lin, lin_d), max(lin, lin_d)), (min(sq, sq_d), max(sq, sq_d)), sig_round(t_lo, t_hi),
                    "range = losses even / the five dying Marksmen fall one by one"))
    # 1D (18 October): the T12 battle's losses even / grow with Starfire (central) / Starfire + Gatot flat absorb
    t_lo, t_hi = turns_of("B00028"), turns_of("B00029")
    res = {}
    for gname, g in (("lin", 1.0), ("sq", 0.5)):
        base_s = _s("B00028", g)
        res[gname] = {k: _s("B00029", g, k) / base_s for k in ("flat", "starfire", "starfire_absorb")}
    out.append(Step("1D Marksman FC10 (18 Oct)", "Marksman", 10, 11, 12, t_lo, t_hi, t_hi / t_lo,
                    res["lin"]["starfire"], res["sq"]["starfire"],
                    (min(res["lin"].values()), max(res["lin"].values())),
                    (min(res["sq"].values()), max(res["sq"].values())), sig_round(t_lo, t_hi),
                    "central = losses grow with Starfire (test 6, SUPPORTED); range adds 'even' and 'Starfire + absorb'"))
    out[-1].variants = res                                            # type: ignore[attr-defined]
    return out


def lancer_steps(c: dict, c_if: float = 0.5) -> list:
    """Incandescent Field II halves a hit with chance 15 % a turn (one roll per Mueller attack, counters 57 / 53 / 58):
    the work a battle took = turns x (1 - c_if x realised proc rate); c_if = 0.5 ('half damage', ADOPTED) or 1/3
    (divisor reading 1 / 1.5)."""
    ids = {10: "B00045", 11: "B00046", 12: "B00047"}
    out = []
    for lo, hi in ((10, 11), (11, 12), (10, 12)):
        b_lo, b_hi = ids[lo], ids[hi]
        t_lo, t_hi = turns_of(b_lo), turns_of(b_hi)
        m_lo = 1 - c_if * proc(c, b_lo, "attacker", "Incandescent Field II") / t_lo
        m_hi = 1 - c_if * proc(c, b_hi, "attacker", "Incandescent Field II") / t_hi
        lin = _s(b_hi, 1.0) / _s(b_lo, 1.0) * m_hi / m_lo
        sq = _s(b_hi, 0.5) / _s(b_lo, 0.5) * m_hi / m_lo
        out.append(Step(f"1I Lancer FC10 T{hi}/T{lo}", "Lancer", 10, lo, hi, t_lo, t_hi, t_hi / t_lo, lin, sq,
                        (lin, lin), (sq, sq), sig_round(t_lo, t_hi), f"realised Incandescent Field procs corrected, c_IF = {c_if:.3f}"))
    return out


def infantry_steps() -> list:
    ids = {10: "B00039", 11: "B00040", 12: "B00041"}
    out = []
    for lo, hi in ((10, 11), (11, 12), (10, 12)):
        t_lo, t_hi = turns_of(ids[lo]), turns_of(ids[hi])
        r = t_hi / t_lo
        out.append(Step(f"1G Infantry FC10 T{hi}/T{lo}", "Infantry", 10, lo, hi, t_lo, t_hi, r, r, r, (r, r), (r, r),
                        sig_round(t_lo, t_hi), "Garvey loses nothing: no attrition; Crystal Shield NOT corrected here (see shield section)"))
    return out


def all_steps(c: dict) -> list:
    return marksman_steps() + lancer_steps(c) + infantry_steps()


# ======================================================================================================= printing helpers
def pct(x: float) -> str:
    return f"{100 * (x - 1):+.1f}%"


def gap_line(label: str, obs: float, sig: float, preds: dict) -> None:
    for name, p in preds.items():
        res = obs / p - 1
        z = (obs - p) / (obs * sig) if sig > 0 else float("nan")
        # sigma on the observed ratio, relative; 'z' = (obs - pred) / (obs * sigma_rel)
        print(f"      vs {name:17s} predicted x{p:.3f}  residual {100 * res:+6.1f}%  gap {z:+6.1f} sigma")


# ============================================================================================================ sections
def section_checks(c: dict) -> None:
    print("== 0. Checks on the data (the premise and the conventions)")
    for bid in ("B00002", "B00027", "B00033", "B00035", "B00028", "B00029", "B00045", "B00046", "B00047"):
        s = side(report(bid), "ller")
        tot = s["injured"] + s["lightly_injured"] + s["survivors"]
        print(f"  {bid}: turns {turns_of(bid)}  Mueller removed {removed_of(bid)} = injured {s['injured']} + lightly "
              f"{s['lightly_injured']}  (injured share {injured_share(bid):.3f}); survivors {s['survivors']}; "
              f"5,000 check {tot}")
    pairs = [("1E", "B00033", "B00035"), ("1D", "B00028", "B00029"), ("1I", "B00045", "B00046"),
             ("1I", "B00046", "B00047"), ("1G", "B00039", "B00040"), ("1G", "B00040", "B00041"),
             ("1A", "B00002", "B00027")]
    for lab, a, b in pairs:
        ra, rb = report(a), report(b)
        same = all(ra[k]["stats_pct"] == rb[k]["stats_pct"] for k in ("attacker", "defender"))
        print(f"  {lab}: panels of {a} and {b} identical on both sides: {same}")
    r28, r35 = report("B00028"), report("B00035")
    for cls in ("Infantry", "Marksman"):
        e = side(r35, "ller")["stats_pct"][cls]
        d = side(r28, "ller")["stats_pct"][cls]
        w28 = side(r28, "Marty")["stats_pct"]["Marksman"]
        w35 = side(r35, "Marty")["stats_pct"]["Marksman"]
        if cls == "Infantry":
            print(f"  Mueller Infantry Lethality 18 Oct {d['Lethality']} vs 19 Oct {e['Lethality']} "
                  f"(the state buff, +{d['Lethality'] - e['Lethality']:.1f} points)")
        else:
            print(f"  whale Marksman rows 18 Oct {w28} vs 19 Oct {w35}  -> Attack / Defense are +13 points HIGHER on "
                  f"19 Oct, Lethality 9 lower: the two days are NOT one panel")
    print("  special popups: Appt +7.5 % (all four stats) is recorded for B00033, B00035, B00028, B00045 but not for "
          "B00029, B00046, B00047 or the three 1G reports although their stat rows are identical to the recorded ones -> "
          "taken as 'same state, popup not captured' (GAME_RULES 6v, 18 Oct); an assumption, see the contradictions list")
    print()


def section_ladders(c: dict, steps: list) -> None:
    print("== 1. Raw turn ratios and attrition-corrected ratios (victim 'work' ratio hi / lo)")
    print("  corrected = [sum over turns of Mueller's standing count ** gamma, hi] / [same, lo] (x the Incandescent Field "
          "term for Lancers); gamma 1 = brief, gamma 0.5 = lab pooling rule C")
    for s in steps:
        print(f"  {s.name:32s} turns {s.t_lo:3d} -> {s.t_hi:3d}  raw x{s.raw:.4f}  corrected gamma1 x{s.lin:.4f} "
              f"[{s.lin_rng[0]:.4f}, {s.lin_rng[1]:.4f}]  gamma0.5 x{s.sq:.4f} [{s.sq_rng[0]:.4f}, {s.sq_rng[1]:.4f}]  "
              f"rounding +-{100 * 2 * s.sig_round:.2f}% (2 sigma)")
        if s.note:
            print(f"      {s.note}")
    # losses and the size of the correction
    print("  size of the attrition correction (Mueller's mean standing count, even losses):")
    for bid in ("B00002", "B00027", "B00033", "B00035", "B00028", "B00029", "B00045", "B00046", "B00047"):
        T, r = turns_of(bid), removed_of(bid)
        print(f"    {bid}: removed {r} of 5,000 in {T} turns = {r / T:.2f} a turn; mean standing {MUELLER - r / 2:.0f}; "
              f"gamma0.5 sum / (T sqrt(5000)) = {standing_sum(T, r, 0.5) / (T * math.sqrt(MUELLER)):.4f}")
    d = [s for s in steps if s.name.startswith("1D")][0]
    print("  1D T12 / T11 by loss shape of the T12 battle (the T11 battle's losses taken as even):")
    for g in ("lin", "sq"):
        v = d.variants[g]                                              # type: ignore[attr-defined]
        print(f"    gamma {'1  ' if g == 'lin' else '0.5'}: even x{v['flat']:.4f}   Starfire ramp x{v['starfire']:.4f}   "
              f"Starfire ramp + Gatot absorb {FLAT_ABSORB}/turn x{v['starfire_absorb']:.4f}")
    print()


def section_readings(steps: list) -> None:
    print("== 2. Corrected ratios against the displayed bases (product, sum, Health alone, Defense alone)")
    for gname, attr, rng in (("gamma 1 (brief)", "lin", "lin_rng"), ("gamma 0.5 (lab pooling C)", "sq", "sq_rng")):
        print(f"  -- {gname}")
        for s in steps:
            if (s.hi, s.lo) == (12, 10):
                continue
            obs = getattr(s, attr)
            r = getattr(s, rng)
            sig_rel = math.hypot(s.sig_round, (r[1] - r[0]) / 2.0 / obs)
            preds = readings(s.cls, s.fc, s.lo, s.hi)
            best = min(preds, key=lambda k: abs(math.log(obs / preds[k])))
            res = obs / preds[best] - 1
            print(f"    {s.name:30s} observed x{obs:.3f} (sigma {100 * sig_rel:.2f}%)  closest reading: {best} "
                  f"(residual {100 * res:+.1f}%, {abs(res) / sig_rel:.1f} sigma)")
            gap_line(s.name, obs, sig_rel, preds)
    print("  NOTE on the sigmas: they count the +-0.5 turn rounding (and the loss-shape range) only.  Unmodelled things "
          "(c_IF 0.5 vs 1/3 moves a Lancer ratio 0.7%; the 0.1-point panel print; the Gatot absorb) set a practical floor of "
          "about 1%, so a reading within 1.5% is called a match and anything beyond 3% a miss.")
    print("  Which reading matches each step (within 1.5%):")
    for gname, attr in (("gamma 1", "lin"), ("gamma 0.5", "sq")):
        for s in steps:
            if (s.hi, s.lo) == (12, 10):
                continue
            obs = getattr(s, attr)
            preds = readings(s.cls, s.fc, s.lo, s.hi)
            ok = [f"{k} ({100 * (obs / v - 1):+.1f}%)" for k, v in preds.items() if abs(obs / v - 1) <= 0.015]
            print(f"    {gname:9s} {s.name:30s} x{obs:.3f}: " + (", ".join(ok) if ok else "none within 1.5%"))
    print()


def section_class_equality(steps: list) -> None:
    print("== 2b. CLASS EQUALITY: FC10 Lancers and Marksmen have identical displayed Defense / Health at T10, T11, T12 "
          "(19 / 21 / 24 and 17 / 20 / 23), so a victim law that depends only on those must give the SAME step for both")
    by = {s.name: s for s in steps}
    mm_a, mm_b = by["1E Marksman FC10 (19 Oct)"], by["1D Marksman FC10 (18 Oct)"]
    la_a, la_b = by["1I Lancer FC10 T11/T10"], by["1I Lancer FC10 T12/T11"]
    inf_a, inf_b = by["1G Infantry FC10 T11/T10"], by["1G Infantry FC10 T12/T11"]
    for gname, attr in (("gamma 1  (linear standing count, brief)", "lin"), ("gamma 0.5 (sqrt, lab pooling C)", "sq")):
        a_m, a_l, a_i = getattr(mm_a, attr), getattr(la_a, attr), getattr(inf_a, attr)
        b_m, b_l, b_i = getattr(mm_b, attr), getattr(la_b, attr), getattr(inf_b, attr)
        print(f"  {gname}")
        print(f"     T11/T10: Marksman x{a_m:.4f}  Lancer x{a_l:.4f}  (Marksman / Lancer {pct(a_m / a_l)})   Infantry (raw) "
              f"x{a_i:.4f}")
        print(f"     T12/T11: Marksman x{b_m:.4f}  Lancer x{b_l:.4f}  (Marksman / Lancer {pct(b_m / b_l)})   Infantry (raw) "
              f"x{b_i:.4f}")
        sa = math.hypot(mm_a.sig_round, la_a.sig_round)
        sb = math.hypot(mm_b.sig_round, la_b.sig_round)
        print(f"     difference in sigma (rounding only): T11/T10 {(a_m / a_l - 1) / sa:+.1f}, T12/T11 {(b_m / b_l - 1) / sb:+.1f}")
    print("  Dealer exponent at which the two classes agree (a consistency scan over gamma, NOT an adopted fit; the lab's "
          "pooling rule C says 0.5):")
    cc = counters()
    for lab, mm_ids, la_ids, shape in (("T11/T10", ("B00033", "B00035"), ("B00045", "B00046"), None),
                                       ("T12/T11", ("B00028", "B00029"), ("B00046", "B00047"), "starfire")):
        row = []
        for g in (1.0, 0.75, 0.5, 0.25, 0.0):
            mm = (_s(mm_ids[1], g, shape or "flat") / _s(mm_ids[0], g))
            ca = 1 - 0.5 * proc(cc, la_ids[0], "attacker", "Incandescent Field II") / turns_of(la_ids[0])
            cb = 1 - 0.5 * proc(cc, la_ids[1], "attacker", "Incandescent Field II") / turns_of(la_ids[1])
            la = _s(la_ids[1], g) / _s(la_ids[0], g) * cb / ca
            row.append((g, mm / la - 1))
        cross = None
        for (g0, d0), (g1, d1) in zip(row, row[1:]):
            if d0 * d1 <= 0 and d0 != d1:
                cross = g0 + (g1 - g0) * (0 - d0) / (d1 - d0)
                break
        print(f"    {lab}: Marksman / Lancer by gamma: " + ", ".join(f"{g:.2f}: {100 * d:+.1f}%" for g, d in row)
              + (f";  they agree at gamma about {cross:.2f}" if cross is not None else ";  no crossing in 0..1"))
    print("  The Marksman T12/T11 value above is the Starfire-ramp reading; 'even losses' gives "
          f"x{mm_b.variants['lin']['flat']:.4f} (gamma 1) / x{mm_b.variants['sq']['flat']:.4f} (gamma 0.5).")  # type: ignore[attr-defined]
    print()


def section_context(c: dict) -> None:
    print("== 3. Context: what the one troop did to Mueller (removed per turn) and the chance-skill rates per turn")
    print("  removed / turn = (injured + lightly injured) / turns; 'net' takes out the skill's own Kills row / 0.35 "
          "(round-2 convention; the Kills row of Crystal Gunpowder / Crystal Lance is the hit's whole credit, so 'net' "
          "is context, not a measurement)")
    rows = [("B00033", "1E T10 Marksman", "Crystal Gunpowder II"), ("B00035", "1E T11 Marksman", "Crystal Gunpowder II"),
            ("B00028", "1D T11 Marksman", "Crystal Gunpowder II"), ("B00029", "1D T12 Marksman", "Crystal Gunpowder II"),
            ("B00045", "1I T10 Lancer", "Crystal Lance II"), ("B00046", "1I T11 Lancer", "Crystal Lance II"),
            ("B00047", "1I T12 Lancer", "Crystal Lance II"), ("B00002", "1A T10 (5 FC7 MM)", "Crystal Gunpowder II"),
            ("B00027", "1A T11 (5 FC7 MM)", "Crystal Gunpowder II")]
    for bid, lab, skill in rows:
        T, r = turns_of(bid), removed_of(bid)
        k = kills_row(c, bid, "attacker", skill)
        net = (r - k / KILL_SHARE) / T
        print(f"  {bid} {lab:20s} removed {r:5d} in {T:3d} turns = {r / T:.3f} a turn;  net of {skill} kills "
              f"({k}/{KILL_SHARE} = {k / KILL_SHARE:.0f}): {net:.3f} a turn")
    print("  chance-skill counts on the DYING side (rate per turn; expected from the catalog chance; z = binomial sigmas):")

    def z(obs, n, p):
        return (obs - n * p) / math.sqrt(n * p * (1 - p))

    for bid, lab in (("B00033", "1E T10 MM"), ("B00035", "1E T11 MM"), ("B00028", "1D T11 MM"), ("B00029", "1D T12 MM"),
                     ("B00002", "1A T10 MM"), ("B00027", "1A T11 MM")):
        T = turns_of(bid)
        v, g = proc(c, bid, "attacker", "Volley"), proc(c, bid, "attacker", "Crystal Gunpowder II")
        rolls_g = T + v                                              # Volley is a second attack event: Gunpowder re-rolls
        print(f"    {bid} {lab}: Volley {v}/{T} = {v / T:.3f} a turn (p 0.10, z {z(v, T, 0.10):+.1f});  Crystal Gunpowder II "
              f"{g}/{T} = {g / T:.3f} (p 0.30 on {rolls_g} rolls, z {z(g, rolls_g, 0.30):+.1f})"
              + ("" if bid not in ("B00029",) else f";  Starfire {proc(c, bid, 'attacker', 'Starfire')} trigger"))
    for bid, lab in (("B00045", "1I T10 Lan"), ("B00046", "1I T11 Lan"), ("B00047", "1I T12 Lan")):
        T = turns_of(bid)
        lance = proc(c, bid, "attacker", "Crystal Lance II")
        amb = proc(c, bid, "attacker", "Ambusher")
        inc = proc(c, bid, "attacker", "Incandescent Field II")
        print(f"    {bid} {lab}: Crystal Lance II {lance}/{T} = {lance / T:.3f} (p 0.15, z {z(lance, T, 0.15):+.1f});  Ambusher "
              f"{amb}/{T} = {amb / T:.3f} (p 0.20, z {z(amb, T, 0.20):+.1f});  Incandescent Field II {inc}/{T} = "
              f"{inc / T:.3f} (p 0.15, z {z(inc, T, 0.15):+.1f}; this one protects the victim)"
              + ("" if bid != "B00047" else f";  Meridian Phalanx {proc(c, bid, 'attacker', 'Meridian Phalanx')} trigger"))
    mm_ids = ("B00033", "B00035", "B00028", "B00029", "B00002", "B00027")
    la_ids = ("B00045", "B00046", "B00047")
    Tm = sum(turns_of(b) for b in mm_ids)
    Tl = sum(turns_of(b) for b in la_ids)
    vol = sum(proc(c, b, "attacker", "Volley") for b in mm_ids)
    gun = sum(proc(c, b, "attacker", "Crystal Gunpowder II") for b in mm_ids)
    rolls = Tm + vol
    print(f"  POOLED over the six Marksman reports ({Tm} turns): Volley {vol} (rate {vol / Tm:.3f}, z {z(vol, Tm, 0.10):+.1f}); "
          f"Crystal Gunpowder II {gun} = {gun / Tm:.3f} a turn (z {z(gun, Tm, 0.30):+.1f} per turn, {z(gun, rolls, 0.30):+.1f} counting "
          f"Volley's re-roll on {rolls} rolls) -> BELOW the catalog 30 % (rate per roll {gun / rolls:.3f}); every earlier "
          "battery was within 3 sigma.")
    print(f"  POOLED over the three Lancer reports ({Tl} turns): " + "; ".join(
        f"{n} {sum(proc(c, b, 'attacker', n) for b in la_ids)} (rate {sum(proc(c, b, 'attacker', n) for b in la_ids) / Tl:.3f}, "
        f"z {z(sum(proc(c, b, 'attacker', n) for b in la_ids), Tl, p):+.1f})"
        for n, p in (("Crystal Lance II", 0.15), ("Ambusher", 0.20), ("Incandescent Field II", 0.15))))
    print("  Lancer ladder: raw turn ratio carries the Incandescent Field luck. Chance noise of the RAW Lancer ratio "
          "(binomial in the proc count, c_IF = 0.5):")
    p = 0.15
    for lo, hi in (("B00045", "B00046"), ("B00046", "B00047")):
        s = 0.5 / (1 - 0.5 * p) * math.sqrt(p * (1 - p)) * math.sqrt(1 / turns_of(lo) + 1 / turns_of(hi))
        print(f"    {lo} -> {hi}: sigma {100 * s:.2f}% on the ratio (rounding alone {100 * sig_round(turns_of(lo), turns_of(hi)):.2f}%); "
              "the corrected ratios above use the REALISED procs and drop this noise")
    print()


# -------------------------------------------------------------------------------------------------- cross-checks
def section_crosschecks(c: dict, steps: list) -> None:
    print("== 4. Cross-checks")
    r28, r35 = report("B00028"), report("B00035")
    mu28, mu35 = side(r28, "ller")["stats_pct"]["Infantry"], side(r35, "ller")["stats_pct"]["Infantry"]
    w28, w35 = side(r28, "Marty")["stats_pct"]["Marksman"], side(r35, "Marty")["stats_pct"]["Marksman"]
    panel = ((1 + w35["Defense"] / 100) / (1 + w28["Defense"] / 100)) * ((1 + mu28["Lethality"] / 100) / (1 + mu35["Lethality"] / 100))
    print("  (a) T11 Marksman on the two days (B00028, 18 Oct, state buff, vs B00035, 19 Oct): the product law on the panel "
          "rows predicts the work ratio 19 Oct / 18 Oct = [(1+D_whale)(1+L_Mueller)]: "
          f"Defense {w28['Defense']} -> {w35['Defense']}, Mueller Lethality {mu28['Lethality']} -> {mu35['Lethality']}, "
          f"predicted x{panel:.4f}")
    for gname, g in (("gamma 1", 1.0), ("gamma 0.5", 0.5)):
        obs = _s("B00035", g) / _s("B00028", g)
        raw = turns_of("B00035") / turns_of("B00028")
        sig = sig_round(turns_of("B00028"), turns_of("B00035"))
        print(f"      {gname}: observed corrected x{obs:.4f} (raw turns x{raw:.4f}); gap {100 * (obs / panel - 1):+.2f}% "
              f"= {(obs / panel - 1) / sig:+.1f} sigma (rounding only); raw gap {100 * (raw / panel - 1):+.2f}%")
    print("      -> the 18 Oct pair (T11 -> T12) can be chained to the 19 Oct pair (T10 -> T11) through this conversion:")
    d = [s for s in steps if s.name.startswith("1D")][0]
    e = [s for s in steps if s.name.startswith("1E")][0]
    for gname, a in (("gamma 1", "lin"), ("gamma 0.5", "sq")):
        g = 1.0 if a == "lin" else 0.5
        s12 = _s("B00029", g, "starfire") / _s("B00033", g)
        print(f"      {gname}: T12 / T10 Marksman on the 19 Oct panel = [S(B00029, Starfire ramp) x panel {panel:.4f}] / S(B00033) "
              f"= x{s12 * panel:.4f}  (product of the two steps without the conversion: x{getattr(d, a) * getattr(e, a):.4f})")
    la = {s.name: s for s in steps}
    for gname, a in (("gamma 1", "lin"), ("gamma 0.5", "sq")):
        print(f"      {gname}: Lancer T12 / T10 (one day, no conversion) = x{getattr(la['1I Lancer FC10 T12/T10'], a):.4f}")

    print("  (b) FC7 against FC10, Marksmen T11 / T10 (1A, five FC7 Marksmen, 17 Oct, vs 1E, one FC10 Marksman, 19 Oct):")
    a, b = [s for s in steps if s.name.startswith("1A")][0], e
    pr7, pr10 = readings("Marksman", 7, 10, 11), readings("Marksman", 10, 10, 11)
    sg = math.hypot(a.sig_round, b.sig_round)
    for gname, attr in (("gamma 1", "lin"), ("gamma 0.5", "sq")):
        o7, o10 = getattr(a, attr), getattr(b, attr)
        print(f"      {gname}: observed FC7 x{o7:.4f}, FC10 x{o10:.4f}; FC7 / FC10 = x{o7 / o10:.4f} (+-{100 * sg:.2f}% 1 sigma, rounding)")
    print("      displayed-base FC7 / FC10 ratio of each reading: " + "; ".join(
        f"{k} x{pr7[k] / pr10[k]:.4f}" for k in pr7) + "; 'no FC dependence' x1.0000")
    print("      " + "; ".join(f"{k}: FC7 x{pr7[k]:.3f}, FC10 x{pr10[k]:.3f}" for k in pr7))

    print("  (c) Is the displayed base even the right yardstick? The lab's own toughness ladder (hidden base m(tau), "
          "lab_engine/cells.py, MEASURED Infantry G_l T1-T10 at FC1) steps per tier by:")
    try:
        from wos_sim.formula_research.lab_engine import cells
        ms = [cells.hidden_base_m(t) for t in range(1, 11)]
        print("      " + ", ".join(f"T{t}/T{t - 1} x{ms[t - 1] / ms[t - 2]:.3f}" for t in range(6, 11)))
    except Exception as exc:                                          # noqa: BLE001
        print(f"      (lab engine not importable: {exc})")
    print("      -> a flat ~1.18 per tier from T6 to T10; the Marksman / Lancer / Infantry steps above (gamma 0.5) are "
          "1.17-1.185 as well; the dealers' own steps in test 1C are 1.172 (T11/T10) and 1.183 (T12/T11).")
    print()


# -------------------------------------------------------------------------------------------- Crystal Shield (task 4)
def events_1g(T: int, with_burst: bool = True) -> int:
    """Attack events that can be shielded: Garvey's Infantry and Marksmen attack once each per turn; Aisling's third
    skill (a burst of its own) fires every 3rd turn."""
    return 2 * T + (T // 3 if with_burst else 0)


def shield_corrected(c: dict, cs: float, b: float = 0.0) -> tuple:
    """(T11/T10, T12/T11, T12/T10) of the 1G clocks after the Crystal Shield term: a shielded event keeps (1 - cs) of its
    damage, so the work a battle took = clock x (1 - cs x realised shielded share of events); the clock itself is
    T + b x floor(T / 3) in normal-turn units (Aisling's burst = b of a normal turn's damage; b = 0 ignores it)."""
    ids = {10: "B00039", 11: "B00040", 12: "B00041"}
    w = {}
    for t, bid in ids.items():
        T = turns_of(bid)
        p_hat = proc(c, bid, "attacker", "Crystal Shield II") / events_1g(T)
        w[t] = (T + b * (T // 3)) * (1 - cs * p_hat)
    return w[11] / w[10], w[12] / w[11], w[12] / w[10]


def section_shield(c: dict) -> None:
    print("== 5. Task 4: can Crystal Shield II (37.5 % per received attack event, 36 flat, FC10 Body of Light II -15 % "
          "while active) distort the 1G ratios?")
    ids = {10: "B00039", 11: "B00040", 12: "B00041"}
    print("  counts: events that can be shielded per turn = 2 (Garvey's Infantry and Marksmen) + 1/3 (Aisling's third skill):")
    for t, bid in ids.items():
        T, n = turns_of(bid), events_1g(turns_of(bid))
        obs = proc(c, bid, "attacker", "Crystal Shield II")
        exp = 0.375 * n
        sd = math.sqrt(n * 0.375 * 0.625)
        exp2 = 0.375 * 2 * T
        print(f"    T{t} {bid}: {obs} procs in {T} turns, {n} events -> shielded share {obs / n:.3f} (expected 0.375; "
              f"expected count {exp:.1f}, z {(obs - exp) / sd:+.2f});  without the Aisling event: expected {exp2:.1f}, "
              f"z {(obs - exp2) / math.sqrt(2 * T * 0.375 * 0.625):+.2f}")
    print("  Garvey's side has NO chance element (T5 Marksmen have no Volley / Gunpowder; Aisling and Gatot run on fixed "
          "cadences: S3 40 / 48 / 56 = floor(turns / 3) firings), so the shield is the only chance in 1G.")
    print("  -> the T12 battle drew 158 shields against 148 expected (+1.1 sigma); T10 and T11 sit on the expectation.")

    print("  The size of a shield block is the unknown: c = the share of a shielded event's damage that is removed "
          "(0 = nothing, 1 = the 36 swallow the whole hit).")
    c_bol = 1 - 1 / 1.15
    print(f"    c lower bound with Body of Light II alone (-15 % as the pooled divisor 1/1.15): {c_bol:.3f}; as a plain "
          "-15 %: 0.150")
    print("  ratios after the shield term, by c (b = Aisling burst weight in normal turns; b = 0.47 from S0: 3.08 kills per "
          "firing against 6.55 per normal turn):")
    print("      c       b      T11/T10   T12/T11   T12/T10")
    for cs in (0.0, c_bol, 0.3, 0.5, 1.0):
        for bw in (0.0, 0.47):
            a, bb, tt = shield_corrected(c, cs, bw)
            print(f"     {cs:5.3f}  {bw:5.2f}   x{a:.4f}   x{bb:.4f}   x{tt:.4f}")
    lo = shield_corrected(c, 0.0)[1]
    hi = shield_corrected(c, 1.0)[1]
    print(f"  spread over c in [0, 1]: T11/T10 x{shield_corrected(c, 1.0)[0]:.4f} .. x{shield_corrected(c, 0.0)[0]:.4f} "
          f"({100 * (shield_corrected(c, 0.0)[0] / shield_corrected(c, 1.0)[0] - 1):.1f}%), T12/T11 x{hi:.4f} .. x{lo:.4f} "
          f"({100 * (lo / hi - 1):.1f}%)")
    print("  chance noise of the RAW 1G ratio if the block is c (binomial in the shielded count; T12/T11):")
    for cs in (c_bol, 0.3, 1.0):
        p = 0.375
        n_lo, n_hi = events_1g(turns_of("B00040")), events_1g(turns_of("B00041"))
        sd = cs / (1 - cs * p) * math.sqrt(p * (1 - p)) * math.sqrt(1 / n_lo + 1 / n_hi)
        print(f"      c = {cs:.3f}: sigma {100 * sd:.2f}% (rounding alone {100 * sig_round(turns_of('B00040'), turns_of('B00041')):.2f}%)")

    print("  Size of the block under the lab law (lab_engine/troops.py conversion: 36 damage = 36 / (K D_t H_t G_w G_l) of "
          "one struck troop per hit; the split between K G_w and the dealer's side is NOT identified, 12.5-567x):")
    try:
        from wos_sim.formula_research import stage6_tables as t6
        from wos_sim.formula_research.stage4_common import base_stats  # noqa: F401  (import check only)
        k, _ = t6.K("Marksman", "Infantry")
        gw, gw_status = t6.g_w("Marksman", 5)
        gl, _ = t6.g_l("Infantry", 10)
        b10 = base(10, 10, "Infantry")
        st = report("B00039")["attacker"]["stats_pct"]["Infantry"]
        d_eff = b10["D"] * (1 + st["Defense"] / 100)
        h_eff = b10["H"] * (1 + st["Health"] / 100)
        off = 36.0 / (k * d_eff * h_eff * gw * gl)
        T = turns_of("B00039")
        hit = 0.99 / T                                               # a Marksman event carries ~99 % of the damage
        print(f"    K(Mar->Inf) {k}, G_w(Marksman T5) {gw} ({gw_status}), G_l(Infantry T10) {gl}; D_eff {d_eff:.1f}, H_eff "
              f"{h_eff:.1f}: 36 damage = {off:.3e} troop; a Marksman hit takes about {hit:.4f} troop (0.99 / {T} turns, observed)")
        print(f"    c(engine conversion) = {off / hit:.2e};  with the unidentified split at its widest (x567) = {min(1.0, 567 * off / hit):.3f}")
    except Exception as exc:                                          # noqa: BLE001
        print(f"    (law tables not importable: {exc})")
    print()


def engine_replay_1g() -> None:
    """Replay B00039 (T10; T11 / T12 are above the engine's tier tables and the adapter refuses them) through the Stage 8R
    lab engine, Garvey's side dealing only (the shield-free diagnostic), to size the shield term in the engine's units."""
    print("  Lab-engine replay of 1G-1 (T10), Garvey dealing only (Options(directions=('def',))):")
    try:
        from wos_sim import troop_catalog as tc
        from wos_sim.formula_research.lab_engine import Options, adapters, simulate
        spec = importlib.util.spec_from_file_location("_bc_victim_tiers", ROOT / "wos_sim" / "data" / "experiments" / "_corpus" / "build_corpus.py")
        bc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bc)
        bc.BASE_TABLE = bc.load_json(bc.TROOP_STATS_PATH)
        f = glob.glob(str(DIR / "1G-1_*.json"))[0]
        row = bc.parse_v2_file(Path(f), "Lab tests for the eight open gaps", bc.BASE_TABLE)
        for r in (row["attacker"], row["defender"]):
            r.pop("_stats_pct_full", None)
        b = adapters.battle_from_corpus(row, channels=True)

        def run(**kw):
            r = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(directions=("def",), **kw))
            return r.turns, dict(r.troop_triggers)
        t0, _ = run(troop_skills=False)
        t1, trig = run()
        print(f"    engine clock of the whale's T10 Infantry: {t0} turns with no troop skills, {t1} with Crystal Shield + Body "
              f"of Light II at the engine's conversion (shield triggers {trig}); OBSERVED {turns_of('B00039')}")
        orig = list(tc.TROOP_SKILL_CATALOG)
        try:
            tc.TROOP_SKILL_CATALOG[:] = [dataclasses.replace(s, flat_offset=s.flat_offset * 1e6) if (s.name.startswith("Crystal Shield") and s.flat_offset) else s for s in orig]
            t2, trig2 = run()
        finally:
            tc.TROOP_SKILL_CATALOG[:] = orig
        print(f"    with the 36 made a full block (offset x1e6): {t2} turns (shield triggers {trig2}) -> full block = x{t2 / t1:.3f} "
              f"over the engine's own reading; the engine's reading itself is x{t1 / t0:.3f} over 'no troop skills' (Body of Light II)")
        print("    cells used: K Mar->Inf measured; G_w Marksman T5 = 1.0 'bounded' (extrapolated, NOT measured); G_l Infantry "
              "T10 measured at FC1-2, not FC10 -> the engine misses the observed clock by "
              f"x{t0 / turns_of('B00039'):.2f} (no skills) / x{t1 / turns_of('B00039'):.2f}: the absolute scale of the Garvey "
              "garrison against a whale is not reproduced, so the replay cannot size the block; it only brackets it. "
              "T11 / T12 are refused by the adapter (tier above the tables).")
    except Exception as exc:                                          # noqa: BLE001
        print(f"    (replay not run: {type(exc).__name__}: {exc})")
    print()


# --------------------------------------------------------------------------------------------------- recommendation
def section_recommendation(c: dict, steps: list) -> None:
    print("== 6. Victim factors the engines should carry (hi tier / lo tier), with label and uncertainty")
    by = {s.name: s for s in steps}
    mm_e, mm_a, mm_d = by["1E Marksman FC10 (19 Oct)"], by["1A Marksman FC7 (5 troops)"], by["1D Marksman FC10 (18 Oct)"]
    l1, l2 = by["1I Lancer FC10 T11/T10"], by["1I Lancer FC10 T12/T11"]
    i1, i2 = by["1G Infantry FC10 T11/T10"], by["1G Infantry FC10 T12/T11"]
    print("  gamma 0.5 (lab pooling rule C) -- the reading under which the three classes AGREE:")
    print(f"    Marksman  T11/T10  x{mm_e.sq:.3f}  (FC10, 1E)   x{mm_a.sq:.3f} (FC7, 1A)       +-{100 * mm_e.sig_round:.2f}% / +-{100 * mm_a.sig_round:.2f}% rounding")
    print(f"    Marksman  T12/T11  x{mm_d.sq:.3f}  (Starfire ramp; {mm_d.sq_rng[0]:.3f} if the losses were even)")
    print(f"    Lancer    T11/T10  x{l1.sq:.3f}  (c_IF 0.5)    T12/T11 x{l2.sq:.3f}")
    ci = lancer_steps(c, c_if=1 / 3)
    print(f"      with c_IF = 1/3 (the 1/1.5 divisor reading of 'half damage'): T11/T10 x{ci[0].sq:.3f}, T12/T11 x{ci[1].sq:.3f}")
    s0 = shield_corrected(c, 0.0, 0.0)
    s1 = shield_corrected(c, 1.0, 0.0)
    sb = shield_corrected(c, 0.13, 0.47)
    print(f"    Infantry  T11/T10  x{i1.sq:.3f}  (raw; x{s1[0]:.3f} if the shield block is total; x{sb[0]:.3f} at c 0.13, b 0.47)")
    print(f"    Infantry  T12/T11  x{i2.sq:.3f}  (raw; x{s1[1]:.3f} if the shield block is total; x{sb[1]:.3f} at c 0.13, b 0.47)")
    print("  gamma 1 (brief convention): Marksman " f"{mm_e.lin:.3f} / {mm_d.lin:.3f} (Starfire; {mm_d.lin_rng[0]:.3f} even), Lancer {l1.lin:.3f} / {l2.lin:.3f}, "
          "Infantry as above (no attrition)")
    print("  What the engines carry today (T12 = T11 + 3 on every stat; tiers above T10 take the T10 rung of G_l): the "
          "displayed-product step")
    for cls in ("Marksman", "Lancer", "Infantry"):
        p1, p2 = readings(cls, 10, 10, 11)["Defense x Health"], readings(cls, 10, 11, 12)["Defense x Health"]
        print(f"    {cls:9s} T11/T10 x{p1:.3f}  T12/T11 x{p2:.3f}")
    print("  Uncertainty and label of each recommended factor (central = gamma 0.5; 1 sigma = rounding; range = the "
          "systematic alternatives named):")
    rows = [("Marksman T11/T10 (FC10)", mm_e.sq, mm_e.sig_round, (mm_e.sq, mm_e.sq), "SUPPORTED (level fixed by the report; the count exponent is the lab's rule C, not measured at n = 5,000)"),
            ("Marksman T11/T10 (FC7, 1A)", mm_a.sq, mm_a.sig_round, mm_a.sq_rng, "SUPPORTED (5 troops; same exponent)"),
            ("Marksman T12/T11 (FC10)", mm_d.sq, mm_d.sig_round, mm_d.sq_rng, "SUPPORTED (Starfire ramp of the T12 battle's losses; 1.149 if even)"),
            ("Lancer T11/T10", l1.sq, l1.sig_round, (ci[0].sq, l1.sq), "SUPPORTED (realised Incandescent Field procs; range = c_IF 1/3 .. 1/2)"),
            ("Lancer T12/T11", l2.sq, l2.sig_round, (ci[1].sq, l2.sq), "SUPPORTED (same)"),
            ("Infantry T11/T10", i1.sq, i1.sig_round, (s1[0], sb[0]), "SUPPORTED (no attrition; chance only through the shield: range c = 1 .. 0.13 with burst)"),
            ("Infantry T12/T11", i2.sq, i2.sig_round, (s1[1], s0[1]), "OPEN at the size of the shield block (1.12 if total); 1.17 if the block is small, which the other two classes favour")]
    for lab, v, sg, rg, tag in rows:
        print(f"    {lab:28s} x{v:.3f}  1 sigma {100 * sg:.2f}%  range x{min(rg):.3f} .. x{max(rg):.3f}   {tag}")
    t12 = {"Marksman": mm_e.sq * mm_d.sq, "Lancer": by["1I Lancer FC10 T12/T10"].sq, "Infantry": by["1G Infantry FC10 T12/T10"].sq}
    print("  T12 over T10 in total (gamma 0.5): " + ", ".join(f"{k} x{v:.3f}" for k, v in t12.items())
          + f"  (Marksman chained through the T11 panel conversion x1.384); displayed Defense x Health: Marksman / Lancer x{readings('Marksman', 10, 10, 12)['Defense x Health']:.3f}, "
          f"Infantry x{readings('Infantry', 10, 10, 12)['Defense x Health']:.3f}")
    print("  -> multiply the engine's current step by (measured / displayed): "
          f"Marksman / Lancer T11 x{mm_e.sq / readings('Marksman', 10, 10, 11)['Defense x Health']:.3f}, "
          f"T12 x{mm_d.sq / readings('Marksman', 10, 11, 12)['Defense x Health']:.3f}; "
          f"Infantry T11 x{i1.sq / readings('Infantry', 10, 10, 11)['Defense x Health']:.3f}, "
          f"T12 x{i2.sq / readings('Infantry', 10, 11, 12)['Defense x Health']:.3f}")
    print()


def main() -> None:
    c = counters()
    steps = all_steps(c)
    section_checks(c)
    section_ladders(c, steps)
    section_readings(steps)
    section_class_equality(steps)
    section_context(c)
    section_crosschecks(c, steps)
    section_shield(c)
    engine_replay_1g()
    section_recommendation(c, steps)


if __name__ == "__main__":
    main()
