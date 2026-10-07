"""rt06: kit-aware army race for the per-set joiner ranking (red team round 3).

MODEL-BASED, NOT AN ENGINE RESULT.  Built only from measured / adopted laws:
  * per-unit clocks = the frozen T1 K cells (stage5/6), counter passives inside them; class ratios are T1
    bookkeeping (+-12 %), equal tiers both sides;
  * absorption Inf -> Lan -> MM; simultaneous fire; rule C pooling (scope per STACK or per SIDE);
  * the Lancer ambush as the owner's extra packet (p 0.2, the Lancers' normal-damage multiplier, no burst / hit);
  * pile algebra: stat = panel x special x (1 + sum increases) / (1 + sum cuts and self-penalties)   [divisor]
                       or panel x special x max(0.4, 1 + sum increases - sum cuts)                   [signed]
    damage dealt increases: one pile per class (X1) or one pool per skill, pools multiplied (X2);
    own damage-taken cuts and the enemy's damage-dealt cuts: one pooled divisor each; 'target takes more': product;
    bursts / extra-damage packets: own term (expected value), amplified by damage-dealt increases;
    per-attack hits: extra damage on the normal attack, copies of one skill share one status (1-(1-p)^k);
    timed / chance rows: expectation over independent on/off states (duty = share of turns on).
No procs of troops (no Crystal skills), no Gatot shield, no T12, no first-fire delay (battles of hundreds of
model turns), no hero skill levels other than 5.  Widgets / territory / items / pets as panel factors;
generation stat blocks as per-class panel factors on the 2026-08-05 main-account panel (STAT_PANELS s.3).
"""
from __future__ import annotations

import itertools
import math

CL = ("I", "L", "M")
# turns for ONE dealer unit to kill ONE target unit (T1, panel 0), counters included
K = {("I", "I"): 12.524 * 24 / 1, ("I", "L"): 22.43 * 4 / 1, ("I", "M"): 73.16 * 1 / 1,
     ("L", "I"): 90.38 * 24 / 20, ("L", "L"): 6.680 * 22.43 * 4 / 20, ("L", "M"): 488.71 * 1 / 20,
     ("M", "I"): 90.11 * 24 / 30, ("M", "L"): 7.472 * 22.43 * 4 / 30, ("M", "M"): 566.66 * 1 / 30}
import os as _os0
if _os0.environ.get("K_LANINF"):
    K[("L", "I")] = float(_os0.environ["K_LANINF"]) * 24 / 20

# --------------------------------------------------------------------------------------------- generations
# lead-hero stat block (hero_stats.GEN_STAT; Gen-16 PROVISIONAL), on the 2026-08-05 panel's 1+std
# (Attack 36.73, Defense 37.08, Lethality 26.31, Health 26.38 = scout (1+x)/(1+S_scout); STAT_PANELS s.3)
GEN = {16: (21.317, 5.325), 15: (19.6156, 4.9), 14: (17.9143, 4.475), 13: (16.2129, 4.05)}
BASE1STD = {"A": 36.73, "D": 37.08, "L": 26.31, "H": 26.38}


def gen_factor(gen, stat):
    ad, lh = GEN[gen]
    ad0, lh0 = GEN[15]
    d = (ad - ad0) if stat in "AD" else (lh - lh0)
    return (BASE1STD[stat] + d) / BASE1STD[stat]


# --------------------------------------------------------------------------------------------- kits (L5)
def R(kind, **kw):
    kw["kind"] = kind
    kw.setdefault("duty", 1.0)
    return kw


URSAR_S2_DUTY = 1.0   # house convention (refresh); R-m alternative 0.5
import os as _os
DOMINIC_S2_EV = float(_os.environ.get("DOMINIC_S2_EV", "0.6"))   # 0.0 = the army engine (row inert)
AMBUSH = _os.environ.get("AMBUSH", "extra")      # "redirect" = reading R-g second
# RECHECK PATCH: ambush target rule when the struck side has NO Marksmen standing
#   none     = original (ambush only ever lands on Marksmen, only if the side still has Marksmen and they are not the front)
#   rearmost = ambush lands on the rearmost standing class in order I -> L -> M (extra packet, that class's cell)
#   front    = if the struck side has no Marksmen standing, the ambush lands on the FRONT class (that class's cell);
#              if Marksmen stand: as original
AMBUSH_NO_MM = _os.environ.get("AMBUSH_NO_MM", "none")
if _os.environ.get("K_LANINF"):
    pass

