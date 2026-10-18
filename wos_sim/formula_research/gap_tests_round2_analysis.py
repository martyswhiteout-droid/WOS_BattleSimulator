"""Analysis of round 2 of the gap tests (B00027-B00031, ingested 2026-10-18; sheet EXPERIMENT_GAP_TESTS_2026-10-12.md v7).

Type 2 throughout (FC7 / FC10 Marksmen roll Volley and Crystal Gunpowder): nothing here is fitted; the readings are
ratios of recorded counts, with the chance part (Crystal Gunpowder's own Kills row) taken out where the report prints it.
Conventions (GAME_RULES 6v): turns = the Gatot second-skill count; a kill is an INJURED troop and the attackers split
35 / 65 injured / lightly injured, so Kills / 0.35 = troops removed; between hits only survivors fight.
Run:  py wos_sim/formula_research/gap_tests_round2_analysis.py
"""
from __future__ import annotations

import csv
import glob
import io
import json
import os

DIR = os.path.join(os.path.dirname(__file__), "..", "data", "experiments", "Lab tests for the eight open gaps")
KILL_SHARE = 0.35
STARFIRE_PER_TICK = 0.015            # level 3: 1.5 % every 5 turns (GAME_RULES 6e; wos_sim/t12.py)


def report(bid: str) -> dict:
    hits = glob.glob(os.path.join(DIR, f"*_{bid}.json"))
    assert len(hits) == 1, (bid, hits)
    return json.load(io.open(hits[0], encoding="utf-8"))


