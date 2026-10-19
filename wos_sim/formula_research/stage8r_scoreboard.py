"""Stage 8R / R0 -- the OFFLINE scoreboard of the lab engine (nothing here is wired into the app).

    py -m wos_sim.formula_research.stage8r_scoreboard            # everything
    py -m wos_sim.formula_research.stage8r_scoreboard --rows     # + one line per corpus row

Every Type-1 corpus row (except the RELATIVE ONLY rows, listed separately as in the lab gate) is replayed two ways
and scored with the blocking gate's REPRODUCED definition
(`wos_sim/data/lab_baseline.json`, first key; `wos_sim.lab_gate.score_row`):

  GATE path       the gate's own profile converter (lab_gate.row_matchup) -> the inputs the app would see
                  -> lab_engine (default reading), and the closed-form law with the Type-1 router's call
                  (stage5_composition.predict_battle via the stage-6 tables, count_law "linear_unless_gatot",
                  router kits; raw, without the router's coin-flip relabel or validity guards).
  VALIDATOR path  the corpus's own effective stats and stage6_validate's kits (Gatot copy from the report's
                  name) -> lab_engine, and the closed form as the validator's W6 calls it (count_law
                  "legacy") and as the router calls it ("linear_unless_gatot").

For every row it prints the lab engine's answer, the closed-form answer and the observed outcome; per
corpus family the counts; the rows where the two differ with the cause (each of the engine's departures
from the closed form toggled one at a time); the REPLICATION check (the engine run with the closed form's
two shortcuts -- dealers at their starting count, literal sqrt(N) -- must equal the closed form on every
row); the R0 acceptance (2026-10-02 review): (a) every lab_baseline row the engine's domain covers, (b)
every kit-free row the closed form reproduces; the NanoMart count rows; SOURCE rows (the answer uses a
cell solved from that same row = non-evidence); and, for information, stage6_validate's per-row sections
recomputed through the engine.

Sections [1]-[9b] (R0-R2) run the R2 composition reading (`composition="stage5"`, the closed form's dispatch)
so they print exactly what they printed before R3.  Section [10] (R3) is the engine's default reading on every
multi-class row (front-class absorption, HP-limited overflow, the duo's cadence only in its measured regime),
with the R2 reading and the HP-limited "front_hp" reading beside it, the router's own reading, the T6b ladder
readings, and the identity of the two readings on every other row.
"""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter, OrderedDict
from dataclasses import replace

from wos_sim import lab_gate
from wos_sim.formula_research import stage5_composition as comp
from wos_sim.formula_research import stage6_gatot as gk
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.formula_research import stage6_tables as t6
from wos_sim.formula_research import stage6_validate as v6
from wos_sim.formula_research.lab_engine import Options, run_battle, simulate
from wos_sim.formula_research.lab_engine import adapters, kits, sources
from wos_sim.formula_research.lab_engine import engine as eng
from wos_sim.formula_research.lab_engine import cells as cells_mod

LAW = t6.law_funcs()
#: R3: sections [1]-[9b] are the R0-R2 scoreboard, PINNED to the R2 reading (the stage-5 composition dispatch and
#: per-stack pooling, the closed form's); they are byte-identical to R2 only because of this pin -- R3's default
#: (front-class absorption, class-scope pooling) is section [10], with the two readings compared on every row
R2_READING = {"composition": "stage5", "pool_scope": "stack"}


def _opts(**kw) -> Options:
    """The engine options of sections [1]-[9b]: the R2 composition reading plus `kw`."""
    return Options(**{**R2_READING, **kw})


#: heroes whose effect is a FIXED schedule already frozen in the law (review 2026-10-02 acceptance (b))
FIXED_SCHEDULE_HEROES = {"seoyoon", "vulcanus"} | {"eleonora", "patrick", "ahmose"}
REPRO, NOT_REPRO, ABSTAIN, NOT_EXPR = "REPRODUCED", "NOT REPRODUCED", "ABSTAIN", "NOT EXPRESSIBLE"


# =========================================================================== answers -> gate scoring
def lab_answer(res, att_total, def_total):
    if res.winner == "uncertain":
        return None
    return lab_gate.Answer(winner=res.scored_winner, turns=float(res.turns),
                           survivors={"attacker": float(res.survivors["attacker"]),
                                      "defender": float(res.survivors["defender"])},
                           p_win_own=float("nan"), path="lab_engine")


def cf_answer(cf, att_total, def_total):
    if cf["winner"] == "uncertain":
        return None
    t = cf["turns"]
    a_lost = sum(1 for tt, _ in cf["att_deaths"] if tt <= t)
    d_lost = sum(1 for tt, _ in cf["def_deaths"] if tt <= t)
    return lab_gate.Answer(winner=cf["winner"], turns=float(t),
                           survivors={"attacker": float(att_total - a_lost), "defender": float(def_total - d_lost)},
                           p_win_own=float("nan"), path="closed_form")


def score(row, ans, abstain_flag=None):
    if ans is None:
        return ABSTAIN, [abstain_flag or "uncertain"]
    ok, fails = lab_gate.score_row(row, ans)
    return (REPRO if ok else NOT_REPRO), fails


def fmt(ans):
    if ans is None:
        return "abstain"
    s = ans.survivors
    return f"{ans.winner[:3]} t{ans.turns:.0f} s{s['attacker']:.0f}/{s['defender']:.0f}"


def fmt_obs(row):
    o = row["outcome"]
    tr = o.get("turns_range") or ([o["turns"], o["turns"]] if o.get("turns") is not None else None)
    t = "-" if tr is None else (f"{tr[0]}" if tr[0] == tr[1] else f"{tr[0]}-{tr[1]}")
    sa = (row["attacker"].get("casualties") or {}).get("survivors")
    sd = (row["defender"].get("casualties") or {}).get("survivors")
    return f"{str(o.get('winner'))[:3]} t{t} s{sa if sa is not None else '?'}/{sd if sd is not None else '?'}"


def closed_form(b, count_law):
    try:
        return comp.predict_battle(b["att_army"], b["def_army"], law=LAW, att_kit=b["att_kit"],
                                   def_kit=b["def_kit"], count_law=count_law)
    except Exception as e:                                             # noqa: BLE001
        return {"winner": "uncertain", "gatot_abstain": {"flag": f"error {type(e).__name__}: {e}"}}


def same_as_cf(res, cf, att_total, def_total, strict_flag=True):
    """Is the engine's result EXACTLY the closed form's (winner, end turn, both sides' losses)?  Two abstains
    are the same answer; `strict_flag` (the replication check) also requires the same abstain flag."""
    if cf["winner"] == "uncertain" or res.winner == "uncertain":
        return cf["winner"] == "uncertain" and res.winner == "uncertain" and (not strict_flag or (
            (cf.get("gatot_abstain") or {}).get("flag") == (res.abstain or {}).get("flag")))
    a, c = lab_answer(res, att_total, def_total), cf_answer(cf, att_total, def_total)
    return (a.winner == c.winner and a.turns == c.turns and a.survivors == c.survivors)


def r_obs_winner(result_row) -> str:
    return result_row["obs"].split()[0]


def kit_free(row) -> bool:
    for side in ("attacker", "defender"):
        for h in row[side].get("heroes") or []:
            if kits.norm(h.get("hero")) not in FIXED_SCHEDULE_HEROES:
                return False
    return True


def attribute(b, base: Options, cf_opts: Options, res, cf, att_total, def_total):
    """Which of the engine's departures from the closed form changes the closed form's answer."""
    causes = []
    for name, opt in (("HP mode (dealers lose output as they lose troops)", replace(cf_opts, dealer_output="live")),
                      ("pooling beyond the measured range (C, not literal sqrt)",
                       replace(cf_opts, pooling_branch=base.pooling_branch)),
                      ("FITTED S-curve off (needs a fitted piece)", replace(cf_opts, gatot_s_curve=False)),
                      ("Gatot budget off (shield mechanism unknown)", replace(cf_opts, gatot_budget="off")),
                      ("capped-gate marker not counted as damage", replace(cf_opts, cap_sentinel_as_damage=False))):
        alt = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], opt)
        if not same_as_cf(alt, cf, att_total, def_total, strict_flag=False):
            causes.append(name)
    if res.winner == "mutual":
        causes.append("mutual wipe (scored for the attacker)")
    return causes or ["combination of the above (no single toggle reproduces the change)"]


# =========================================================================== one row, both paths
def replay_row(row, registry, baseline_ids):
    rid = row["id"]
    out = {"id": rid, "folder": row.get("folder", "?"), "obs": fmt_obs(row), "kit_free": kit_free(row),
           "baseline": rid in baseline_ids}
    # ---------------- GATE path
    try:
        matchup, _notes = lab_gate.row_matchup(row)
        b = adapters.battle_from_matchup(matchup)
    except lab_gate.NotExpressible as e:
        out["gate"] = {"status": NOT_EXPR, "detail": str(e)}
        b = None
    except Exception as e:                                             # noqa: BLE001
        out["gate"] = {"status": NOT_EXPR, "detail": f"conversion failed: {type(e).__name__}: {e}"}
        b = None
    if b is not None:
        out["gate"] = _path(row, b, "linear_unless_gatot", registry)
    # ---------------- VALIDATOR path
    try:
        bv = adapters.battle_from_corpus(row)
    except adapters.CorpusInputMissing as e:
        out["validator"] = {"status": NOT_EXPR, "detail": str(e)}
    else:
        out["validator"] = _path(row, bv, "linear_unless_gatot", registry, extra_cf="legacy")
    return out


def _path(row, b, count_law, registry, extra_cf=None):
    att_total = sum(u["count"] for u in b["att_army"])
    def_total = sum(u["count"] for u in b["def_army"])
    base = _opts(count_law=count_law)
    ans = run_battle(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], options=base,
                     unmodelled=b["unmodelled"])
    res, prov = ans["result"], ans["provenance"]
    la = lab_answer(res, att_total, def_total)
    status, fails = score(row, la, (res.abstain or {}).get("flag"))
    cf = closed_form(b, count_law)
    ca = cf_answer(cf, att_total, def_total)
    cf_status, cf_fails = score(row, ca, (cf.get("gatot_abstain") or {}).get("flag"))
    rep = ans["branches"]["closed_form"]
    p = {"status": status, "fails": fails, "answer": fmt(la), "abstain": (res.abstain or {}).get("flag"),
         "cf_status": cf_status, "cf_fails": cf_fails, "cf_answer": fmt(ca),
         "replication_identical": same_as_cf(rep, cf, att_total, def_total),
         "engine_equals_cf": same_as_cf(res, cf, att_total, def_total, strict_flag=False),
         "rollup": prov.rollup(), "all_cells_measured": prov.all_cells_measured,
         "headline_allowed": prov.confident_headline_allowed,
         "unmodelled": prov.unmodelled(), "fitted": prov.fitted(),
         "in_domain": not prov.unmodelled() and res.winner != "uncertain",
         "source_hits": sources.sources_hit(prov, row["id"], registry["cells"], registry["construction"]),
         "beyond_measured_pooling": res.beyond_measured_pooling,
         "branches": {}}
    for name, br in ans["branches"].items():
        if name == "closed_form":
            continue
        bans = lab_answer(br, att_total, def_total)
        bst, _ = score(row, bans, (br.abstain or {}).get("flag"))
        p["branches"][name] = {"answer": fmt(bans), "status": bst, "winner": br.scored_winner,
                               "turns": br.turns, "capped": br.capped}
    p["winner"] = res.scored_winner
    if not p["engine_equals_cf"]:
        p["causes"] = attribute(b, base, replace(base, dealer_output="start", pooling_branch="sqrt",
                                                  gatot_s_curve=True, gatot_budget="start",
                                                  cap_sentinel_as_damage=True), res, cf, att_total, def_total)
    if extra_cf:
        cf2 = closed_form(b, extra_cf)
        ca2 = cf_answer(cf2, att_total, def_total)
        p["cf_" + extra_cf] = {"answer": fmt(ca2),
                               "status": score(row, ca2, (cf2.get("gatot_abstain") or {}).get("flag"))[0]}
        rep2 = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options.closed_form(extra_cf))
        p["replication_identical_" + extra_cf] = same_as_cf(rep2, cf2, att_total, def_total)
    return p


# =========================================================================== stage6_validate sections
def _unit(u):
    return {"cls": u["cls"], "tier": u["tier"], "count": u["count"], "eff": dict(u["eff"]),
            "panel_pct": u.get("panel_pct")}


def _one_direction(dealer, target, opt):
    res = simulate([dealer], [target], None, None, opt)
    return res.wipe_turn.get("def"), res.t_cross.get("def"), res


