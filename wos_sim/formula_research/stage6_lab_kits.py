"""Stage 6.9 -- LAB-BATTLE HERO KITS for the deterministic law (2026-10-02).

What this module is: the three heroes whose skills the Health ladder (H01-H11) and the
Ahmose Viper-Formation ladder (AV01-AV03) exercised, written as the two effects the law
needs -- a HEALTH PILE and DAMAGE-TAKEN CUTS -- plus the per-turn schedule the cuts run on.

    effective Health  = base x (1 + panel) x (1 + SUM of hero Health skills)      GAME_RULES s.6t
    a cut x of damage taken passes 1/(1 + x); cuts ACTIVE ON THE SAME TURN add
    inside ONE divisor:  pass(turn) = 1 / (1 + SUM x_active(turn))               GAME_RULES s.6t / s.6u

    the target dies on the first turn T whose cumulative pass reaches the pool the
    law computes in undefended turns:  SUM_{k<=T} pass(k) >= t_law   (the law's clock
    is the number of turns with NO cut; a cut stretches it turn by turn)

MEASURED vs PRESUMED (stated per element, never blended):
  * MEASURED  Health skills ADD in one pile that multiplies the panel (Eleonora S1 L4 +
              Patrick S1 L1 / L2: H01-H11, `health_pools_20261001`).
  * MEASURED  a single cut passes 1/(1+x) up to x = 0.40 (Ahmose S1 L1 / L2 / L3, 2 turns
              in 5: AV01-AV03; the literal 1-x form is rejected by 11 turns) and 1/(1+0.08)
              (Eleonora S2 L4, always on).
  * MEASURED  the Ahmose counter floor((turns + 1) / 5): first trigger on turn 4.
  * SUPPORTED by two independent ladders, but the reading was CHOSEN after seeing H01-H10:
              cuts active on the same turn add inside ONE divisor.  (1) Eleonora's two cuts
              (8 % always + 20 % on 2 turns in 5): the pooled reading fits H01-H10 to <= 2
              turns, one divisor each misses by up to 6 (the cell G_w that anchors that
              comparison was taken from H11, the one battle with no cut).  (2) The Wu Ming
              ladder of 2026-09-11 (captain + joiner, five rungs, PERMANENT cuts only):
              pooled 1/(1 + SUM x) worst error 0.7 %, one divisor per cut 2.4 %, the product
              of (1 - x) 4.8 % (`dt_pooled_divisor_wuming_20261002.py`, which re-reads that
              folder without touching the 09-11 script).  A timed cut overlapping a
              permanent one is measured by Eleonora's pair alone.
  * PRESUMED  the WINDOW of a timed cut: active on the trigger turn and the next one.
              The lab counts cannot tell this from "the two turns after" (the pool
              intervals are identical); the choice moves a prediction by at most one turn.
  * NOT MODELLED  the heroes' OFFENSE skills (Eleonora S2 Marksman damage / S3 damage
              dealt, Patrick S2 Attack, Ahmose S2 / S3).  They shorten THEIR OWN SIDE's clock
              by an amount the law does not compute, and that clock is used in two places:
              as the REVERSE clock of a winner call when the lab hero is on the LOSING side,
              and as the ANSWERED turn count when the lab hero is on the WINNING side (the
              winner's clock is the loser's death turn).  The router's validity guard
              (`type1_router._unsupported_winner`, which only ever turns a validated answer
              into an abstain and never changes a clock) therefore (a) abstains when the
              WINNING side carries any lab hero (`offense_skills_present`: its own offense is
              not in the answered turns), and (b) validates a call with a LOSING lab hero only
              if every offense level is recorded (`offense_missing`; Ahmose S2 / S3 are not in
              AV01-AV03) and the law's clock margin exceeds the largest offense multiplier
              those skills could have at their RECORDED levels (`offense_multiplier_bound`,
              ladders from the hero catalog rows cited at `OFFENSE_LADDERS`).

Levels: the law accepts ONLY (hero, skill, level) combinations that a recorded battle
exercised (`SKILLS[...].measured`).  A level outside that set, or a level the profile does
not record, DECLINES the input (`LabKitDecline`) -- it is never filled in.

The kit descriptor this module returns is the plain dict `stage5_composition` reads:
    {"health_pile": float, "dt_cuts": [ {x, first, period, length, who}, ... ], "lab_heroes": {...}}
"""
from __future__ import annotations

