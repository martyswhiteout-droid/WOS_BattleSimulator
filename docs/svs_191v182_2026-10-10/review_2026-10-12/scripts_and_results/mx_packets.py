"""DIAGNOSTIC (report only): how much of each side's delivered damage, in troops of the struck stacks, comes from the
"extra damage against all enemy troops" bursts (Aisling S3, Viveca S2) in the lab, against the report's share
(the burst's Kills row / 0.35 -- Kills = dead + severely injured, 35 % of casualties in SIDE_TOTALS -- over the enemy's
casualties).  Default reading and the W2 / W3 / W13 what-ifs of mx_diag_matrix.  Nothing fitted.
Usage: py mx_packets.py n_seeds"""
import sys, json, statistics, importlib.util, copy
from fractions import Fraction
from multiprocessing import Pool

ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
OUT = r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review"
IDS = ["B00009", "B00014", "B00016", "B00022", "B00023", "B00024", "B00025", "B00026", "B00002", "B00005", "B00012", "B00021"]
VARS = ["default", "W2_ae_spread_equal", "W3_ae_full_each_class", "W13_W3_plus_hold_GlMM"]


def task(args):
    bid, vname, seeds = args
    sys.path.insert(0, OUT)
    import mx_diag_matrix as M
    from wos_sim.formula_research.lab_engine import Options, adapters, simulate
    from wos_sim.formula_research.lab_engine import engine as E
    from wos_sim.predictor import serialize
    from wos_sim.predictor.profiles import Matchup
    er = M._load_er()
    b = copy.deepcopy({x["id"]: x for x in er.build()}[bid])
    m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
    bb = adapters.battle_from_real(m)
    v = M.VARIANTS[vname]
    undo = M._install(v["patch"], v.get("mode")) if v.get("patch") else (lambda: None)
    # bookkeeping patch (as mx_diag_matrix) + an accumulator of the all-enemy streams' troops on the first stack they
    # reach (overflow ignored: a read-out, not an engine change)
    orig_record = E._Side.record

    def _record(self, turn, stack, k, t_cross=None):
        if k > 0:
            self.deaths.append((turn, stack.cls, k))
        stack.dead += k
        if t_cross is not None:
            self.t_cross_last = t_cross
    E._Side.record = _record
    acc = {}
    orig_fs = E._Direction._front_streams

    def fs(self, turn):
        streams = orig_fs(self, turn)
        if streams:
            for st in streams:
                if st.redirect == "ae-spread":
                    first = next((s for s in self.Y.stacks if s.n > 0 and s.cls == st.cls), None)
                    if first is not None and first.idx in st.per:
                        acc[self.X.name] = acc.get(self.X.name, 0.0) + float(st.per[first.idx][1])
        return streams
    E._Direction._front_streams = fs
    # in the DEFAULT reading the all-enemy packets ride in the normal stream: split them out of 'hero packets'
    orig_cp = E._Direction._channel_packets
    is_ae = lambda sk: (str(sk.owner).casefold(), sk.slot) in M.ALL_ENEMY

    def cp(self, target, struck_cls, redirect, parts, mult, *a, **k):
        val = orig_cp(self, target, struck_cls, redirect, parts, mult, *a, **k)
        if vname == "default" and target is next((s for s in self.Y.stacks if s.n > 0), None):
            # the AE part of this packet sum onto the struck front stack (same terms as _channel_packets)
            ch = self.chan
            ae = 0.0
            for src_cls, amount, t_cls, nxt, sk in ch.packets(self.X.name):
                if not is_ae(sk) or (t_cls is not None and t_cls != struck_cls):
                    continue
                r_src = sum(r for s, r in parts if s.cls == src_cls)
                mag = amount * ch.factor(self.X.name, src_cls, target.cls, E.DamageCategory.SKILLS)
                ae += float(r_src) * mag * float(ch.curse(self.X.name, src_cls, target.cls, E.DamageCategory.SKILLS)) \
                    * float(mult) * float(ch.lift(self.X.name, src_cls, sk)) * float(ch.pet_fed(self.X.name, src_cls))
            if ae and getattr(self, "_ae_turn", None) != self._cur_turn:
                self._ae_turn = self._cur_turn
                acc[self.X.name] = acc.get(self.X.name, 0.0) + ae
        return val
    E._Direction._channel_packets = cp
    orig_inc = E._Direction.incoming

    def inc(self, turn):
        self._cur_turn = turn
        return orig_inc(self, turn)
    E._Direction.incoming = inc
    out = []
    try:
        for seed in seeds:
            acc.clear()
            r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"],
                         Options(seed=seed, beyond_table="t10_standin", **v.get("opt", {})))
            tot = {}
            for (side, src), val in r.damage_by_source.items():
                tot[side] = tot.get(side, 0.0) + val
            fires = {}
            for (side, role, hero, slot), k in r.hero_triggers.items():
                if (hero.casefold(), slot) in M.ALL_ENEMY:
                    fires[side[:3]] = fires.get(side[:3], 0) + k
            out.append({"winner": r.scored_winner, "turns": r.turns,
                        "ae": dict(acc), "tot": tot, "fires": fires})
    finally:
        E._Direction._front_streams = orig_fs
        E._Direction._channel_packets = orig_cp
        E._Direction.incoming = orig_inc
        E._Side.record = orig_record
        undo()
    return {"id": bid, "variant": vname, "runs": out}


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    tasks = [(bid, vn, list(range(n))) for vn in VARS for bid in IDS]
    with Pool(12) as p:
        res = p.map(task, tasks, chunksize=1)
    json.dump(res, open(f"{OUT}/mx_packets_results.json", "w"))
    print("done", len(res))
