"""DIAGNOSTICS, REPORT ONLY (never a fit; these are Type-2 chance battles): the lab engine on the 9 SvS rally wins and
4 garrison-win controls under every documented Option and a few monkeypatched what-ifs.  Engine, catalog and data
untouched; every patch lives in this process only and is removed after its task.

Usage: py diag_matrix.py [n_seeds] [workers] [variant,...]"""
from __future__ import annotations

import copy
import importlib.util
import json
import statistics
import sys
import time
from dataclasses import replace
from fractions import Fraction
from multiprocessing import Pool

ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
OUT = r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review"
CLASSES = ("Infantry", "Lancer", "Marksman")
RALLY_WINS = ["B00009", "B00013", "B00014", "B00016", "B00022", "B00023", "B00024", "B00025", "B00026"]
CONTROLS = ["B00002", "B00005", "B00012", "B00021"]
ALL_ENEMY = {("aisling", "skill_3"), ("viveca", "skill_2")}

VARIANTS = {
    "default": {},
    "comp_front_hp": {"opt": {"composition": "front_hp"}},
    "comp_stage5": {"opt": {"composition": "stage5"}},
    "comp_hp_limited": {"opt": {"composition": "hp_limited"}},
    "pool_side": {"opt": {"pool_scope": "side"}},
    "pool_stack": {"opt": {"pool_scope": "stack"}},
    "pool_L_diag": {"opt": {"pooling_branch": "L"}},
    "amb_redirect": {"opt": {"ambusher": "redirect"}},
    "no_troop_skills": {"opt": {"troop_skills": False}},
    "no_kits": {"opt": {"apply_kits": False}},
    "W1_ae_spread_count": {"patch": "ae", "mode": "count"},
    "W2_ae_spread_equal": {"patch": "ae", "mode": "equal"},
    "W3_ae_full_each_class": {"patch": "ae", "mode": "full"},
    "W4_all_spread_count": {"patch": "all", "mode": "count"},
    "W5_no_ambusher_damage": {"patch": "noamb"},
    "W6_W1_plus_no_amb": {"patch": "ae+noamb", "mode": "count"},
    "D1_all_tiers_T10": {"tiers": 10},
    "W7_no_passive_stat_rows": {"patch": "nostat"},
    "W8_W1_plus_no_stat_rows": {"patch": "ae+nostat", "mode": "count"},
    "W9_W4_plus_no_stat_rows": {"patch": "all+nostat", "mode": "count"},
    "D3_all_tiers_T12": {"tiers": 12},
    "D4_hold_GlMM_T6": {"opt": {"g_l_hold": ("Marksman",)}},
    "W12_W2_plus_hold_GlMM": {"patch": "ae", "mode": "equal", "opt": {"g_l_hold": ("Marksman",)}},
    "W13_W3_plus_hold_GlMM": {"patch": "ae", "mode": "full", "opt": {"g_l_hold": ("Marksman",)}},
    "W14_no_stat_increases": {"patch": "statinc"},
    "W19_all_spread_equal": {"patch": "all", "mode": "equal"},
    "W20_W19_plus_hold_GlMM": {"patch": "all", "mode": "equal", "opt": {"g_l_hold": ("Marksman",)}},
    "W16_W13_plus_no_stat_rows": {"patch": "ae+nostat", "mode": "full", "opt": {"g_l_hold": ("Marksman",)}},
    "W17_W13_plus_no_stat_increases": {"patch": "ae+statinc", "mode": "full", "opt": {"g_l_hold": ("Marksman",)}},
    "W18_W13_plus_no_stat_cuts": {"patch": "ae+statcut", "mode": "full", "opt": {"g_l_hold": ("Marksman",)}},
    "W15_no_stat_cuts": {"patch": "statcut"},
    "D5_hold_Gl_all": {"opt": {"g_l_hold": ("Infantry", "Lancer", "Marksman")}},
    "W10_W4_plus_hold_GlMM": {"patch": "all", "mode": "count", "opt": {"g_l_hold": ("Marksman",)}},
    "W11_W1_plus_hold_GlMM": {"patch": "ae", "mode": "count", "opt": {"g_l_hold": ("Marksman",)}},
    "D2_no_joiners": {"joiners": "none"},
}


def _load_er():
    spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
    er = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(er)
    return er