import glob
import json
import math
import os
from dataclasses import dataclass

#: absolute guard against float noise when a pool is an exact integer (e.g. 458.00000000000006)
EPS = 1e-9
#: hard stop for the per-turn loop (the law's global cap is 1500 turns)
_LOOP_LIMIT = 20000


class LabKitDecline(ValueError):
    """The input is outside what the lab ladders measured; the router must decline it."""


@dataclass(frozen=True)
class Skill:
    kind: str                    # "health" | "cut_always" | "cut_timed"
    ladder: tuple                # value per level 1..5 (the hero catalog's ladder)
    measured: tuple              # levels a recorded battle exercised
    classes: tuple = ("Infantry",)
    first: int | None = None     # first trigger turn (timed cuts)
    period: int | None = None    # turns between triggers
    length: int | None = None    # turns a trigger stays active
    source: str = ""


_PCT5 = (0.05, 0.10, 0.15, 0.20, 0.25)

#: (normalized hero, slot) -> modeled skill.  Ladders: wos_sim/data/skill_display/hero_skills.json.
SKILLS = {
    ("eleonora", 1): Skill("health", _PCT5, (4,), ("Infantry", "Lancer", "Marksman"),
                           source="Scorching Sun: Health +20 % at L4 (H01-H11 README + report JSON)"),
    ("eleonora", 2): Skill("cut_always", (0.02, 0.04, 0.06, 0.08, 0.10), (4,),
                           source="Solaris Nexus: Infantry damage taken -8 % at L4 (report JSON)"),
    ("eleonora", 3): Skill("cut_timed", _PCT5, (4,), ("Infantry", "Lancer", "Marksman"),
                           first=5, period=5, length=2,
                           source="Soaring Flame: -20 % damage taken for 2 turns every 5 Infantry attacks at L4; "
                                  "counter = floor(turns / 5) in H01-H09"),
    ("patrick", 1): Skill("health", _PCT5, (1, 2), ("Infantry", "Lancer", "Marksman"),
                          source="Super Nutrients: Health +5 % at L1 (H04/H06/H08), +10 % at L2 (H09, tooltip; H10)"),
    ("ahmose", 1): Skill("cut_timed", (0.10, 0.25, 0.40, 0.55, 0.70), (1, 2, 3), ("Infantry",),
                         first=4, period=5, length=2,
                         source="Viper Formation: Infantry damage taken -10 / -25 / -40 % for 2 turns; "
                                "counter = floor((turns + 1) / 5) (AV01-AV03, Norah_Ahmose A01-A06)"),
}

#: offense skills of the same heroes -- present in the lab battles, NOT in the law
UNMODELLED_OFFENSE = {
    "eleonora": "S2 Marksman damage dealt, S3 damage dealt +5..25 %",
    "patrick": "S2 Attack +5..25 %",
    "ahmose": "S2 Infantry damage dealt, S3 damage per attack / target damage taken",
}

LAB_HEROES = frozenset(UNMODELLED_OFFENSE)
#: skill slots a hero's kit REQUIRES a recorded level for
_REQUIRED_SLOTS = {"eleonora": (1, 2, 3), "patrick": (1,), "ahmose": (1,)}
#: skill slots that are the hero's OFFENSE (not in the law): they shorten that side's own clock by an amount
#: the law does not compute.  A winner call needs their levels RECORDED (see `offense_missing`).
OFFENSE_SLOTS = {"eleonora": (2, 3), "patrick": (2,), "ahmose": (2, 3)}