def section_rows(rows):
    """stage6_validate's per-row verdicts (its own helper functions) next to the engine's, same criterion."""
    out = {"A6": [], "B6": [], "C6": [], "H6": [], "E6": []}
    kitfree = _opts(apply_kits=False, directions=("att",))
    for r in rows:                                      # A6 (validator section_a filter, verbatim)
        if r["determinism"] != "clean" or r["outcome"]["turns"] is None:
            continue
        w, l = v6.wl(r)
        if not w:
            continue
        uw, ul = v6.single(w), v6.single(l)
        if not (uw and ul and uw["count"] == 1 and ul["count"] == 1) or r["outcome"]["turns"] >= v6.CAP:
            continue
        _, t6_, _, _ = v6.predict_both(r)
        val_pass, _ = v6._passes(t6_, r)
        wt, tc, _ = _one_direction(_unit(uw), _unit(ul), kitfree)
        lo, hi = v6.band(r)
        lab_pass = (wt == r["outcome"]["turns"]) or (tc is not None and abs(v6.pct(tc, lo, hi)) <= 0.03)
        out["A6"].append((r["id"], val_pass, lab_pass, f"law {t6_:.2f} ceil {math.ceil(t6_)} | engine turn {wt} "
                                                       f"cross {tc:.2f} | obs {r['outcome']['turns']}"))
    for r in rows:                                      # B6
        if r["determinism"] != "gordon_deterministic":
            continue
        w, l = v6.wl(r)
        uw, ul = v6.single(w), v6.single(l)
        if not (uw and ul):
            continue
        lo, hi = v6.band(r)
        if lo is None:
            continue
        _, t6_, _, _ = v6.predict_both(r, n=uw["count"])
        val_pass = lo <= round(t6_) <= hi
        wt, tc, _ = _one_direction(_unit(uw), _unit(ul), kitfree)
        lab_pass = tc is not None and lo <= round(tc) <= hi
        out["B6"].append((r["id"], val_pass, lab_pass, f"law {t6_:.2f} | engine turn {wt} cross {tc:.2f} | "
                                                       f"band [{lo},{hi}]"))
    for r in rows:                                      # C6
        if r["folder"] != "Lab Rat" or "Beast" not in r["id"]:
            continue
        w, l = v6.wl(r)
        uw = v6.single(w)
        t_obs = r["outcome"]["turns"]
        if not (uw and t_obs) or t_obs >= v6.CAP:
            continue
        n = sum(c["count"] for c in l["classes"])
        if w["casualties"]["kills"] != n:
            continue
        ul = l["classes"][0]
        t6_, _ = t6.predict_turns_1v1(v6.unit_arg(uw), v6.unit_arg(ul))
        wt, tc, _ = _one_direction(_unit(uw), {**_unit(ul), "count": n}, kitfree)
        out["C6"].append((r["id"], True, wt == lab.ceil_turns(t6_ * n),
                          f"law n*t {t6_ * n:.1f} | engine turn {wt} (ceil {math.ceil(t6_ * n)}) | obs {t_obs} "
                          f"(engine {wt - t_obs:+d})"))
    budget = gk.solve_budget(rows)                      # H6 thresholds (validator logic) vs the engine
    B, Bf = budget["B_mueller"]["value"], budget["B_farseer"]["value"]
    for key in ("M_MM_21", "M_MM_22", "M_Lan_40", "M_Lan_41", "F_MM_32", "F_MM_33", "F_Lan_66", "F_Lan_67"):
        r = gk._get(rows, gk.MOB_IDS[key])
        b = gk._battle(r)
        Bd = B if key.startswith("M") else Bf
        if b["cls"] == "Marksman":
            r1, _ = gk.clean_rate(b)
        else:
            src = budget["K_LanInf_G6" if key.startswith("M") else "K_LanInf_G3"]
            r1 = b["AL"] / src["value"]
        net = b["N"] * r1 - Bd
        pred_capped = net * v6.CAP < b["pool"]
        pred_t = v6.CAP if pred_capped else b["pool"] / net
        val_pass = pred_capped == b["capped"] and (b["capped"] or abs(math.ceil(pred_t) - b["turns"]) <= 1)
        bv = adapters.battle_from_corpus(r)
        # the H6 model IS the budget model: its branch, at the starting volley (one direction, no deaths)
        res = simulate(bv["att_army"], bv["def_army"], bv["att_kit"], bv["def_kit"],
                       _opts(directions=("att",), gatot_budget="start"))
        lab_capped = res.capped
        lab_pass = lab_capped == b["capped"] and (b["capped"] or abs(res.turns - b["turns"]) <= 1)
        out["H6"].append((r["id"], val_pass, lab_pass, f"{key}: validator {'CAP' if pred_capped else f'{pred_t:.1f}'}"
                                                       f" | engine {'CAP' if lab_capped else res.turns} | obs "
                                                       f"{'CAP' if b['capped'] else b['turns']}"))
    for key, rid in gk.SINGLE_IDS.items():              # H6 hero-led singles: need the FITTED S-curve
        r = gk._get(rows, rid)
        bv = adapters.battle_from_corpus(r)
        res = simulate(bv["att_army"], bv["def_army"], bv["att_kit"], bv["def_kit"], _opts(directions=("att",)))
        fit = simulate(bv["att_army"], bv["def_army"], bv["att_kit"], bv["def_kit"],
                       _opts(directions=("att",), gatot_s_curve=True, fold_mode="h6_model"))
        obs = r["outcome"]["turns"]
        out["H6"].append((r["id"], True, fit.turns == obs and not fit.capped,
                          f"{key}: default (naive lower bound, one direction) {res.turns} | with the FITTED S-curve "
                          f"(h6_model folds) turn {fit.turns} | obs {obs}"))
    ladder = {}                                          # E6 anchor-mode exactness
    for r in rows:
        if r["id"].startswith("manual_ladder_n"):
            ladder[sum(c["count"] for c in r["attacker"]["classes"])] = (r["id"], r["outcome"]["turns"])
    one = {"A": 1, "D": 1, "L": 1, "H": 1}
    for n, (rid, obs) in sorted(ladder.items()):
        res = simulate([{"cls": "Infantry", "tier": 1, "count": n, "eff": one}],
                       [{"cls": "Marksman", "tier": 1, "count": 1, "eff": one}], None, None,
                       _opts(apply_kits=False, directions=("def",), anchor_t_solo=(78.0, None)))
        out["E6"].append((rid, True, res.wipe_turn.get("att") == obs,
                          f"N={n} anchor 78: engine {res.wipe_turn.get('att')} | obs {obs}"))
    res = simulate([{"cls": "Infantry", "tier": 1, "count": 2, "eff": one}],
                   [{"cls": "Marksman", "tier": 1, "count": 1, "eff": one}], None, None,
                   _opts(apply_kits=False, directions=("def",), anchor_t_solo=(6.0, None)))
    out["E6"].append(("naked pair (anchor 6)", True, res.wipe_turn.get("att") == 8,
                      f"engine {res.wipe_turn.get('att')} | obs 8"))
    return out


# =========================================================================== printing
COUNT_ROW_PREFIXES = ("NanoMart_2v1", "NanoMart_SetC_3v1", "NanoMart_1v2", "NanoMart_SetC_1v3", "NanoMart_SetC_1v5",
                      "NanoMart_SetC_2v2", "NanoMart_10v10", "NanoMart_100_", "NanoMart_200_", "NanoMart_250_",
                      "NanoMart_300_")


def print_family_table(results, path):
    print(f"\n  {path.upper()} path, per corpus family (lab_engine | closed form):")
    print(f"    {'family':34} {'rows':>4} {'expr':>4} | {'REPRO':>5} {'NOT':>4} {'ABST':>4} {'outdom':>6} "
          f"{'src':>4} | {'cf REPRO':>8} | {'eng=cf':>6} {'repl=cf':>7}")
    fam = OrderedDict()
    for r in results:
        fam.setdefault(r["folder"], []).append(r[path])
    tot = Counter()
    for folder, ps in sorted(fam.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        c = Counter()
        for p in ps:
            c["rows"] += 1
            if p["status"] == NOT_EXPR:
                continue
            c["expr"] += 1
            c[p["status"]] += 1
            c["outdom"] += not p["in_domain"]
            c["src"] += any(h[2] == "SOURCE" for h in p["source_hits"]) and p["status"] == REPRO
            c["cf"] += p["cf_status"] == REPRO
            c["eq"] += p["engine_equals_cf"]
            c["repl"] += p["replication_identical"]
        tot.update(c)
        print(f"    {folder[:34]:34} {c['rows']:4d} {c['expr']:4d} | {c[REPRO]:5d} {c[NOT_REPRO]:4d} {c[ABSTAIN]:4d} "
              f"{c['outdom']:6d} {c['src']:4d} | {c['cf']:8d} | {c['eq']:6d} {c['repl']:7d}")
    print(f"    {'TOTAL':34} {tot['rows']:4d} {tot['expr']:4d} | {tot[REPRO]:5d} {tot[NOT_REPRO]:4d} "
          f"{tot[ABSTAIN]:4d} {tot['outdom']:6d} {tot['src']:4d} | {tot['cf']:8d} | {tot['eq']:6d} {tot['repl']:7d}")
    print("    (REPRO/NOT/ABST = lab_engine under the gate's REPRODUCED definition; outdom = an unmodelled hero / "
          "joiner / buff present or abstain; src = REPRODUCED but the answer uses a cell solved from that row; "
          "eng=cf = engine answer identical to the closed form; repl=cf = engine in closed-form replication mode "
          "identical to the closed form)")
    return tot


# =========================================================================== R2: hero channels (section [9])
#: the R0/R1 adapters' words for a hero or joiner no frozen kit models
_UNMODELLED_HERO = ("hero ", "joiner ", "joiners ", "lab kit declined")


def _r0_unmodelled(row) -> list:
    """The hero / joiner items the R0/R1 adapters leave UNMODELLED on either path ([] = none)."""
    items = []
    try:
        items += [f"val {u}" for v in adapters.battle_from_corpus(row)["unmodelled"].values() for u in v]
    except adapters.CorpusInputMissing:
        pass
    try:
        m, _ = lab_gate.row_matchup(row)
        items += [f"gate {u}" for v in adapters.battle_from_matchup(m)["unmodelled"].values() for u in v]
    except Exception:                                                  # noqa: BLE001
        pass
    return sorted({i for i in items if i.split(" ", 1)[1].startswith(_UNMODELLED_HERO)})


def _row_heroes(row) -> set:
    return {kits.norm(h.get("hero")) for k in ("attacker", "defender") for h in (row[k].get("heroes") or [])}


def _channel_heroes(b) -> list:
    out = []
    for role in ("att", "def"):
        spec = (b[f"{role}_kit"] or {}).get("hero_channels")
        for e in (spec.entries if spec else ()):
            lv = [f"S{i + 1} L{x}" if x else f"S{i + 1} L5?" for i, x in enumerate(e.levels)
                  if (i + 1) in (e.slots if e.role == "captain" else (1,))]
            out.append(f"{role}:{e.role[0]}:{e.hero}({','.join(lv)})")
    return out


def _r2_run(b, seed=0):
    return simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], _opts(seed=seed))


def _loo_r2(row, b, res, status, registry, all_rows, derived_all, run=None):
    """SOURCE / EVIDENCE by the lab gate's leave-one-out rule (lab_gate.SOURCE_RULE), on the channel engine (R2) or
    on the engine reading `run` re-runs (R3: the default reading)."""
    run = run or _r2_run
    hits = sources.sources_hit(res.provenance, row["id"], registry["cells"], registry["construction"])
    if not hits:
        return "EVIDENCE", "no cell or rule solved from the row"
    without = None
    overrides = {}
    for key, n, kind in hits:
        if n <= 1:
            return "SOURCE", f"{key}: cannot be solved without the row (1 of 1)"
        full = lab_gate.resolve_cell(key, derived_all)
        if kind != "SOURCE" or full is lab_gate._NO_RESOLVER:
            return "SOURCE", f"{key} (1 of {n}): no function in the repo re-solves it"
        if without is None:
            without = lab_gate._derived([r for r in all_rows if r["id"] != row["id"]])
        w = lab_gate.resolve_cell(key, without)
        if w is None or not full:
            return "SOURCE", f"{key} (1 of {n}): no value without the row"
        overrides[key] = res.provenance.cells[key]["value"] * w / full
    if status != REPRO:
        return "EVIDENCE", "re-solvable without the row; the row does not reproduce either way"
    with lab_gate._CellsOverridden(overrides):
        again = run(b)
    att_total = sum(u["count"] for u in b["att_army"])
    def_total = sum(u["count"] for u in b["def_army"])
    st2, _ = score(row, lab_answer(again, att_total, def_total), (again.abstain or {}).get("flag"))
    keys = ", ".join(overrides)
    return ("EVIDENCE" if st2 == REPRO else "SOURCE"), f"{keys} re-solved without the row: {'still reproduces' if st2 == REPRO else 'no longer reproduces'}"


def _overlap(row, b, res, registry, heroes_by_row) -> list:
    """Double-count risk: a hero the channels apply that is also present in the source rows of a cell the answer
    uses (the cell may already contain its effect -- design 4.7 'never re-apply what the cell contains')."""
    applied = set()
    for role in ("att", "def"):
        spec = (b[f"{role}_kit"] or {}).get("hero_channels")
        applied |= {kits.norm(e.hero) for e in (spec.entries if spec else ())}
    out = []
    for key in res.provenance.cells:
        ids = registry["cells"].get(key) or set()
        inside = applied & set().union(*(heroes_by_row.get(i, set()) for i in ids)) if ids else set()
        if inside:
            out.append(f"{'/'.join(sorted(inside))} in the source rows of {key} ({len(ids)})")
    return out


