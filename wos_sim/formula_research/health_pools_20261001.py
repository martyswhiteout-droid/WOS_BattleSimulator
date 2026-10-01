"""Health ladder of 2026-10-01 (H01-H09, plus H10-H11 of 2026-10-02): how a Health SKILL, a Health WIDGET and a
Health buff ITEM combine.

Data: wos_sim/data/experiments/Health_Eleanora_Patrick_2026-10-01 (eleven Type-1 reports; attacker MatiSparks
1 x FC2 T10 Infantry + Gatot 3/2/2, constant; defender MatiLife 1 x T9 Infantry + Eleonora 4/4/4, sometimes Patrick).
Observable: the attacker's Gatot Skill 2 count = turns until the defender dies.  Everything on the attacker's side
and the defender's Attack / Defense are identical in H01-H09, so turns are proportional to the defender's
effective Health.

Read from each report: the defender's displayed Infantry Health panel, the widget and item Health entries of the
special-bonus popup, and the Health skills in play (Eleonora Scorching Sun L4 = +20% always; Patrick Super
Nutrients L1 = +5%, L2 = +10% when deployed).

Candidate laws for the effective Health (S = 1 + standard pool, reconstructed from the panel; w, i = widget, item;
e, p = Eleonora's and Patrick's skill):
  three_layers        S * (1 + w + i) * (1 + e + p)        widget + item add; skills add; the layers multiply
  skills_multiply     S * (1 + w + i) * (1 + e) * (1 + p)  each skill its own multiplier
  patrick_in_special  S * (1 + w + i + p) * (1 + e)        the second skill joins the widget / item pile
  all_in_special      S * (1 + w + i + e + p)              every skill joins the widget / item pile
  skills_in_standard  (S + e + p) * (1 + w + i)            skills join the big additive pile
Each law has ONE free constant (turns per unit of effective Health), fitted by least squares; nothing else is fitted.

H10 / H11 (2026-10-02) repeat the test with NO Eleonora in the march: Patrick alone (S1 level 2 = +10%) against no
hero, both with the +20% item.  They are not in the fit (a different Defense panel and no Eleonora kit); they test
the one prediction the ladder left weakest: Patrick alone must be worth exactly x1.10.

Usage: py -m wos_sim.formula_research.health_pools_20261001
"""
from __future__ import annotations

import glob
import json
import os

FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "data", "experiments", "Health_Eleanora_Patrick_2026-10-01")


def load():
    rows = []
    for path in sorted(glob.glob(os.path.join(FOLDER, "H[0-9][0-9]_*.json"))):
        d = json.load(open(path, encoding="utf-8"))
        de = d["defender"]
        panel = de["stats_pct"]["Infantry"]["Health"] / 100.0
        w = sum(s["value"] for s in de.get("specials", []) if s.get("stat") == "Health" and s.get("source") == "widget") / 100.0
        i = sum(s["value"] for s in de.get("specials", []) if s.get("stat") == "Health" and s.get("source") != "widget") / 100.0
        e = p = 0.0
        for sk in de.get("hero_skills", []):
            if sk["hero"] == "Eleonora" and sk["slot"] == "Skill 1":
                e = 0.05 * sk["level"]
            if sk["hero"] == "Patrick" and sk["slot"] == "Skill 1":
                p = 0.05 * sk["level"]
        rows.append({"id": os.path.basename(path)[:3], "turns": d["turn_inference"]["turns"], "panel": panel,
                     "w": w, "i": i, "e": e, "p": p, "S": (1.0 + panel) / (1.0 + w + i),
                     "att": d["attacker"]["stats_pct"]["Infantry"], "def": de["stats_pct"]["Infantry"]})
    return rows


LAWS = {
    "three_layers": lambda r: r["S"] * (1 + r["w"] + r["i"]) * (1 + r["e"] + r["p"]),
    "skills_multiply": lambda r: r["S"] * (1 + r["w"] + r["i"]) * (1 + r["e"]) * (1 + r["p"]),
    "patrick_in_special": lambda r: r["S"] * (1 + r["w"] + r["i"] + r["p"]) * (1 + r["e"]),
    "all_in_special": lambda r: r["S"] * (1 + r["w"] + r["i"] + r["e"] + r["p"]),
    "skills_in_standard": lambda r: (r["S"] + r["e"] + r["p"]) * (1 + r["w"] + r["i"]),
}