def norm_level_tuple(levels):
    """[l1, l2, l3] (any length 1-3, ints or None) -> a 3-tuple, or None if malformed."""
    if not isinstance(levels, (list, tuple)) or not 1 <= len(levels) <= 3:
        return None
    out = []
    for v in levels:
        if v is not None and (isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 5):
            return None
        out.append(v)
    return tuple(out) + (None,) * (3 - len(out))


def offense_missing(heroes: dict) -> list:
    """['ahmose S2', ...]: offense skills of the given lab heroes whose level is NOT recorded.
    `heroes` = {normalized name: (l1, l2, l3)}, as in the kit's `lab_heroes`."""
    out = []
    for hero in sorted(heroes):
        lv = norm_level_tuple(heroes[hero]) or (None, None, None)
        for slot in OFFENSE_SLOTS.get(hero, ()):
            if lv[slot - 1] is None:
                out.append(f"{hero} S{slot}")
    return out


def offense_skills_present(heroes: dict) -> list:
    """['ahmose S2 (level 5)', 'ahmose S3 (unrecorded)', ...]: every offense skill of the given lab heroes, recorded
    or not.  Each is outside the law's clock, so a side that carries any of them has a clock that is not the law's."""
    out = []
    for hero in sorted(heroes):
        lv = norm_level_tuple(heroes[hero]) or (None, None, None)
        for slot in OFFENSE_SLOTS.get(hero, ()):
            level = lv[slot - 1]
            out.append(f"{hero} S{slot} (" + (f"level {level}" if level is not None else "unrecorded") + ")")
    return out


#: Per-level value ladders of the offense skills that raise a side's DAMAGE, taken from the hero catalog
#: (`wos_sim/data/skill_display/hero_skills.json`, the same file the kit ladders come from; a test re-parses the
#: rows and compares).  Rows: heroes.Patrick.skills[skill_2] "increasing Attack by 5%/10%/15%/20%/25% for all troops";
#: heroes.Eleonora.skills[skill_3] "increasing all troops' damage dealt by 5%/10%/15%/20%/25% ... every 5 attacks made
#: by Infantry for 2 turns" (first ladder); heroes.Ahmose.skills[skill_2] "increasing their damage dealt by
#: 20%/40%/60%/80%/100%"; heroes.Ahmose.skills[skill_3] "increasing his infantries' damage per attack by
#: 12%/24%/36%/48%/60% and the target's damage taken by 5%/10%/15%/20%/25% for 1 turn".  Eleonora S2 (damage dealt
#: for her MARKSMEN, 2-10 %) is not listed: the lab kits accept Infantry deployments only.  Each entry is a list of
#: ladders; one factor (1 + ladder[level - 1]) per ladder.
OFFENSE_LADDERS = {
    ("patrick", 2): [(0.05, 0.10, 0.15, 0.20, 0.25)],
    ("eleonora", 3): [(0.05, 0.10, 0.15, 0.20, 0.25)],
    ("ahmose", 2): [(0.20, 0.40, 0.60, 0.80, 1.00)],
    ("ahmose", 3): [(0.12, 0.24, 0.36, 0.48, 0.60), (0.05, 0.10, 0.15, 0.20, 0.25)],
}


def offense_multiplier_bound(heroes: dict):
    """The largest factor by which the given lab heroes' offense skills could multiply their side's damage, at their
    RECORDED levels: the PRODUCT over every skill and every ladder of (1 + value) (a ceiling: timed skills are not on
    every turn and stacking is not known to be multiplicative).  1.0 for no lab hero; None if an offense level is not
    recorded (the caller abstains separately).  A validity guard, not a model: it is only ever compared with the law's
    clock margin and never enters a clock."""
    bound = 1.0
    for hero in sorted(heroes):
        lv = norm_level_tuple(heroes[hero]) or (None, None, None)
        for slot in OFFENSE_SLOTS.get(hero, ()):
            ladders = OFFENSE_LADDERS.get((hero, slot))
            if ladders is None:
                continue                                  # Eleonora S2: Marksman-only
            level = lv[slot - 1]
            if level is None:
                return None
            for ladder in ladders:
                bound *= 1.0 + ladder[level - 1]
    return bound