def _r2_one(row, b, registry, all_rows, derived_all, heroes_by_row) -> dict:
    att_total = sum(u["count"] for u in b["att_army"])
    def_total = sum(u["count"] for u in b["def_army"])
    res = _r2_run(b)
    la = lab_answer(res, att_total, def_total)
    status, fails = score(row, la, (res.abstain or {}).get("flag"))
    out = {"status": status, "fails": fails, "answer": fmt(la), "abstain": (res.abstain or {}).get("flag"),
           "heroes": _channel_heroes(b), "rollup": res.provenance.rollup(),
           "misencoded": sorted({k.split(':')[0] for k, v in res.provenance.rules.items()
                                 if v["status"] == "MISENCODED"}),
           "overlap": _overlap(row, b, res, registry, heroes_by_row)}
    if any("chance rolled" in k for k in res.provenance.rules):
        runs = [_r2_run(b, seed=s) for s in range(lab_gate.N_RUNS)]
        sts = [score(row, lab_answer(x, att_total, def_total), (x.abstain or {}).get("flag"))[0] for x in runs]
        out["distribution"] = f"{sum(1 for s in sts if s == REPRO)}/{len(runs)} seeds reproduce"
    out["tag"], out["tag_why"] = _loo_r2(row, b, res, status, registry, all_rows, derived_all)
    # CONSTRUCTION (eval-R2 condition 3): a channel reading was read off this row
    from wos_sim.formula_research.lab_engine import heroes
    for reading, prefixes in heroes.CONSTRUCTION_ROWS.items():
        uses = any(reading.split(" (")[0] in k for k in res.provenance.rules)
        if uses and row["id"].startswith(prefixes) and out["tag"] != "SOURCE":
            out["tag"], out["tag_why"] = "CONSTRUC", f"the reading '{reading}' was constructed on this row"
    # NON-DISCRIMINATING: the same battle WITHOUT the channel heroes reproduces too
    free = {**b, "att_kit": _without_channels(b["att_kit"]), "def_kit": _without_channels(b["def_kit"])}
    fres = _r2_run(free)
    fst, _ = score(row, lab_answer(fres, att_total, def_total), (fres.abstain or {}).get("flag"))
    out["free_answer"], out["free_status"] = fmt(lab_answer(fres, att_total, def_total)), fst
    out["discriminating"] = not (status == REPRO and fst == REPRO)
    # +/-1: a reproduced turn count outside the recorded interval passes only on the gate's one-turn widening
    iv = lab_gate.turn_interval(row)
    out["tolerance"] = bool(status == REPRO and iv and la is not None and not (iv[0] <= la.turns <= iv[1]))
    # the report's trigger counts against the engine's, where the row records them (the gate does not score them)
    trig = []
    for side in ("attacker", "defender"):
        for h in row[side].get("heroes") or []:
            n_rep = h.get("triggers")
            if not isinstance(n_rep, int) or "joiner" in str(h.get("slot", "")).lower():
                continue
            m = heroes._SLOT_ANY.search(str(h.get("slot") or ""))
            if not m:
                continue
            slot = f"skill_{m.group(1)}"
            want = kits.norm(lab_gate.HERO_ALIASES.get(kits.norm(h.get("hero")), h.get("hero")))
            got = [v for (sd, role, hero, sl), v in res.hero_triggers.items()
                   if sd == side and role == "captain" and sl == slot and kits.norm(hero) == want]
            if got:
                trig.append(f"{h.get('hero')} S{m.group(1)} report {n_rep} / engine {got[0]}")
    out["triggers"] = trig
    return out


def _with_levels(b, hero_n, levels):
    """The battle with every captain `hero_n` of the channel specs set to `levels` (a report reading only)."""
    from dataclasses import replace as _rep
    out = dict(b)
    for role in ("att", "def"):
        kit = b[f"{role}_kit"]
        spec = (kit or {}).get("hero_channels")
        if spec is None:
            continue
        entries = tuple(_rep(e, levels=tuple(levels)) if kits.norm(e.hero) == hero_n and e.role == "captain" else e
                        for e in spec.entries)
        out[f"{role}_kit"] = {**kit, "hero_channels": _rep(spec, entries=entries)}
    return out


def _without_channels(kit):
    if not kit:
        return kit
    k = {kk: vv for kk, vv in kit.items() if kk != "hero_channels"}
    return k or None


def _count_changes(rows, names, frozen_captains, path="val", vulcanus_level=None):
    """Rows with a captain in `names`: (rows, answers changed, REPRODUCED default -> channel reading, the rows
    whose REPRODUCED status moves).  `vulcanus_level`: the Vulcanus captain's three skills at that level (the
    corpus records none) instead of the level-5 default."""
    n = changed = rep0 = rep1 = 0
    moved = []
    for r in rows:
        if not _row_heroes(r) & names:
            continue
        try:
            b0 = adapters.battle_from_corpus(r, channels=True)
            b1 = adapters.battle_from_corpus(r, channels=True, frozen_captains=frozen_captains)
        except adapters.CorpusInputMissing:
            continue
        if vulcanus_level is not None:
            b1 = _with_levels(b1, "vulcanus", (vulcanus_level,) * 3)
        att_total = sum(u["count"] for u in b0["att_army"])
        def_total = sum(u["count"] for u in b0["def_army"])
        x0, x1 = _r2_run(b0), _r2_run(b1)
        n += 1
        a0, a1 = lab_answer(x0, att_total, def_total), lab_answer(x1, att_total, def_total)
        changed += fmt(a0) != fmt(a1)
        s0, s1 = score(r, a0)[0], score(r, a1)[0]
        rep0 += s0 == REPRO
        rep1 += s1 == REPRO
        if (s0 == REPRO) != (s1 == REPRO):
            moved.append(f"{'GAINED' if s1 == REPRO else 'LOST'} {r['id'][:70]} {fmt(a0)} -> {fmt(a1)} obs {fmt_obs(r)}")
    return n, changed, rep0, rep1, moved


def _key(res):
    return (res.winner, res.turns, res.capped, tuple(sorted(res.survivors.items())), tuple(res.att_deaths),
            tuple(res.def_deaths), (res.abstain or {}).get("flag"))


def channel_identity(rows, names, opts):
    """(rows, identical): the frozen kit's answer against the channel code's on every row (both paths) where a
    hero in `names` is present and nothing else is left unmodelled (death turns of both sides compared)."""
    n = same = 0
    for path in ("val", "gate"):
        for r in rows:
            hs = _row_heroes(r)
            if not hs & names or ("seoyoon" in names and hs - {"seoyoon", "vulcanus", "gatot"}):
                continue
            try:
                if path == "val":
                    b0, b1 = adapters.battle_from_corpus(r), adapters.battle_from_corpus(r, channels=True, **opts)
                else:
                    m, _ = lab_gate.row_matchup(r)
                    b0 = adapters.battle_from_matchup(m)
                    b1 = adapters.battle_from_matchup(m, channels=True, **opts)
            except (adapters.CorpusInputMissing, lab_gate.NotExpressible):
                continue
            if any(b0["unmodelled"][s] for s in ("att", "def")):
                continue
            x0 = simulate(b0["att_army"], b0["def_army"], b0["att_kit"], b0["def_kit"], _opts())
            x1 = simulate(b1["att_army"], b1["def_army"], b1["att_kit"], b1["def_kit"], _opts())
            n += 1
            same += _key(x0) == _key(x1)
    return n, same


def r2_section(rows, registry):
    """[9] R2 -- every Type-1 row with a hero or joiner the R0/R1 engine left UNMODELLED, answered through the
    hero channels; SOURCE / EVIDENCE by leave-one-out.  Nothing here touches the baseline."""
    from wos_sim.formula_research.lab_engine import heroes
    print("\n[9] R2 HERO CHANNELS -- rows with a hero or joiner the R0/R1 engine left UNMODELLED, answered through")
    print("    lab_engine.heroes (catalog rows at the recorded levels; Gatot / Vulcanus captains on their frozen kits).")
    print("    Status = the lab gate's REPRODUCED definition; SOURCE / EVIDENCE = the gate's leave-one-out rule run on")
    print("    the channel engine.  overlap = a hero applied by the channels that is also in the source rows of a cell")
    print("    the answer uses (the cell may already contain it).  Nothing is added to lab_baseline.json.")
    print("    NON-DISCRIMINATING = the same battle without the channel heroes reproduces too (the row cannot tell the")
    print("    channels right from wrong); CONSTRUC = a channel reading was constructed on the row; '+/-1' = the turn")
    print("    count passes only on the gate's one-turn widening.  RELATIVE ONLY rows are not replayed (R4b).")
    heroes_by_row = {r["id"]: _row_heroes(r) for r in rows}
    derived_all = lab_gate._derived(rows)
    abs_rows = [r for r in rows if not lab_gate.is_relative_only(r)]
    sel = [(r, _r0_unmodelled(r)) for r in abs_rows]
    sel = [(r, u) for r, u in sel if u]
    tot = {"val": Counter(), "gate": Counter()}
    oos = []
    for r, items in sel:
        for path in ("val", "gate"):
            try:
                if path == "val":
                    b = adapters.battle_from_corpus(r, channels=True)
                else:
                    m, _ = lab_gate.row_matchup(r)
                    b = adapters.battle_from_matchup(m, channels=True)
            except (adapters.CorpusInputMissing, lab_gate.NotExpressible) as e:
                tot[path]["not expressible"] += 1
                if path == "gate":
                    print(f"    {'-':8} {'NOT EXPR':9} gate {r['id'][:70]:70} ({str(e)[:60]})")
                continue
            p = _r2_one(r, b, registry, rows, derived_all, heroes_by_row)
            tot[path][p["status"]] += 1
            if p["status"] == REPRO:
                tot[path][f"REPRODUCED {p['tag']}"] += 1
                if not p["discriminating"]:
                    tot[path]["REPRODUCED NON-DISCRIMINATING"] += 1
                elif p["tag"] == "EVIDENCE":
                    oos.append(f"{path} {r['id'][:60]}" + (" (+/-1)" if p["tolerance"] else ""))
            extra = []
            if p["status"] == REPRO and not p["discriminating"]:
                extra.append(f"NON-DISCRIMINATING (without the channel heroes: {p['free_answer']} "
                             f"{p['free_status'][:9]})")
            if p["tolerance"]:
                extra.append("+/-1: passes only on the one-turn widening")
            if p["triggers"]:
                extra.append("triggers " + "; ".join(p["triggers"]) + " (not scored by the gate)")
            if p.get("distribution"):
                extra.append(f"procs: {p['distribution']}")
            if p["misencoded"]:
                extra.append("MISENCODED " + "; ".join(p["misencoded"]))
            if p["overlap"]:
                extra.append("overlap: " + "; ".join(p["overlap"]))
            if p["status"] == NOT_REPRO:
                extra.append(f"fails {p['fails']}")
            if p["status"] == ABSTAIN:
                extra.append(f"abstain {p['abstain']}")
            print(f"    {p['tag']:8} {p['status'][:9]:9} {path:4} {r['id'][:70]:70} obs {fmt_obs(r):16} | R2 "
                  f"{p['answer']:18} {p['rollup'][:10]:10} | {' '.join(p['heroes'])}")
            print(f"             {p['tag_why']}" + ("  |  " + "  |  ".join(extra) if extra else ""))
    print(f"    rows selected: {len(sel)}")
    for path in ("val", "gate"):
        c = tot[path]
        print(f"    {path:4}: REPRODUCED {c[REPRO]} (SOURCE {c['REPRODUCED SOURCE']} / CONSTRUCTION "
              f"{c['REPRODUCED CONSTRUC']} / EVIDENCE {c['REPRODUCED EVIDENCE']}; of these NON-DISCRIMINATING "
              f"{c['REPRODUCED NON-DISCRIMINATING']}), NOT REPRODUCED {c[NOT_REPRO]}, ABSTAIN {c[ABSTAIN]}, "
              f"not expressible {c['not expressible']}")
    print(f"    out-of-sample EVIDENCE for the channels (reproduced, discriminating, not a source or construction "
          f"row): {len(oos)} -- " + "; ".join(oos))

    print("\n[9b] R2 the frozen kits against the channel code (both paths for the identities; VALIDATOR path for the "
          "changes)")
    for label, names, opts in (("lab kits (Eleonora / Patrick / Ahmose) through the channels, the rows the frozen "
                                "kits model, no pause", {"eleonora", "patrick", "ahmose"},
                                dict(only_lab_kit_rows=True, pause=False, seoyoon_via_channels=False)),
                               ("Seo-yoon through the channels instead of its frozen fold", {"seoyoon"},
                                dict(seoyoon_via_channels=True))):
        n, same = channel_identity(abs_rows, names, opts)
        print(f"    {label}: rows {n}, identical answers {same}" + ("  => channels" if n == same else ""))
    for label, names, frozen in (
            ("Vulcanus through the channels instead of its frozen folds (level 5: no Vulcanus level is recorded)",
             {"vulcanus"}, ("gatot",)),
            ("Gatot's catalog rows added through the channels on top of its frozen kit", {"gatot"}, ("vulcanus",))):
        n, changed, rep0, rep1, moved = _count_changes(abs_rows, names, frozen)
        print(f"    {label}: rows {n}, answers changed {changed}, REPRODUCED {rep0} -> {rep1}  => frozen kit kept")
        for m in moved:
            print(f"        {m}")
    n, changed, rep0, rep1, moved = _count_changes(abs_rows, {"vulcanus"}, ("gatot",), vulcanus_level=1)
    print(f"    Vulcanus through the channels at LEVEL 1 (the frozen folds' level; the corpus records no Vulcanus "
          f"level): rows {n}, answers changed {changed}, REPRODUCED {rep0} -> {rep1}")
    for m in moved:
        print(f"        {m}")
    print("    the catalog's Vulcanus rows against the MEASURED mechanics (inputs to R4 / R5; nothing changed here):")
    for i, d in enumerate(heroes.VULCANUS_CATALOG_DISCREPANCIES, 1):
        print(f"      ({i}) {d}")
    for hero, why in heroes.FROZEN_CAPTAINS.items():
        print(f"      {hero}: {why}")
    print("    lab-kit rows (H01-H11, AV01-AV03) with ALL their catalog rows through the channels (offense included):")
    for r in abs_rows:
        if not r["id"].startswith(("H0", "H1", "AV0")):
            continue
        try:
            b0 = adapters.battle_from_corpus(r)
            b1 = adapters.battle_from_corpus(r, channels=True)
        except adapters.CorpusInputMissing:
            continue
        att_total = sum(u["count"] for u in b0["att_army"])
        def_total = sum(u["count"] for u in b0["def_army"])
        x0 = simulate(b0["att_army"], b0["def_army"], b0["att_kit"], b0["def_kit"], _opts())
        x1 = _r2_run(b1)
        a0, a1 = lab_answer(x0, att_total, def_total), lab_answer(x1, att_total, def_total)
        print(f"      {r['id'][:66]:66} obs {fmt_obs(r):16} | frozen kit {fmt(a0):18} {score(r, a0)[0][:9]:9} | "
              f"channels {fmt(a1):18} {score(r, a1)[0][:9]:9}"
              + (f"  ({(x1.abstain or {}).get('flag')})" if a1 is None else ""))