CAPTAINS = {
    "Seigel": dict(cls="I", gen=16, widget={"garrison": ("L", 0.15)}, rows=[
        R("stat", stat="H", cls="ILM", val=0.25, skill="Seigel1"),
        R("stat", stat="A", cls="I", val=-0.20, skill="Seigel2s"),
        R("foestat", stat="A", cls="LM", val=0.35, skill="Seigel2"),
        R("dt", cls="I", val=0.25, skill="Seigel3")]),
    "Ursar": dict(cls="L", gen=16, widget={"rally": ("A", 0.15)}, rows=[
        R("foestat", stat="A", cls="ILM", val=0.25, skill="Ursar1"),
        R("stat", stat="L", cls="LM", val=0.30, duty=URSAR_S2_DUTY, skill="Ursar2a"),
        R("foestat", stat="D", cls="ILM", val=0.30, duty=0.5, skill="Ursar2b"),
        R("burst", cls="L", ev=0.5, needs="L", skill="Ursar3"),
        R("amp", val=0.25, duty=0.5, needs="L", skill="Ursar3r")]),
    "Viveca": dict(cls="M", gen=15, widget={"rally": ("L", 0.15)}, rows=[
        R("stat", stat="A", cls="ILM", val=0.25, skill="Viveca1"),
        R("burst", cls="M", ev=0.2, needs="M", skill="Viveca2"),
        R("dt", cls="I", val=0.10, skill="Viveca3a"),
        R("dd", cls="M", val=0.10, needs="M", skill="Viveca3b")]),
    "Dominic": dict(cls="L", gen=14, widget={"rally": ("L", 0.15)}, rows=[
        R("dd", cls="ILM", val=0.20, skill="Dominic1"),
        R("burst", cls="L", ev=DOMINIC_S2_EV, needs="L", skill="Dominic2"),  # TEXT (+60 % per Lancer attack); engine: inert
        R("amp", val=0.25, duty=1.0, needs="L", skill="Dominic2r"),
        R("dt", cls="IM", val=0.15, skill="Dominic3a"),
        R("dd", cls="IM", val=0.15, skill="Dominic3b")]),
    "Estrella": dict(cls="L", gen=15, widget={"garrison": ("A", 0.15)}, rows=[
        R("foestat", stat="D", cls="ILM", val=0.25, skill="Estrella1"),
        R("stat", stat="A", cls="ILM", val=0.15, skill="Estrella2a"),
        R("stat", stat="D", cls="ILM", val=0.10, skill="Estrella2b"),
        R("dt", cls="I", val=0.25, skill="Estrella3a"),
        R("dd", cls="L", val=0.25, needs="L", skill="Estrella3b")]),
    "Aisling": dict(cls="M", gen=16, widget={"garrison": ("D", 0.15)}, rows=[
        R("dd", cls="ILM", val=0.20, skill="Aisling1"),
        R("burst", cls="M", ev=0.5, needs="M", skill="Aisling2"),
        R("foedd", cls="ILM", val=0.30, duty=1 / 3, needs="M", skill="Aisling2c"),
        R("burst", cls="M", ev=0.4 / 3, needs="M", skill="Aisling3")]),
}

