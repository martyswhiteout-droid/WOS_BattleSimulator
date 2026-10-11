"""enemy_karol_20261011: why the SvS enemy's Seigel / Karol / Aisling line at 55-5-40 with Ligeia, Nora, Elif and Jessie (or
Bradley) beat the owner's Gen-16 / Gen-15 sets on both roles.  MODEL-BASED (fmodel docstring), divisor reading only (the
signed reading is retired), procs on, one target-damage-taken factor per hero, all flags level 5.

Karol (Gen 12 Lancer, a META hero: no row tied to his own class):
  S1 all troops' damage taken -20 % (own damage-taken pile, a divisor)        MEASURED kind (Ahmose ladder)
  S2 all troops' Damage Dealt +25 % to Infantry (+30 % to Lancers): the hits land on the enemy's front line, so the
     Infantry part is taken as a damage-dealt pile row on every hit (ADOPTED, front-to-back targeting; the Lancer part
     is dropped: Lancers sit behind the wall), sensitivity: the same +25 % as a separate factor ('tamp' on Infantry targets)
  S3 all troops' Attack +15 %, Defense +10 % (stat piles)                       ADOPTED by wording
  widget: Rally Attack +15 % (kits.md)
  stat block: generation 12, extrapolated from the wiki ladder (16: 21.317 / 5.325, 15: 19.6156 / 4.9, 14: 17.9143 / 4.475,
     13: 16.2129 / 4.05: -1.7013 per generation on Attack = Defense, -0.425 on Lethality = Health) -> 12: 14.5116 / 3.625
     (ASSUMED). It lands on the Lancers only (5 % of a 55-5-40 army).
Bradley S1: Attack +25 % for all troops (the model's Attack flag group).
Usage: py enemy_karol_20261011.py   (env FWORKERS / FCACHE as common.py)"""
import json
import math
import os

os.environ.setdefault("FCACHE", "cache_enemy_karol_20261011.pkl")
import common as C
import fmodel as F
import greedy as G

# --- the lab-driven flags of update_20261010.py (same keys, same encodings)
W_L5 = "Wayne L5 extra attack (own x1.25 normal-only, lab-based)"
M_L5 = "Mia L5 target curse (EV x1.25 all damage, lab-based)"
F.J[W_L5] = dict(heroes=["Wayne"], rows=[F.R("ddn", cls="ILM", val=0.25)], tier="primary", cat="off", family="Wayne")
F.J[M_L5] = dict(heroes=["Mia", "Flora"], rows=[F.R("amp", val=0.25)], tier="primary", cat="off", family="Mia")
G_GWEN = "Gwen target +25 (all-enemy, OPEN)"
F.J[G_GWEN]["tier"] = "primary"
G_LIG, G_HANK, G_JES, G_GIS = F.G_LIG, F.G_HANK, F.G_JES, "Inf Def+30 Gisela/Gatot"
G_NORA, G_ELIF, G_ATK = "Nora (I+M DT-15, DD+15)", "en-Atk-25 Elif/Ursar", "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca"

# --- Karol as a captain
F.GEN[12] = (14.5116, 3.625)
F.GEN[1216] = (21.317, 5.325)      # "Karol with a Gen-16 block": the decomposition's stat-only swap
KAROL_ROWS = [F.R("dt", cls="ILM", val=0.20, skill="Karol1"),
              F.R("dd", cls="ILM", val=0.25, skill="Karol2"),
              F.R("stat", stat="A", cls="ILM", val=0.15, skill="Karol3a"),
              F.R("stat", stat="D", cls="ILM", val=0.10, skill="Karol3b")]
F.CAPTAINS["Karol"] = dict(cls="L", gen=12, widget={"rally": ("A", 0.15)}, rows=KAROL_ROWS)
F.CAPTAINS["Karol16"] = dict(cls="L", gen=1216, widget={"rally": ("A", 0.15)}, rows=KAROL_ROWS)
F.CAPTAINS["KarolTamp"] = dict(cls="L", gen=12, widget={"rally": ("A", 0.15)}, rows=[
    F.R("dt", cls="ILM", val=0.20, skill="Karol1"), F.R("tamp", tcls="I", cls="ILM", val=0.25, skill="Karol2"),
    F.R("stat", stat="A", cls="ILM", val=0.15, skill="Karol3a"), F.R("stat", stat="D", cls="ILM", val=0.10, skill="Karol3b")])