def fit(rows, law):
    x = [law(r) for r in rows]
    c = sum(a * r["turns"] for a, r in zip(x, rows)) / sum(a * a for a in x)
    pred = [c * a for a in x]
    res = [pr - r["turns"] for pr, r in zip(pred, rows)]
    return c, pred, res


def solo_check(solo, rows):
    """H11 -> H10: Patrick alone, no Eleonora.  Counts are whole turns, so the true ratio lies in an interval."""
    h10, h11 = solo["H10"], solo["H11"]
    obs = h10["turns"] / h11["turns"]
    lo, hi = (h10["turns"] - 1) / h11["turns"], h10["turns"] / (h11["turns"] - 1)
    sp = 1 + h11["w"] + h11["i"]
    print()
    print("4. Patrick with NO Eleonora (H11 -> H10; same panel, item +%.0f%%, Patrick +%.0f%%)" % (100 * h11["i"], 100 * h10["p"]))
    print("   observed %d -> %d turns = x%.4f; a count is a whole number of turns, so the true ratio lies in (%.4f, %.4f)"
          % (h11["turns"], h10["turns"], obs, lo, hi))
    verdicts = {}
    for name, val in (("three layers: Patrick alone in the skill pile", 1 + h10["p"]),
                      ("Patrick inside the widget + item pile", (sp + h10["p"]) / sp),
                      ("Patrick at level 1 (+5%)", 1.05)):
        inside = lo < val < hi
        verdicts[name] = inside
        print("   %-48s x%.4f -> %5.1f turns  %s" % (name, val, h11["turns"] * val, "inside" if inside else "OUTSIDE"))
    ref = [r for r in rows if r["id"] == "H07"][0]
    dh_ref = (1 + ref["def"]["Defense"] / 100) * (1 + ref["panel"]) * (1 + ref["e"])
    dh_11 = (1 + h11["def"]["Defense"] / 100) * (1 + h11["panel"])
    naive = ref["turns"] * dh_11 / dh_ref
    print()
    print("5. side check, not a measurement: scaling H07 (%d turns) to H11 by Defense x Health alone gives %.1f turns;"
          % (ref["turns"], naive))
    print("   observed %d, so Eleonora's two damage-taken skills (S2 -8%% always, S3 -20%% on 2 turns in 5) were worth x%.3f."
          % (h11["turns"], naive / h11["turns"]))
    div_pool = 5 / (3 / 1.08 + 2 / 1.28)
    div_each = 5 / (3 / 1.08 + 2 / (1.08 * 1.20))
    literal = 5 / (3 * 0.92 + 2 * 0.92 * 0.80)
    print("   divide rule, cuts added in one divisor x%.3f | divide rule, one divisor each x%.3f | literal x%.3f"
          % (div_pool, div_each, literal))
    print("   (this leans on the Defense law holding over a fourfold change in Defense: a consistency check only)")
    return verdicts