# ----------------------------------------------------------------------------- monkeypatched what-ifs
def _install(kind, mode):
    """Returns an undo function.  kind: 'ae' (all-enemy packets spread), 'all' (every stream spread), 'noamb'."""
    from wos_sim.formula_research.lab_engine import engine as E, troops as T
    undo = []

    def is_ae(sk):
        return (str(sk.owner).casefold(), sk.slot) in ALL_ENEMY

    def weights(Y):
        live = [s for s in Y.stacks if s.n > 0]
        cnt = {}
        for s in live:
            cnt[s.cls] = cnt.get(s.cls, 0) + s.n
        tot = sum(cnt.values())
        if mode == "count":
            return {c: Fraction(n, tot) for c, n in cnt.items()}
        if mode == "equal":
            return {c: Fraction(1, len(cnt)) for c in cnt}
        return {c: Fraction(1) for c in cnt}                  # "full": each standing class takes the whole packet

    if "ae" in kind:
        orig_cp = E._Direction._channel_packets

        def cp(self, target, struck_cls, redirect, parts, mult, _only_ae=False):
            """E._Direction._channel_packets with a filter: the all-enemy packets are left out of the normal stream
            (self._skip_ae) or taken alone (_only_ae).  Same terms as the original, line for line."""
            skip = getattr(self, "_skip_ae", False)
            if not skip and not _only_ae:
                return orig_cp(self, target, struck_cls, redirect, parts, mult)
            chan = self.chan
            inc = Fraction(0)
            for src_cls, amount, t_cls, nxt, sk in chan.packets(self.X.name):
                if is_ae(sk) != _only_ae:
                    continue
                if t_cls is not None and t_cls != struck_cls:
                    if redirect and t_cls in E.CLASS_ORDER:
                        continue
                    continue
                r_src = sum(r for s, r in parts if s.cls == src_cls)
                if r_src <= 0:
                    continue
                inst = chan.instant_dt(nxt, target.cls)
                mag = amount * chan.factor(self.X.name, src_cls, target.cls, E.DamageCategory.SKILLS)
                if inst:
                    mag *= max(0.0, 1.0 + inst)
                term = Fraction(r_src) * Fraction(mag)
                c = chan.curse(self.X.name, src_cls, target.cls, E.DamageCategory.SKILLS)
                if c != 1.0:
                    term *= Fraction(c)
                if mult != 1.0:
                    term *= Fraction(mult)
                lift = chan.lift(self.X.name, src_cls, sk)
                if lift != 1.0:
                    term *= Fraction(lift)
                pf = chan.pet_fed(self.X.name, src_cls)
                if pf != 1:
                    term *= pf
                inc += term
            return inc

        orig_fs = E._Direction._front_streams

        def fs(self, turn):
            if self.chan is None:
                return orig_fs(self, turn)
            self._skip_ae = True
            try:
                streams = orig_fs(self, turn)
            finally:
                self._skip_ae = False
            if streams is None:
                return streams
            live = [s for s in self.Y.stacks if s.n > 0]
            per = {}
            for s in live:
                parts = self.rate_parts(s)
                mult = self.plan.per_turn(turn, s.cls)
                per[s.idx] = (streams[0].per[s.idx][0], cp(self, s, s.cls, False, parts, mult, _only_ae=True))
            if all(v[1] == 0 for v in per.values()):
                return streams
            for c, w in weights(self.Y).items():
                streams.append(E._Stream(c, {i: (r, inc * w) for i, (r, inc) in per.items()}, redirect="ae-spread"))
            return streams

        E._Direction._channel_packets = cp
        E._Direction._front_streams = fs
        undo.append(lambda: setattr(E._Direction, "_channel_packets", orig_cp))
        undo.append(lambda: setattr(E._Direction, "_front_streams", orig_fs))

    if kind.split("+")[0] == "all":
        orig_fs2 = E._Direction._front_streams

        def fs2(self, turn):
            streams = orig_fs2(self, turn)
            if streams is None:
                return streams
            w = weights(self.Y)
            out = []
            for st in streams:
                for c, wc in w.items():
                    out.append(E._Stream(c, {i: (r, inc * wc) for i, (r, inc) in st.per.items()}, redirect=st.redirect))
            # keep the engine's normal stream dict first (its rates are the guard / focus keys; incs scaled)
            return out

        E._Direction._front_streams = fs2
        undo.append(lambda: setattr(E._Direction, "_front_streams", orig_fs2))

    if "statinc" in kind or "statcut" in kind:
        from wos_sim.formula_research.lab_engine import heroes as Hh
        orig_sm2 = Hh.Channels.static_multiplier
        drop_inc, drop_cut = "statinc" in kind, "statcut" in kind

        def sm(self, side, cls, letter):
            m = self.base
            key = (Hh.SIDE[side], Hh.CLS[cls], Hh.EFF_STAT[letter])
            item = m.item_stat.get((key[0], key[2]), 0.0)
            special = (1.0 + item + m.special_stat.get(key, 0.0)) / (1.0 + item)
            inc = 0.0 if drop_inc else m.skill_stat.get(key, 0.0)
            cut = 0.0 if drop_cut else m.cut_stat.get(key, 0.0)
            return special * (1.0 + inc) * (1.0 + m.troop_stat.get(key, 0.0)) / (1.0 + cut)
        Hh.Channels.static_multiplier = sm
        undo.append(lambda: setattr(Hh.Channels, "static_multiplier", orig_sm2))

    if "nostat" in kind:
        from wos_sim.formula_research.lab_engine import heroes as Hh
        orig_sm = Hh.Channels.static_multiplier
        Hh.Channels.static_multiplier = lambda self, side, cls, letter: 1.0
        undo.append(lambda: setattr(Hh.Channels, "static_multiplier", orig_sm))

    if "noamb" in kind:
        orig_at = T.TroopLayer.ambush_target
        T.TroopLayer.ambush_target = lambda self, name: None
        undo.append(lambda: setattr(T.TroopLayer, "ambush_target", orig_at))

    def _undo():
        for u in reversed(undo):
            u()
    return _undo


