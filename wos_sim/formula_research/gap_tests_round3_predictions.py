"""Frozen expectations for round 3 of the gap tests (sheet EXPERIMENT_GAP_TESTS_2026-10-12.md, version 10, 2026-10-18).

Reads the recorded reports and the troop table only; nothing is fitted.  For each tier ladder it prints the two
readings a battle can tell apart -- the stats' own ratio (Attack x Lethality for how hard a troop hits, Defense x
Health for how hard it is to kill) and the pattern measured so far (T11 over T10 Marksmen 1.174 to kill = Defense +
Health; T12 over T11 1.18 hitting, 1.02 to 1.08 to kill) -- plus the Wayne copies readings and a rough length check.
Run:  py wos_sim/formula_research/gap_tests_round3_predictions.py
"""
from __future__ import annotations

import glob
import io
import json
import os

from wos_sim.troop_catalog import troop_base_stats

DIR = os.path.join(os.path.dirname(__file__), "..", "data", "experiments", "Lab tests for the eight open gaps")


def base(tier: int, cls: str) -> dict:
    a, d, l, h = troop_base_stats(tier, 10, cls).values()          # catalog order: Attack, Defense, Lethality, Health
    return {"A": a, "D": d, "L": l, "H": h}


def turns(bid: str) -> int:
    d = json.load(io.open(glob.glob(os.path.join(DIR, f"*_{bid}.json"))[0], encoding="utf-8"))
    return d["turn_inference"]["turns"]


def main() -> None:
    print("== Tier ladders at Fire Crystal 10 (the whale's troops)")
    for cls in ("Lancer", "Infantry", "Marksman"):
        s = {t: base(t, cls) for t in (10, 11, 12)}
        for lo, hi in ((10, 11), (11, 12)):
            hit = s[hi]["A"] * s[hi]["L"] / (s[lo]["A"] * s[lo]["L"])
            hit_add = (s[hi]["A"] + s[hi]["L"]) / (s[lo]["A"] + s[lo]["L"])
            kill = s[hi]["D"] * s[hi]["H"] / (s[lo]["D"] * s[lo]["H"])
            kill_add = (s[hi]["D"] + s[hi]["H"]) / (s[lo]["D"] + s[lo]["H"])
            print(f"  {cls:8s} T{hi} over T{lo}: hits  x{hit:.3f} (Attack x Lethality)  x{hit_add:.3f} (Attack + "
                  f"Lethality);  to kill  x{kill:.3f} (Defense x Health)  x{kill_add:.3f} (Defense + Health)")
    print("  measured so far: Infantry hitting T11/T10 x1.172, T12/T11 x1.183 (1C); Marksmen to kill T11/T10 x1.174 "
          "(1A, FC7), T12/T11 x1.02-1.08 (1D)")

    print("\n== Wayne copies (A A Ron's and TaMouThee's Wayne L4 on 17 October; a fourth character joins the RTS "
          "headquarters with 1 T1 Infantry, badge 6 or more, and Wayne L4)")
    s0, w1, w2 = turns("B00003"), turns("B00025"), turns("B00026")
    a = s0 / w1 - 1
    second = (s0 / w2 - 1) / a - 1
    print(f"  one Wayne {w1} turns (adds {a:.4f}), two {w2} (the second adds {second:.3f} of the first)")
    # the fourth character's T1 Infantry hits like the other three (all fight on Mr Garvey's stats; its badge only adds
    # Crystal Shield, which never fires because it is never hit): S0's three Infantry made 29 of the 1,513 normal-hit
    # kills (B00003 Battle Details), so one more lifts the normal hits by 29 / 3 / 1,513; the normal hits are 1,513 of
    # S0's 1,750 kills (Aisling's third skill makes the rest)
    inf = 1 + (29 / 3 / 1513) * (1513 / 1750)
    print(f"  the fourth character's T1 Infantry alone: x{inf:.4f} (its kills are read from Battle Details)")
    for label, f in (("each further copy adds the same as the second", 1 + a * (1 + 2 * second)),
                     ("each further copy shrinks by the same ratio", 1 + a * (1 + second + second ** 2)),
                     ("copies simply add (the engine today)", 1 + 3 * a)):
        print(f"  three Waynes, {label}: {s0 / f / inf:.1f} turns at a {s0}-turn standard battle (x{f * inf:.4f})")

    print("\n== Length check, the whale's single Infantry against the RTS headquarters (to size the battle)")
    s0_rate = 5000 / s0                                           # Müller T1 Infantry removed per turn, 17 October
    mu_dh = (1 + 1.897) * (1 + 1.107)                             # Müller's Infantry Defense x Health (bonus rows)
    wh_dh = (1 + 16.612) * (1 + 15.932)                           # the whale's Infantry without Gatot (B00021)
    for tier in (10, 11, 12):
        b = base(tier, "Infantry")
        tough = b["D"] * b["H"] / (4 * 6) * wh_dh / mu_dh         # in Müller T1 Infantry, by Defense x Health
        print(f"  T{tier}: about {tough / s0_rate:.0f} turns if Defense x Health holds")


if __name__ == "__main__":
    main()
