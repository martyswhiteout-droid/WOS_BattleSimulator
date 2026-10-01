"""Ahmose Viper Formation ladder of 2026-10-02 (AV01-AV03): does a damage-taken cut DIVIDE or is it literal?

Data: wos_sim/data/experiments/Ahmose_ViperFormation_2026-10-02 (three Type-1 reports).  Attacker [Lab]minimart
1 x T6 Infantry + Gatot (constant); defender [RTS]MartysOtherFarm 4 x T1 Infantry + Ahmose, Viper Formation at
level 1 / 2 / 3 (Infantry damage taken -10% / -25% / -40% for 2 turns of every 5).  Both panels are identical in
all three, so only the skill level changes.  Clock: Gatot Skill 2 count = 264 / 277 / 287.

The defender has a fixed pool of damage to absorb.  On a turn with the shield down it absorbs one unit; on a
shielded turn it absorbs g units:
    divide   g = 1 / (1 + x)        (-40% lets 71% through)
    literal  g = 1 - x              (-40% lets 60% through)
The battle ends on the first turn the absorbed total reaches the pool P (= the turn count with no shield).
P is the ONE unknown; a reading is consistent when a single P reproduces all three counts.

Shield timing: Ahmose's counter reads 53 / 55 / 57, and the 2026-09-29 ladder read 134 at 673 turns and 141 at
705.  All five equal floor((turns + 1) / 5): the skill triggers on turn 4, 9, 14, ... (after the fourth attack)
and the shield then covers 2 turns.  Both placements of those 2 turns are tried.

Usage: py -m wos_sim.formula_research.ahmose_viper_20261002
"""
from __future__ import annotations

import glob
import json
import os

FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "data", "experiments", "Ahmose_ViperFormation_2026-10-02")
CUT = {1: 0.10, 2: 0.25, 3: 0.40, 4: 0.55, 5: 0.70}


def load():
    rows = []
    for path in sorted(glob.glob(os.path.join(FOLDER, "AV[0-9][0-9]_*.json"))):
        d = json.load(open(path, encoding="utf-8"))
        s1 = [s for s in d["defender"]["hero_skills"] if s["hero"] == "Ahmose" and s["slot"] == "Skill 1"][0]
        rows.append({"id": os.path.basename(path)[:4], "level": s1["level"], "turns": d["turn_inference"]["turns"],
                     "triggers": s1["triggers"], "att": d["attacker"]["stats_pct"], "def": d["defender"]["stats_pct"]})
    return rows


def shielded(turn: int, first: int) -> bool:
    """Shield on 2 turns of every 5; `first` = the first shielded turn (4: trigger turn and the next; 5: the two after)."""
    return turn >= first and (turn - first) % 5 in (0, 1)


def turns_to_absorb(pool: float, g: float, first: int) -> int:
    total, t = 0.0, 0
    while total < pool - 1e-9:
        t += 1
        total += g if shielded(t, first) else 1.0
    return t


def pool_interval(turns: int, g: float, first: int):
    """All pools P for which the battle ends exactly on `turns`: (absorbed by turns-1, absorbed by turns]."""
    total = 0.0
    for t in range(1, turns):
        total += g if shielded(t, first) else 1.0
    return total, total + (g if shielded(turns, first) else 1.0)


def main():
    rows = load()
    same = all(r["att"] == rows[0]["att"] and r["def"] == rows[0]["def"] for r in rows)
    print("validity: both stat panels identical in all three reports: %s" % same)
    print("trigger counter vs floor((turns + 1) / 5): " + ", ".join(
        "%d turns -> %d (counter %d)" % (r["turns"], (r["turns"] + 1) // 5, r["triggers"]) for r in rows))
    print()
    for form, gfun in (("divide  g = 1/(1+x)", lambda x: 1.0 / (1.0 + x)), ("literal g = 1-x", lambda x: 1.0 - x)):
        for first in (5, 4):
            ivs = [pool_interval(r["turns"], gfun(CUT[r["level"]]), first) for r in rows]
            lo, hi = max(a for a, b in ivs), min(b for a, b in ivs)
            ok = lo < hi
            print("%-20s shield from turn %d: pool that reproduces each count: %s -> %s" % (
                form, first, "  ".join("L%d (%.1f, %.1f]" % (r["level"], a, b) for r, (a, b) in zip(rows, ivs)),
                "ONE pool fits all three: P in (%.2f, %.2f]" % (lo, hi) if ok else "NO common pool (gap %.1f turns)" % (lo - hi)))
            if ok:
                p = 0.5 * (lo + hi)
                print("%-20s   with P = %.1f: no shield %d turns; level 1-5 -> %s" % (
                    "", p, turns_to_absorb(p, 1.0, first),
                    ", ".join("%d" % turns_to_absorb(p, gfun(CUT[l]), first) for l in (1, 2, 3, 4, 5))))
    print()
    base = rows[0]["turns"]
    for form, gfun in (("divide", lambda x: 1.0 / (1.0 + x)), ("literal", lambda x: 1.0 - x)):
        f = {l: 5.0 / (3.0 + 2.0 * gfun(x)) for l, x in CUT.items()}
        print("%-8s long-run toughness factor by level: %s | from %d at level 1: level 2 -> %.1f, level 3 -> %.1f (observed %d, %d)"
              % (form, ", ".join("L%d x%.4f" % (l, f[l]) for l in (1, 2, 3, 4, 5)), base,
                 base * f[2] / f[1], base * f[3] / f[1], rows[1]["turns"], rows[2]["turns"]))


if __name__ == "__main__":
    main()
