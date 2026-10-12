"""lancer_slot_model (scratch, 2026-10-12): the joiner model's verdict on the Lancer slot of the state-182 line
Seigel / X / Aisling, X in Karol, Dominic, Ursar, Estrella, Flora.  MODEL-BASED (docs/joiner_redteam_2026-10-07/final/
fmodel.py docstring): NOT the battle engine, NOT a measurement at army scale, NOT a fit.  Divisor reading only (the
signed reading is retired), procs on, cfg ampform product (one target-damage-taken factor per hero), Dominic S2 EV 0.6,
all skills level 5.  Nothing in the project is edited: Flora, the generation-15 copies, the ablation copies and the
Karol S2 lab-reading diagnostic are registered in THIS script only.

Flora (Lancer, Gen 13), encoded from hero_skills.json with the model's existing row kinds:
  S1 'a 50% chance of increasing enemies' Damage Taken by 50%'  -> kind 'amp' 0.25 (face average; the Mia L5 flag form)
  S2 'reduces Infantry Damage Taken by 25%'                     -> kind 'dt' cls I 0.25
     'joint attacks [with Lancers] dealing 25% extra damage'    -> kind 'burst' cls L ev 0.25, needs Lancers (ASSUMED:
        every Lancer attack, the text gives no cadence); sensitivity FLORA_S2 = 'dd' (kits.md owner reading: a Lancer
        damage-dealt row, the Estrella S3 shape)
  S3 'enemy Infantry's Damage Taken +30%, enemy Marksmen's Damage Dealt -30%, 2 turns every 4'
                                                                -> 'tamp' tcls I 0.30 duty 0.5 and 'foedd' cls M 0.30
                                                                   duty 0.5 (the Hank S3 encoding)
  widget: Garrison Health +0.15 (kits.md)
Karol: enemy_karol_20261011.KAROL_ROWS (S2 = a damage-dealt pile row +25 on every hit).  Diagnostics for S2 only:
  'KarolTamp' (EK: a separate +25 factor on Infantry targets) and 'KarolLab' (this script: the lab engine's
  DAMAGE_DEALT_TO_CLASS reading -- +25 to the attacker's damage-dealt pile when the target is Infantry, +30 when it is
  Lancers, nothing on Marksmen -- via a patched copy of fmodel.race_state that is byte-identical when no 'ddt' row exists).
Usage: FWORKERS=24 py lancer_slot_model.py
"""
import json
import math
import os
import sys
import time

FINAL = r"E:\WOS\Battle Simulator\docs\joiner_redteam_2026-10-07\final"
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["FCACHE"] = os.path.join(HERE, "cache_lancer_slot_20261012.pkl")
if FINAL not in sys.path:
    sys.path.insert(0, FINAL)

import common as C            # noqa: E402
import fmodel as F            # noqa: E402
import greedy as G            # noqa: E402
import enemy_karol_20261011 as EK   # noqa: E402  (Karol, Gen-12 block, the owner's lines R_S1new / R_S2new / G_S3new)

C.READINGS = ("divisor",)     # the signed reading is retired; halves the work
CFG = EK.CFG                  # (("ampform", "product"), ("dominic", 0.6), ("proc", True))
FLORA_S2 = os.environ.get("FLORA_S2", "burst")

# ------------------------------------------------------------------ Flora as a captain
FLORA_ROWS = [F.R("amp", val=0.25, skill="Flora1"),
              F.R("dt", cls="I", val=0.25, skill="Flora2a"),
              (F.R("burst", cls="L", ev=0.25, needs="L", skill="Flora2b") if FLORA_S2 == "burst"
               else F.R("dd", cls="L", val=0.25, needs="L", skill="Flora2b")),
              F.R("tamp", tcls="I", cls="I", val=0.30, duty=0.5, skill="Flora3a"),
              F.R("foedd", cls="M", val=0.30, duty=0.5, skill="Flora3b")]
