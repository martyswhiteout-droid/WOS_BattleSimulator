"""Re-read the Wu Ming ladder of 2026-09-11 against the DIVIDE-RULE readings of damage taken (2026-10-02).

The 09-11 script (`dt_stacking_wuming_20260911.py`, NOT edited here) tested three families written as
literal reductions: additive (1 - SUM x), multiplicative PROD(1 - x) and the engine's gamma form, and accepted
PROD(1 - x) under its pre-registered +-5 % rule, with a note that every rung sat 2.8-4.5 % BELOW that curve.
The Ahmose ladder (AV01-AV03, `ahmose_viper_20261002.py`) later measured a single cut as a DIVIDER, 1/(1 + x),
not a literal 1 - x.  This script asks the one question that is left for the Wu Ming data: with cuts as
dividers, do two cuts that are active together add inside ONE divisor, or does each cut divide on its own?

Readings, as the multiple of the kill clock (clock ~ D*H*M_DT, the 09-11 model; attacker constant):
    pooled      one divisor:        M = 1 + SUM x              (the lab-law reading)
    per cut     one divisor each:   M = PROD (1 + x_i)
    literal     the 09-11 product:  M = PROD 1 / (1 - x_i)     (the form GAME_RULES s.3 recorded as MEASURED)
Rungs are the five single-step comparisons of the 09-11 script (captain Wu Ming -10 / -15 %, joiner -10 / -15 %).
All five rungs are PERMANENT cuts; a timed cut overlapping a permanent one is not in this data.

Nothing is fitted.  Usage: py -m wos_sim.formula_research.dt_pooled_divisor_wuming_20261002
"""
from __future__ import annotations

from wos_sim.formula_research.dt_stacking_wuming_20260911 import dh, load

READINGS = ("pooled", "per cut", "literal")


def _mult(reading: str, cuts) -> float:
    if reading == "pooled":
        return 1.0 + sum(cuts)
    if reading == "per cut":
        out = 1.0
        for x in cuts:
            out *= 1.0 + x
        return out
    out = 1.0
    for x in cuts:
        out /= 1.0 - x
    return out


def rungs():
    """[(name, observed multiple, {reading: predicted multiple})] -- the observed multiples come only from the
    reports' turn counts and defender panels (D*H correction as in the 09-11 script)."""
    b = load()
    corr = dh(b["B3"]) / dh(b["B1"])
    spec = [
        ("(a) B1->B3  captain -15 %   (D*H-corrected)", (b["B3"]["turns"] / b["B1"]["turns"]) / corr, (), (0.15,)),
        ("(b) B3->B4  + joiner -10 % on captain -15 %", b["B4"]["turns"] / b["B3"]["turns"], (0.15,), (0.15, 0.10)),
        ("(c) B3->B5  + joiner -15 % on captain -15 %", b["B5"]["turns"] / b["B3"]["turns"], (0.15,), (0.15, 0.15)),
        ("(d) B2->B6  captain -10 % -> -15 %", b["B6"]["turns"] / b["B2"]["turns"], (0.10,), (0.15,)),
        ("(e) B4->B5  joiner -10 % -> -15 %", b["B5"]["turns"] / b["B4"]["turns"], (0.15, 0.10), (0.15, 0.15)),
    ]
    out = []
    for name, obs, before, after in spec:
        out.append((name, obs, {r: _mult(r, after) / _mult(r, before) for r in READINGS}))
    return out


def worst_errors():
    """{reading: worst |predicted / observed - 1| over the five rungs}."""
    worst = {r: 0.0 for r in READINGS}
    for _name, obs, pred in rungs():
        for r in READINGS:
            worst[r] = max(worst[r], abs(pred[r] / obs - 1.0))
    return worst


def main():
    print("Wu Ming ladder (2026-09-11), five rungs: observed multiple of the kill clock vs three readings of the cuts\n")
    print(f"{'rung':48s} {'observed':>9s}" + "".join(f"{r:>16s}" for r in READINGS))
    for name, obs, pred in rungs():
        print(f"{name:48s} {obs:9.4f}" + "".join(f"{pred[r]:8.4f} ({pred[r] / obs - 1:+5.1%})" for r in READINGS))
    w = worst_errors()
    print("\nworst error over the five rungs: " + ", ".join(f"{r} {w[r]:.1%}" for r in READINGS))


if __name__ == "__main__":
    main()