# =========================================================================== R3: multi-class sides (section [10])
#: the R4b army-scale rows (one class per side; the brief's exp3a / 4 / 4b / 4c / 5 / 7, X1, X2 and exp1 / exp2)
ARMY_SCALE_FOLDER = "ArmyScale_FullPanel_2026-07"
#: the readings printed next to R3's default (class scope) on every multi-class row
R3_READINGS = (("side scope", {"pool_scope": "side"}), ("R2 reading", dict(R2_READING)),
               ("front_hp", {"composition": "front_hp"}))


def multi_class(row) -> bool:
    """A side with more than one class, or more than one stack of one class (mixed tiers)."""
    for k in ("attacker", "defender"):
        names = [c["cls"] for c in row[k].get("classes") or []]
        if len(set(names)) > 1 or len(names) > len(set(names)):
            return True
    return False


def multi_unit_gatot(row) -> bool:
    """A Gatot-led side whose Infantry has more than one unit (R3 puts its front under the shield-free clock guard)."""
    for k in ("attacker", "defender"):
        side = row[k]
        if any(h.get("hero") == "Gatot" for h in side.get("heroes") or []) and sum(
                c["count"] for c in side.get("classes") or [] if c["cls"] == "Infantry") > 1:
            return True
    return False


def _r3_battles(row) -> dict:
    """{"val" | "gate": the battle, or the reason the row is not expressible on that path}."""
    out = {}
    for path in ("val", "gate"):
        try:
            if path == "val":
                out[path] = adapters.battle_from_corpus(row)
            else:
                m, _ = lab_gate.row_matchup(row)
                out[path] = adapters.battle_from_matchup(m)
        except (adapters.CorpusInputMissing, lab_gate.NotExpressible) as e:
            out[path] = str(e)
    return out


def _r3_run(b, **kw):
    return simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(**kw))


def _totals(b):
    return sum(u["count"] for u in b["att_army"]), sum(u["count"] for u in b["def_army"])


def _abstain_text(res) -> str:
    ab = res.abstain or {}
    return " ".join(str(ab[k]) for k in ("flag", "direction", "why") if ab.get(k))