F.CAPTAINS["Flora"] = dict(cls="L", gen=13, widget={"garrison": ("H", 0.15)}, rows=FLORA_ROWS)
FLORA_DD = [r if r["skill"] != "Flora2b" else F.R("dd", cls="L", val=0.25, needs="L", skill="Flora2b") for r in FLORA_ROWS]
F.CAPTAINS["FloraDD"] = dict(cls="L", gen=13, widget={"garrison": ("H", 0.15)}, rows=FLORA_DD)

# ------------------------------------------------------------------ Karol S2 lab reading (diagnostic)
KAROL_LAB_ROWS = [F.R("dt", cls="ILM", val=0.20, skill="Karol1"),
                  F.R("ddt", tcls="I", val=0.25, skill="Karol2"),
                  F.R("ddt", tcls="L", val=0.30, skill="Karol2b"),
                  F.R("stat", stat="A", cls="ILM", val=0.15, skill="Karol3a"),
                  F.R("stat", stat="D", cls="ILM", val=0.10, skill="Karol3b")]
F.CAPTAINS["KarolLab"] = dict(cls="L", gen=12, widget={"rally": ("A", 0.15)}, rows=KAROL_LAB_ROWS)

XS = ["Karol", "Dominic", "Ursar", "Estrella", "Flora"]
SENS = ["KarolTamp", "KarolLab", "FloraDD"]
for x in XS + SENS:
    base = F.CAPTAINS[x]
    F.CAPTAINS[x + "@15"] = dict(cls="L", gen=15, widget=base["widget"], rows=base["rows"])   # same dicts: set_dominic reaches them
F.CAPTAINS["Empty@15"] = dict(cls="L", gen=15, widget={}, rows=[])                      # no Lancer captain: the reference


def skill_no(r):
    s = r["skill"]
    for x in XS + ["Karol"]:
        if s.startswith(x):
            return s[len(x)]
    raise ValueError(s)


ABL = ("S1", "S2", "S3", "widget")
for x in XS:
    base = F.CAPTAINS[x]
    for a in ABL:
        if a == "widget":
            F.CAPTAINS[f"{x}@15-{a}"] = dict(cls="L", gen=15, widget={}, rows=base["rows"])
        else:
            F.CAPTAINS[f"{x}@15-{a}"] = dict(cls="L", gen=15, widget=base["widget"],
                                              rows=[r for r in base["rows"] if skill_no(r) != a[1]])

# ------------------------------------------------------------------ patched mults / race_state (diagnostic 'ddt' kind)
_orig_mults = F.mults
_orig_race_state = F.race_state


def mults_ddt(own_rows, opp_rows, own_shape, opp_shape, role, captains, reading):
    res = _orig_mults(own_rows, opp_rows, own_shape, opp_shape, role, captains, reading)
    own = F._active(own_rows, own_shape)
    ddt = [r for r in own if r["kind"] == "ddt"]
    if not ddt:
        return res
    fac = {}
    for c in F.CL:
        ddr = [r for r in own if r["kind"] == "dd" and c in r["cls"]]
        P = F._expect(ddr, lambda on: 1 + sum(r["val"] for r in on))
        for t in F.CL:
            v = sum(r["val"] for r in ddt if t in r["tcls"])
            fac[(c, t)] = (P + v) / P
    return tuple(res) + (fac,)


