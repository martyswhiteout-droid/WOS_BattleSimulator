"""MANDATORY engine back-test. Run this BEFORE and AFTER any engine or TURN_PARAMS change:

    py -m wos_sim.backtest

Martin's decision of 2026-10-02 ("no fudge factors should exist and that includes anything that predates my
declaration"): the verdict depends ONLY on the deterministic lab corpus.

  * LAB GATE (blocking) - every row of the Type-1 corpus is turned into the profiles the app would receive and
    answered by the production facade (wos_sim/predictor/api.py: the deterministic router first, the army turn engine
    where it abstains). A row is REPRODUCED when the winner, the turn count (recorded interval +/- 1 turn) and the
    recorded survivors all match (definition: wos_sim/lab_gate.py and wos_sim/data/lab_baseline.json). The ratchet in
    wos_sim/data/lab_baseline.json lists the rows reproduced today: the verdict FAILS if any stops reproducing; newly
    reproduced rows print as IMPROVED and are added deliberately (--accept-improved). Per-family and per-status counts
    are printed.
  * REAL BATTLES (report only) - the 13 real army battles (Type 2: procs, one sample each) are printed with the
    simulated win fraction of the real winner (n >= 200), median turns, displayed win % and the coin-flip flag column,
    flagged IMPOSSIBLE when the real winner wins 0 of the runs (the 2026-07-09 rule: outside the entire distribution),
    with a line listing every CONFIDENT WRONG headline (displayed win % on the wrong side of 0.5, not flagged as a
    coin flip: display honesty stays visible). They never change the verdict. wos_sim/data/golden_baseline.json is a historical record, not a gate.
  * COMPOSITION MAGNITUDES (report only, printed as before) - the 4 hand-built Lv6 controlled matchups against their
    real survivor %. Their battles (exp7 / exp4 / exp5 / exp3a) entered the corpus as full-panel v2 rows in Stage 8R
    R4b (2026-10-02) and are scored by the lab gate like every other row; this table stays a printed record.
    Relative-only rows (the v9 ladders, no panel ever captured) print in their own status, RELATIVE ONLY.

Exit code 0 = PASS (the lab ratchet holds), 1 = FAIL (a reproduced lab row regressed or there is no baseline file).

    py -m wos_sim.backtest --accept-improved   # add the IMPROVED rows to lab_baseline.json (never removes one)
    py -m wos_sim.backtest --tag-sources       # refresh the SOURCE / EVIDENCE tags of the listed rows (adds none)
"""
from __future__ import annotations

import sys

from wos_sim import lab_gate

# Deterministic controlled experiments (Martin's in-game tests): the real
# attacker-survivor% for magnitude tracking. Winners are all correct already;
# these track how close the MAGNITUDE is (the open calibration target).
COMPOSITION_ANCHORS = {
    # 2026-07-25 CORRECTION (Stage 8.1): this row was MIS-PAIRED. Its profiles are
    # built from AP/DP below (Inf 199.2/192.0/119.7/119.3 vs 189.1/167.2/122.0/118.7)
    # -- those are the panels of exp7_alliance_garrison_mirror_20k.json, whose REAL
    # observed attacker survival is 30.2%. The old 24.0% target came from a DIFFERENT
    # battle (exp1_mirror_20k, panels 176.2/169.0/109.7/109.3). Stats and target
    # belonged to two different mirrors, so this line was unmeetable by construction.
    # (Report-only line, as it has been since 2026-07-25; since 2026-10-02 the whole verdict is the lab gate.)
    "mirror (inf v inf)":        30.2,
    "inf > lancer":              45.4,
    "inf < marksman":             4.9,
    "lancer > marksman":         42.0,
}


