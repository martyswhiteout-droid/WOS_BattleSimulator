"""DIAGNOSTIC probe 3 (report only): the turn-1 terms of every dealer class -> the enemy front stack, both directions:
the effective stats after the hero passives, K, G_w, G_l, the passive factor, t_unit, pooling P, rate, and the channel
factor split into its stat / damage-dealt / damage-taken parts.  Read from the engine's own objects; nothing changed."""
import sys, importlib.util, math
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.formula_research.lab_engine import engine as E, heroes as H
from wos_sim import pvp_turn_engine as pte
from wos_sim.models import StatType, DamageCategory
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

bid = sys.argv[1] if len(sys.argv) > 1 else "B00023"
TURN = int(sys.argv[2]) if len(sys.argv) > 2 else 1
b = {x["id"]: x for x in er.build()}[bid]
m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
bb = adapters.battle_from_real(m)
done = {}
orig = E._Direction._front_streams


def wrapped(self, turn):
    streams = orig(self, turn)
    if turn == TURN and self.X.name not in done:
        done[self.X.name] = True
        ch = self.chan
        live = [s for s in self.Y.stacks if s.n > 0]
        front = live[0]
        print(f"=== {self.X.name} -> {self.Y.name} front stack {front.cls} T{front.tier} n={front.n} eff={ {k: round(v) for k, v in front.eff.items()} }")
        tot = 0.0
        for s, r in self.rate_parts(front):
            t1 = self.clock[(s.idx, front.idx)]
            xs, ys = H.SIDE[self.X.name], H.OTHER[H.SIDE[self.X.name]]
            td, tt = H.CLS[s.cls], H.CLS[front.cls]
            mm, bs = ch.mods, ch.base
            def rr(side, troop, stat):
                return pte._stat_multiplier(mm, side, troop, stat) / pte._stat_multiplier(bs, side, troop, stat)
            statf = rr(xs, td, StatType.ATTACK) * rr(xs, td, StatType.LETHALITY) / (rr(ys, tt, StatType.DEFENSE) * rr(ys, tt, StatType.HEALTH))
            ddf = mm.dd_factor(xs, td, DamageCategory.NORMAL, tt)
            dtf = mm.dt_factor(ys, tt, DamageCategory.NORMAL)
            f = ch.factor(self.X.name, s.cls, front.cls)
            pile = ch.pile(self.X.name, s.cls)
            eff_rate = r * f * pile
            tot += eff_rate
            print(f"  {s.cls:9s} T{s.tier} n={s.n:8d} A={s.eff['A']:.0f} L={s.eff['L']:.0f} t_unit={t1:9.3f} rate={r:9.2f} "
                  f"timed-stat x{statf:.3f} dd x{ddf:.3f} dt x{dtf:.3f} (factor {f:.3f}) pile {pile:.3f} -> {eff_rate:9.2f}")
        print(f"  TOTAL front-stack troops per turn (no procs, no packets): {tot:.1f}")
    return streams


E._Direction._front_streams = wrapped
r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=0, beyond_table="t10_standin"))
print("winner", r.winner, r.turns)
