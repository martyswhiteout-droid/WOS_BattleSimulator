"""fmodel: final joiner / formation re-run (2026-10-08).  MODEL-BASED, NOT AN ENGINE RESULT.

A copy of recheck/rt06_model.py (+ recheck/multilib.py) with ONLY these changes (each labelled):
  F1  AMBUSH_NO_MM defaults to 'rearmost' (the engine default; owner rule), AMBUSH stays 'extra'.
  F2  Dominic S2 EV is a runtime setting (set_dominic): 0.6 = the game text, 0.0 = the engine's inert row.
  F3  Hank as a CAPTAIN (S4 softener): S1 Lethality +25 % all; S2 damage dealt +25 % and damage taken -25 % all,
      'for every 5 attacks Hank's Infantry perform', no duration in the text -> 1 turn in 5 (duty 0.2, primary;
      engine default 1 turn; reading R-n 2 turns -> duty 0.4 via HANK_S2_DUTY); S3 every 4 turns for 2 turns
      (duty 0.5): enemy INFANTRY damage taken +30 % (target-class amplifier, new row kind 'tamp') and enemy
      MARKSMEN damage dealt -30 % (pooled enemy-damage-dealt divisor, the existing 'foedd' kind).
      Widget = Garrison Health (inactive in a rally).
  F4  'target takes more' amplifier is computed PER TARGET CLASS (needed for Hank S3); rows of kind 'amp' hit every
      class, so all previous results are unchanged.
  F5  Ahmose S1 pause factor 0.8 (measured: 4 attacks then a pause, every 5 turns; the round-3 copy had 0.75).
  F6  Reina 'pooled with damage dealt' reading = kind 'ddnp': adds to the damage-dealt pile on NORMAL attacks only
      (not on bursts); the 'own pool' reading is the old kind 'ddn'.
  F7  Troop-proc expected-value SENSITIVITY hook (PROC=True, same for both sides; ASSUMED expected values):
      normal-attack output x1.33 Marksmen, x1.15 Lancers (bursts and the ambush packet untouched);
      toughness x1/0.925 Lancers, x1.06 Infantry and a further x1.10 on the (Lancer -> Infantry) cells.
      Implemented as plain factors on the normal-attack offense term and on the K cells of the target class;
      no new behaviour.
  F8  race_state also returns the elapsed model time t (relative units; the army is normalised to 1, so t is NOT a
      game turn count; compare only between runs).
Everything else (K cells, rule-C pooling, pile algebra, one-status rule, special piles, generation blocks) is
byte-for-byte the rt06 logic.  Readings: cut 'divisor' (primary) / 'signed' (report); damage dealt 'X1'.
"""
from __future__ import annotations

import itertools
import math

CL = ("I", "L", "M")
K = {("I", "I"): 12.524 * 24 / 1, ("I", "L"): 22.43 * 4 / 1, ("I", "M"): 73.16 * 1 / 1,
     ("L", "I"): 90.38 * 24 / 20, ("L", "L"): 6.680 * 22.43 * 4 / 20, ("L", "M"): 488.71 * 1 / 20,
     ("M", "I"): 90.11 * 24 / 30, ("M", "L"): 7.472 * 22.43 * 4 / 30, ("M", "M"): 566.66 * 1 / 30}

GEN = {16: (21.317, 5.325), 15: (19.6156, 4.9), 14: (17.9143, 4.475), 13: (16.2129, 4.05)}
BASE1STD = {"A": 36.73, "D": 37.08, "L": 26.31, "H": 26.38}


def gen_factor(gen, stat):
    ad, lh = GEN[gen]
    ad0, lh0 = GEN[15]
    d = (ad - ad0) if stat in "AD" else (lh - lh0)
    return (BASE1STD[stat] + d) / BASE1STD[stat]


def R(kind, **kw):
    kw["kind"] = kind
    kw.setdefault("duty", 1.0)
    return kw