def router_reading(b):
    """(Answer | None, text): what the Type-1 router would answer IF it classified the input -- the bridge's reading
    (router options: the frozen stage-6.5 Gatot rule, rule A on the independent clocks) and its validity guards."""
    from wos_sim.formula_research.lab_engine import bridge
    from wos_sim.predictor import type1_router as tr
    rb = bridge.router_battle(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
    if rb["winner"] == "uncertain":
        return None, f"abstain {(rb.get('gatot_abstain') or {}).get('flag')}"
    at, dt = _totals(b)
    res = rb["lab_result"]
    if rb["winner"] == res.scored_winner and rb["turns"] == res.turns:
        ans = lab_answer(res, at, dt)
    else:
        left = float(rb["survivors"]["winner_units_left"])
        ans = lab_gate.Answer(winner=rb["winner"], turns=float(rb["turns"]),
                              survivors={"attacker": left if rb["winner"] == "attacker" else 0.0,
                                         "defender": left if rb["winner"] == "defender" else 0.0},
                              p_win_own=float("nan"), path="router")
    guard = tr._unsupported_winner(rb, at, dt, b["att_kit"], b["def_kit"])
    return ans, (f"validity guard {guard[0]}: the router would abstain" if guard else "no guard: would answer")


def _r3_tag(row, b, res, status, registry, rows, derived_all):
    """SOURCE / CONSTRUCTION / EVIDENCE of the R3 answer: a construction row of a rule it uses is CONSTRUC; else
    the lab gate's leave-one-out rule on the default reading."""
    hits = sources.sources_hit(res.provenance, row["id"], registry["cells"], registry["construction"])
    cons = sorted({k for k, _n, kind in hits if kind == "CONSTRUCTION"})
    if cons:
        return "CONSTRUC", f"a construction row of {', '.join(cons)}"
    return _loo_r2(row, b, res, status, registry, rows, derived_all, run=lambda bb: _r3_run(bb))


def r3_one(row, b, registry, rows, derived_all) -> dict:
    """The R3 default on one battle, scored, with the other readings and the SOURCE / EVIDENCE tag."""
    at, dt = _totals(b)
    res = _r3_run(b)
    la = lab_answer(res, at, dt)
    status, fails = score(row, la, (res.abstain or {}).get("flag"))
    out = {"status": status, "fails": fails, "answer": fmt(la), "abstain": _abstain_text(res),
           "regimes": dict(res.regimes), "rollup": res.provenance.rollup(), "readings": {},
           "redirects": sorted(f for f in res.provenance.flags if "REDIRECTED" in f)}
    for name, kw in R3_READINGS:
        x = _r3_run(b, **kw)
        xa = lab_answer(x, at, dt)
        out["readings"][name] = (fmt(xa) if xa else f"abstain {(x.abstain or {}).get('flag')}",
                                 score(row, xa, (x.abstain or {}).get("flag"))[0])
    # eval-R3 condition 3(c): a row every reading answers alike cannot tell R3's rules from R2's
    out["discriminating"] = any(a != (out["answer"] if la else f"abstain {(res.abstain or {}).get('flag')}")
                                for a, _s in out["readings"].values())
    out["tag"], out["tag_why"] = _r3_tag(row, b, res, status, registry, rows, derived_all)
    return out


def r3_identity(rows):
    """(compared, identical, [(path, id)] that differ): R3's default against the R2 reading on every row, both paths."""
    n = same = 0
    diff = []
    for r in rows:
        for path, b in _r3_battles(r).items():
            if isinstance(b, str):
                continue
            n += 1
            if _key(_r3_run(b)) == _key(_r3_run(b, **R2_READING)):
                same += 1
            else:
                diff.append((path, r["id"]))
    return n, same, diff


def t6b_tables(rows):
    """[10c] The duo ladders under the two readings T6b decides between, in ANCHOR mode (the law cannot give the duo's
    clock into a Gatot-led front without the FITTED S-curve; the measured N = 1 rung gives it: t_solo = 78).
      cadence     the stage-5 factors 33/54/57 of 78 and the mop-up 4/3 turns per unit (the engine's anchor mode, E6)
      HP-limited  rule C: each of the duo's two one-unit stacks pools P = sqrt(1 x min(2, N_target)) instead of the
                  single-target 1, so a unit takes t / P; deaths on whole turns with carry-over (the linear count);
                  front t = 78; a backliner's t = the LAW clock of the duo onto one backliner of that row (validator
                  path, Vulcanus folds) -- no number fitted, nothing taken from the observed turns."""
    from wos_sim.formula_research.lab_engine import pooling
    one = {"A": 1, "D": 1, "L": 1, "H": 1}             # anchor mode reads no stat (as section [7] E6)
    ladder = {1: "ColonelMuller_1v2_T1InfvT1Inf+T1MM_Gatot_Gatot", 2: "MuellerAlpaca_2v2_2T1InfvFC1T1Inf",
              3: "manual_ladder_n3", 4: "manual_ladder_n4", 5: "manual_ladder_n5"}
    obs_by_n = {n: (next((x for x in rows if x["id"].startswith(p)), None) or {}).get("outcome", {}).get("turns")
                for n, p in ladder.items()}
    t_solo = float(obs_by_n[1])                          # the MEASURED N = 1 rung (78)
    print(f"    front ladder (N T1 Infantry against the duo): end turn; t_solo = {t_solo:g} (the N = 1 row, MEASURED)")
    print(f"      {'N':>2} {'observed':>9} {'cadence':>8} {'HP-limited (C)':>15}   per unit: cadence 54 / 57, HP-limited "
          f"t_solo/P = {t_solo / pooling.pool(pooling.BEYOND, 'C', 1, 2, 2):.2f}")
    for n in ladder:
        obs = obs_by_n[n]
        cad = simulate([{"cls": "Infantry", "tier": 1, "count": n, "eff": one}],
                       [{"cls": "Marksman", "tier": 1, "count": 1, "eff": one}], None, None,
                       _opts(apply_kits=False, directions=("def",), anchor_t_solo=(t_solo, None))).wipe_turn.get("att")
        p = pooling.pool(pooling.BEYOND, "C", 1, 2, n) if n > 1 else 1.0
        hp = lab.ceil_turns(n * t_solo / p)
        print(f"      {n:2d} {str(obs):>9} {str(cad):>8} {hp:15d}")
    print("    backline ladders (1 Gatot-led T1 Infantry + k T1 backliners against the duo): front death / end turn")
    print("      (observed = the attacker's / defender's Gatot S2 trigger counts, stage5_composition.derive_ratios' "
          "convention, or the recorded turns; the gate scores neither)")
    print(f"      {'row':52} {'k':>2} {'observed':>11} | {'cadence':>9} | {'law t_back':>10} {'HP-limited (C)':>14}")
    for r in rows:
        if r["folder"] not in ("Meuller_Alpaca_v5_8_Battle", "MuellerAlpaca_Gatot_2v2") and not r["id"].startswith(
                "manual_mixed_1_infantry"):
            continue
        att = r["attacker"]["classes"]
        backs = [c for c in att if c["cls"] != "Infantry"]
        if len(backs) != 1 or sum(c["count"] for c in att if c["cls"] == "Infantry") != 1:
            continue
        k, bcls = backs[0]["count"], backs[0]["cls"]
        s2 = {side: [h.get("triggers") for h in r[side].get("heroes") or []
                     if h.get("hero") == "Gatot" and h.get("slot") == "Skill 2"] for side in ("attacker", "defender")}
        front_obs = s2["attacker"][0] if s2["attacker"] and s2["attacker"][0] else None
        end_obs = (s2["defender"][0] if s2["defender"] and s2["defender"][0] else None) or r["outcome"].get("turns")
        cadx = simulate([{"cls": "Infantry", "tier": 1, "count": 1, "eff": one},
                         {"cls": bcls, "tier": 1, "count": k, "eff": one}],
                        [{"cls": "Marksman", "tier": 1, "count": 1, "eff": one}], None, None,
                        _opts(apply_kits=False, directions=("def",), anchor_t_solo=(t_solo, None)))
        cad_front = next(t for t, c in cadx.att_deaths if c == "Infantry")
        try:
            bv = adapters.battle_from_corpus(r)
        except adapters.CorpusInputMissing:
            bv = None
        t_back = None
        if bv is not None:
            unit = next(u for u in bv["att_army"] if u["cls"] == bcls)
            lone = simulate([{**unit, "count": 1}], bv["def_army"], None, bv["def_kit"], Options(directions=("def",)))
            t_back = lone.t_cross.get("att")
        p = pooling.pool(pooling.BEYOND, "C", 1, 2, 1 + k)
        hp = "-" if t_back is None else f"{lab.ceil_turns(t_solo / p)}/{lab.ceil_turns((t_solo + k * t_back) / p)}"
        note = "  (manual row: tier assumed, no panel -- its law clock is not comparable)" if r["id"].startswith(
            "manual_") else ""
        print(f"      {r['id'][:52]:52} {k:2d} {str(front_obs) + '/' + str(end_obs):>11} | "
              f"{cad_front:>3}/{cadx.wipe_turn.get('att')!s:<5} | {('-' if t_back is None else f'{t_back:.2f}'):>10} "
              f"{hp:>14}{note}")
    per = t_solo / pooling.pool(pooling.BEYOND, "C", 1, 2, 2)
    print("    cadence = the stage-5 rule on its own SOURCE rows (it reproduces them by construction: not evidence);")
    print(f"    HP-limited misses every rung through the first death ({lab.ceil_turns(per)} against "
          f"{math.ceil(comp.TANK_FIRST * t_solo)}: the design's listed miss);")
    print(f"    its per-unit interval is C's {per:.1f} against the measured {round(comp.TANK_MIDDLE * t_solo)} / "
          f"{round(comp.TANK_LAST * t_solo)}.  The owner's T6b (the hero-less duo ladder) decides.")


def r3_section(rows, registry):
    """[10] R3 -- sides with more than one class (or several stacks of one class): front-class absorption, HP-limited
    overflow, the duo's tanking / mop-up only in its measured regime.  Nothing here touches the baseline."""
    from wos_sim.predictor import type1_router as tr
    print("\n[10] R3 MULTI-CLASS SIDES -- every dealer stack hits the enemy FRONT class (Infantry -> Lancer -> Marksman);")
    print("     the damage beyond the front class's last troop flows to the next class in the same turn (HP-limited,")
    print("     ASSUMED); a class of several stacks is hit one troop at a time, the next from the stack with the most")
    print("     standing troops (ASSUMED); the stage-5 tanking factors and the mop-up cadence only in their MEASURED")
    print(f"     regime (the Alpaca duo, a known copy, against Mueller's aura'd Gatot-led T1 front: Infantry x "
          f"{eng.DUO_FRONT_RUNGS}, or 1 Infantry + {eng.DUO_BACKLINE_RUNGS} backliners of one class).")
    print("     Pooling: the stacks of one class pool together (class scope, R3 default); the side scope is the")
    print("     printed alternative -- class vs side scope is ASSUMED, decided by the pooling-scope ladder (round-2")
    print("     red team: 300 hero-less T1 Inf+MM vs 480 T1 Inf).  A multi-unit Gatot-led front gets the shield-free")
    print("     clock guard, as a one-unit front does.")
    print("     Sections [1]-[9b] are PINNED to the R2 reading (composition='stage5', pool_scope='stack') and are")
    print("     byte-identical to R2 only because of that pin; this section is R3's default reading.")
    abs_rows = [r for r in rows if not lab_gate.is_relative_only(r)]
    by_id = {r["id"]: r for r in abs_rows}
    n, same, diff = r3_identity(abs_rows)
    mc = [(p, rid) for p, rid in diff if multi_class(by_id[rid])]
    gm = [(p, rid) for p, rid in diff if not multi_class(by_id[rid]) and multi_unit_gatot(by_id[rid])]
    off = [(p, rid) for p, rid in diff if not multi_class(by_id[rid]) and not multi_unit_gatot(by_id[rid])]
    print(f"\n[10a] R3 default against the R2 reading, every row, both paths: compared {n}, identical {same}, differ "
          f"{len(diff)}: multi-class {len(mc)}, single-class with a multi-unit Gatot-led side (the R3 guard) "
          f"{len(gm)}, any other single-class row {len(off)}")
    for p, rid in gm:
        print(f"      multi-unit Gatot-led side: {p} {rid}")
    for p, rid in off:
        print(f"      OTHER single-class row differs: {p} {rid}")
    baseline = lab_gate.load_baseline() or {}
    base_ids = set(baseline.get("reproduced", []))
    tags = baseline.get("row_tags") or {}
    derived_all = lab_gate._derived(rows)
    print("\n[10b] multi-class rows: R3 default = class scope (status by the lab gate's definition) | side scope (the")
    print("      alternative, ASSUMED either way) | the R2 reading | front_hp | regimes")
    print("      tag = SOURCE / CONSTRUC / EVIDENCE of the R3 answer (leave-one-out); the router line = what the Type-1")
    print("      router would answer if it classified the input (it does not: multi_class)")
    tot = {"val": Counter(), "gate": Counter()}
    router_tot = Counter()
    sel = [r for r in abs_rows if multi_class(r)]
    for r in sel:
        bs = _r3_battles(r)
        mark = ""
        if r["id"] in base_ids:
            t = tags.get(r["id"], {})
            mark = (f"  [lab_baseline.json: {'SOURCE' if t.get('source') else 'EVIDENCE'}, answered by "
                    f"{t.get('answered_by')}]")
        print(f"    {r['id'][:96]}  obs {fmt_obs(r)}{mark}")
        for path in ("val", "gate"):
            b = bs[path]
            if isinstance(b, str):
                tot[path]["not expressible"] += 1
                print(f"      {path:4} NOT EXPRESSIBLE ({b[:70]})")
                continue
            p = r3_one(r, b, registry, rows, derived_all)
            tot[path][p["status"]] += 1
            for name, (_a, s) in p["readings"].items():
                tot[path][f"{name} {s}"] += 1
            if p["status"] == REPRO:
                tot[path][f"REPRODUCED {p['tag']}"] += 1
                tot[path]["REPRODUCED discriminating"] += p["discriminating"]
            rd = " | ".join(f"{k} {a} {s[:9]}" for k, (a, s) in p["readings"].items())
            print(f"      {path:4} {p['tag']:8} {p['status'][:9]:9} {p['answer']:18} | {rd} | {p['regimes']}")
            extra = [x for x in (p["abstain"], f"fails {p['fails']}" if p["status"] == NOT_REPRO else "",
                                 "; ".join(p["redirects"]),
                                 "NON-DISCRIMINATING: every reading gives the same answer" if not p["discriminating"]
                                 else "") if x]
            print(f"           {p['tag_why']}" + ("  |  " + "  |  ".join(extra) if extra else ""))
            if path == "gate":
                ans, why = router_reading(b)
                rs = score(r, ans)[0] if ans is not None else ABSTAIN
                router_tot[rs] += 1
                if ans is not None and not why.startswith("validity guard"):
                    router_tot["unguarded " + rs] += 1
                print(f"           router: {fmt(ans) if ans else why} {rs[:9] if ans else ''} "
                      f"{why if ans else ''}; classifier: {tr._type1_classifiable(lab_gate.row_matchup(r)[0])[1][:60]}")
    print(f"    multi-class rows: {len(sel)} (RELATIVE ONLY rows with several classes, not replayed: "
          f"{sum(1 for r in rows if lab_gate.is_relative_only(r) and multi_class(r))})")
    for path in ("val", "gate"):
        c = tot[path]
        print(f"    {path:4}: class scope (R3 default) REPRODUCED {c[REPRO]} (SOURCE {c['REPRODUCED SOURCE']} / "
              f"CONSTRUCTION {c['REPRODUCED CONSTRUC']} / EVIDENCE {c['REPRODUCED EVIDENCE']}; discriminating "
              f"{c['REPRODUCED discriminating']}), NOT REPRODUCED {c[NOT_REPRO]}, ABSTAIN {c[ABSTAIN]}, "
              f"not expressible {c['not expressible']}")
        print("          " + "  |  ".join(f"{name} REPRO/NOT/ABST {c[name + ' ' + REPRO]}/{c[name + ' ' + NOT_REPRO]}/"
                                         f"{c[name + ' ' + ABSTAIN]}" for name, _kw in R3_READINGS))
    print(f"    router reading on the gate path: REPRODUCED {router_tot[REPRO]}, NOT REPRODUCED {router_tot[NOT_REPRO]}, "
          f"ABSTAIN {router_tot[ABSTAIN]}; answered AND past the router's validity guards: REPRODUCED "
          f"{router_tot['unguarded ' + REPRO]}, NOT REPRODUCED {router_tot['unguarded ' + NOT_REPRO]}")
    if router_tot["unguarded " + REPRO] == 0:
        print("    => ROUTER DOMAIN (R3): no multi-class row is reproduced by the router's own reading past its validity")
        print("       guards, so no multi-class shape qualifies: type1_router._type1_classifiable keeps declining every")
        print("       multi-class input ('multi_class') -- the widening is EMPTY, the router is unchanged")
    else:
        print("    => ROUTER DOMAIN (R3): rows reproduced by the router's reading past its guards exist -- review them "
              "before any widening (none is applied by this scoreboard)")

    print("\n[10c] T6b: the duo ladders under the two readings (anchor mode)")
    t6b_tables(rows)

    print("\n[10d] army-scale rows (R4b; ONE class per side, so R3's targeting does not apply: the linear regime, unchanged)")
    for r in abs_rows:
        if r["folder"] != ARMY_SCALE_FOLDER:
            continue
        for path, b in _r3_battles(r).items():
            if isinstance(b, str):
                print(f"      {path:4} {'-':8} {r['id'][:60]:60} NOT EXPRESSIBLE ({b[:50]})")
                continue
            at, dt = _totals(b)
            res = _r3_run(b)
            la = lab_answer(res, at, dt)
            st_ = score(r, la, (res.abstain or {}).get("flag"))[0]
            same_r2 = _key(res) == _key(_r3_run(b, **R2_READING))
            tag, _why = _r3_tag(r, b, res, st_, registry, rows, derived_all)
            print(f"      {path:4} {tag:8} {r['id'][:60]:60} obs {fmt_obs(r):18} | R3 {fmt(la):20} {st_[:9]:9} | "
                  f"{'= R2 reading' if same_r2 else 'DIFFERS from the R2 reading'} | {res.regimes}")


# =========================================================================== R4: troop skills (new)
#: [11c] runs per real battle (CRN seeds 0..n-1): the R4 default, and the two comparison readings with fewer runs
REAL_RUNS, REAL_RUNS_BRANCH = 50, 25
R4_REAL_READINGS = (("R4 default", {}), ("Ambusher redirect", {"ambusher": "redirect"}),
                    ("R3 (no troop skills)", {"troop_skills": False}))
#: eval-R4 condition 1: where an Ambusher strike lands when the enemy has NO Marksmen standing (the default first)
NO_MM_READINGS = (("rearmost (default)", "rearmost"), ("front (branch)", "front"), ("none (branch)", "none"))
#: eval-R4 condition 2, REPORT ONLY: G_l of the Marksmen above their last MEASURED rung held at that rung's value
HELD_GL = ("Marksman",)
HELD = "R4 default, G_l(MM) held"
#: the runs behind each no-Marksmen reading
NO_MM_RUNS = {"rearmost": "R4 default", "front": "no-MM front (branch)", "none": "no-MM none (branch)"}
#: STAGE7A s.4.6: the candidate identities of the unidentified troop-skill icon rows (hypotheses only, never fitted)
ICON_CANDIDATES = (("fiery gate", "Infantry", "Crystal Shield"), ("blue blade", "Lancer", "Crystal Lance"),
                   ("gun", "Marksman", "Crystal Gunpowder"))
#: the class each proc family belongs to and the damage sources (troops.TroopLayer.deliver) its kills compare with
PROC_CLASS = {"Ambusher": "Lancer", "Volley": "Marksman", "Crystal Lance": "Lancer", "Crystal Gunpowder": "Marksman",
              "Crystal Shield": "Infantry", "Incandescent Field": "Lancer"}
KILL_SOURCES = {"Ambusher": ("Ambusher",), "Volley": ("Volley",),
                "Crystal Gunpowder": ("Crystal Gunpowder", "Flame Charge")}


def _unlocks():
    """(the T-unlock of the T7 troop skills, the lowest FC unlocking a troop PROC) -- read from troop_catalog."""
    from wos_sim.troop_catalog import TROOP_SKILL_CATALOG as cat
    t_min = min(int(s.unlock[1:]) for s in cat if s.unlock.startswith("T") and s.proc_chance)
    fc_min = min(int(s.unlock[2:]) for s in cat if s.unlock.startswith("FC") and s.proc_chance)
    return t_min, fc_min


def _row_troop_skills(row) -> list:
    from wos_sim.formula_research.lab_engine import troops
    counters = {n for n, _p in troops.COUNTERS.values()}
    out = set()
    for k in ("attacker", "defender"):
        for c in row[k].get("classes") or []:
            for s in troops.stack_skills(c["cls"], c.get("tier"), c.get("fc")):
                if s.name not in counters:
                    out.add(f"{k[:3]} {c['cls'][:3]} T{c.get('tier')}: {s.name}")
    return sorted(out)


def troop_rows(rows) -> list:
    """Corpus rows with a class at the T7 unlock or above, or at FC >= the lowest troop-proc unlock."""
    t_min, fc_min = _unlocks()
    return [r for r in rows if any((c.get("tier") or 0) >= t_min or (c.get("fc") or 0) >= fc_min
                                   for k in ("attacker", "defender") for c in r[k].get("classes") or [])]


def r4_identity(sel) -> tuple:
    """(compared, identical, [(path, reading, id, R4 answer, troop-free answer, obs)]): R4's default against
    troop_skills=False, both paths, under R3's default and the R2 reading ([1]-[9b])."""
    n = same = 0
    diff = []
    for r in sel:
        if lab_gate.is_relative_only(r):
            continue
        for path, b in _r3_battles(r).items():
            if isinstance(b, str):
                continue
            at, dt = _totals(b)
            for reading, kw in (("R3 default", {}), ("R2 reading", dict(R2_READING))):
                n += 1
                x, y = _r3_run(b, **kw), _r3_run(b, troop_skills=False, **kw)
                if _key(x) == _key(y):
                    same += 1
                else:
                    diff.append((path, reading, r["id"], fmt(lab_answer(x, at, dt)), fmt(lab_answer(y, at, dt)),
                                 fmt_obs(r)))
    return n, same, diff


def passive_matrix(tier: int, fc=None) -> dict:
    """{(dealer class, target class): the factor the troop PASSIVES put on t_unit} for one stack per side."""
    from wos_sim.formula_research.lab_engine import troops
    from wos_sim.formula_research.lab_engine.provenance import Provenance
    out = {}
    for dc in comp.ABSORB_ORDER:
        for tc in comp.ABSORB_ORDER:
            unit = lambda c: {"cls": c, "tier": tier, "fc": fc, "count": 1,          # noqa: E731
                              "eff": {"A": 1.0, "D": 1.0, "L": 1.0, "H": 1.0}}
            A, D = eng._Side("att", [unit(dc)], None), eng._Side("def", [unit(tc)], None)
            layer = troops.TroopLayer({"att": A, "def": D}, {}, Provenance())
            out[(dc, tc)] = layer.passive_clock_factor(
                "att", A.stacks[0], D.stacks[0], (f"K {dc[:3]}->{tc[:3]}", f"G_w {dc} T{tier}", f"G_l {tc} T{tier}"))
    return out


def _telemetry() -> dict:
    import os
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage7a_telemetry.json"),
              encoding="utf-8") as fh:
        return json.load(fh)