def race_state_ddt(A_abs, E_abs, Mo, Me, scope="stack", dt=None, max_t=1e9):
    """fmodel.race_state with ONE change: when a side's mults carry a 5th element (the per-(attacker, target) damage-
    dealt-to-class factor), its cells and ambush packets are multiplied by it.  Otherwise the original is called."""
    if len(Mo) == 4 and len(Me) == 4:
        return _orig_race_state(A_abs, E_abs, Mo, Me, scope, dt, max_t)
    CL, K, eps = F.CL, F.K, 1e-12
    A = dict(A_abs)
    E = dict(E_abs)
    m = min(sum(A.values()), sum(E.values()))
    offA, ambA, touA, ampA = Mo[:4]
    offE, ambE, touE, ampE = Me[:4]
    fA = Mo[4] if len(Mo) > 4 else {(c, t): 1.0 for c in CL for t in CL}
    fE = Me[4] if len(Me) > 4 else {(c, t): 1.0 for c in CL for t in CL}
    pair = F._pair
    cA = {(c, t): offA[c] * ampA[t] * fA[(c, t)] / (K[(c, t)] * touE[t] * pair(c, t)) for c in CL for t in CL}
    cE = {(c, t): offE[c] * ampE[t] * fE[(c, t)] / (K[(c, t)] * touA[t] * pair(c, t)) for c in CL for t in CL}
    aAt = {t: ambA["L"] * ampA[t] * fA[("L", t)] / (K[("L", t)] * touE[t] * pair("L", t)) for t in CL}
    aEt = {t: ambE["L"] * ampE[t] * fE[("L", t)] / (K[("L", t)] * touA[t] * pair("L", t)) for t in CL}
    a0, e0 = sum(A.values()), sum(E.values())
    t = 0.0
    if e0 <= 1e-9 or a0 <= 1e-9:
        return A, E, a0, e0, t
    if dt is None:
        pA0 = sum(math.sqrt(A[c] * m) for c in CL if A[c] > eps)
        pE0 = sum(math.sqrt(E[c] * m) for c in CL if E[c] > eps)
        rE = pA0 * max(cA.values()) * (1.2)
        rA = pE0 * max(cE.values()) * (1.2)
        dt = 0.0025 / max(rE / e0, rA / a0)
    assert F.AMBUSH == "extra" and F.AMBUSH_NO_MM == "rearmost"
    while t < max_t:
        totA = A["I"] + A["L"] + A["M"]
        totE = E["I"] + E["L"] + E["M"]
        if totA <= 1e-9 or totE <= 1e-9:
            break
        if scope == "stack":
            pA = {c: math.sqrt(A[c] * m) if A[c] > eps else 0.0 for c in CL}
            pE = {c: math.sqrt(E[c] * m) if E[c] > eps else 0.0 for c in CL}
        else:
            sa, se = math.sqrt(totA * m), math.sqrt(totE * m)
            pA = {c: sa * A[c] / totA for c in CL}
            pE = {c: se * E[c] / totE for c in CL}
        frE = "I" if E["I"] > eps else ("L" if E["L"] > eps else "M")
        frA = "I" if A["I"] > eps else ("L" if A["L"] > eps else "M")
        dE = {"I": 0.0, "L": 0.0, "M": 0.0}
        dA = {"I": 0.0, "L": 0.0, "M": 0.0}
        for c in CL:
            dE[frE] += pA[c] * cA[(c, frE)] * dt
            dA[frA] += pE[c] * cE[(c, frA)] * dt
        if pA["L"] > 0:
            tE = F._amb_target(E, frE, eps)
            if tE is not None:
                dE[tE] += 0.2 * pA["L"] * aAt[tE] * dt
        if pE["L"] > 0:
            tA = F._amb_target(A, frA, eps)
            if tA is not None:
                dA[tA] += 0.2 * pE["L"] * aEt[tA] * dt
        for c in CL:
            A[c] = max(0.0, A[c] - dA[c])
            E[c] = max(0.0, E[c] - dE[c])
        t += dt
    return A, E, a0, e0, t


F.mults = mults_ddt
F.race_state = race_state_ddt

# ------------------------------------------------------------------ sets, joiners, variants
JOINERS = {"none": [], "182 four": list(EK.ENEMY_FOUR)}       # Ligeia, Nora, Elif, Jessie
ROLES = ("garrison", "rally")


def cap_name(x, block):
    return x if block == "own" else f"{x}@15"


def setkey(role, cap):
    k = f"LS|{role}|{cap}"
    if k not in C.SETS:
        C.SETS[k] = dict(name=k, role=role, captains=["Seigel", cap, "Aisling"], fixed=[])
    return k


for role in ROLES:
    for cap in list(F.CAPTAINS):
        if cap.split("@")[0].split("-")[0] in XS + SENS + ["Empty"]:
            setkey(role, cap)

