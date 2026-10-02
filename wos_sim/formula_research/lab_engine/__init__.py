"""Stage 8R / R0 -- the lab engine (design: wos_sim/formula_research/STAGE8R_DESIGN.md, sections 4-5).

ONE turn-by-turn simulation whose per-turn damage is the measured lab law (the frozen stage-6 tables,
the stage-6.7 hero folds, the stage6_gatot / stage6_hero_state Gatot kit, the stage6_lab_kits kits),
with a provenance record on every answer.  NOT wired into the app (R0): nothing outside
wos_sim/formula_research imports it.

    from wos_sim.formula_research.lab_engine import simulate, run_battle, Options
    res = simulate(att_army, def_army, att_kit, def_kit)            # one reading
    ans = run_battle(att_army, def_army, att_kit, def_kit)          # + branches side by side

Scoreboard: py -m wos_sim.formula_research.stage8r_scoreboard
"""
from .battle import run_battle, same_outcome, summary
from .engine import CAP_TURNS, Options, Result, simulate
from .provenance import Provenance

__all__ = ["CAP_TURNS", "Options", "Provenance", "Result", "run_battle", "same_outcome", "simulate",
           "summary"]
