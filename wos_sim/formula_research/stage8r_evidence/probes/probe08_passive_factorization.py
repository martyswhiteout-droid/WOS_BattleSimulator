"""probe08: out-of-sample test of the passive-corrected factorisation.

The two never-measured K cells (Lan->Lan, MM->Lan) are filled today by
K_F[d]*K_G[t] (no counter term).  probe04(b) shows the six measured cells
factorise to <=2.2 % once the game's +10 % counter passive (Inf->Lan, Lan->MM,
MM->Inf) is taken out of f*g.  That reading fills the two cells as
    K(Lan->Lan) = f(Lan) * g(Lan),   K(MM->Lan) = f(MM) * g(Lan)
with g(Lan) = 22.43*1.10 and f = geometric mean of each dealer's two passive-
corrected estimates.  Neither cell's value uses any row it is tested on.
This script monkeypatches stage6_tables.K IN MEMORY ONLY (no file is written),
re-runs the repo's own stage6_validate, and prints the rows whose verdict moves.
"""
import contextlib
import io
import math
import re

from wos_sim.formula_research import stage6_tables as t6

meas = {k: v["value"] for k, v in t6.K_CELLS.items()}
g_lan = meas[("Infantry", "Lancer")] * 1.10
g_inf = meas[("Infantry", "Infantry")]
g_mm = meas[("Infantry", "Marksman")]
f_lan = math.sqrt((meas[("Lancer", "Marksman")] * 1.10 / g_mm) * (meas[("Lancer", "Infantry")] / g_inf))
f_mm = math.sqrt((meas[("Marksman", "Infantry")] * 1.10 / g_inf) * (meas[("Marksman", "Marksman")] / g_mm))
NEW = {("Lancer", "Lancer"): f_lan * g_lan, ("Marksman", "Lancer"): f_mm * g_lan}
_orig_K = t6.K


def K_patched(dealer_cls, target_cls):
    if (dealer_cls, target_cls) in NEW:
        return NEW[(dealer_cls, target_cls)], "factorized"
    return _orig_K(dealer_cls, target_cls)


def run():
    from wos_sim.formula_research import stage6_validate as v
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            v.main()
        except SystemExit:          # the validator exits 1 on its two standing gate FAILs
            pass
    return buf.getvalue().splitlines()


def main():
    print("cells: current factorised  Lan->Lan %.2f  MM->Lan %.2f" %
          (_orig_K("Lancer", "Lancer")[0], _orig_K("Marksman", "Lancer")[0]))
    print("       passive-corrected   Lan->Lan %.2f  MM->Lan %.2f" % (NEW[("Lancer", "Lancer")], NEW[("Marksman", "Lancer")]))
    base = run()
    t6.K = K_patched
    try:
        new = run()
    finally:
        t6.K = _orig_K
    keys = ("Lan->Lan", "Lan->Mar", "Mar->Lan", "WRONG", "CORRECT", "COIN_FLIP", "W6 gate", "D6 factorized",
            "LabRat_1v1_T1LanvT1MM", "Alpaca_1v1_FC1T1LanvT1Lan", "OVERALL")
    print("\n--- baseline lines ---")
    for ln in base:
        if any(k in ln for k in keys):
            print(ln)
    print("\n--- with the passive-corrected cells ---")
    for ln in new:
        if any(k in ln for k in keys):
            print(ln)


if __name__ == "__main__":
    main()
