"""DIAGNOSTIC probe (report only, nothing fitted): one lab-engine run of a battle with its inputs and per-class survivors."""
import sys, time, importlib.util, json
from collections import Counter
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

bid = sys.argv[1] if len(sys.argv) > 1 else "B00023"
battles = {b["id"]: b for b in er.build()}
b = battles[bid]
m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
bb = adapters.battle_from_real(m)
for role in ("att", "def"):
    print(role, "army:")
    for s in bb[f"{role}_army"]:
        print("   ", s["cls"], "T", s["tier"], "FC", s["fc"], "n", s["count"], {k: round(v, 1) for k, v in s["eff"].items()})
    kit = bb[f"{role}_kit"] or {}
    print("   kit keys", list(kit))
    hc = kit.get("hero_channels")
    if hc:
        for e in hc.entries:
            print("     ", e)
    print("   t12", kit.get("t12_levels"))
print("notes", bb["notes"])
t0 = time.time()
r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=0, beyond_table="t10_standin"))
print("time", round(time.time() - t0, 2))
print("winner", r.winner, "turns", r.turns, "surv", r.survivors, "regimes", r.regimes)
for side, deaths in (("att", r.att_deaths), ("def", r.def_deaths)):
    c = Counter(cls for _, cls in deaths)
    print(side, "deaths by class", dict(c))
    # first / last death turn per class
    first = {}; last = {}
    for t, cls in deaths:
        first.setdefault(cls, t); last[cls] = t
    print("   first", first, "last", last)
print("hero triggers", {k: v for k, v in r.hero_triggers.items()})
print("troop triggers", r.troop_triggers)
print("damage_by_source", {k: round(v, 1) for k, v in r.damage_by_source.items()})
print("ambush", r.ambush_strikes)
print("abstain", r.abstain)
print("flags", sorted(set(r.provenance.flags))[:40] if hasattr(r.provenance, 'flags') else None)
