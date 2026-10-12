"""DIAGNOSTIC, REPORT ONLY (critic pass; nothing fitted, engine/catalog/data untouched): the KRS Lancer-slot swap
(Karol -> Ursar / Dominic / Estrella / Flora, with the role-correct widget correction of lab_lancer_swap_widget.py) run
under the lab analyst's W13 reading (Aisling S3 / Viveca S2 packets re-landed in full on every standing enemy class,
mx_diag_matrix._install('ae','full'), plus Options(g_l_hold=('Marksman',))) -- the only lab reading that reproduces the
KRS rally wins -- next to the default reading.  Same seeds for every variant (common random numbers)."""
import copy, json, statistics, sys, time
SR = r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review"
sys.path.insert(0, SR)
sys.path.insert(0, SR + "/critic")
import mx_diag_matrix as M
from tiles_prod import er as ER, fix
CL = ("Infantry", "Lancer", "Marksman")
W = 0.15
def variants(role):
    if role == "def":
        return {"Karol": ("Karol", {}), "Ursar": ("Ursar", {}), "Dominic": ("Dominic", {}),
                "Estrella_W": ("Estrella", {"Attack": 1 + W}), "Flora_W": ("Flora", {"Health": 1 + W}),
                "Estrella": ("Estrella", {}), "Flora": ("Flora", {})}
    return {"Karol": ("Karol", {}), "Ursar": ("Ursar", {}), "Dominic_W": ("Dominic", {"Attack": 1 / (1 + W), "Lethality": 1 + W}),
            "Estrella_W": ("Estrella", {"Attack": 1 / (1 + W)}), "Flora_W": ("Flora", {"Attack": 1 / (1 + W)})}
def krs_role(b):
    for role in ("att", "def"):
        if "Karol" in (b[role]["lead_heroes"] or {}).values():
            return role
def task(args):
    bid, reading, vname, seeds = args
    from wos_sim.formula_research.lab_engine import Options, adapters, simulate
    from wos_sim.formula_research.lab_engine import engine as _E
    from wos_sim.predictor import serialize
    from wos_sim.predictor.profiles import Matchup
    b = copy.deepcopy({x["id"]: fix(x) for x in ER.build()}[bid])
    role = krs_role(b)
    hero, factors = variants(role)[vname]
    side = b[role]
    slot = [k for k, v in side["lead_heroes"].items() if v == "Karol"][0]
    side["lead_heroes"][slot] = hero
    for cls in CL:
        for stat, f in factors.items():
            key = f"{cls}|{stat}"
            side["panel"][key] = (1.0 + side["panel"][key]) * f - 1.0
    bb = adapters.battle_from_real(Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"])))
    krs_side = "attacker" if role == "att" else "defender"
    en_side = "defender" if role == "att" else "attacker"
    en_start = sum(u["count"] for u in bb["def_army" if role == "att" else "att_army"])
    krs_start = sum(u["count"] for u in bb["att_army" if role == "att" else "def_army"])
    undo = M._install("ae", "full") if reading == "W13" else (lambda: None)
    orig_rec = _E._Side.record
    def _record(self, turn, stack, k, t_cross=None):
        if k > 0:
            self.deaths.append((turn, stack.cls, k))
        stack.dead += k
        if t_cross is not None:
            self.t_cross_last = t_cross
    _E._Side.record = _record
    out = []
    try:
        for s in seeds:
            opt = Options(seed=s, beyond_table="t10_standin", **({"g_l_hold": ("Marksman",)} if reading == "W13" else {}))
            r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], opt)
            out.append({"win": r.scored_winner == krs_side, "turns": r.turns,
                        "killed": en_start - r.survivors[en_side], "lost": krs_start - r.survivors[krs_side]})
    finally:
        _E._Side.record = orig_rec
        undo()
    return {"id": bid, "reading": reading, "variant": vname, "role": role, "runs": out, "seeds": list(seeds)}
if __name__ == "__main__":
    from multiprocessing import Pool
    n = int(sys.argv[1]); ids = sys.argv[2].split(","); readings = sys.argv[3].split(","); workers = int(sys.argv[4])
    tag = sys.argv[5]
    blds = {x["id"]: x for x in ER.build()}
    tasks = []
    for bid in ids:
        role = krs_role(blds[bid])
        for rd in readings:
            for vn in variants(role):
                for k in range(0, n, 5):
                    tasks.append((bid, rd, vn, list(range(k, min(n, k + 5)))))
    merged = {}
    t0 = time.time()
    with Pool(workers) as p:
        for r in p.imap_unordered(task, tasks):
            key = (r["id"], r["reading"], r["variant"])
            merged.setdefault(key, {"role": r["role"], "runs": []})["runs"] += sorted(zip(r["seeds"], r["runs"]))
    res = []
    for (bid, rd, vn), v in sorted(merged.items()):
        runs = [x for _, x in sorted(v["runs"], key=lambda t: t[0])]
        res.append({"id": bid, "reading": rd, "variant": vn, "role": v["role"], "n": len(runs),
                    "win": sum(x["win"] for x in runs) / len(runs),
                    "turns_med": sorted(x["turns"] for x in runs)[len(runs) // 2],
                    "killed": statistics.mean(x["killed"] for x in runs), "lost": statistics.mean(x["lost"] for x in runs),
                    "lost_per_run": [x["lost"] for x in runs], "killed_per_run": [x["killed"] for x in runs]})
    json.dump(res, open(f"swap_w13_{tag}.json", "w"), indent=1)
    base = {(r["id"], r["reading"]): r for r in res if r["variant"] == "Karol"}
    for r in res:
        k = base[(r["id"], r["reading"])]
        print(f"{r['id']} {r['role']} {r['reading']:7s} {r['variant']:10s} KRS win {r['win']:.2f} turns {r['turns_med']} "
              f"killed {r['killed']:,.0f} ({100*(r['killed']/k['killed']-1):+.1f}%) lost {r['lost']:,.0f} "
              f"({100*(r['lost']/k['lost']-1):+.1f}%)")
    print("secs", round(time.time() - t0))