# ------------------------------------------------------------------ runtime settings (set per task)
AMBUSH = "extra"
AMBUSH_NO_MM = "rearmost"            # F1
AMP_FORM = "X1"                      # target damage-taken rows: "X1" = one additive pile (2026-10-08 runs); "product" = one factor per hero (Gwen x Mia MEASURED 2026-10-09, M06)
PROC = False                         # F7
PROC_OFF_N = {"I": 1.0, "L": 1.15, "M": 1.15 * 1.10 * 1.06}
PROC_TOUGH = {"I": 1.06, "L": 1 / 0.925, "M": 1.0}
PROC_PAIR = {("L", "I"): 1.10}
URSAR_S2_DUTY = 1.0
HANK_S2_DUTY = 0.2                   # F3 primary (1 turn in 5)
AHMOSE_PAUSE = 0.8                   # F5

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
        R("burst", cls="L", ev=0.6, needs="L", skill="Dominic2"),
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
    # F3 -- Hank (Infantry, Gen 15) as captain; kits.json Hank skill_1..3 (loader.py:352, 357-371)
    "Hank": dict(cls="I", gen=15, widget={"garrison": ("H", 0.15)}, rows=[
        R("stat", stat="L", cls="ILM", val=0.25, skill="Hank1"),
        R("dd", cls="ILM", val=0.25, duty=HANK_S2_DUTY, needs="I", skill="Hank2a"),
        R("dt", cls="ILM", val=0.25, duty=HANK_S2_DUTY, needs="I", skill="Hank2b"),
        R("tamp", tcls="I", cls="I", val=0.30, duty=0.5, skill="Hank3a"),
        R("foedd", cls="M", val=0.30, duty=0.5, skill="Hank3b")]),
}


def set_dominic(ev):
    for r in CAPTAINS["Dominic"]["rows"]:
        if r["skill"] == "Dominic2":
            r["ev"] = ev


def set_hank_s2_duty(d):
    for r in CAPTAINS["Hank"]["rows"]:
        if r["skill"] in ("Hank2a", "Hank2b"):
            r["duty"] = d