F.CAPTAINS["KarolNoWidget"] = dict(cls="L", gen=12, widget={}, rows=KAROL_ROWS)

ENEMY_FOUR = [("Ligeia", G_LIG), ("Nora", G_NORA), ("Elif", G_ELIF), ("Jessie", G_JES)]
ENEMY_FOUR_B = [("Ligeia", G_LIG), ("Nora", G_NORA), ("Elif", G_ELIF), ("Bradley", G_ATK)]
OWNER_FOUR = [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_LIG), ("Hank", G_HANK)]
OWNER_S3_FOUR = [("Hank", G_HANK), ("Gwen", G_GWEN), ("Gisela", G_GIS), ("Mia", M_L5)]

# enemy lines (what the OWNER's sets fight)
F.ENEMY_LINES["G_K"] = dict(role="garrison", captains=["Seigel", "Karol", "Aisling"], joiners=ENEMY_FOUR)
F.ENEMY_LINES["G_KB"] = dict(role="garrison", captains=["Seigel", "Karol", "Aisling"], joiners=ENEMY_FOUR_B)
F.ENEMY_LINES["G_S3new"] = dict(role="garrison", captains=["Seigel", "Estrella", "Aisling"], joiners=OWNER_S3_FOUR)
F.ENEMY_LINES["R_S1new"] = dict(role="rally", captains=["Seigel", "Ursar", "Viveca"], joiners=OWNER_FOUR)
F.ENEMY_LINES["R_S2new"] = dict(role="rally", captains=["Seigel", "Dominic", "Viveca"], joiners=OWNER_FOUR)
F.ENEMY_LINES["R_K"] = dict(role="rally", captains=["Seigel", "Karol", "Aisling"], joiners=ENEMY_FOUR)

# sets (what is being evaluated)
for key, caps, role in (("EK", ["Seigel", "Karol", "Aisling"], "rally"), ("EK16", ["Seigel", "Karol16", "Aisling"], "rally"),
                        ("EKT", ["Seigel", "KarolTamp", "Aisling"], "rally"), ("EKW", ["Seigel", "KarolNoWidget", "Aisling"], "rally"),
                        ("EU", ["Seigel", "Ursar", "Aisling"], "rally"), ("ED", ["Seigel", "Dominic", "Aisling"], "rally"),
                        ("EKg", ["Seigel", "Karol", "Aisling"], "garrison"), ("S3g", ["Seigel", "Estrella", "Aisling"], "garrison")):
    C.SETS[key] = dict(name=key, role=role, captains=caps, fixed=[])

CFG = (("ampform", "product"), ("dominic", 0.6), ("proc", True))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results_enemy_karol_20261011.json")


def vs_rally(own_shape, line="G_S3new"):
    return [(own_shape, line, es, sc, None) for es in C.GAR_SHAPES for sc in C.SCOPES]


def vs_garrison(own_shape, line_shapes):
    return [(own_shape, line, es, sc, None) for line, es in line_shapes for sc in C.SCOPES]


def pct(x):
    return (math.exp(x) - 1) * 100