def _composition_rows():
    """Run the 4 controlled composition matchups (Lv6, no skills)."""
    from wos_sim.predictor import api
    from wos_sim.predictor.profiles import ClassQuality, SideProfile
    CL = ("Infantry", "Lancer", "Marksman"); ST = ("Attack", "Defense", "Lethality", "Health")
    AP = {"Infantry": {"Attack": 1.992, "Defense": 1.920, "Lethality": 1.197, "Health": 1.193},
          "Lancer": {"Attack": 2.057, "Defense": 1.86, "Lethality": 1.455, "Health": 1.441},
          "Marksman": {"Attack": 1.992, "Defense": 1.89, "Lethality": 1.391, "Health": 1.390}}
    DP = {"Infantry": {"Attack": 1.891, "Defense": 1.672, "Lethality": 1.22, "Health": 1.187},
          "Lancer": {"Attack": 1.891, "Defense": 1.607, "Lethality": 1.153, "Health": 1.126},
          "Marksman": {"Attack": 1.891, "Defense": 1.657, "Lethality": 1.312, "Health": 1.286}}

    def mk(role, cls, P):
        comp = {c: (10000 if c == cls else 0) for c in CL}
        return SideProfile(role=role, troops_total=10000, stats_mode="scouted",
                           formation={c: comp[c] / 10000 for c in CL},
                           formation_counts={c: float(comp[c]) for c in CL},
                           quality={c: ClassQuality(tier=6, fc=1) for c in CL},
                           panel={(c, s): P[c][s] for c in CL for s in ST},
                           panel_is_final=True, lead_heroes={}, joiners=[])
    pairs = [("mirror (inf v inf)", "Infantry", "Infantry"),
             ("inf > lancer", "Infantry", "Lancer"),
             ("inf < marksman", "Infantry", "Marksman"),
             ("lancer > marksman", "Lancer", "Marksman")]
    out = []
    for label, a, d in pairs:
        fc = api.predict(mk("rally", a, AP), mk("garrison", d, DP), n=1, seed=1,
                         params={"engine": "turn"})
        out.append((label, 100.0 - fc.army_losses["own"].median, COMPOSITION_ANCHORS[label]))
    return out


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    print("=" * 72)
    print(" MANDATORY ENGINE BACK-TEST - the lab gate (run before AND after any change)")
    print("=" * 72)

    # 1. LAB GATE (blocking) ---------------------------------------------------------
    res = lab_gate.run(update="--accept-improved" in argv, tag_sources="--tag-sources" in argv)
    print("\n[1] LAB GATE (BLOCKING) - every Type-1 corpus row through the production facade")
    lab_gate.print_lab_report(res["results"], res["corpus"], res["baseline"])
    print("\n[2] RATCHET - wos_sim/data/lab_baseline.json")
    lab_gate.print_ratchet(res["verdict"], res["results"], res["corpus"], res["baseline"])

    # 3. REAL BATTLES (report only) ----------------------------------------------------
    print(f"\n[3] REAL ARMY BATTLES - REPORT ONLY (Type 2; n >= {lab_gate.REAL_N} runs each)")
    lab_gate.print_real_report(lab_gate.real_battle_rows())

    # 4. COMPOSITION MAGNITUDES (report only) --------------------------------------------
    print("\n[4] COMPOSITION MAGNITUDES - controlled experiments (report only)")
    print(f"    {'matchup':22} {'engine surv%':>12} {'real surv%':>11}")
    for label, eng, real in _composition_rows():
        print(f"    {label:22} {eng:11.1f}% {real:10.1f}%")

    # 5. VERDICT ---------------------------------------------------------------------------
    v = res["verdict"]
    print("\n" + "=" * 72)
    if res["ok"]:
        print(" VERDICT: PASS - every lab row in the baseline still reproduces.")
        if v.get("dropped_source_accepted"):
            print(f"   (SOURCE rows retired explicitly via source_drops_accepted: {v['dropped_source_accepted']})")
        if v["improved"]:
            print(f"   IMPROVED ({len(v['improved'])} rows; add deliberately with --accept-improved): {v['improved']}")
        print("=" * 72)
        return 0
    print(" VERDICT: FAIL - DO NOT SHIP THIS CHANGE.")
    if v is None:
        print("   no wos_sim/data/lab_baseline.json (create it once with --accept-improved)")
    else:
        print(f"   DROPPED (reproduced in the baseline, not now): {v['dropped']}")
        if "dropped_evidence" in v:
            print(f"   of which EVIDENCE: {v['dropped_evidence']}; SOURCE: {v['dropped_source']} "
                  f"(accepted by a dated reason and a changed cell value: {v['dropped_source_accepted']})")
        if v.get("acceptances_refused"):
            print(f"   source_drops_accepted entries NOT honoured: {v['acceptances_refused']}")
        if v["missing_from_corpus"]:
            print(f"   (no longer in the corpus: {v['missing_from_corpus']})")
    print("=" * 72)
    return 1


if __name__ == "__main__":
    sys.exit(main())