def _raw_report(aid: str):
    """RAW_0n -> wos_sim/data/reports/report_00n.json (None for the T12 reports)."""
    import os
    if not aid.startswith("RAW_"):
        return None
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "reports",
                     f"report_0{aid[4:]}.json")
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def real_clocks(tel) -> dict:
    """{battle: ((lo, hi), source)}: RAW = STAGE7A s.4.1 (stage7a_telemetry.json `clocks`, T_band); T12_0n =
    anchor_eval.REALITY An (the same five battles, A1-A5)."""
    from wos_sim import anchor_eval as ae
    out = {c["rid"]: (tuple(c["T_band"]), "STAGE7A s.4.1") for c in tel["clocks"]}
    for i, a in enumerate(sorted(ae.REALITY), start=1):
        out[f"T12_{i:02d}"] = (tuple(ae.REALITY[a]["turns"]), f"anchor_eval {a}")
    return out


def _summary(res, real) -> dict:
    return {"win": res.scored_winner == real, "turns": res.turns, "capped": res.capped,
            "abstain": (res.abstain or {}).get("flag"), "trig": dict(res.troop_triggers),
            "src": dict(res.damage_by_source), "amb": dict(res.ambush_strikes)}


def real_battles(n_main: int, n_branch: int) -> list:
    """The 13 real battles (REPORT ONLY) through lab_engine: adapters.battle_from_real, the default Options (since
    2026-10-20 beyond_table="measured_steps": T11 / T12 on the T10 base x wos_sim.tier_steps' net steps; until then
    "t10_standin"), each reading over CRN seeds 0..n-1.  Nothing here is scored or enters any ratchet."""
    from wos_sim.normalize_reports import golden_anchors
    from wos_sim.predictor import serialize
    from wos_sim.predictor.profiles import Matchup
    out = []
    for aid, scen, exp in golden_anchors():
        m = Matchup(serialize.profile_from_dict(scen["own"]), serialize.profile_from_dict(scen["enemy"]))
        b = adapters.battle_from_real(m)
        real = "attacker" if (exp["real_winner"] == "own") == m.own_is_attacker else "defender"
        rec = {"id": aid, "real": real, "own": "att" if m.own_is_attacker else "def", "notes": b["notes"],
               "t12": {k: (b[f"{k}_kit"] or {}).get("t12_levels") for k in ("att", "def")},
               "army": {k: [(u["cls"][:3], u["tier"], u.get("fc"), u["count"]) for u in b[f"{k}_army"]]
                        for k in ("att", "def")}, "runs": {}}
        t_min, _fc_min = _unlocks()
        # a side whose T7+ Lancers (Ambusher) face an enemy that deploys no Marksmen (eval-R4 condition 1: RAW_07)
        rec["no_mm"] = [k for k, o in (("att", "def"), ("def", "att"))
                        if any(u["cls"] == "Lancer" and u["tier"] >= t_min for u in b[f"{k}_army"])
                        and not any(u["cls"] == "Marksman" for u in b[f"{o}_army"])]
        # [11e]: the default with G_l(MM) held (the counterfactual); [11c] / [11e]: the two other no-Marksmen readings
        # where a side's Ambusher faces no Marksmen
        extra = [(HELD, {"g_l_hold": HELD_GL})]
        if rec["no_mm"]:
            extra += [(NO_MM_RUNS[v], {"ambusher_no_mm": v}) for _lab, v in NO_MM_READINGS[1:]]
        for name, kw in tuple(R4_REAL_READINGS) + tuple(extra):
            n = n_main if not kw else n_branch
            rec["runs"][name] = [_summary(simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"],
                                                   Options(seed=s, **kw)), real)
                                 for s in range(n)]
        out.append(rec)
    return out


def _ambush_per_trigger(runs, side, unit=1.0, on=None):
    """(mean Ambusher damage per trigger over the runs that triggered, runs that triggered, runs whose Ambusher dealt
    nothing although it triggered) -- `unit` converts troops into the report's Kills unit.  `on` = a class: per
    strike that LANDED on that class instead (Result.ambush_strikes)."""
    per, dead = [], 0
    for r in runs:
        if on is not None:
            t, mine = r["amb"].get((side, on), (0, 0.0))
        else:
            t, mine = r["trig"].get((side, "Lancer", "Ambusher"), 0), r["src"].get((side, "Ambusher"), 0.0)
        if not t:
            continue
        per.append(mine / t * unit)
        dead += mine == 0
    return (sum(per) / len(per) if per else float("nan")), len(per), dead


def _median(xs):
    """The conventional median of a non-empty list (the [11e] ratio summaries)."""
    import statistics
    return statistics.median(xs)


def _q(xs, q):
    """Nearest-rank quantile of a non-empty list."""
    s = sorted(xs)
    return s[min(len(s) - 1, max(0, math.ceil(q * len(s)) - 1))]


def _report_rows(tel, aid, own) -> tuple:
    """({(side, family): (n, label)} trigger rows, [kills rows]) of one RAW battle from stage7a_telemetry.json;
    side = "att" | "def" (friendly = the profile's own side)."""
    side_of = {"friendly": own, "enemy": "def" if own == "att" else "att"}
    trig = {}
    for t in tel["tests"]:
        if t["rid"] == aid and t["skill"] in ("Ambusher", "Volley"):
            trig[(side_of[t["side"]], t["skill"])] = (t["n"], "identified" if t.get("identified_in_file", True)
                                                      else "likely")
    for u in tel["unidentified"]:
        if u["rid"] != aid:
            continue
        for text, _cls, fam in ICON_CANDIDATES:
            if text in u["skill"]:
                n0, _l = trig.get((side_of[u["side"]], fam), (0, ""))
                trig[(side_of[u["side"]], fam)] = (n0 + u["n"], f"candidate '{text}'")
    kills = []
    for k in tel["kills"]:
        if k["rid"] != aid:
            continue
        fam = ("Ambusher" if "Ambusher" in k["skill"] else "Volley" if "Volley" in k["skill"]
               else "Crystal Gunpowder" if "gun" in k["skill"] else None)
        if fam is not None:
            kills.append((side_of[k["side"]], fam, k["kills"], k["n"], k["skill"]))
    return trig, kills, side_of


def r4_section(rows, n_main=REAL_RUNS, n_branch=REAL_RUNS_BRANCH):
    """[11] R4 -- troop passives, troop procs (Type 2) and the T12 skills in lab_engine.  Nothing enters the ratchet."""
    from wos_sim.formula_research.lab_engine import troops
    t_min, fc_min = _unlocks()
    print("\n[11] R4 TROOP SKILLS -- passives on the clock (each once, skipped where a cell already carries it), troop")
    print("     procs as chance events per CLASS attack event on their measured / assumed streams (any unlocked proc")
    print("     makes a battle Type 2: a distribution, CRN-seeded), the T12 skills pooled with the hero channels' sums.")
    print("     Nothing in this section is scored against the ratchet or enters it.")
    sel = troop_rows(rows)
    print(f"\n[11a] corpus rows with a class at T{t_min}+ or FC >= {fc_min} (the troop-proc unlocks): {len(sel)} "
          f"(RELATIVE ONLY: {sum(1 for r in sel if lab_gate.is_relative_only(r))})")
    for r in sel:
        rel = lab_gate.is_relative_only(r)
        print(f"    {'REL ' if rel else '    '}{r['id'][:72]:72} {'; '.join(_row_troop_skills(r))[:120]}")
    n, same, diff = r4_identity(sel)
    print(f"    R4 default against troop_skills=False (both paths; R3's default and the R2 reading): compared {n}, "
          f"identical {same}, differ {len(diff)}")
    for path, reading, rid, a, z, obs in diff:
        print(f"      NEWLY APPLIES {path} {reading:10} {rid[:70]:70} R4 {a:18} troop-free {z:18} obs {obs}")
    if not diff:
        print("    => no replayed row has a passive that applies (every T7+ class is Infantry; Bands of Steel needs a")
        print("       LANCER attacker; no row reaches FC3) and no row unlocks a proc or carries a T12 level: every lab")
        print("       row is byte-identical, [1]-[10] included.  The one row where a passive would apply is RELATIVE")
        print("       ONLY (v9c_7500: T6 Lancers attack T7 Infantry -> Bands of Steel x1.10 on that clock), not replayed.")
    print("\n[11b] NO DOUBLE COUNT -- the passives ACTIVE in each cell's own-pair source rows (ratchet rule 2; the roles")
    print("      from the cell key: K A->B the class-A side deals, G_w the dealer, G_l the struck side) and the factor")
    print("      the layer puts on t_unit, one stack per side:")
    reg = troops.cell_passives()
    for key in sorted(k for k in reg if k.startswith("K ")):
        print(f"      {key:14} carries {sorted(reg[key]) or '-'}")
    other = {k: sorted(v) for k, v in sorted(reg.items()) if v and not k.startswith("K ")}
    print(f"      other cells carrying a passive: {other}")
    conf = troops.cell_passive_conflicts()
    print(f"      conflicts (active in some of a cell's own-pair source rows, not all): {conf or 'none'}")
    print("        -> on the cells the layer reads they are T1 COUNTERS in TIER cells (G_w Infantry T2-T6: rows against")
    print("           Lancers and against Infantry); each row's solve divides by the K cell of its own pair, which")
    print("           carries the same counter, so it cancels in the tier ratio.  Budget / gate / rule entries are not")
    print("           read by the troop layer")
    for d_cls, t_cls in (("Lancer", "Lancer"), ("Marksman", "Lancer")):
        v, stt = t6.K(d_cls, t_cls)
        print(f"      K {d_cls[:3]}->{t_cls[:3]} is {stt} ({v:.2f}; with the passive, design L5's other reading, "
              f"{cells_mod.passive_corrected_k(d_cls, t_cls):.2f}), built from other pairs' rows carrying "
              f"{troops.cell_factor_sources().get(f'K {d_cls[:3]}->{t_cls[:3]}')}: not a counter pair, so the layer "
              "adds nothing; the factorisation itself is L5 (T5a / T5c, R6) -- R4 moves no cell")
    for tier, fc in ((1, None), (t_min, None), (10, 10)):
        mx = passive_matrix(tier, fc)
        txt = ", ".join(f"{d[:3]}->{t[:3]} {v:.4f}" for (d, t), v in mx.items() if v != 1.0) or "all 1"
        print(f"      T{tier} FC{fc or 0}: factors != 1: {txt}")
    print("      => the T1 counters never enter a factor (their K cells carry them): no battle gets x1.21; Bands of")
    print("         Steel / Body of Light / Flame Charge enter once each, at face value; every damage-taken cut (lab")
    print("         kits, T12, Body of Light's extra) is one pooled divisor; T12 damage-dealt rows pool with the hero")
    print("         channels' sums (heroes.Channels.extra_rows)")

    tel = _telemetry()
    clocks = real_clocks(tel)
    print(f"\n[11c] the 13 REAL battles through lab_engine (REPORT ONLY; adapters.battle_from_real: mixed tiers split,")
    print("      T11/T12 on the T10 base of their class and FC, the T10 cells moved by wos_sim.tier_steps' net steps --")
    print("      Infantry dealers MEASURED, the rest SUPPORTED on pooling rule C, flagged; 2026-10-20, until then the")
    print("      displayed troop_catalog base with the T10 rung's cells standing in).")
    print(f"      n = {n_main} runs (R4 default) / {n_branch} (every other reading), CRN seeds 0..n-1;")
    print("      'real' = the share of runs the REAL winner wins; turns = median [p10, p90] of the runs' end turns")
    recs = real_battles(n_main, n_branch)
    called = Counter()
    in_band = Counter()
    for rec in recs:
        (lo, hi), src = clocks.get(rec["id"], ((None, None), "no clock"))
        t12 = {k: v for k, v in rec["t12"].items() if v}
        print(f"    {rec['id']:7} real {rec['real']:8} clock {lo}-{hi} ({src})" + (f"; T12 levels {t12}" if t12 else ""))
        print(f"            att {rec['army']['att']}  def {rec['army']['def']}")
        for name, _kw in R4_REAL_READINGS:
            runs = rec["runs"][name]
            wins = sum(r["win"] for r in runs)
            ab = sum(1 for r in runs if r["abstain"])
            ts = [r["turns"] for r in runs if r["turns"] is not None]
            med = _q(ts, 0.5) if ts else None
            called[name] += wins * 2 > len(runs)
            in_band[name] += bool(med is not None and lo is not None and lo <= med <= hi)
            print(f"            {name:20} n {len(runs):3}: real winner {wins:3}/{len(runs)} = {wins / len(runs):4.0%} | "
                  f"turns {med} [{_q(ts, 0.1) if ts else '-'}, {_q(ts, 0.9) if ts else '-'}]"
                  + (f" | abstain {ab}" if ab else "") + (f" | capped {sum(r['capped'] for r in runs)}"
                                                          if any(r["capped"] for r in runs) else ""))
        for side in rec["no_mm"]:
            other = "def" if side == "att" else "att"
            print(f"            {side}'s Ambusher faces a side with NO Marksmen deployed ({other}: "
                  f"{sorted({u[0] for u in rec['army'][other]})}): where the strike lands (eval-R4 condition 1)")
            kills = _no_mm_report(tel, rec, side)
            for lab, v in NO_MM_READINGS:
                runs = rec["runs"][NO_MM_RUNS[v]]
                wins = sum(r["win"] for r in runs)
                ts = [r["turns"] for r in runs if r["turns"] is not None]
                per, n_t, dead = _ambush_per_trigger(runs, side, kills["unit"] if kills else 1.0)
                imp = kills and n_t and dead == n_t
                print(f"              {lab:20} n {len(runs):3}: real winner {wins:3}/{len(runs)} = "
                      f"{wins / len(runs):4.0%} | turns {_q(ts, 0.5) if ts else None} | {side} Ambusher "
                      + (f"{per:,.0f} Kills/trigger (report {kills['per']:,.0f})" if kills else f"{per:,.0f} troops/trigger")
                      + (f" | 0 kills in every run: IMPOSSIBLE (the report shows {kills['kills']:,} in {kills['n']} procs)"
                         if imp else ""))
    print("    called (the real winner wins > half the runs) / median end turn inside the clock band, of 13:")
    for name, _kw in R4_REAL_READINGS:
        print(f"      {name:20} called {called[name]:2}/13; median turn in band {in_band[name]:2}/13")

    print("\n[11d] troop-skill TRIGGERS (R4 default, median over runs) against the reports (stage7a_telemetry.json:")
    print("      Ambusher / Volley rows; the unidentified icon rows only as STAGE7A s.4.6 CANDIDATES).  Rates are per turn")
    print("      of the battle (the report's n over its clock midpoint; the sim's count over its own end turn)")
    for rec in recs:
        if not rec["id"].startswith("RAW_"):
            continue
        (lo, hi), _src = clocks[rec["id"]]
        mid = (lo + hi) / 2
        trig, _kills, _so = _report_rows(tel, rec["id"], rec["own"])
        runs = rec["runs"]["R4 default"]
        fams = sorted({(k[0], k[2]) for r in runs for k in r["trig"]} | set(trig))
        parts = []
        for side, fam in fams:
            key = (side, PROC_CLASS[fam], fam)
            cnt = [r["trig"].get(key, 0) for r in runs]
            rate = [r["trig"].get(key, 0) / r["turns"] for r in runs if r["turns"]]
            rep = trig.get((side, fam))
            parts.append(f"{side} {fam}: sim {_q(cnt, 0.5)} ({_q(rate, 0.5):.2f}/t)" +
                         (f" vs {rep[0]} ({rep[0] / mid:.2f}/t, {rep[1]})" if rep else ""))
        print(f"    {rec['id']}: " + "; ".join(parts))

    print("\n[11e] KILL SHARES (R4 default, mean over runs) against the reports' Kills (= Losses + Injured of the side")
    print("      struck; share = the skill's Kills / that total).  sim share = the source's damage / all the side's")
    print("      damage (front-class troops' worth); per trigger in the Kills unit = sim casualties x the struck side's")
    print("      (Losses + Injured) / all its casualties, read from the same report")
    ratios = {}
    for rec in recs:
        if not rec["id"].startswith("RAW_"):
            continue
        raw = _raw_report(rec["id"])
        _trig, kills, side_of = _report_rows(tel, rec["id"], rec["own"])
        block = {side_of["friendly"]: raw["friendly"], side_of["enemy"]: raw["enemy"]}
        runs = rec["runs"]["R4 default"]
        for side, fam, k, n_rep, label in kills:
            opp = block["def" if side == "att" else "att"]
            li = (opp.get("losses") or 0) + (opp.get("injured") or 0)
            ratio_ki = li / (li + (opp.get("lightly_injured") or 0)) if li else 0.0
            shares, per = [], []
            for r in runs:
                tot = sum(v for (sd, _s), v in r["src"].items() if sd == side)
                mine = sum(r["src"].get((side, s), 0.0) for s in KILL_SOURCES[fam])
                if tot > 0:
                    shares.append(mine / tot)
                t = r["trig"].get((side, PROC_CLASS[fam], fam), 0)
                if t:
                    per.append(mine / t * ratio_ki)
            sim_share = sum(shares) / len(shares) if shares else float("nan")
            sim_per = sum(per) / len(per) if per else float("nan")
            no_mm = fam == "Ambusher" and not any(u[0] == "Mar" for u in rec["army"]["def" if side == "att" else "att"])
            if per and not no_mm:
                ratios.setdefault(fam, []).append(sim_per / (k / n_rep))
            print(f"    {rec['id']} {side} {fam:17} report {k:7,} kills = {k / li if li else float('nan'):5.1%} of "
                  f"{li:,}; {k / n_rep:8,.0f}/trigger (n {n_rep}) | sim share {sim_share:5.1%}, {sim_per:9,.0f}/trigger"
                  f"   [{label[:44]}]" + ("  << NO enemy Marksmen deployed: the three readings below"
                                          if no_mm else ""))
    for fam, xs in ratios.items():
        print(f"    {fam}: sim / report kills per trigger, median over {len(xs)} report sides: {_median(xs):.1f}x "
              f"(range {min(xs):.1f}x - {max(xs):.1f}x)")
    r4e_confound(recs, tel, clocks)