def main():
    ev = C.Evaluator(workers=int(os.environ.get("FWORKERS", "8")))
    out = {}

    def run(label, setkey, joiners, vs):
        reqs = [(setkey, tuple(joiners), v, CFG) for v in vs]
        ev.run(reqs)
        vals = ev.vals(setkey, joiners, vs, CFG)
        per = {C.vlabel(v): vals[v]["divisor"] for v in vs}
        rob = min(per.values())
        out[label] = dict(robust=rob, per=per)
        print(f"{label:70s} robust ln B {rob:+.3f}  (B = {math.exp(rob):.2f})", flush=True)
        return rob

    print("== A. RALLIES against the owner's S3 garrison (Seigel / Estrella / Aisling + Hank, Gwen, Gisela, Mia), ln B = break-even garrison size")
    a_k = run("enemy: Seigel/Karol/Aisling 55-5-40 + Ligeia, Nora, Elif, Jessie", "EK", ENEMY_FOUR, vs_rally("55-5-40"))
    run("enemy with Bradley for Jessie", "EK", ENEMY_FOUR_B, vs_rally("55-5-40"))
    a_s1 = run("owner S1: Seigel/Ursar/Viveca 5-1-4 + Gwen, Mia, Hendrik, Hank", "S1", OWNER_FOUR, vs_rally("5-1-4"))
    a_s2 = run("owner S2: Seigel/Dominic/Viveca 5-1-4 + Gwen, Mia, Hendrik, Hank", "S2", OWNER_FOUR, vs_rally("5-1-4"))
    print("\n== A2. Decomposition of the enemy rally (one change at a time, ln B delta against the enemy line)")
    for label, setkey, joiners, shape in (
            ("Karol's block raised to Gen 16 (skills unchanged)", "EK16", ENEMY_FOUR, "55-5-40"),
            ("Karol S2 as a separate factor on Infantry targets (sensitivity)", "EKT", ENEMY_FOUR, "55-5-40"),
            ("Karol without his rally widget", "EKW", ENEMY_FOUR, "55-5-40"),
            ("Ursar (Gen 16) in Karol's slot, same four, same shape", "EU", ENEMY_FOUR, "55-5-40"),
            ("Dominic (Gen 14) in Karol's slot, same four, same shape", "ED", ENEMY_FOUR, "55-5-40"),
            ("enemy line at 5-1-4 instead of 55-5-40", "EK", ENEMY_FOUR, "5-1-4"),
            ("enemy line at 6-0-4 (no Lancers at all)", "EK", ENEMY_FOUR, "6-0-4"),
            ("enemy captains with the OWNER's four (Gwen, Mia, Hendrik, Hank)", "EK", OWNER_FOUR, "55-5-40"),
            ("enemy captains, no joiners", "EK", [], "55-5-40"),
            ("owner S1 captains, no joiners", "S1", [], "5-1-4"),
            ("owner S1 captains with the ENEMY's four", "S1", ENEMY_FOUR, "5-1-4")):
        r = run(label, setkey, joiners, vs_rally(shape))
        print(f"      delta vs the enemy line {r - a_k:+.3f} ln B = {pct(r - a_k):+.1f} %")
    print(f"\n   enemy rally against owner S1 rally: {a_k - a_s1:+.3f} ln B ({pct(a_k - a_s1):+.1f} %); against S2: {a_k - a_s2:+.3f} ({pct(a_k - a_s2):+.1f} %)")

    print("\n== B. The owner's rallies against the ENEMY garrison (same trio and four at 55-5-40, garrison widgets on) vs against his own S3 garrison")
    b1 = run("owner S1 + four vs enemy garrison", "S1", OWNER_FOUR, vs_garrison("5-1-4", [("G_K", "55-5-40")]))
    b1o = run("owner S1 + four vs owner S3 garrison (reference)", "S1", OWNER_FOUR, vs_garrison("5-1-4", [("G_S3new", "5-1-4")]))
    b2 = run("owner S2 + four vs enemy garrison", "S2", OWNER_FOUR, vs_garrison("5-1-4", [("G_K", "55-5-40")]))
    b2o = run("owner S2 + four vs owner S3 garrison (reference)", "S2", OWNER_FOUR, vs_garrison("5-1-4", [("G_S3new", "5-1-4")]))
    print(f"   the enemy garrison is harder than the owner's S3 by {b1o - b1:+.3f} ln B for S1 ({pct(b1o - b1):+.1f} %), {b2o - b2:+.3f} for S2 ({pct(b2o - b2):+.1f} %)")

    print("\n== C. Garrison duty head to head: enemy trio at 55-5-40 vs owner S3 trio at 5-1-4, both with their fours, against the owner's S1 and S2 rallies")
    g_k = run("enemy garrison (Seigel/Karol/Aisling + their four)", "EKg", ENEMY_FOUR,
              vs_garrison("55-5-40", [("R_S1new", "5-1-4"), ("R_S2new", "5-1-4")]))
    g_o = run("owner S3 garrison (Seigel/Estrella/Aisling + Hank, Gwen, Gisela, Mia)", "S3g", OWNER_S3_FOUR,
              vs_garrison("5-1-4", [("R_S1new", "5-1-4"), ("R_S2new", "5-1-4")]))
    print(f"   enemy garrison minus owner garrison: {g_k - g_o:+.3f} ln B ({pct(g_k - g_o):+.1f} %)")
    ev.close()
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