# joiner effect groups (Skill 1, level 5); heroes listed in preference order (non-captain heroes first at use time)
J = {
    "DD+25 Jessie/Jasser/Jeronimo": (["Jessie", "Jasser", "Jeronimo"], [R("dd", cls="ILM", val=0.25)]),
    "DD+20 Sonya/Dominic/Aisling": (["Sonya", "Dominic", "Aisling"], [R("dd", cls="ILM", val=0.20)]),
    "Reina normal-attack +30": (["Reina"], [R("ddn", cls="ILM", val=0.30)]),
    "Leth+25 Hank/Hervor/Blanchette": (["Hank", "Hervor", "Blanchette"], [R("stat", stat="L", cls="ILM", val=0.25)]),
    "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca": (["Seo-yoon", "Rufus", "Magnus", "Bradley", "Viveca"],
                                                    [R("stat", stat="A", cls="ILM", val=0.25)]),
    "Atk+15 Def+10 Gregory/Philly": (["Gregory", "Philly"], [R("stat", stat="A", cls="ILM", val=0.15),
                                                            R("stat", stat="D", cls="ILM", val=0.10)]),
    "Inf Def+30 Gisela/Gatot": (["Gisela", "Gatot"], [R("stat", stat="D", cls="I", val=0.30)]),
    "HP+25 Eleonora/Patrick/Seigel": (["Eleonora", "Patrick", "Seigel"], [R("stat", stat="H", cls="ILM", val=0.25)]),
    "Zinman Def+10 HP+10": (["Zinman"], [R("stat", stat="D", cls="ILM", val=0.10), R("stat", stat="H", cls="ILM", val=0.10)]),
    "DT-20 Karol/Sergey/Bahiti": (["Karol", "Sergey", "Bahiti"], [R("dt", cls="ILM", val=0.20)]),
    "Wu Ming Inf DT-25": (["Wu Ming"], [R("dt", cls="I", val=0.25)]),
    "DT-50 40%/turn Hector/Molly/Natalia": (["Hector", "Molly", "Natalia"], [R("dt", cls="ILM", val=0.50, duty=0.4, chance=True)]),
    "Ahmose S1 (DT 2-in-5, pause)": (["Ahmose"], [R("dt", cls="I", val=0.70, duty=0.4), R("dt", cls="LM", val=0.30, duty=0.4),
                                                 R("pause", cls="I", f=0.75)]),
    "Edith (Lan DD+20, MM DT-20)": (["Edith"], [R("dd", cls="L", val=0.20), R("dt", cls="M", val=0.20)]),
    "Nora (I+M DT-15, DD+15)": (["Nora"], [R("dt", cls="IM", val=0.15), R("dd", cls="IM", val=0.15)]),
    "en-Leth-20 Cara/Lloyd/Fred": (["Cara", "Lloyd", "Fred"], [R("foestat", stat="L", cls="ILM", val=0.20)]),
    "en-Atk-25 Elif/Ursar": (["Elif", "Ursar"], [R("foestat", stat="A", cls="ILM", val=0.25)]),
    "en-Atk-20 Ling Xue/Vulcanus/Freya/Logan": (["Ling Xue", "Vulcanus", "Freya", "Logan"],
                                                [R("foestat", stat="A", cls="ILM", val=0.20)]),
    "en-Def-25 Estrella/Ligeia/Hendrik": (["Ligeia", "Hendrik", "Estrella"], [R("foestat", stat="D", cls="ILM", val=0.25)]),
    "en-DD-20 Lumak Bokan/Xura": (["Lumak Bokan", "Xura"], [R("foedd", cls="ILM", val=0.20)]),
    "Gwen target +25 (OPEN: ALL reading)": (["Gwen"], [R("amp", val=0.25)]),
    "Mia/Flora per-attack +50% p0.5": (["Mia", "Flora"], [R("hit", cls="ILM", p=0.5, val=0.5)]),
    "Lynn DD+50 40%/turn": (["Lynn"], [R("dd", cls="ILM", val=0.50, duty=0.4, chance=True)]),
    "Greg DD+40 3t on 20%/turn": (["Greg"], [R("dd", cls="ILM", val=0.40, duty=1 - 0.8 ** 3, chance=True)]),
    "Alonso Leth+50 40%/turn": (["Alonso"], [R("stat", stat="L", cls="ILM", val=0.50, duty=0.4, chance=True)]),
    "Wayne extra attack every 4t": (["Wayne"], [R("burst", cls="ILM", ev=0.25)]),
    "Renee Lancer +200% every 2t (OPEN)": (["Renee"], [R("burst", cls="L", ev=1.0, needs="L")]),
    "Gordon Lancer +100%/2 + poison": (["Gordon"], [R("burst", cls="L", ev=0.5, needs="L"),
                                                     R("foedd", cls="I", val=0.20, duty=0.5, needs="L")]),
    "Flint Inf DD+100 (OPEN)": (["Flint"], [R("dd", cls="I", val=1.00)]),
}