def _no_mm_report(tel, rec, side):
    """The report's Ambusher kills of a side that faces no Marksmen: {kills, n, per, unit} or None."""
    if not rec["id"].startswith("RAW_"):
        return None
    raw = _raw_report(rec["id"])
    _trig, kills, side_of = _report_rows(tel, rec["id"], rec["own"])
    block = {side_of["friendly"]: raw["friendly"], side_of["enemy"]: raw["enemy"]}
    for sd, fam, k, n_rep, _label in kills:
        if sd == side and fam == "Ambusher":
            opp = block["def" if side == "att" else "att"]
            li = (opp.get("losses") or 0) + (opp.get("injured") or 0)
            return {"kills": k, "n": n_rep, "per": k / n_rep,
                    "unit": li / (li + (opp.get("lightly_injured") or 0)) if li else 0.0}
    return None


def r4e_confound(recs, tel, clocks):
    """[11e] cont. (eval-R4 condition 2): what confounds the Ambusher's kills-per-trigger gap, the held-G_l
    counterfactual beside the default, the no-Marksmen readings of RAW_07, and the lab test that would measure one
    strike (T4b)."""
    top = cells_mod.last_measured_g_l("Marksman")
    g_top, g_t10 = t6.g_l("Marksman", top)[0], t6.g_l("Marksman", cells_mod.TABLE_TOP_TIER)[0]
    ratios = []
    for rec in recs:
        if not rec["id"].startswith("RAW_"):
            continue
        (lo, hi), _src = clocks[rec["id"]]
        ts = [r["turns"] for r in rec["runs"]["R3 (no troop skills)"] if r["turns"] is not None]
        if ts:
            ratios.append(((lo + hi) / 2) / _q(ts, 0.5))
    shorter = sum(1 for x in ratios if x > 1)
    print("    The Ambusher gap is CONFOUNDED (it cannot yet speak to the strike's size, A12):")
    print(f"      (a) the struck Marksmen's G_l above T{top} is the stage-6 geometric extrapolation: T{top} {g_top:.4f} "
          f"(last measured) -> T{cells_mod.TABLE_TOP_TIER} {g_t10:.4f}, which T11 / T12 move by the measured victim "
          "steps (x1.172 / x1.182, tier_steps);")
    print(f"      (b) the army-scale damage rate: without troop skills (R3) the median end turn is SHORTER than the real "
          f"clock in {shorter} of {len(ratios)} RAW battles (real / sim: median {_median(ratios):.2f}x, up to "
          f"{max(ratios):.2f}x) -- the law's army-scale rate is unvalidated.")
    print(f"    Held-cell counterfactual (REPORT ONLY: G_l(MM, T>{top}) held at the T{top} value {g_top:.4f}): troops per")
    print("      Ambusher strike that LANDED on the Marksmen, default cells / held cells (R4 default otherwise)")
    held_ratios = []
    for rec in recs:
        parts = []
        for side in ("att", "def"):
            d, nd, _ = _ambush_per_trigger(rec["runs"]["R4 default"], side, on="Marksman")
            h, nh, _ = _ambush_per_trigger(rec["runs"][HELD], side, on="Marksman")
            if nd and nh and h > 0:
                parts.append(f"{side} {d:,.0f} / {h:,.0f} = {d / h:.2f}x")
                if side not in rec["no_mm"]:
                    held_ratios.append(d / h)
        if parts:
            print(f"      {rec['id']:7} " + "; ".join(parts))
    if held_ratios:
        print(f"      default / held: median {_median(held_ratios):.2f}x (range {min(held_ratios):.2f}x - "
              f"{max(held_ratios):.2f}x) over {len(held_ratios)} sides with Marksmen to strike")
    sides, with_mm = [], []
    for rec in recs:
        if not rec["id"].startswith("RAW_"):
            continue
        raw = _raw_report(rec["id"])
        _trig, kills, side_of = _report_rows(tel, rec["id"], rec["own"])
        block = {side_of["friendly"]: raw["friendly"], side_of["enemy"]: raw["enemy"]}
        for side, fam, k, n_rep, _label in kills:
            if fam != "Ambusher" or side in rec["no_mm"]:
                continue
            with_mm.append(k / n_rep)
            opp = block["def" if side == "att" else "att"]
            li = (opp.get("losses") or 0) + (opp.get("injured") or 0)
            unit = li / (li + (opp.get("lightly_injured") or 0)) if li else 0.0
            d, nd, _ = _ambush_per_trigger(rec["runs"]["R4 default"], side, unit, on="Marksman")
            h, nh, _ = _ambush_per_trigger(rec["runs"][HELD], side, unit, on="Marksman")
            if nd and nh:
                sides.append((d / (k / n_rep), h / (k / n_rep)))
    if sides:
        dd, hh = sorted(x for x, _ in sides), sorted(y for _, y in sides)
        print(f"      Ambusher sim per strike on the Marksmen / report per trigger (Kills unit), {len(sides)} report "
              f"sides: default cells median {_median(dd):.1f}x ({dd[0]:.1f}x - {dd[-1]:.1f}x); G_l(MM) held: median "
              f"{_median(hh):.1f}x ({hh[0]:.1f}x - {hh[-1]:.1f}x)")
    for rec in recs:
        for side in rec["no_mm"]:
            kills = _no_mm_report(tel, rec, side)
            if not kills:
                continue
            print(f"    {rec['id']} {side} Ambusher against a side with NO Marksmen deployed: report {kills['kills']:,} "
                  f"kills in {kills['n']} procs = {kills['per']:,.0f} per trigger (the {len(with_mm)} report rows "
                  f"with Marksmen: {min(with_mm):,.0f} - {max(with_mm):,.0f})")
            for lab, v in NO_MM_READINGS:
                runs = rec["runs"][NO_MM_RUNS[v]]
                per, n_t, dead = _ambush_per_trigger(runs, side, kills["unit"])
                imp = n_t and dead == n_t
                print(f"      {lab:20} sim {per:9,.0f} Kills/trigger ({n_t} runs triggered)"
                      + ("  IMPOSSIBLE: 0 kills in every run" if imp else ""))
    print("    Lab test that measures ONE Ambusher strike (design v2.2 s.6, T4b): Gatot-clocked, no FC, T7 Lancers")
    print("      attack ONE Gatot-led T1 Infantry + 10 T1 Marksmen.  Every Marksman casualty is an Ambusher kill (the")
    print("      front absorbs the normal attack).  Compare kills per trigger with 1 / t_unit(Lan->MM) from measured")
    print("      cells (K 488.7, G_l MM T1 = 1); N = 1 against N > 1 Lancers shows how the strike pools.")
    print("    => report only: nothing is tuned to these rows")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", action="store_true", help="one line per corpus row")
    ap.add_argument("--json", help="write the per-row results to this JSON file")
    ap.add_argument("--real-runs", type=int, default=REAL_RUNS,
                    help="[11c] runs per real battle, R4 default reading (CRN seeds 0..n-1)")
    ap.add_argument("--real-runs-branch", type=int, default=REAL_RUNS_BRANCH,
                    help="[11c] runs per real battle, the two comparison readings")
    args = ap.parse_args(argv)
    corpus = lab_gate.load_corpus()
    rows = corpus["rows"]
    baseline = lab_gate.load_baseline() or {}
    baseline_ids = set(baseline.get("reproduced", []))
    registry = {"cells": sources.build(rows), "construction": sources.construction(rows)}
    # Stage 8R R4b: relative-only rows (no Stat Bonuses panel ever captured) are never replayed or scored here,
    # as in the lab gate; they are listed under their own status in [2]
    rel_rows = [r for r in rows if lab_gate.is_relative_only(r)]
    results = [replay_row(r, registry, baseline_ids) for r in rows if not lab_gate.is_relative_only(r)]
    by_id = {r["id"]: r for r in results}

    print("=" * 110)
    print("STAGE 8R / R0 -- lab_engine offline scoreboard (corpus rows: %d, of which %d RELATIVE ONLY; generated %s)"
          % (len(rows), len(rel_rows), corpus.get("generated_at")))
    print("REPRODUCED = the lab gate's definition (wos_sim/data/lab_baseline.json `_definition`)")
    print("=" * 110)

    # ------------------------------------------------------------------ replication
    print("\n[1] REPLICATION -- the turn loop with the closed form's shortcuts (dealers at starting count, literal sqrt(N),")
    print("    the budget at the starting volley, the S-curve on, the capped-gate marker 1/(CAP+1) counted as damage)")
    print("    against stage5_composition.predict_battle, winner + end turn + both sides' losses:")
    for path, keys in (("gate", ("replication_identical",)),
                       ("validator", ("replication_identical", "replication_identical_legacy"))):
        for key in keys:
            ps = [r[path] for r in results if r[path]["status"] != NOT_EXPR]
            n_ok = sum(1 for p in ps if p[key])
            label = {"replication_identical": "count_law linear_unless_gatot",
                     "replication_identical_legacy": "count_law legacy (W6)"}[key]
            print(f"    {path:9} {label:32} identical {n_ok}/{len(ps)}")
            for r in results:
                if r[path]["status"] != NOT_EXPR and not r[path][key]:
                    print(f"      DIFFERS {r['id']}")

    # ------------------------------------------------------------------ family tables
    print("\n[2] SCOREBOARD per corpus family")
    gate_tot = print_family_table(results, "gate")
    print_family_table(results, "validator")
    if rel_rows:
        print(f"\n  {lab_gate.RELATIVE_ONLY_LABEL}: {len(rel_rows)} rows, not replayed on either path "
              "(not in the tables above):")
        for r in rel_rows:
            print(f"    {r['folder'][:30]:30} {r['id'][:66]:66} "
                  f"{(r.get('relative_only') or {}).get('evidence_role', '')[:48]}")

    # ------------------------------------------------------------------ acceptance
    print("\n[3] R0 ACCEPTANCE (2026-10-02 review), GATE path")
    a_rows = [r for r in results if r["baseline"]]
    a_dom = [r for r in a_rows if r["gate"]["status"] != NOT_EXPR and r["gate"]["in_domain"]]
    a_ok = [r for r in a_dom if r["gate"]["status"] == REPRO]
    print(f"    (a) lab_baseline rows: {len(a_rows)}; inside the engine's domain: {len(a_dom)}; reproduced: {len(a_ok)}")
    for r in a_rows:
        g = r["gate"]
        tag = "OK " if g.get("status") == REPRO else "MISS"
        if g["status"] == NOT_EXPR or not g["in_domain"]:
            tag = "out"
        src = (" [" + ", ".join(f"{kind} {k}: 1 of {n}" for k, n, kind in g["source_hits"]) + "]") if g.get("source_hits") else ""
        print(f"      {tag:4} {r['id'][:84]:84} engine {g.get('answer', '-'):18} cf {g.get('cf_answer', '-'):18} "
              f"obs {r['obs']}{src}" + (f"  [{'; '.join(g['unmodelled'])}{g.get('abstain') or ''}]"
                                        if tag == "out" else "") + (f"  fails {g['fails']}" if tag == "MISS" else ""))
    b_rows = [r for r in results if r["kit_free"] and r["gate"]["status"] != NOT_EXPR and r["gate"]["cf_status"] == REPRO]
    b_ok = [r for r in b_rows if r["gate"]["status"] == REPRO]
    print(f"    (b) kit-free rows (no hero, or only Seo-yoon / Vulcanus / lab kits) the closed form reproduces: "
          f"{len(b_rows)}; the engine reproduces: {len(b_ok)}")
    for r in b_rows:
        if r["gate"]["status"] != REPRO:
            print(f"      MISS {r['id']}  engine {r['gate']['answer']}  cf {r['gate']['cf_answer']}  obs {r['obs']}  "
                  f"fails {r['gate']['fails']}  causes {r['gate'].get('causes')}")
    gained = [r for r in results if r["gate"]["status"] == REPRO and r["gate"]["cf_status"] != REPRO]
    lost = [r for r in results if r["gate"]["status"] != NOT_EXPR and r["gate"]["status"] != REPRO
            and r["gate"]["cf_status"] == REPRO]
    print(f"    rows the engine reproduces and the closed form does not (GAINED): {len(gained)}")
    for r in gained:
        print(f"      GAINED {r['id'][:90]:90} engine {r['gate']['answer']:18} cf {r['gate']['cf_answer']:18} "
              f"obs {r['obs']}  causes {r['gate'].get('causes')}")
    print(f"    rows the closed form reproduces and the engine does not (LOST): {len(lost)}")
    for r in lost:
        print(f"      LOST   {r['id'][:90]:90} engine {r['gate']['answer']:18} cf {r['gate']['cf_answer']:18} "
              f"obs {r['obs']}  kit_free {r['kit_free']}  causes {r['gate'].get('causes')}"
              f"  {r['gate'].get('abstain') or ''}")
    print("    VALIDATOR path, for information (corpus kits; closed form with the router's count law):")
    for tag, cond in (("GAINED", lambda p: p["status"] == REPRO and p["cf_status"] != REPRO),
                      ("LOST", lambda p: p["status"] != REPRO and p["cf_status"] == REPRO)):
        sel = [r for r in results if r["validator"]["status"] != NOT_EXPR and cond(r["validator"])]
        print(f"      {tag}: {len(sel)}")
        for r in sel:
            p = r["validator"]
            print(f"        {tag:6} {r['id'][:84]:84} engine {p['answer']:18} cf {p['cf_answer']:18} obs {r['obs']}  "
                  f"{p.get('abstain') or ''} {p.get('causes') or ''}")

    # ------------------------------------------------------------------ headline flag
    print("\n[3c] HEADLINE FLAG (design 4.9: True only when EVERY cell and EVERY rule used is MEASURED)")
    for path in ("gate", "validator"):
        ps = [(r, r[path]) for r in results if r[path]["status"] not in (NOT_EXPR, ABSTAIN)]
        on = [(r, p) for r, p in ps if p["headline_allowed"]]
        repro = sum(1 for _, p in on if p["status"] == REPRO)
        wrong = [r for r, p in on if (p["winner"] or "")[:3] != r_obs_winner(r)]
        print(f"    {path:9} answered rows {len(ps)}; headline allowed on {len(on)} ({repro} of them reproduced, "
              f"{len(on) - repro} not, {len(wrong)} with the wrong winner)")
        for r, p in on:
            if p["status"] != REPRO:
                print(f"      NOT REPRODUCED with the flag on: {r['id'][:80]:80} engine {p['answer']:18} obs {r['obs']} "
                      f"fails {p['fails']}")

    # ------------------------------------------------------------------ Gatot budget branches
    print("\n[3d] GATOT BUDGET (VALIDATOR path, where the Gatot copy is known): the default treats the shield as UNKNOWN")
    print("     (naive lower-bound clock + monotonicity guard); the budget model survives only as two branches")
    print(f"     {'row':58} {'obs':16} | {'default':22} | {'budget at start volley':22} | {'budget at live volley':22}")
    for r in results:
        p = r["validator"]
        if p["status"] == NOT_EXPR or "gatot_budget_start" not in p["branches"]:
            continue
        bs, bl = p["branches"]["gatot_budget_start"], p["branches"]["gatot_budget_live"]
        d = p["answer"] if p["status"] != ABSTAIN else f"abstain {p.get('abstain')}"[:22]
        print(f"     {r['id'][:58]:58} {r['obs']:16} | {d:22} | {bs['answer']:18} {bs['status'][:3]} | "
              f"{bl['answer']:18} {bl['status'][:3]}")

    # ------------------------------------------------------------------ count rows
    print("\n[4] NanoMart COUNT rows (GATE path; engine = C beyond the measured range; L = diagnostic; fold cadence =")
    print("    the Vulcanus folds turn by turn; cf = closed form).  S = SOURCE of rule C (its exponent was chosen by best")
    print("    fit on these rows, probe03); c = a CONSTRUCTION row of rule C (rv04); unmarked = out of sample for C's exponent")
    print(f"    {'row':56} {'obs':18} | {'engine':18} {'st':3} | {'L diag':18} {'st':3} | {'fold cadence':18} {'st':3} | "
          f"{'closed form':18} {'st':3}")

    def st(x):
        return {REPRO: "Y", NOT_REPRO: "n", ABSTAIN: "abs"}.get(x, "-")
    for r in results:
        if not r["id"].startswith(COUNT_ROW_PREFIXES):
            continue
        g = r["gate"]
        if g["status"] == NOT_EXPR:
            print(f"    {r['id'][:56]:56} NOT EXPRESSIBLE: {g['detail']}")
            continue
        kinds = {kind for k, _, kind in g["source_hits"] if k == "rule pooling C"}
        ld = g["branches"].get("pool_L_diagnostic", {"answer": "(same)", "status": g["status"]})
        fcad = g["branches"].get("fold_cadence", {"answer": "(no Vulcanus)", "status": g["status"]})
        star = "S" if "SOURCE" in kinds else ("c" if "CONSTRUCTION" in kinds else " ")
        print(f"   {star}{r['id'][:56]:56} {r['obs']:18} | {g['answer']:18} {st(g['status']):3} | {ld['answer']:18} "
              f"{st(ld['status']):3} | {fcad['answer']:18} {st(fcad['status']):3} | {g['cf_answer']:18} "
              f"{st(g['cf_status']):3}")

    print("\n[4b] BRANCHES that change a row's REPRODUCED status (either path; the default never takes their number)")
    for path in ("gate", "validator"):
        for r in results:
            p = r[path]
            if p["status"] == NOT_EXPR:
                continue
            moved = {k: v for k, v in p["branches"].items() if v["status"] != p["status"]}
            if moved:
                print(f"    {path:9} {r['id'][:66]:66} default {p['status'][:9]:9} | " + "; ".join(
                    f"{k}: {v['answer']} {v['status'][:9]}" for k, v in moved.items()))

    # ------------------------------------------------------------------ differences
    print("\n[5] rows where the engine's answer differs from the closed form's (GATE path), with the cause")
    for r in results:
        g = r["gate"]
        if g["status"] == NOT_EXPR or g["engine_equals_cf"]:
            continue
        print(f"    {r['id'][:84]:84} engine {g['answer']:18} cf {g['cf_answer']:18} obs {r['obs']:16} "
              f"-> {'; '.join(g.get('causes') or [])}")
    print("\n    ... and on the VALIDATOR path (corpus kits; the Gatot gate engages here):")
    for r in results:
        p = r["validator"]
        if p["status"] == NOT_EXPR or p["engine_equals_cf"]:
            continue
        print(f"    {r['id'][:84]:84} engine {p['answer']:18} cf {p['cf_answer']:18} obs {r['obs']:16} "
              f"-> {'; '.join(p.get('causes') or [])}")

    # ------------------------------------------------------------------ SOURCE rows / fitted
    print("\n[6] SOURCE / CONSTRUCTION rows (REPRODUCED by the engine, but the answer uses a cell or rule solved from,")
    print("    ('1 of n' = the row is one of the n rows the cell was solved from: n = 1 is fully circular, a median "
          "of many is barely moved by one row -- every hit is listed, the reader judges)")
    for path in ("gate", "validator"):
        src = [r for r in results if r[path]["status"] == REPRO and r[path]["source_hits"]]
        print(f"    {path}: {len(src)} reproduced rows are SOURCE / CONSTRUCTION rows")
        for r in sorted(src, key=lambda x: min(n for _, n, _ in x[path]["source_hits"])):
            hits = ", ".join(f"{kind} {k} (1 of {n})" for k, n, kind in sorted(r[path]["source_hits"],
                                                                              key=lambda h: h[1]))
            print(f"      {r['id'][:84]:84} {hits}")
    print("    rows that need a FITTED piece (the hero-led Gatot S-curve, off by default):")
    for path in ("gate", "validator"):
        for r in results:
            p = r[path]
            if p["status"] == ABSTAIN and p.get("abstain") == "needs_fitted_piece":
                fb = p["branches"].get("gatot_s_curve_fitted", {})
                print(f"      {path:9} {r['id'][:80]:80} with the fitted S-curve: {fb.get('answer')} "
                      f"[{fb.get('status')}]  obs {r['obs']}")

    # ------------------------------------------------------------------ validator sections (information)
    print("\n[7] stage6_validate sections recomputed through the engine (FOR INFORMATION; same criterion per section)")
    sec = section_rows(rows)
    for name, items in sec.items():
        val = sum(1 for _, v, _, _ in items if v)
        both = sum(1 for _, v, lp, _ in items if v and lp)
        print(f"    {name}: rows {len(items)}; validator passes {val}; engine passes {both} of those")
        for rid, v, lp, detail in items:
            if v and not lp:
                print(f"      ENGINE MISSES {rid[:70]:70} {detail}")
        if name in ("C6", "H6", "E6"):
            for rid, v, lp, detail in items:
                print(f"      {'ok ' if lp else 'MISS'} {rid[:62]:62} {detail}")

    # ------------------------------------------------------------------ per row
    if args.rows:
        print("\n[8] every row (GATE path | VALIDATOR path)")
        for r in results:
            g, p = r["gate"], r["validator"]

            def one(x):
                if x["status"] == NOT_EXPR:
                    return f"NOT EXPR ({x['detail'][:40]})"
                return (f"{x['status'][:9]:9} {x['answer']:18} cf {x['cf_status'][:9]:9} {x['cf_answer']:18} "
                        f"{x['rollup'][:12]:12}")
            print(f"    {r['id'][:70]:70} obs {r['obs']:16} | {one(g)} | {one(p)}")

    # ------------------------------------------------------------------ R2: hero channels
    r2_section(rows, registry)
    # ------------------------------------------------------------------ R3: multi-class sides (new)
    r3_section(rows, registry)
    # ------------------------------------------------------------------ R4: troop skills (new)
    r4_section(rows, args.real_runs, args.real_runs_branch)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"results": results, "relative_only": [r["id"] for r in rel_rows],
                       "sections": {k: [list(x) for x in v] for k, v in sec.items()}},
                      fh, indent=1, default=str)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
