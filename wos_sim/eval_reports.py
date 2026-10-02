"""Run every normalized real battle through the PRODUCTION engine path
(api.predict, engine=turn) and tabulate engine-vs-reality. REPORT ONLY since
2026-10-02: these 13 real battles are Type 2 (procs, one sample each) and never
decide a gate (`py -m wos_sim.backtest` prints them with the IMPOSSIBLE flag).

    py -m wos_sim.eval_reports            # full engine-vs-reality table
"""
from __future__ import annotations

from wos_sim.normalize_reports import golden_anchors
from wos_sim.predictor import api, serialize

# 2026-10-02 (Martin): the 13 real army battles are REPORT ONLY. The winner lock that lived here
# (`golden_regression`, reading data/golden_baseline.json) is retired: the blocking gate is the Type-1 lab
# corpus (wos_sim/lab_gate.py, `py -m wos_sim.backtest`); golden_baseline.json is a historical record.


def evaluate(n: int = 200, seed: int = 4471):
    rows = []
    for aid, scen, exp in golden_anchors():
        own = serialize.profile_from_dict(scen["own"])
        enemy = serialize.profile_from_dict(scen["enemy"])
        fc = api.predict(own, enemy, n=n, seed=seed, params={"engine": "turn"})
        eng_winner = "own" if fc.p_win.p >= 0.5 else "enemy"
        own_surv = 1.0 - fc.army_losses["own"].median / 100.0
        near_even = "coin" if fc.p_win.p not in (0.0, 1.0) or "coin_flip" in (fc.engine_note or "") else ""
        # honest near-even flag: read the Forecast's own flag fields. The note-text
        # match used before 2026-09-28 ("near-even" in engine_note) was satisfied by
        # the directional note "... this battle is not near-even" (winprob_calibrated,
        # since 41a17ea), so every miss counted as flagged and the silent-miss gate
        # could never fail (Gen-16 QA gate Round 2, R2-MAJOR-1).
        near = "Y" if (bool(getattr(fc, "near_even", False))
                       or str(getattr(fc, "confidence", "")) == "coin_flip") else "-"
        rows.append({
            "id": aid, "real": exp["real_winner"], "eng": eng_winner,
            "match": eng_winner == exp["real_winner"],
            "p_win": fc.p_win.p, "eng_own_surv": own_surv,
            "real_own_surv": exp["own_surv_frac"], "near_even": near,
            "role": exp.get("own_role"),
        })
    return rows


def main():
    rows = evaluate()
    print(f"{'id':9} {'role':9} {'REAL':6} {'ENGINE':6} {'match':6} "
          f"{'p_win':>6} {'eng_surv':>8} {'real_surv':>9} near-even")
    n_match = 0
    for r in rows:
        mark = "OK" if r["match"] else "**MISS**"
        n_match += r["match"]
        print(f"{r['id']:9} {r['role']:9} {r['real']:6} {r['eng']:6} {mark:8} "
              f"{r['p_win']:6.2f} {r['eng_own_surv']*100:7.1f}% {r['real_own_surv']*100:8.1f}% "
              f"  {r['near_even']}")
    print(f"\nWINNER match: {n_match}/{len(rows)}")
    misses = [r for r in rows if not r["match"]]
    if misses:
        near = [r for r in misses if r["near_even"] == "Y"]
        print(f"  misses: {[r['id'] for r in misses]}")
        print(f"  of which flagged near-even/coin-flip (honest miss): {[r['id'] for r in near]}")
        print(f"  NOT flagged (silent wrong-winner - the dangerous ones): "
              f"{[r['id'] for r in misses if r['near_even'] != 'Y']}")


if __name__ == "__main__":
    main()
