"""sonya_readings_20261010: Sonya S1 ("increasing Damage by 20 %") under her lab readings, as single flags per set.
Reading C (2026-10-10, the decider battles + the specials popup): Sonya adds into the captain's CHARM Lethality sub-pile; beside
Mr Garvey's charms she delivered x1.12 (L5) on the clock, so reading C is run as an own x1.12 on all damage (the model has no
charm sub-pile; the owner's own captains carry their own charm levels, unknown here).
MODEL-BASED (fmodel docstring); same cfg and variants as update_20261010.py (shares its cache).

Reading A (M01, Sonya L4 alone: burst 1.153 = (1.04 + 0.16) / 1.04): the damage-dealt pile, 20 points, diluted by the
captains' damage-dealt rows exactly like Jessie -> the existing flag "DD+20 Sonya/Dominic/Aisling".
Reading B (G06, Sonya L5 beside Hendrik: burst 1.142 = (1.34 + 0.20) / 1.34, clock 1.19): the captain's EXTRA-DAMAGE pile
(Aisling S2 / S3 kill-dash rows), the lab engine's current encoding (3791ac4). Beside captains with no such rows (S1,
S2, S4: Ursar S3's Lancer burst is the only member, on 10 % of the troops) that is a full x1.20 on all damage; the model
has no extra-damage pile, so reading B is run as an own x1.20 factor on everything ("amp" 0.20). In S3 (Aisling's S2 +30
and S3 +32 on the Marksmen) reading B is diluted on the Marksman bursts (G06 measured 1.142 on the burst, 1.19 on the
clock), so the S3 number of reading B is an UPPER bound."""
import json
import os

os.environ.setdefault("FCACHE", "cache_update_20261010b.pkl")
import common as C
import fmodel as F
import greedy as G

W_L5 = "Wayne L5 extra attack (own x1.25 normal-only, lab-based)"
M_L5 = "Mia L5 target curse (EV x1.25 all damage, lab-based)"
S_B = "Sonya reading B: own x1.20 on all damage (extra-damage pile, G06)"
F.J[W_L5] = dict(heroes=["Wayne"], rows=[F.R("ddn", cls="ILM", val=0.25)], tier="primary", cat="off", family="Wayne")
F.J[M_L5] = dict(heroes=["Mia", "Flora"], rows=[F.R("amp", val=0.25)], tier="primary", cat="off", family="Mia")
F.J[S_B] = dict(heroes=["Sonya"], rows=[F.R("amp", val=0.20)], tier="primary", cat="off", family="Sonya")
S_C = "Sonya reading C: measured x1.12 beside a charmed captain (charm sub-pile, 2026-10-10)"
F.J[S_C] = dict(heroes=["Sonya"], rows=[F.R("amp", val=0.12)], tier="primary", cat="off", family="Sonya")
F.J["DD+20 Sonya/Dominic/Aisling"]["family"] = "Sonya"
C.SETS["S4"]["fixed"] = [("Mia", M_L5)]
CFG = (("ampform", "product"), ("dominic", 0.6), ("proc", True))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results_sonya_readings_20261010.json")


def main():
    ev = C.Evaluator(workers=int(os.environ.get("FWORKERS", "8")))
    out = {}
    for setkey in ("S1", "S2", "S3", "S4"):
        vs = C.variants("S4", "5-1-4") if setkey == "S4" else C.variants(setkey)
        s = G.singles(ev, setkey, CFG, vs, ["DD+20 Sonya/Dominic/Aisling", S_B, S_C])
        out[setkey] = {g: {k: v for k, v in r.items() if not k.startswith("per_")} for g, r in s.items()}
        for g, r in s.items():
            print(f"{setkey} {g[:62]:62s} robust div {r['robust_divisor']:+.4f} signed {r['robust_signed']:+.4f}", flush=True)
    ev.close()
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