GAR_LINES = (("R_S1new", "5-1-4"), ("R_S1new", "4-3-3"), ("R_S2new", "5-1-4"), ("R_S2new", "5-2-3"))


def vs_gar(own):
    return [(own, line, es, sc, None) for line, es in GAR_LINES for sc in C.SCOPES]


def vs_gar_514(own):
    return [(own, line, es, sc, None) for line, es in GAR_LINES if es == "5-1-4" for sc in C.SCOPES]


def vs_ral(own):
    return [(own, "G_S3new", es, sc, None) for es in C.GAR_SHAPES for sc in C.SCOPES]


def vs_of(role, own):
    return vs_gar(own) if role == "garrison" else vs_ral(own)


MAIN_SHAPES = {"garrison": ["64-0-36", "55-6-39", "5-1-4", "4-2-4"], "rally": ["55-5-40", "5-1-4", "4-2-4"]}
SWEEP = ["60-0-40", "57-5-38", "54-10-36", "51-15-34", "48-20-32", "42-30-28", "36-40-24"]
ABL_SHAPES = {"garrison": ["64-0-36", "55-6-39"], "rally": ["55-5-40"]}


def pct(x):
    return (math.exp(x) - 1) * 100


def main():
    t0 = time.time()
    ev = C.Evaluator(workers=int(os.environ.get("FWORKERS", "24")))
    reqs = []

    def add(role, cap, jl, own):
        k = setkey(role, cap)
        reqs.extend((k, tuple(JOINERS[jl]), v, CFG) for v in vs_of(role, own))

    for role in ROLES:
        for own in MAIN_SHAPES[role]:
            for jl in JOINERS:
                for block in ("own", "g15"):
                    for x in XS + SENS:
                        add(role, cap_name(x, block), jl, own)
                add(role, "Empty@15", jl, own)
        for own in SWEEP:
            for block in ("own", "g15"):
                for x in XS + SENS:
                    add(role, cap_name(x, block), "182 four", own)
            add(role, "Empty@15", "182 four", own)
        for own in ABL_SHAPES[role]:
            for jl in JOINERS:
                for x in XS:
                    for a in ABL:
                        add(role, f"{x}@15-{a}", jl, own)
    ev.run(reqs)
    print(f"evaluated {ev.n_run} new jobs in {time.time() - t0:.0f}s", flush=True)

    out = {"cfg": dict(CFG), "flora_s2": FLORA_S2, "main": [], "sweep": [], "ablation": []}

    def rob(role, cap, jl, own, vs=None):
        k = setkey(role, cap)
        vs = vs or vs_of(role, own)
        vals = ev.vals(k, tuple(JOINERS[jl]), vs, CFG)
        per = {C.vlabel(v): vals[v]["divisor"] for v in vs}
        worst = min(per, key=per.get)
        return min(per.values()), sum(per.values()) / len(per), worst, per

    for role in ROLES:
        for own in MAIN_SHAPES[role]:
            for jl in JOINERS:
                for block in ("own", "g15"):
                    kr, km, _, _ = rob(role, cap_name("Karol", block), jl, own)
                    er, _, _, _ = rob(role, "Empty@15", jl, own)
                    for x in XS + SENS:
                        r, mn, worst, per = rob(role, cap_name(x, block), jl, own)
                        rec = dict(role=role, own=own, joiners=jl, block=block, x=x, robust=r, mean=mn, worst=worst,
                                   pct_vs_karol=pct(r - kr), pct_mean_vs_karol=pct(mn - km), pct_vs_empty=pct(r - er),
                                   per=per)
                        if role == "garrison":
                            r5, _, _, _ = rob(role, cap_name(x, block), jl, own, vs_gar_514(own))
                            k5, _, _, _ = rob(role, cap_name("Karol", block), jl, own, vs_gar_514(own))
                            rec["pct_vs_karol_514only"] = pct(r5 - k5)
                        out["main"].append(rec)
        for own in SWEEP:
            for block in ("own", "g15"):
                kr, _, _, _ = rob(role, cap_name("Karol", block), "182 four", own)
                for x in XS + SENS:
                    r, mn, worst, _ = rob(role, cap_name(x, block), "182 four", own)
                    out["sweep"].append(dict(role=role, own=own, block=block, x=x, robust=r, pct_vs_karol=pct(r - kr), worst=worst))
        for own in ABL_SHAPES[role]:
            for jl in JOINERS:
                er, _, _, _ = rob(role, "Empty@15", jl, own)
                for x in XS:
                    full, _, _, _ = rob(role, f"{x}@15", jl, own)
                    rec = dict(role=role, own=own, joiners=jl, x=x, full_vs_empty=pct(full - er))
                    for a in ABL:
                        r, _, _, _ = rob(role, f"{x}@15-{a}", jl, own)
                        rec[f"loss_without_{a}"] = pct(full - r)
                    out["ablation"].append(rec)
    ev.close()
    fn = os.path.join(HERE, "results_lancer_slot_20261012" + ("" if FLORA_S2 == "burst" else f"_flora{FLORA_S2}") + ".json")
    json.dump(out, open(fn, "w", encoding="utf-8"), indent=1)

    # ---------------- printout
    print("\n== MAIN: percent vs Karol (robust = worst case over the standard variants), divisor, procs on")
    for role in ROLES:
        for jl in JOINERS:
            for block in ("g15", "own"):
                print(f"\n-- {role} | joiners {jl} | block {block}")
                print("   shape     " + "".join(f"{x:>10s}" for x in XS + SENS) + "     Empty  (Karol robust lnB)")
                for own in MAIN_SHAPES[role]:
                    rs = {r["x"]: r for r in out["main"] if r["role"] == role and r["own"] == own and r["joiners"] == jl and r["block"] == block}
                    print(f"   {own:9s} " + "".join(f"{rs[x]['pct_vs_karol']:10.1f}" for x in XS + SENS)
                          + f"  {-rs['Karol']['pct_vs_empty'] / (1 + rs['Karol']['pct_vs_empty'] / 100):8.1f}"
                          + f"  ({rs['Karol']['robust']:+.3f}, worst {rs['Karol']['worst']})")
                if role == "garrison":
                    print("   5-1-4-only enemy shapes (karol-script convention):")
                    for own in MAIN_SHAPES[role]:
                        rs = {r["x"]: r for r in out["main"] if r["role"] == role and r["own"] == own and r["joiners"] == jl and r["block"] == block}
                        print(f"   {own:9s} " + "".join(f"{rs[x]['pct_vs_karol_514only']:10.1f}" for x in XS + SENS))
                print("   mean over variants instead of worst case:")
                for own in MAIN_SHAPES[role]:
                    rs = {r["x"]: r for r in out["main"] if r["role"] == role and r["own"] == own and r["joiners"] == jl and r["block"] == block}
                    print(f"   {own:9s} " + "".join(f"{rs[x]['pct_mean_vs_karol']:10.1f}" for x in XS + SENS))
    print("\n== SWEEP (182 four): percent vs Karol as the Lancer share grows")
    for role in ROLES:
        for block in ("g15", "own"):
            print(f"\n-- {role} | block {block}")
            print("   shape     " + "".join(f"{x:>10s}" for x in XS + SENS))
            for own in SWEEP:
                rs = {r["x"]: r for r in out["sweep"] if r["role"] == role and r["own"] == own and r["block"] == block}
                print(f"   {own:9s} " + "".join(f"{rs[x]['pct_vs_karol']:10.1f}" for x in XS + SENS))
    print("\n== ABLATION (generation-15 block): X over an empty slot, and what each part is worth (percent lost when removed)")
    for r in out["ablation"]:
        print(f"   {r['role']:8s} {r['own']:8s} {r['joiners']:8s} {r['x']:9s} full {r['full_vs_empty']:6.1f}  "
              + "  ".join(f"-{a} {r[f'loss_without_{a}']:5.1f}" for a in ABL))
    print(f"ALL DONE {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