ENEMY_LINES = {   # GEN16_TACTICS_DESIGN s.3.6 line c (newest in-role trio) with its real joiners
    "garrison_c": dict(role="garrison", captains=["Seigel", "Estrella", "Aisling"],
                       joiners=[("Ling Xue", "en-Atk-20 Ling Xue/Vulcanus/Freya/Logan"),
                                ("Gatot", "Inf Def+30 Gisela/Gatot"),
                                ("Ahmose", "Ahmose S1 (DT 2-in-5, pause)"),
                                ("Wu Ming", "Wu Ming Inf DT-25")]),
    "rally_c": dict(role="rally", captains=["Seigel", "Ursar", "Viveca"],
                    joiners=[("Jessie", "DD+25 Jessie/Jasser/Jeronimo")] * 4),
}

SETS = {
    "set1 rally Seigel/Ursar/Viveca": dict(role="rally", captains=["Seigel", "Ursar", "Viveca"], enemy="garrison_c"),
    "set2 rally Seigel/Dominic/Viveca": dict(role="rally", captains=["Seigel", "Dominic", "Viveca"], enemy="garrison_c"),
    "set3 garrison Seigel/Estrella/Aisling": dict(role="garrison", captains=["Seigel", "Estrella", "Aisling"], enemy="rally_c"),
}


# --------------------------------------------------------------------------------------------- side assembly
def side_rows(captains, joiners):
    """joiners: list of (hero, group). Returns (rows, captain_classes_gen)."""
    rows = []
    for c in captains:
        for r in CAPTAINS[c]["rows"]:
            rows.append(dict(r))
    for hero, group in joiners:
        for r in J[group][1]:
            r2 = dict(r)
            r2["skill"] = f"{hero}1"
            rows.append(r2)
    return rows


def special(role, captains):
    sp = {s: 1.30 for s in "ADLH"}       # items +20 % and pets +10 % on every stat (both sides)
    for c in captains:
        w = CAPTAINS[c]["widget"].get(role)
        if w:
            sp[w[0]] += w[1]
    if role == "garrison":               # territory rows at home
        sp["A"] += 0.10
        sp["D"] += 0.10
    return {s: v / 1.30 for s, v in sp.items()}


def gens(captains):
    g = {}
    for c in captains:
        g[CAPTAINS[c]["cls"]] = CAPTAINS[c]["gen"]
    return {cl: g.get(cl, 15) for cl in CL}


def _active(rows, shape):
    rows = [r for r in rows if not r.get("needs") or shape[r["needs"]] > 0]
    return _one_status(rows)


def _one_status(rows):
    """Copies of one TIMED / CHANCE / BURST skill share ONE status (GAME_RULES s.3: Ahmose S1 copies add nothing;
    chance copies raise only the chance that a turn is on, 1-(1-p)^k).  Passive rows (duty 1, not bursts) keep stacking."""
    out, groups = [], {}
    for r in rows:
        if r["kind"] == "burst" or r["duty"] < 1.0:
            key = (r.get("skill"), r["kind"], r.get("stat"), r.get("cls"), r.get("val"), r.get("ev"))
            groups.setdefault(key, []).append(r)
        else:
            out.append(r)
    for key, rs in groups.items():
        r = dict(rs[0])
        if r.get("chance") and len(rs) > 1:
            r["duty"] = 1 - (1 - r["duty"]) ** len(rs)
        out.append(r)
    return out


def _expect(rows, fn):
    """E over independent on/off states of the rows with duty < 1 of fn(list_of_on_rows)."""
    fixed = [r for r in rows if r["duty"] >= 1.0]
    var = [r for r in rows if r["duty"] < 1.0]
    tot = 0.0
    for bits in itertools.product((0, 1), repeat=len(var)):
        p = 1.0
        on = list(fixed)
        for b, r in zip(bits, var):
            p *= r["duty"] if b else (1 - r["duty"])
            if b:
                on.append(r)
        tot += p * fn(on)
    return tot