def build_kit(heroes: dict, deployed_cls: str) -> dict:
    """heroes: {normalized hero name: (l1, l2, l3)} for the lab heroes on ONE side.
    Returns the kit descriptor; raises LabKitDecline for anything the ladders did not measure."""
    if deployed_cls != "Infantry":
        raise LabKitDecline(f"deployed class {deployed_cls}: the lab ladders measured Infantry only")
    pile, cuts, used = 0.0, [], {}
    for hero in sorted(heroes):
        lv = norm_level_tuple(heroes[hero])
        if lv is None:
            raise LabKitDecline(f"{hero}: skill levels malformed")
        for slot in _REQUIRED_SLOTS[hero]:
            sk = SKILLS[(hero, slot)]
            level = lv[slot - 1]
            if level is None:
                raise LabKitDecline(f"{hero} skill {slot}: level not recorded")
            if level not in sk.measured:
                raise LabKitDecline(f"{hero} skill {slot} level {level}: no recorded battle exercised it "
                                    f"(measured levels {list(sk.measured)})")
            value = sk.ladder[level - 1]
            if deployed_cls not in sk.classes:
                continue                                  # e.g. a cut that is Infantry-only on a non-Infantry side
            if sk.kind == "health":
                pile += value
            elif sk.kind == "cut_always":
                cuts.append({"x": value, "first": None, "period": None, "length": None,
                             "who": f"{hero} S{slot}"})
            else:
                cuts.append({"x": value, "first": sk.first, "period": sk.period, "length": sk.length,
                             "who": f"{hero} S{slot}"})
        used[hero] = lv
    return {"health_pile": pile, "dt_cuts": cuts, "lab_heroes": used}


class DamageTakenSchedule:
    """Per-turn pass fraction of a target's incoming damage: pass(turn) = 1 / (1 + SUM x_active(turn)).
    Cuts active on the same turn add inside ONE divisor (PRESUMED -- see the module docstring)."""

    def __init__(self, cuts):
        self.cuts = tuple(cuts)

    def x_at(self, turn: int) -> float:
        total = 0.0
        for c in self.cuts:
            if c["first"] is None:
                total += c["x"]
            elif turn >= c["first"] and (turn - c["first"]) % c["period"] < c["length"]:
                total += c["x"]
        return total

    def pass_at(self, turn: int) -> float:
        return 1.0 / (1.0 + self.x_at(turn))

    def advance(self, t_prev: int, need: float) -> int:
        """Smallest turn T > t_prev whose cumulative pass since turn t_prev + 1 reaches `need`
        (undefended turns of damage); `t_prev` itself when need <= 0."""
        acc, t = 0.0, t_prev
        while acc < need - EPS:
            t += 1
            if t - t_prev > _LOOP_LIMIT:
                return t
            acc += self.pass_at(t)
        return t


def schedule_from_kit(kit):
    """DamageTakenSchedule for a kit dict, or None when the kit carries no cut."""
    cuts = (kit or {}).get("dt_cuts")
    return DamageTakenSchedule(cuts) if cuts else None


def ceil_turns(x: float) -> int:
    """ceil with an absolute 1e-9 guard so an exact integer pool is not pushed up one turn by float noise."""
    return max(0, math.ceil(x - EPS))


def apply_health_pile(eff: dict, kit) -> dict:
    """Return a COPY of an effective-stat dict with Health x (1 + pile); the input is never mutated."""
    pile = (kit or {}).get("health_pile")
    if not pile:
        return eff
    out = dict(eff)
    out["H"] = eff["H"] * (1.0 + pile)
    return out


# --------------------------------------------------------------------------- #
#  the cell: G_w for a T10 FC2 Infantry dealer (Gatot 3/2/2) against a T9 Infantry target
# --------------------------------------------------------------------------- #
HEALTH_FOLDER = os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data", "experiments",
    "Health_Eleanora_Patrick_2026-10-01"))