# ------------------------------------------------------------------ joiner candidates (Skill 1, level 5)
# tier: 'primary' or 'OPEN' (catalog row OPEN / unmeasured pool); cat: 'def' (longer life) / 'off' (more damage per turn)
# / 'mixed'.
def _J():
    return {
        "DD+25 Jessie/Jasser/Jeronimo": dict(heroes=["Jessie", "Jasser", "Jeronimo"], rows=[R("dd", cls="ILM", val=0.25)], tier="primary", cat="off"),
        "DD+20 Sonya/Dominic/Aisling": dict(heroes=["Sonya", "Dominic", "Aisling"], rows=[R("dd", cls="ILM", val=0.20)], tier="primary", cat="off"),
        "Reina normal +30 (pooled with DD)": dict(heroes=["Reina"], rows=[R("ddnp", cls="ILM", val=0.30)], tier="primary", cat="off", family="Reina"),
        "Reina normal +30 (own pool, OPEN)": dict(heroes=["Reina"], rows=[R("ddn", cls="ILM", val=0.30)], tier="OPEN", cat="off", family="Reina"),
        "Leth+25 Hank/Hervor/Blanchette": dict(heroes=["Hank", "Hervor", "Blanchette"], rows=[R("stat", stat="L", cls="ILM", val=0.25)], tier="primary", cat="off"),
        "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca": dict(heroes=["Seo-yoon", "Rufus", "Magnus", "Bradley", "Viveca"], rows=[R("stat", stat="A", cls="ILM", val=0.25)], tier="primary", cat="off"),
        "Atk+15 Def+10 Gregory/Philly": dict(heroes=["Gregory", "Philly"], rows=[R("stat", stat="A", cls="ILM", val=0.15), R("stat", stat="D", cls="ILM", val=0.10)], tier="primary", cat="mixed"),
        "Inf Def+30 Gisela/Gatot": dict(heroes=["Gisela", "Gatot"], rows=[R("stat", stat="D", cls="I", val=0.30)], tier="primary", cat="def"),
        "HP+25 Eleonora/Patrick/Seigel": dict(heroes=["Eleonora", "Patrick", "Seigel"], rows=[R("stat", stat="H", cls="ILM", val=0.25)], tier="primary", cat="def"),
        "Zinman Def+10 HP+10": dict(heroes=["Zinman"], rows=[R("stat", stat="D", cls="ILM", val=0.10), R("stat", stat="H", cls="ILM", val=0.10)], tier="primary", cat="def"),
        "DT-20 Karol/Sergey/Bahiti (= Xura wording)": dict(heroes=["Karol", "Sergey", "Bahiti"], rows=[R("dt", cls="ILM", val=0.20)], tier="primary", cat="def"),
        "Wu Ming Inf DT-25": dict(heroes=["Wu Ming"], rows=[R("dt", cls="I", val=0.25)], tier="primary", cat="def"),
        "DT-50 40%/turn Hector/Molly/Natalia": dict(heroes=["Hector", "Molly", "Natalia"], rows=[R("dt", cls="ILM", val=0.50, duty=0.4, chance=True)], tier="primary", cat="def"),
        "Ahmose S1 (DT 2-in-5, pause)": dict(heroes=["Ahmose"], rows=[R("dt", cls="I", val=0.70, duty=0.4), R("dt", cls="LM", val=0.30, duty=0.4), R("pause", cls="I", f=AHMOSE_PAUSE)], tier="primary", cat="def"),
        "Edith (Lan DD+20, MM DT-20)": dict(heroes=["Edith"], rows=[R("dd", cls="L", val=0.20), R("dt", cls="M", val=0.20)], tier="primary", cat="mixed"),
        "Nora (I+M DT-15, DD+15)": dict(heroes=["Nora"], rows=[R("dt", cls="IM", val=0.15), R("dd", cls="IM", val=0.15)], tier="primary", cat="mixed"),
        "en-Leth-20 Cara/Lloyd/Fred": dict(heroes=["Cara", "Lloyd", "Fred"], rows=[R("foestat", stat="L", cls="ILM", val=0.20)], tier="primary", cat="def"),
        "en-Atk-25 Elif/Ursar": dict(heroes=["Elif", "Ursar"], rows=[R("foestat", stat="A", cls="ILM", val=0.25)], tier="primary", cat="def"),
        "en-Atk-20 Ling Xue/Vulcanus/Freya": dict(heroes=["Ling Xue", "Vulcanus", "Freya"], rows=[R("foestat", stat="A", cls="ILM", val=0.20)], tier="primary", cat="def"),
        "en-Def-25 Ligeia/Hendrik/Estrella": dict(heroes=["Ligeia", "Hendrik", "Estrella"], rows=[R("foestat", stat="D", cls="ILM", val=0.25)], tier="primary", cat="off"),
        "en-DD-20 Lumak Bokan/Xura (catalog)": dict(heroes=["Lumak Bokan", "Xura"], rows=[R("foedd", cls="ILM", val=0.20)], tier="primary", cat="def"),
        "Mia/Flora per-attack +50% p0.5": dict(heroes=["Mia", "Flora"], rows=[R("hit", cls="ILM", p=0.5, val=0.5)], tier="primary", cat="off"),
        "Lynn DD+50 40%/turn": dict(heroes=["Lynn"], rows=[R("dd", cls="ILM", val=0.50, duty=0.4, chance=True)], tier="primary", cat="off"),
        "Greg DD+40 3t on 20%/turn": dict(heroes=["Greg"], rows=[R("dd", cls="ILM", val=0.40, duty=1 - 0.8 ** 3, chance=True)], tier="primary", cat="off"),
        "Alonso Leth+50 40%/turn": dict(heroes=["Alonso"], rows=[R("stat", stat="L", cls="ILM", val=0.50, duty=0.4, chance=True)], tier="primary", cat="off"),
        "Gwen target +25 (all-enemy, OPEN)": dict(heroes=["Gwen"], rows=[R("amp", val=0.25)], tier="OPEN", cat="off", family="Gwen"),
        "Logan en-Atk-20 (OPEN)": dict(heroes=["Logan"], rows=[R("foestat", stat="A", cls="ILM", val=0.20)], tier="OPEN", cat="def"),
        "Wayne extra attack every 4t (OPEN)": dict(heroes=["Wayne"], rows=[R("burst", cls="ILM", ev=0.25)], tier="OPEN", cat="off"),
        "Renee Lancer +200% every 2t (OPEN)": dict(heroes=["Renee"], rows=[R("burst", cls="L", ev=1.0, needs="L")], tier="OPEN", cat="off"),
        "Gordon Lancer +100%/2 + poison (OPEN)": dict(heroes=["Gordon"], rows=[R("burst", cls="L", ev=0.5, needs="L"), R("foedd", cls="I", val=0.20, duty=0.5, needs="L")], tier="OPEN", cat="mixed"),
        "Flint Inf DD+100 (OPEN)": dict(heroes=["Flint"], rows=[R("dd", cls="I", val=1.00)], tier="OPEN", cat="off"),
    }