def mults(own_rows, opp_rows, own_shape, opp_shape, role, captains, reading):
    """per-class offense / toughness multipliers and the outgoing amplifier of one side."""
    cut, dd_form = reading["cut"], reading["dd"]
    own = _active(own_rows, own_shape)
    opp = _active(opp_rows, opp_shape)
    sp = special(role, captains)
    g = gens(captains)
    off, off_amb, tough = {}, {}, {}
    for c in CL:
        st = {}
        for s in "ADLH":
            rows = [r for r in own if r["kind"] == "stat" and r["stat"] == s and c in r["cls"]]
            rows += [dict(r, val=-r["val"]) for r in opp if r["kind"] == "foestat" and r["stat"] == s and c in r["cls"]]

            def f(on):
                inc = sum(r["val"] for r in on if r["val"] > 0)
                cu = -sum(r["val"] for r in on if r["val"] < 0)
                if cut == "divisor":
                    return (1 + inc) / (1 + cu)
                return max(0.4, 1 + inc - cu)
            st[s] = _expect(rows, f) * sp[s] * gen_factor(g[c], s)
        # damage dealt (both channels)
        ddr = [r for r in own if r["kind"] == "dd" and c in r["cls"]]

        def fdd(on):
            if dd_form == "X1":
                return 1 + sum(r["val"] for r in on)
            pools = {}
            for r in on:
                pools[r["skill"]] = pools.get(r["skill"], 0.0) + r["val"]
            return math.prod(1 + v for v in pools.values())
        DD = _expect(ddr, fdd)
        DDn = _expect([r for r in own if r["kind"] == "ddn" and c in r["cls"]], lambda on: 1 + sum(r["val"] for r in on))
        burst = sum(r["ev"] for r in own if r["kind"] == "burst" and c in r["cls"])
        hits = {}
        for r in own:
            if r["kind"] == "hit" and c in r["cls"]:
                hits.setdefault(r["skill"], []).append(r)
        hit_ev = sum((1 - (1 - rs[0]["p"]) ** len(rs)) * rs[0]["val"] for rs in hits.values())
        pause = math.prod(r["f"] for r in own if r["kind"] == "pause" and c in r["cls"])
        foedd = _expect([r for r in opp if r["kind"] == "foedd" and c in r["cls"]],
                        lambda on: 1 / (1 + sum(r["val"] for r in on)))
        AL = st["A"] * st["L"]
        off[c] = AL * DD * (DDn * (1 + hit_ev) + burst) * pause * foedd
        off_amb[c] = AL * DD * DDn * pause * foedd
        inc_dt = _expect([r for r in own if r["kind"] == "dt" and c in r["cls"]],
                         lambda on: 1 / (1 + sum(r["val"] for r in on)))
        tough[c] = st["D"] * st["H"] / inc_dt
    # 'target takes more' increases: copies of one skill ADD; different skills one pool (X1) or multiplied (X2)
    ampr = [r for r in own if r["kind"] == "amp"]

    def famp(on):
        if dd_form == "X1":
            return 1 + sum(r["val"] for r in on)
        pools = {}
        for r in on:
            pools[r["skill"]] = pools.get(r["skill"], 0.0) + r["val"]
        return math.prod(1 + v for v in pools.values())
    amp = _expect(ampr, famp)
    return off, off_amb, tough, amp


def _amb_target(S, front, eps):
    """RECHECK PATCH: class struck by the Lancer ambush on side S (front = its front class), or None.
    Only called when AMBUSH_NO_MM != 'none'."""
    if AMBUSH_NO_MM == "rearmost":
        for c in reversed(CL):
            if S[c] > eps:
                return c
        return None
    if AMBUSH_NO_MM == "front":
        if S["M"] > eps:
            return "M" if front != "M" else None       # original behaviour
        return front
    raise ValueError(AMBUSH_NO_MM)


