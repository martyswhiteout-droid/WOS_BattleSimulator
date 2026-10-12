"""DIAGNOSTIC MODEL RUN (not an engine, not a fit): the red-team army model (docs/joiner_redteam_2026-10-07/final/fmodel.py,
imported read-only) with the Lancer-captain slot beside Seigel + Aisling swapped among Karol, Dominic, Ursar, Estrella
and Flora, on the 182 side, in both roles, at five Lancer shares, against the 191 lines as recorded in the SvS reports.
Standard cfg of the 2026-10-10 table: target-damage-taken rows one factor per hero ("product"), Dominic S2 at its text
(0.6), troop procs on (ASSUMED expected values).  Reading: cuts divide (the measured rule).  Output: ln B, B = the
break-even enemy size multiplier; differences between candidates in percent.  Nothing is written into the project."""
import itertools
import json
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/joiner_redteam_2026-10-07/final")
import fmodel as F  # noqa: E402

R = F.R
F.GEN[12] = (14.5116, 3.625)       # hero_stats.GEN_STAT generation 12 (workbook-verified ladder)
F.CAPTAINS["KarolPile"] = dict(cls="L", gen=12, widget={"rally": ("A", 0.15)}, rows=[
    R("dt", cls="ILM", val=0.20, skill="Karol1"),
    R("dd", cls="ILM", val=0.25, skill="Karol2"),            # lab reading: damage dealt (vs the Infantry front) in the pile
    R("stat", stat="A", cls="ILM", val=0.15, skill="Karol3a"),
    R("stat", stat="D", cls="ILM", val=0.10, skill="Karol3b")])
F.CAPTAINS["KarolCat"] = dict(cls="L", gen=12, widget={"rally": ("A", 0.15)}, rows=[
    R("dt", cls="ILM", val=0.20, skill="Karol1"),
    R("tamp", tcls="I", val=0.25, skill="Karol2"),            # catalog reading: enemy Infantry takes +25 (own factor)
    R("tamp", tcls="L", val=0.30, skill="Karol2"),            # enemy Lancers take +30
    R("stat", stat="A", cls="ILM", val=0.15, skill="Karol3a"),
    R("stat", stat="D", cls="ILM", val=0.10, skill="Karol3b")])
F.CAPTAINS["Flora"] = dict(cls="L", gen=13, widget={"garrison": ("H", 0.15)}, rows=[
    R("amp", val=0.25, skill="Flora1"),                       # target curse, face EV (Mia's MEASURED form, ADOPTED)
    R("dt", cls="I", val=0.25, skill="Flora2a"),
    R("dd", cls="L", val=0.25, needs="L", skill="Flora2b"),
    R("tamp", tcls="I", val=0.30, duty=0.5, skill="Flora3a"),
    R("foedd", cls="M", val=0.30, duty=0.5, skill="Flora3b")])

TIED = {"Ursar3", "Ursar3r", "Dominic2", "Dominic2r", "Estrella3b", "Flora2b"}
FOUR = [("Ligeia", F.G_LIG), ("Nora", "Nora (I+M DT-15, DD+15)"), ("Elif", "en-Atk-25 Elif/Ursar"), ("Jessie", F.G_JES)]
G191 = dict(role="garrison", captains=["Seigel", "Estrella", "Aisling"],
            joiners=[("Nora", "Nora (I+M DT-15, DD+15)"), ("Nora", "Nora (I+M DT-15, DD+15)"),
                     ("Gatot", "Inf Def+30 Gisela/Gatot"), ("Elif", "en-Atk-25 Elif/Ursar")])
R191a = dict(role="rally", captains=["Seigel", "Ursar", "Viveca"],
             joiners=[("Mia", F.G_MIA), ("Jessie", F.G_JES), ("Hendrik", F.G_LIG), ("Jessie", F.G_JES)])
R191b = dict(role="rally", captains=["Hank", "Ursar", "Viveca"],
             joiners=[("Mia", F.G_MIA), ("Jessie", F.G_JES), ("Jessie", F.G_JES), ("Hendrik", F.G_LIG)])
CANDS = ["KarolPile", "KarolCat", "Dominic", "Ursar", "Estrella", "Flora"]
SHARES = ["58-0-42", "55-5-40", "53-10-37", "50-15-35", "45-20-35"]


def one(args):
    cand, role, own, enemy_key, es, scope, tied_on, joiners_on = args
    F.PROC = True
    F.AMP_FORM = "product"
    F.set_dominic(0.6)
    F.AMBUSH_NO_MM = "rearmost"
    caps = ["Seigel", cand, "Aisling"]
    own_rows = F.side_rows(caps, FOUR if joiners_on else [])
    if not tied_on:
        own_rows = [r for r in own_rows if r.get("skill") not in TIED]
    en = {"G191": G191, "R191a": R191a, "R191b": R191b}[enemy_key]
    en_rows = F.side_rows(en["captains"], en["joiners"])
    osh, esh = F.shape(own), F.shape(es)
    rd = {"cut": "divisor", "dd": "X1"}
    Mo = F.mults(own_rows, en_rows, osh, esh, role, caps, rd)
    Me = F.mults(en_rows, own_rows, esh, osh, en["role"], en["captains"], rd)
    return args, math.log(F.breakeven(osh, esh, Mo, Me, scope))


def jobs():
    out = []
    for cand, own, tied_on in itertools.product(CANDS, SHARES, (True, False)):
        for es, sc in itertools.product(("70-5-25", "55-10-35"), ("stack", "side")):
            out.append((cand, "rally", own, "G191", es, sc, tied_on, True))
        for ek, sc in itertools.product(("R191a", "R191b"), ("stack", "side")):
            out.append((cand, "garrison", own, ek, "50-10-40", sc, tied_on, True))
    for cand in CANDS:      # captains only, at the observed 55-5-40
        for es, sc in itertools.product(("70-5-25", "55-10-35"), ("stack", "side")):
            out.append((cand, "rally", "55-5-40", "G191", es, sc, True, False))
        for ek, sc in itertools.product(("R191a", "R191b"), ("stack", "side")):
            out.append((cand, "garrison", "55-5-40", ek, "50-10-40", sc, True, False))
    return out


if __name__ == "__main__":
    J = jobs()
    with ProcessPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(one, J, chunksize=2))
    store = [dict(args=list(a), lnB=v) for a, v in res]
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(store, open(os.path.join(here, "slot_model_results.json"), "w"), indent=1)
    # robust = worst case over enemy variants; report per (cand, role, share, tied, joiners)
    from collections import defaultdict
    g = defaultdict(list)
    for a, v in res:
        cand, role, own, ek, es, sc, tied_on, jon = a
        g[(role, own, tied_on, jon, cand)].append(v)
    for role in ("rally", "garrison"):
        for jon in (True, False):
            for tied_on in (True, False):
                for own in SHARES:
                    keys = [(role, own, tied_on, jon, c) for c in CANDS]
                    if not all(k in g for k in keys):
                        continue
                    rob = {c: min(g[(role, own, tied_on, jon, c)]) for c in CANDS}
                    ref = rob["KarolPile"]
                    print(f"{role:8s} four={jon!s:5s} tied_rows={'on ' if tied_on else 'off'} {own:9s} " +
                          "  ".join(f"{c}:{(math.exp(rob[c] - ref) - 1) * 100:+5.1f}%" for c in CANDS) +
                          f"   (KarolPile B={math.exp(ref):.3f})")
