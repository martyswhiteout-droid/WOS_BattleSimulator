"""DIAGNOSTIC: the production engine's two ONE-SIDED clocks per battle (monkeypatch: the other side's damage packets
are dropped), mean over 20 runs (seed 4471).  rally clock = turns the rally needs to wipe the garrison; garrison clock
= turns the garrison needs to wipe the rally.  With fire_mode "start" (every stack fires at its starting count until
wiped) the two-sided battle is close to a race of these two clocks.  Engine margin M = rally clock / garrison clock
(> 1: the garrison wins the race).  Real margin from the report (OBSERVED totals, read through the same
constant-rate race, ASSUMED): garrison win M = garrison troops / garrison casualties; rally win M = rally casualties /
rally troops.  Nothing is fitted."""
import sys, csv, io, json, statistics
from multiprocessing import Pool
ROOT = r"E:/WOS/Battle Simulator"
SCR = r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine"
for pth in (ROOT, ROOT + r"/docs/svs_191v182_2026-10-10", SCR):
    sys.path.insert(0, pth)
N = 20


def one_clock(con, ep, keep_side, i):
    from wos_sim import pvp_turn_engine as pte
    from wos_sim.predictor import kernel
    orig = pte._apply_packets_full
    hist = []

    def wrapped(packets, stacks):
        if packets and packets[0].side != keep_side:
            return {t: 0.0 for t in stacks}, {}, {}, {}
        before = sum(st.n for st in stacks.values())
        out = orig(packets, stacks)
        if packets and packets[0].side == keep_side:
            hist.append((before, sum(out[0].values())))
        return out
    pte._apply_packets_full = wrapped
    try:
        res = pte.run_construct(con, kernel._run_rng(4471, i), ep)
    finally:
        pte._apply_packets_full = orig
    # fractional clock: whole turns before the last + the share of the last turn's (previous-turn-rate) damage needed
    t = res.turns
    if len(hist) >= 2 and hist[-2][1] > 0:
        rem = hist[-1][0]
        return (t - 1) + min(1.0, rem / hist[-2][1])
    return float(t)


def job(args):
    bid, v = args
    import engine_replay as er
    from variants import variant_params
    from wos_sim.predictor import serialize, construct
    from wos_sim.predictor.profiles import Matchup
    b = {x["id"]: x for x in er.build()}[bid]
    vv = v.replace("E", "")
    att, de, p = variant_params(b, vv if vv else "A")
    if "E" in v:
        p["K_skill"] = 1.0
    con = construct.build(Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(de)), apply_legacy_skills=False)
    ep = dict(con.engine_params); ep.update(p)
    rc = [one_clock(con, ep, "attacker", i) for i in range(N)]
    gc = [one_clock(con, ep, "defender", i) for i in range(N)]
    return {"id": bid, "v": v, "rally_clock": statistics.mean(rc), "garrison_clock": statistics.mean(gc),
            "M": statistics.mean(rc) / statistics.mean(gc)}


if __name__ == "__main__":
    import engine_replay as er
    B = er.build()
    vs = sys.argv[1].split(",") if len(sys.argv) > 1 else ["A", "B", "C", "E", "BC", "BCE", "D", "BCDE"]
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 12) as pool:
        res = pool.map(job, [(b["id"], v) for b in B for v in vs], chunksize=1)
    tot = {}
    for r in csv.DictReader(io.open(er.DATA / "SIDE_TOTALS.csv", encoding="utf-8-sig")):
        tot[(r["report_id"], r["side"])] = (int(r["troops"]), int(r["troops"]) - int(r["survivors"] or 0))
    out = []
    for b in B:
        (na, la), (nd, ld) = tot[(b["id"], "attacker")], tot[(b["id"], "defender")]
        real_M = nd / ld if b["winner"] == "defender" else la / na
        row = {"id": b["id"], "winner": b["winner"], "real_M": real_M}
        for r in res:
            if r["id"] == b["id"]:
                row[r["v"]] = {k: r[k] for k in ("rally_clock", "garrison_clock", "M")}
        out.append(row)
    json.dump(out, io.open("clocks.json", "w", encoding="utf-8"), indent=1)
    for row in out:
        print(row["id"], row["winner"][:3], f"real M {row['real_M']:.2f}", " ".join(
            f"{v}: M {row[v]['M']:.2f} (r {row[v]['rally_clock']:.1f} g {row[v]['garrison_clock']:.1f})" for v in vs))
