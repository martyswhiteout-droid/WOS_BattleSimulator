"""DIAGNOSTIC (report only): the lab engine's turn-1 terms for each battle -- each side's front stack after the hero
passives (D, H), its damage-taken factor, and each dealer class's share of the normal damage onto it, with the
damage-dealt factor.  Read from the engine's own objects in a one-turn run (Options(turn_limit=1)); nothing changed."""
import sys, importlib.util
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.formula_research.lab_engine import engine as E, heroes as H
from wos_sim.models import DamageCategory
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

IDS = sys.argv[1:] or ["B00009", "B00014", "B00016", "B00022", "B00023", "B00024", "B00025", "B00026",
                       "B00002", "B00005", "B00012", "B00021"]
bs = {x["id"]: x for x in er.build()}
orig = E._Direction._front_streams
out = {}


def wrapped(self, turn):
    streams = orig(self, turn)
    if turn == 1:
        ch = self.chan
        live = [s for s in self.Y.stacks if s.n > 0]
        front = live[0]
        n_front_cls = sum(s.n for s in live if s.cls == front.cls)
        per_cls = {}
        ddf = {}
        for s, r in self.rate_parts(front):
            f = ch.factor(self.X.name, s.cls, front.cls)
            per_cls[s.cls] = per_cls.get(s.cls, 0.0) + r * f
            ddf[s.cls] = ch.mods.dd_factor(H.SIDE[self.X.name], H.CLS[s.cls], DamageCategory.NORMAL, H.CLS[front.cls])
        dtf = ch.mods.dt_factor(H.OTHER[H.SIDE[self.X.name]], H.CLS[front.cls], DamageCategory.NORMAL)
        out[self.X.name] = dict(front=front.cls, D=front.eff["D"], H=front.eff["H"], dt=dtf, n_front=n_front_cls,
                                per_cls=per_cls, dd=ddf, total=sum(per_cls.values()))
    return streams


E._Direction._front_streams = wrapped
for bid in IDS:
    b = bs[bid]
    m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
    bb = adapters.battle_from_real(m)
    out.clear()
    simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=0, beyond_table="t10_standin", turn_limit=1))
    a, d = out["att"], out["def"]       # a = the rally dealing onto the garrison front
    # front-class clock in turns at turn-1 rates (no procs, no packets): front troops / troops per turn
    ca = d["n_front"] / d["total"] if d["total"] else float("inf")      # turns for the garrison to kill the rally front
    cd = a["n_front"] / a["total"] if a["total"] else float("inf")      # turns for the rally to kill the garrison front
    def fmt(x):
        return " ".join(f"{c[:3]} {v / x['total']:.0%}" for c, v in sorted(x["per_cls"].items()))
    print(f"{bid} real {b['winner']:8s}| rally->garrison front {a['front'][:3]} D {a['D']:6.0f} H {a['H']:5.0f} dt x{a['dt']:.3f} "
          f"n {a['n_front']:>9,} rate {a['total']:7.0f}/turn [{fmt(a)}] dd MM x{a['dd'].get('Marksman', 0):.2f} -> {cd:5.1f} turns "
          f"|| garrison->rally front {d['front'][:3]} D {d['D']:6.0f} H {d['H']:5.0f} dt x{d['dt']:.3f} n {d['n_front']:>9,} rate {d['total']:7.0f}/turn "
          f"[{fmt(d)}] dd MM x{d['dd'].get('Marksman', 0):.2f} -> {ca:5.1f} turns", flush=True)