# ----------------------------------------------------------------------------- one task
def _class_totals(army):
    out = {}
    for s in army:
        out[s["cls"]] = out.get(s["cls"], 0) + s["count"]
    return out


def run_task(args):
    bid, vname, seeds = args
    er = _load_er()
    from wos_sim.formula_research.lab_engine import Options, adapters, simulate
    from wos_sim.predictor import serialize
    from wos_sim.predictor.profiles import Matchup
    v = VARIANTS[vname]
    b = copy.deepcopy({x["id"]: x for x in er.build()}[bid])
    if v.get("tiers"):
        for side in ("att", "def"):
            for c in CLASSES:
                b[side]["quality"][c]["tier"] = float(v["tiers"])
    if v.get("joiners") == "none":
        b["att"]["joiners"], b["def"]["joiners"] = [], []
    m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
    bb = adapters.battle_from_real(m)
    start = {"att": _class_totals(bb["att_army"]), "def": _class_totals(bb["def_army"])}
    undo = _install(v["patch"], v.get("mode")) if v.get("patch") else (lambda: None)
    # BOOKKEEPING ONLY (no damage arithmetic touched): _Side.record logs (turn, class, k) once per call instead of k
    # tuples (one per dead troop, ~2.6 million per battle); the engine reads the log only as len(deaths) > 0
    from wos_sim.formula_research.lab_engine import engine as _E
    _orig_record = _E._Side.record

    def _record(self, turn, stack, k, t_cross=None):
        if k > 0:
            self.deaths.append((turn, stack.cls, k))
        stack.dead += k
        if t_cross is not None:
            self.t_cross_last = t_cross
    _E._Side.record = _record
    _undo_inner = undo

    def undo():
        _E._Side.record = _orig_record
        _undo_inner()
    runs = []
    t0 = time.time()
    try:
        for seed in seeds:
            opt = Options(seed=seed, beyond_table="t10_standin", **v.get("opt", {}))
            try:
                r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], opt)
            except Exception as e:  # report, never hide
                runs.append({"error": f"{type(e).__name__}: {e}"})
                continue
            rec = {"winner": r.scored_winner, "raw_winner": r.winner, "turns": r.turns}
            for side, deaths in (("att", r.att_deaths), ("def", r.def_deaths)):
                dead = {}
                last = {}
                for t, c, k in deaths:           # aggregated by the bookkeeping patch below
                    dead[c] = dead.get(c, 0) + k
                    last[c] = t
                rec[side] = {c: (start[side].get(c, 0) - dead.get(c, 0)) / start[side][c] if start[side].get(c) else None
                             for c in CLASSES}
                rec[side + "_wipe"] = {c: (last.get(c) if start[side].get(c) and dead.get(c, 0) >= start[side][c] else None)
                                       for c in CLASSES}
            trig = {}
            for (side, role, hero, slot), k in r.hero_triggers.items():
                if hero in ("Aisling", "Viveca") and slot in ("skill_2", "skill_3"):
                    trig[f"{side[:3]}:{hero}:{slot}"] = k
            rec["trig"] = trig
            rec["amb"] = {f"{k[0]}->{k[1]}": v_[0] for k, v_ in r.ambush_strikes.items()}
            runs.append(rec)
    finally:
        undo()
    return {"id": bid, "variant": vname, "real_winner": b["winner"], "runs": runs, "secs": round(time.time() - t0, 1),
            "start": start}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    names = sys.argv[3].split(",") if len(sys.argv) > 3 else list(VARIANTS)
    tag = sys.argv[4] if len(sys.argv) > 4 else "run"
    chunk = int(__import__("os").environ.get("MX_CHUNK", "5"))
    tasks = [(bid, vn, list(range(k, min(n, k + chunk)))) for vn in names for bid in RALLY_WINS + CONTROLS
             for k in range(0, n, chunk)]
    merged = {}
    t0 = time.time()
    with Pool(workers) as p:
        for i, r in enumerate(p.imap_unordered(run_task, tasks), 1):
            key = (r["id"], r["variant"])
            if key in merged:
                merged[key]["runs"] += r["runs"]
                merged[key]["secs"] += r["secs"]
            else:
                merged[key] = r
            if i % 10 == 0 or i == len(tasks):
                with open(f"{OUT}/diag_progress_{tag}.txt", "w") as f:
                    f.write(f"{i}/{len(tasks)} tasks, {time.time() - t0:.0f} s")
                with open(f"{OUT}/diag_results_{tag}.json", "w", encoding="utf-8") as f:
                    json.dump(list(merged.values()), f)
    print("done", len(merged))


if __name__ == "__main__":
    main()
