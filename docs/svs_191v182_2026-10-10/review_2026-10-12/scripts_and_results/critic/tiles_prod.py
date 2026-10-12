"""DIAGNOSTIC, REPORT ONLY (critic pass): the production engine (api.predict, FACADE_PARAMS, n=200, seed 4471) on the
battles whose class counts engine_replay.build() scaled from visible participants, re-run with the aggregate class
tiles read directly from the reports' own Stat Bonuses screenshots (B00008 S0004, B00009 S0003 / B00013 S0004,
B00010 S0003, B00011 S0003 = B00017 S0003).  Nothing fitted; engine, catalog and data untouched."""
import copy, importlib.util, json, sys, time
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
TILES = {  # (side) -> Infantry, Lancer, Marksman read from the screenshot tiles
    "B00008": {"att": (876164, 177980, 725668), "def": (431904, 0, 507266)},
    "B00009": {"att": (889644, 177924, 711720), "def": (1029807, 145522, 680139)},
    "B00013": {"att": (889644, 177924, 711720), "def": (1029807, 145522, 680139)},
    "B00010": {"att": (793064, 161180, 657568), "def": (1068216, 80900, 706352)},
    "B00011": {"att": (778194, 245339, 706447), "def": (899557, 81804, 501808)},
}
CL = ("Infantry", "Lancer", "Marksman")
def fix(b):
    b = copy.deepcopy(b)
    t = TILES.get(b["id"])
    if not t: return b
    for s in ("att", "def"):
        cnt = dict(zip(CL, map(float, t[s])))
        tot = b[s]["troops_total"]
        assert abs(sum(cnt.values()) - tot) < 1, (b["id"], s, sum(cnt.values()), tot)
        b[s]["formation_counts"] = cnt
        b[s]["formation"] = {k: cnt[k] / tot for k in CL}
    return b
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    ids = sys.argv[2].split(",") if len(sys.argv) > 2 else list(TILES)
    out = {}
    bs = {b["id"]: b for b in er.build()}
    for bid in ids:
        for tag, bb in (("build", bs[bid]), ("tiles", fix(bs[bid]))):
            t0 = time.time()
            r = er.run_production(bb, n)
            r2 = er.run_production(bb, n, joiners=False)
            out[f"{bid}:{tag}"] = {"prod": r, "prod_nojoin": r2, "secs": round(time.time() - t0, 1)}
            print(bid, tag, "real winner", bb["winner"], "prod", round(r["real_frac"], 3), "nojoin", round(r2["real_frac"], 3),
                  "turns", r["median_turns"], f"({out[f'{bid}:{tag}']['secs']} s)", flush=True)
    json.dump(out, open("tiles_prod_results.json", "w"), indent=1)