J = _J()
G_MIA = "Mia/Flora per-attack +50% p0.5"
G_HANK = "Leth+25 Hank/Hervor/Blanchette"
G_GP = "Atk+15 Def+10 Gregory/Philly"
G_LIG = "en-Def-25 Ligeia/Hendrik/Estrella"
G_JES = "DD+25 Jessie/Jasser/Jeronimo"

ENEMY_LINES = {
    "G_S3": dict(role="garrison", captains=["Seigel", "Estrella", "Aisling"],
                 joiners=[("Hank", G_HANK), ("Gregory", G_GP), ("Philly", G_GP), ("Ligeia", G_LIG)]),
    "R_S1": dict(role="rally", captains=["Seigel", "Ursar", "Viveca"],
                 joiners=[("Gregory", G_GP), ("Philly", G_GP), ("Jessie", G_JES), ("Ligeia", G_LIG)]),
    "R_S2": dict(role="rally", captains=["Seigel", "Dominic", "Viveca"],
                 joiners=[("Hank", G_HANK), ("Gregory", G_GP), ("Ligeia", G_LIG), ("Philly", G_GP)]),
    # round-3 enemies (GEN16 design s.3.6 line c), for the attribution cross-check only
    "G_c": dict(role="garrison", captains=["Seigel", "Estrella", "Aisling"],
                joiners=[("Ling Xue", "en-Atk-20 Ling Xue/Vulcanus/Freya"), ("Gatot", "Inf Def+30 Gisela/Gatot"),
                         ("Ahmose", "Ahmose S1 (DT 2-in-5, pause)"), ("Wu Ming", "Wu Ming Inf DT-25")]),
    "R_c": dict(role="rally", captains=["Seigel", "Ursar", "Viveca"], joiners=[("Jessie", G_JES)] * 4),
}


def side_rows(captains, joiners):
    rows = []
    for c in captains:
        for r in CAPTAINS[c]["rows"]:
            rows.append(dict(r))
    for hero, group in joiners:
        for r in J[group]["rows"]:
            r2 = dict(r)
            r2["skill"] = f"{hero}1"
            rows.append(r2)
    return rows


def special(role, captains):
    sp = {s: 1.30 for s in "ADLH"}
    for c in captains:
        w = CAPTAINS[c]["widget"].get(role)
        if w:
            sp[w[0]] += w[1]
    if role == "garrison":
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
    cut, dd_form = reading["cut"], reading["dd"]
    own = _active(own_rows, own_shape)
    opp = _active(opp_rows, opp_shape)
    sp = special(role, captains)
    g = gens(captains)
    off, off_amb, tough = {}, {}, {}

    def fdd(on):
        if dd_form == "X1":
            return 1 + sum(r["val"] for r in on)
        pools = {}
        for r in on:
            pools[r["skill"]] = pools.get(r["skill"], 0.0) + r["val"]
        return math.prod(1 + v for v in pools.values())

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
        ddr = [r for r in own if r["kind"] == "dd" and c in r["cls"]]
        ddnp = [r for r in own if r["kind"] == "ddnp" and c in r["cls"]]
        DD = _expect(ddr, fdd)                                     # bursts
        DDnorm = _expect(ddr + ddnp, fdd) if ddnp else DD          # F6: normal attacks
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
        pn = PROC_OFF_N[c] if PROC else 1.0                        # F7
        off[c] = AL * (DDnorm * DDn * (1 + hit_ev) * pn + DD * burst) * pause * foedd
        off_amb[c] = AL * DDnorm * DDn * pause * foedd
        inc_dt = _expect([r for r in own if r["kind"] == "dt" and c in r["cls"]],
                         lambda on: 1 / (1 + sum(r["val"] for r in on)))
        tough[c] = st["D"] * st["H"] / inc_dt * (PROC_TOUGH[c] if PROC else 1.0)   # F7

    def famp(on):
        if dd_form == "X1" and AMP_FORM == "X1":
            return 1 + sum(r["val"] for r in on)
        pools = {}                                                 # one factor per hero (copies of one hero add)
        for r in on:
            pools[r.get("skill")] = pools.get(r.get("skill"), 0.0) + r["val"]
        return math.prod(1 + v for v in pools.values())
    amp = {}
    for t in CL:                                                   # F4
        ampr = [r for r in own if r["kind"] == "amp" or (r["kind"] == "tamp" and t in r["tcls"])]
        amp[t] = _expect(ampr, famp)
    return off, off_amb, tough, amp