def counters() -> dict:
    out = {}
    with io.open(os.path.join(DIR, "TROOP_SKILL_COUNTERS.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            out[(r["report_id"], r["name"])] = (int(r["triggers"] or 0), int(r["kills"] or 0))
    return out


def side(d: dict, name_part: str) -> dict:
    return d["attacker"] if name_part in d["attacker"]["name"] else d["defender"]


def removed(s: dict) -> int:
    return s["injured"] + s["lightly_injured"] + s["losses"]


def starfire(turn: int, convention: str) -> float:
    """Starfire factor on the Marksmen's damage at `turn` (1-indexed). "t12" = wos_sim/t12.py (one stack from turn 1,
    one more every 5 turns); "late" = the first stack after 5 full turns."""
    ticks = (turn - 1) // 5 + 1 if convention == "t12" else turn // 5
    return 1 + STARFIRE_PER_TICK * ticks


def mean_starfire(turns: float, convention: str) -> float:
    n = int(round(turns))
    return sum(starfire(t, convention) for t in range(1, n + 1)) / n


def alive_sum(total_turns: int, total_removed: float, shape) -> float:
    """Sum over turns of the killers still standing, when `total_removed` of 5,000 go at a per-turn rate
    proportional to shape(t)."""
    w = [shape(t) for t in range(1, total_turns + 1)]
    scale = total_removed / sum(w)
    alive, acc = 0.0, 0.0
    for wt in w:
        alive += 5000 - acc                      # standing at the start of the turn
        acc += wt * scale
    return alive


def main() -> None:
    c = counters()

    print("== Test 1A: how hard T11 Marksmen are to kill, against T10 (A A Ron, 5 FC7 Marksmen, vs Müller + Gatot 2/2/2)")
    a1, a2 = report("B00002"), report("B00027")
    for d in (a1, a2):
        assert side(d, "Ron")["stats_pct"] == side(a1, "Ron")["stats_pct"], "A A Ron's panel differs"
        assert side(d, "ller")["stats_pct"] == side(a1, "ller")["stats_pct"], "Müller's panel differs"
    t1, t2 = a1["turn_inference"]["turns"], a2["turn_inference"]["turns"]
    r1, r2 = removed(side(a1, "ller")), removed(side(a2, "ller"))
    s1, s2 = t1 * (5000 - r1 / 2), t2 * (5000 - r2 / 2)
    print(f"  turns T10 {t1}, T11 {t2} (x{t2 / t1:.3f}); Müller removed {r1} and {r2}; with those losses spread evenly "
          f"the killers' work is x{s2 / s1:.3f} (one turn of rounding: +-{1 / t1 + 1 / t2:.1%})")
    print("  base stats FC7: Defense x Health 225 -> 306 = x1.360; Defense + Health 30 -> 35 = x1.167")

    print("\n== Test 1D redone: how hard T12 Marksmen are to kill, against T11 (the whale's single FC10 Marksman, vs "
          "Müller + Gatot 2/2/2)")
    d1, d2 = report("B00028"), report("B00029")
    assert side(d1, "Marty")["stats_pct"] == side(d2, "Marty")["stats_pct"]
    assert side(d1, "ller")["stats_pct"] == side(d2, "ller")["stats_pct"]
    t1, t2 = d1["turn_inference"]["turns"], d2["turn_inference"]["turns"]
    r1, r2 = removed(side(d1, "ller")), removed(side(d2, "ller"))
    flat = lambda t: 1.0                                              # noqa: E731
    w1 = alive_sum(t1, r1, flat)
    for label, shape in (("evenly", flat), ("growing with Starfire (t12.py)", lambda t: starfire(t, "t12"))):
        w2 = alive_sum(t2, r2, shape)
        print(f"  Müller's losses in the T12 battle {label}: T12 / T11 = x{w2 / w1:.3f}")
    print(f"  turns T11 {t1}, T12 {t2}; Müller removed {r1} and {r2} (the T11 battle's losses taken as even)")
    print("  base stats FC10: Defense x Health 420 -> 552 = x1.314; Defense + Health 41 -> 47 = x1.146")
    g1, g2 = c[("B00028", "Crystal Gunpowder II")], c[("B00029", "Crystal Gunpowder II")]
    n1 = (r1 - g1[1] / KILL_SHARE) / t1
    n2 = (r2 - g2[1] / KILL_SHARE) / t2
    sf2 = mean_starfire(t2, "t12")
    print(f"  as killers, Crystal Gunpowder taken out ({g1[0]} procs / {g1[1]} kills; {g2[0]} / {g2[1]}): removed per "
          f"turn T11 {n1:.2f}, T12 {n2:.2f} (x{n2 / n1:.3f}); over {t2} turns Starfire averages x{sf2:.3f}, leaving "
          f"x{n2 / n1 / sf2:.3f} for the T12 Marksman itself (base Attack x Lethality x1.222; T12 Infantry measured "
          f"x1.183 in test 1C)")

    print("\n== Test 6: does Starfire build up (whale 1 T12 Infantry + 1 T12 Marksman + Gatot 5/5/5, normal attack)")
    b1, b2, inf = report("B00030"), report("B00031"), report("B00009")
    t1, t2 = b1["turn_inference"]["turns"], b2["turn_inference"]["turns"]
    n1, n2 = side(b1, "ller")["troops"], side(b2, "ller")["troops"]
    print(f"  {n1} defenders in {t1} turns, {n2} in {t2}: {n1 / t1:.2f} and {n2 / t2:.2f} removed per turn "
          f"(x{(n1 / t1) / (n2 / t2):.3f}; without any build-up both would be the same)")
    g1, g2 = c[("B00030", "Crystal Gunpowder II")], c[("B00031", "Crystal Gunpowder II")]
    print(f"  Crystal Gunpowder: {g1[0]} procs in {t1} turns ({g1[0] / t1:.2f} a turn), {g1[1]} kills; {g2[0]} in {t2} "
          f"({g2[0] / t2:.2f} a turn), {g2[1]} kills -- the short battle was unlucky")
    inf_rate = 5000 / inf["turn_inference"]["turns"]                  # 1C-3: the same whale's T12 Infantry alone
    for dt in (-0.5, 0.0, 0.5):
        tt2 = t2 + dt
        m1 = (n1 - g1[1] / KILL_SHARE) / t1 - inf_rate
        m2 = (n2 - g2[1] / KILL_SHARE) / tt2 - inf_rate
        tag = "" if dt else "   <- the printed count"
        print(f"  battle 2 at {tt2} turns: Marksman's normal damage, long over short, x{m1 / m2:.3f}{tag}")
    for conv in ("t12", "late"):
        pred = mean_starfire(t1, conv) / mean_starfire(t2, conv)
        print(f"  Starfire level 3, 1.5 % every 5 turns ({conv}): predicts x{pred:.3f}")
    print(f"  (T12 Infantry alone, test 1C-3: {inf_rate:.2f} removed per turn, taken out above)")


if __name__ == "__main__":
    main()