def main():
    every = load()
    rows = [r for r in every if r["e"] > 0]          # the nine ladder battles (Eleonora deployed)
    solo = {r["id"]: r for r in every if r["e"] == 0}  # H10 / H11: no Eleonora
    a0, d0 = rows[0]["att"], rows[0]["def"]
    same_att = all(r["att"] == a0 for r in every)
    same_def_ad = all((r["def"]["Attack"], r["def"]["Defense"]) == (d0["Attack"], d0["Defense"]) for r in rows)
    print("validity: attacker panel identical in all %d: %s; defender Attack / Defense identical in H01-H09: %s"
          % (len(every), same_att, same_def_ad))
    print()
    print("1. the PANEL: standard pile S = (1 + Health panel) / (1 + widget + item)")
    print("%-4s %6s %7s %6s %6s %8s %7s %7s" % ("", "turns", "panel%", "widget", "item", "S", "Eleon.", "Patrick"))
    for r in every:
        print("%-4s %6d %7.1f %6.0f%% %5.0f%% %8.4f %6.0f%% %6.0f%%" % (
            r["id"], r["turns"], 100 * r["panel"], 100 * r["w"], 100 * r["i"], r["S"], 100 * r["e"], 100 * r["p"]))
    print("   With Eleonora S takes three values (2.426, 2.746, 3.066): her exclusive gear's own Health is +32.0 points")
    print("   per gear level (levels 1, 2, 3; the same +32.0 shows on Infantry Lethality, which has no widget or item).")
    print("   Without her (H10, H11) S = 2.106: one more step of 32.0 points lower.  Inside each group the panel follows")
    print("   S * (1 + widget + item) to the displayed digit, so widget and item ADD in one pile.")
    print()
    print("2. turns against each candidate law, H01-H09 (one fitted constant each)")
    print("%-20s %9s  %s   %s" % ("law", "constant", "residual in turns, H01..H09 (predicted - observed)", "worst"))
    out = {}
    for name, law in LAWS.items():
        c, pred, res = fit(rows, law)
        out[name] = (c, pred, res)
        print("%-20s %9.3f  %s   %5.1f" % (name, c, " ".join("%+6.1f" % x for x in res), max(abs(x) for x in res)))
    print()
    print("3. the Patrick steps on their own (same panel, same widget and item; only Patrick changes)")
    byid = {r["id"]: r for r in rows}
    for a, b in (("H03", "H04"), ("H05", "H06"), ("H07", "H08"), ("H07", "H09"), ("H08", "H09")):
        ra, rb = byid[a], byid[b]
        obs = rb["turns"] / ra["turns"]
        sp = 1 + ra["w"] + ra["i"]
        add_sk = (1 + rb["e"] + rb["p"]) / (1 + ra["e"] + ra["p"])
        mult = (1 + rb["p"]) / (1 + ra["p"])
        add_sp = (sp + rb["p"]) / (sp + ra["p"])
        print("   %s -> %s  Patrick %2.0f%% -> %2.0f%%: observed x%.4f | adds to Eleonora's skill x%.4f (%6.1f turns) | "
              "own multiplier x%.4f (%6.1f) | adds to widget+item x%.4f (%6.1f) | observed %d" % (
                  a, b, 100 * ra["p"], 100 * rb["p"], obs, add_sk, ra["turns"] * add_sk, mult, ra["turns"] * mult,
                  add_sp, ra["turns"] * add_sp, rb["turns"]))
    print()
    print("   the pile Patrick's skill adds into has size 1 + x with x = step / (observed ratio - 1) - 1:")
    for a, b in (("H03", "H04"), ("H05", "H06"), ("H07", "H08"), ("H07", "H09")):
        ra, rb = byid[a], byid[b]
        lo = (rb["p"] - ra["p"]) / ((rb["turns"] + 0.5) / (ra["turns"] - 0.5) - 1) - 1
        hi = (rb["p"] - ra["p"]) / ((rb["turns"] - 0.5) / (ra["turns"] + 0.5) - 1) - 1
        mid = (rb["p"] - ra["p"]) / (rb["turns"] / ra["turns"] - 1) - 1
        print("   %s -> %s: x = %.3f  (%.3f to %.3f allowing half a turn on each count)   Eleonora's skill = 0.200, "
              "widget + item = %.2f" % (a, b, mid, lo, hi, ra["w"] + ra["i"]))
    best = min(out, key=lambda k: max(abs(x) for x in out[k][2]))
    if "H10" in solo and "H11" in solo:
        solo_check(solo, rows)
    print()
    print("VERDICT: '%s' reproduces all nine ladder counts within %.1f turns; every other law misses at least one count "
          "by %.1f turns or more." % (best, max(abs(x) for x in out[best][2]),
                                       min(max(abs(x) for x in v[2]) for k, v in out.items() if k != best)))


if __name__ == "__main__":
    main()
