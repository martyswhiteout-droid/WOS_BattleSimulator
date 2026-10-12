"""READ-OUT (report only): every built hero skill of a battle's lab channels -- trigger, troop, rows as the lab applies them."""
import sys, importlib.util, copy
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
from wos_sim.formula_research.lab_engine import Options, adapters
from wos_sim.formula_research.lab_engine import engine as E, heroes as Hh
from wos_sim.formula_research import stage5_composition as comp
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim import pvp_turn_engine as pte
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup
seen = set()
for bid in sys.argv[1:]:
    b = {x["id"]: x for x in er.build()}[bid]
    m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
    bb = adapters.battle_from_real(m)
    A = comp._norm_army(copy.deepcopy(bb["att_army"])); D = comp._norm_army(copy.deepcopy(bb["def_army"]))
    prov = Provenance()
    ch = E._hero_channels(A, D, bb["att_kit"], bb["def_kit"], Options(seed=0, beyond_table="t10_standin"), prov)
    for bl in ch.built:
        sk = bl.skill
        key = (sk.owner, sk.slot, sk.role)
        if key in seen:
            continue
        seen.add(key)
        tied = "UNTIED(no troops of its class)" if id(sk) in ch.untied else ""
        print(f"[{bid}] {sk.side:8s} {sk.role:7s} {sk.owner:9s} {sk.slot} L{bl.level} passive={sk.is_passive} troop={getattr(sk.troop,'value',sk.troop)} "
              f"freq={pte._skill_frequency(sk)} unit={getattr(pte._skill_trigger_unit(sk),'value',None)} p={pte._skill_probability(sk)} start={getattr(sk,'start_turn',None)} "
              f"dur={pte._skill_duration(sk)} bypass={[t.value for t in (sk.bypass_targets or ())]} {tied}")
        for r in sk.rows:
            lr = bl.level_rows[id(r)]
            lab, st = Hh.channel_of(sk, r, lr, bl.level)
            print(f"      {getattr(r.attribute,'value',r.attribute)} side={getattr(r.side,'value',r.side)} recv={getattr(r.receiver,'value',r.receiver)} "
                  f"tgt={r.specific_target} val={pte._row_amount(lr):+.3f} cat={getattr(r.damage_category,'value',r.damage_category)} -> [{st}] {lab[:120]}")
