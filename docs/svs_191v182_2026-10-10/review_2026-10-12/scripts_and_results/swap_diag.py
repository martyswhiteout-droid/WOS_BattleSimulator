"""DIAGNOSTIC ONLY (never a fit): the lab engine (no fudge, Options(beyond_table="t10_standin")) on chosen SvS battles,
with the recorded Lancer captain replaced by each of Karol / Estrella / Ursar / Dominic / Flora in the SAME slot.
The panel is final and carries the widgets (widgets_in_panel True), so the swap changes the captain's three SKILLS only;
his stat block and widget stay those of the recorded hero.  Reports the real winner's win fraction and median turns.
Usage: py swap_diag.py N B00024 B00010 ..."""
import sys, time, copy
from pathlib import Path
ROOT = Path(r"E:/WOS/Battle Simulator")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "docs" / "svs_191v182_2026-10-10"))
import engine_replay as E  # noqa
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

CAPS = ("Karol", "Estrella", "Ursar", "Dominic", "Flora")


def run(b, n, side_key=None, cap=None):
    att, dfn = copy.deepcopy(b["att"]), copy.deepcopy(b["def"])
    if side_key:
        s = att if side_key == "att" else dfn
        s["lead_heroes"] = {**s["lead_heroes"], "Lancer": cap}
    m = Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(dfn))
    bb = adapters.battle_from_real(m)
    wins, turns, sa, sd = 0, [], 0.0, 0.0
    for seed in range(n):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=seed, beyond_table="t10_standin"))
        wins += r.scored_winner == b["winner"]
        turns.append(r.turns)
        sa += r.survivors["attacker"] / b["att"]["troops_total"] / n
        sd += r.survivors["defender"] / b["def"]["troops_total"] / n
    turns.sort()
    return wins / n, turns[len(turns) // 2], sa, sd


def main():
    n = int(sys.argv[1])
    ids = sys.argv[2:]
    battles = {b["id"]: b for b in E.build()}
    for bid in ids:
        b = battles[bid]
        t0 = time.time()
        base = run(b, n)
        print(f"{bid} real winner {b['winner']}; recorded caps att {b['att']['lead_heroes']} def {b['def']['lead_heroes']}", flush=True)
        print(f"   recorded: real-winner fraction {base[0]:.2f}, median turns {base[1]}, mean survivors att {base[2]:.1%} def {base[3]:.1%}  ({time.time()-t0:.0f}s)", flush=True)
        for side_key in ("att", "def"):
            rec = b[side_key]["lead_heroes"].get("Lancer")
            for cap in CAPS:
                if cap == rec:
                    continue
                f, t, sa, sd = run(b, n, side_key, cap)
                print(f"   {side_key} Lancer {rec} -> {cap:8s}: real-winner fraction {f:.2f}, median turns {t}, mean survivors att {sa:.1%} def {sd:.1%}", flush=True)


if __name__ == "__main__":
    main()