# --------------------------------------------------------------------------------------------- race
def race(own_shape, en_shape, Mo, Me, scope="stack", B=1.0, dt=None, max_t=1e9):
    """continuous race; own army total 1, enemy total B. Returns margin (own left frac - enemy left frac)."""
    A = dict(own_shape)
    E = {c: v * B for c, v in en_shape.items()}
    m = min(sum(A.values()), sum(E.values()))
    offA, ambA, touA, ampA = Mo
    offE, ambE, touE, ampE = Me
    # precompute coefficients: X class c -> Y class t (kills of t per unit pool per turn)
    cA = {(c, t): offA[c] * ampA / (K[(c, t)] * touE[t]) for c in CL for t in CL}
    aA = ambA["L"] * ampA / (K[("L", "M")] * touE["M"])
    cE = {(c, t): offE[c] * ampE / (K[(c, t)] * touA[t]) for c in CL for t in CL}
    aE = ambE["L"] * ampE / (K[("L", "M")] * touA["M"])
    # RECHECK PATCH: ambush cell per target class t (t = "M" is exactly aA / aE above)
    aAt = {t: ambA["L"] * ampA / (K[("L", t)] * touE[t]) for t in CL}
    aEt = {t: ambE["L"] * ampE / (K[("L", t)] * touA[t]) for t in CL}
    a0, e0 = sum(A.values()), sum(E.values())
    t = 0.0
    eps = 1e-12
    if dt is None:   # auto step: at most ~0.25 % of the faster-dying side per step at the start
        pA0 = sum(math.sqrt(A[c] * m) for c in CL if A[c] > eps)
        pE0 = sum(math.sqrt(E[c] * m) for c in CL if E[c] > eps)
        rE = pA0 * max(cA.values()) * (1.2)
        rA = pE0 * max(cE.values()) * (1.2)
        dt = 0.0025 / max(rE / e0, rA / a0)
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
        fE = next(c for c in CL if E[c] > eps)
        fA = next(c for c in CL if A[c] > eps)
        dE = {c: 0.0 for c in CL}
        dA = {c: 0.0 for c in CL}
        redirE = AMBUSH == "redirect" and E["M"] > eps and fE != "M"
        redirA = AMBUSH == "redirect" and A["M"] > eps and fA != "M"
        for c in CL:
            dE[fE] += pA[c] * cA[(c, fE)] * dt * (0.8 if (c == "L" and redirE) else 1.0)
            dA[fA] += pE[c] * cE[(c, fA)] * dt * (0.8 if (c == "L" and redirA) else 1.0)
        if AMBUSH_NO_MM == "none":
            if pA["L"] > 0 and E["M"] > eps and fE != "M":
                dE["M"] += 0.2 * pA["L"] * aA * dt
            if pE["L"] > 0 and A["M"] > eps and fA != "M":
                dA["M"] += 0.2 * pE["L"] * aE * dt
        else:
            # RECHECK PATCH
            if pA["L"] > 0:
                tE = _amb_target(E, fE, eps)
                if tE is not None:
                    dE[tE] += 0.2 * pA["L"] * aAt[tE] * dt
            if pE["L"] > 0:
                tA = _amb_target(A, fA, eps)
                if tA is not None:
                    dA[tA] += 0.2 * pE["L"] * aEt[tA] * dt
        for c in CL:
            A[c] = max(0.0, A[c] - dA[c])
            E[c] = max(0.0, E[c] - dE[c])
        t += dt
    return (A["I"] + A["L"] + A["M"]) / a0 - (E["I"] + E["L"] + E["M"]) / e0


def breakeven(own_shape, en_shape, Mo_fn, Me_fn, scope, tol=1e-4):
    """B where the margin crosses 0. Mo_fn / Me_fn(B) return the multiplier tuples (they depend on B only through
    'needs' rows, which they do not) -- passed as fixed tuples for speed."""
    Mo, Me = Mo_fn, Me_fn

    def g(B):
        return race(own_shape, en_shape, Mo, Me, scope, B)
    lo, hi = 0.5, 2.0
    glo, ghi = g(lo), g(hi)
    while glo < 0:
        lo /= 1.5
        glo = g(lo)
    while ghi > 0:
        hi *= 1.5
        ghi = g(hi)
    # Illinois on log B
    a, b = math.log(lo), math.log(hi)
    fa, fb = glo, ghi
    side = 0
    for _ in range(60):
        c = (a * fb - b * fa) / (fb - fa)
        fc = g(math.exp(c))
        if abs(b - a) < tol or fc == 0:
            return math.exp(c)
        if fc * fb > 0:
            b, fb = c, fc
            if side == -1:
                fa /= 2
            side = -1
        else:
            a, fa = c, fc
            if side == 1:
                fb /= 2
            side = 1
    return math.exp((a + b) / 2)


def shape(s):
    i, l, mm = (float(x) for x in s.split("-"))
    tot = i + l + mm
    return {"I": i / tot, "L": l / tot, "M": mm / tot}