def _levels_from_report(side: dict) -> dict:
    out: dict = {}
    for s in side.get("hero_skills", []):
        name = "".join(ch for ch in str(s["hero"]).lower() if ch.isalnum())
        slot = int(str(s["slot"]).split()[-1])
        out.setdefault(name, [None, None, None])[slot - 1] = s.get("level")
    return out


def derive_pair_cell(folder: str | None = None) -> dict:
    """Recompute the T10-FC2 cell from the eleven H reports.

    For each battle the law gives t = u * G_w undefended turns (u = K * D*H_eff * G_l(9) / (A*L)); the
    kit's schedule turns that into turns; the observed count n means the cumulative pass first reached
    t on turn n, i.e. G_w in (S(n-1)/u, S(n)/u].  `joint` is the intersection of the eleven bands.
    The cell is taken from the joint band when it is non-empty, otherwise from H11's own band (the one
    battle with no skill: its band does not depend on any composition reading); value = band midpoint,
    the convention of the other measured cells (T7: 14.285 = midpoint of [14.097, 14.473])."""
    from wos_sim.formula_research import stage6_tables as s6
    folder = folder or HEALTH_FOLDER
    k, _ = s6.K("Infantry", "Infantry")
    gl, _ = s6.g_l("Infantry", 9)
    bands = {}
    for path in sorted(glob.glob(os.path.join(folder, "H[0-9][0-9]_*.json"))):
        d = json.load(open(path, encoding="utf-8"))
        bid = os.path.basename(path)[:3]
        a, de = d["attacker"], d["defender"]
        lv = {h: tuple(v) for h, v in _levels_from_report(de).items() if h in LAB_HEROES}
        kit = build_kit(lv, "Infantry") if lv else {"health_pile": 0.0, "dt_cuts": []}
        ea = s6.eff_stats("Infantry", 10, 2, a["stats_pct"]["Infantry"])
        ed = apply_health_pile(s6.eff_stats("Infantry", 9, None, de["stats_pct"]["Infantry"]), kit)
        u = k * ed["D"] * ed["H"] / (ea["A"] * ea["L"]) * gl
        n = d["turn_inference"]["turns"]
        sched = schedule_from_kit(kit)
        if sched is None:
            s_n, s_n1 = float(n), float(n - 1)
        else:
            s_n = sum(sched.pass_at(t) for t in range(1, n + 1))
            s_n1 = sum(sched.pass_at(t) for t in range(1, n))
        bands[bid] = (s_n1 / u, s_n / u, n)
    lo = max(b[0] for b in bands.values())
    hi = min(b[1] for b in bands.values())
    h11 = bands["H11"]
    if lo < hi:
        source, (c_lo, c_hi) = "joint", (lo, hi)
    else:
        source, (c_lo, c_hi) = "H11", (h11[0], h11[1])
    return {"bands": bands, "joint": (lo, hi), "joint_empty": not lo < hi, "joint_gap": lo - hi,
            "source": source, "band": (c_lo, c_hi), "value": 0.5 * (c_lo + c_hi)}


if __name__ == "__main__":      # py -m wos_sim.formula_research.stage6_lab_kits
    from wos_sim.formula_research import stage6_tables as s6
    d = derive_pair_cell()
    print("G_w(Inf, T10 FC2 dealer | Gatot 3/2/2, vs T9 Inf) -- per-battle feasible bands:")
    for bid, (lo, hi, n) in d["bands"].items():
        print(f"   {bid} obs {n:5d}  ({lo:.4f}, {hi:.4f}]")
    print(f"   JOINT ({d['joint'][0]:.4f}, {d['joint'][1]:.4f}]  "
          + ("EMPTY (gap %.4f)" % d["joint_gap"] if d["joint_empty"] else "non-empty"))
    print(f"   taken from {d['source']}: band ({d['band'][0]:.4f}, {d['band'][1]:.4f}]  midpoint {d['value']:.4f}")
    fro = s6.PAIR_CELLS[("Infantry", 10, 2, "Infantry", 9)]
    print(f"   frozen {fro['value']} band {fro['band']}  drift {d['value'] / fro['value'] - 1:+.4%}")