def _amb_target(S, front, eps):
    if AMBUSH_NO_MM == "rearmost":
        for c in reversed(CL):
            if S[c] > eps:
                return c
        return None
    if AMBUSH_NO_MM == "front":
        if S["M"] > eps:
            return "M" if front != "M" else None
        return front
    raise ValueError(AMBUSH_NO_MM)


def _pair(c, t):
    return PROC_PAIR.get((c, t), 1.0) if PROC else 1.0


def race_state(A_abs, E_abs, Mo, Me, scope="stack", dt=None, max_t=1e9):
    """rt06 race / multilib.race_state with absolute troop dicts for BOTH sides.  Returns (A, E, a0, e0, t)."""
    A = dict(A_abs)
    E = dict(E_abs)
    m = min(sum(A.values()), sum(E.values()))
    offA, ambA, touA, ampA = Mo
    offE, ambE, touE, ampE = Me
    cA = {(c, t): offA[c] * ampA[t] / (K[(c, t)] * touE[t] * _pair(c, t)) for c in CL for t in CL}
    cE = {(c, t): offE[c] * ampE[t] / (K[(c, t)] * touA[t] * _pair(c, t)) for c in CL for t in CL}
    aAt = {t: ambA["L"] * ampA[t] / (K[("L", t)] * touE[t] * _pair("L", t)) for t in CL}
    aEt = {t: ambE["L"] * ampE[t] / (K[("L", t)] * touA[t] * _pair("L", t)) for t in CL}
    a0, e0 = sum(A.values()), sum(E.values())
    t = 0.0
    eps = 1e-12
    if e0 <= 1e-9 or a0 <= 1e-9:
        return A, E, a0, e0, t
    if dt is None:
        pA0 = sum(math.sqrt(A[c] * m) for c in CL if A[c] > eps)
        pE0 = sum(math.sqrt(E[c] * m) for c in CL if E[c] > eps)
        rE = pA0 * max(cA.values()) * (1.2)
        rA = pE0 * max(cE.values()) * (1.2)
        dt = 0.0025 / max(rE / e0, rA / a0)
    AMB = AMBUSH_NO_MM
    redir = AMBUSH == "redirect"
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
        fE = "I" if E["I"] > eps else ("L" if E["L"] > eps else "M")
        fA = "I" if A["I"] > eps else ("L" if A["L"] > eps else "M")
        dE = {"I": 0.0, "L": 0.0, "M": 0.0}
        dA = {"I": 0.0, "L": 0.0, "M": 0.0}
        redirE = redir and E["M"] > eps and fE != "M"
        redirA = redir and A["M"] > eps and fA != "M"
        for c in CL:
            dE[fE] += pA[c] * cA[(c, fE)] * dt * (0.8 if (c == "L" and redirE) else 1.0)
            dA[fA] += pE[c] * cE[(c, fA)] * dt * (0.8 if (c == "L" and redirA) else 1.0)
        if AMB == "none":
            if pA["L"] > 0 and E["M"] > eps and fE != "M":
                dE["M"] += 0.2 * pA["L"] * aAt["M"] * dt
            if pE["L"] > 0 and A["M"] > eps and fA != "M":
                dA["M"] += 0.2 * pE["L"] * aEt["M"] * dt
        else:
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
    return A, E, a0, e0, t


def race(own_shape, en_shape, Mo, Me, scope="stack", B=1.0):
    A, E, a0, e0, _ = race_state(own_shape, {c: v * B for c, v in en_shape.items()}, Mo, Me, scope)
    return (A["I"] + A["L"] + A["M"]) / a0 - (E["I"] + E["L"] + E["M"]) / e0


def breakeven(own_shape, en_shape, Mo, Me, scope, tol=1e-4):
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
