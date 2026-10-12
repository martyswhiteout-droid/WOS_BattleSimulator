"""DIAGNOSTIC arithmetic: per candidate, at 0 percent Lancers (Lancer-tied and Lancer-only rows dropped), the product of
its rows on (O) our Marksmen's damage into the enemy Infantry front, (TI) our Infantry's toughness against enemy
Marksman normal hits, (TM) our Marksmen's toughness against enemy Marksman hits.  Rules of record only; time-averaged
duty for cadenced rows (ASSUMED equal base damage per turn)."""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("ra", "row_arith.py")
src = open("row_arith.py").read().split("for four in")[0]
ns = {}; exec(src, ns)
base, add, cut, SP_R, SP_G, fl = ns["base"], ns["add"], ns["cut"], ns["SP_RALLY"], ns["SP_GARR"], ns["flora_s3_mm_cut"]
for four in (False, True):
    b = base(four)
    for role in ("rally", "garrison"):
        res = {}
        # Karol, lab pile reading of S2 / catalog reading
        for nm, s2 in (("Karol (S2 pile)", add(b["dd_IM"], 0.25)), ("Karol (S2 own factor)", 1.25)):
            O = s2 * add(b["atk"], 0.15) * (add(SP_R, 0.15) if role == "rally" else 1)
            TI = cut(b["dt_I_n"], 0.20) * add(b["deff"], 0.10)
            TM = cut(b["dt_M"], 0.20) * add(b["deff"], 0.10)
            res[nm] = (O, TI, TM)
        O = cut(b["edef"], 0.25) * add(b["atk"], 0.15) * (add(SP_G, 0.15) if role == "garrison" else 1)
        res["Estrella"] = (O, cut(b["dt_I_n"], 0.25) * add(b["deff"], 0.10), add(b["deff"], 0.10))
        O = add(b["leth"], 0.30) * (0.5 * cut(b["edef"], 0.30) + 0.5) * (add(SP_R, 0.15) if role == "rally" else 1)
        res["Ursar"] = (O, cut(b["eatk_LM"], 0.25), cut(b["eatk_LM"], 0.25))
        O = add(b["dd_IM"], 0.35) * (add(SP_R, 0.15) if role == "rally" else 1)
        res["Dominic"] = (O, cut(b["dt_I_n"], 0.15), cut(b["dt_M"], 0.15))
        hp = add(SP_R, 0.15) if role == "garrison" else 1
        res["Flora"] = (1.25 * 1.15, cut(b["dt_I_n"], 0.25) * hp * fl(), hp * fl())
        print(f"== {role}, {'with the 182 four' if four else 'captains only'}")
        for k, (O, TI, TM) in res.items():
            print(f"  {k:24s} O {O:.3f}  TI {TI:.3f}  TM {TM:.3f}  O*TI {O*TI:.3f}  O*TM {O*TM:.3f}")
