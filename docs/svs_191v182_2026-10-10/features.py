"""features: a descriptive table of the 25 SvS reports (no fitting, no regression): who won, by how much, and the measured
quantities each side brought.  Every number is read from the canonical reports; the two derived indices are the
measured product law (Attack x Lethality over Defense x Health, exponent 1 each), nothing fitted.

  panel edge  = [ (1+A)(1+L) of the attacker's Marksmen / (1+D)(1+H) of the defender's Infantry ]
              / [ (1+A)(1+L) of the defender's Marksmen / (1+D)(1+H) of the attacker's Infantry ]
                (> 1: the attacker's dealers out-hit the defender's front by more than the reverse)
  turns       = 3 x the Aisling Skill-2 count where an Aisling fought (she fires every third turn), else blank
  Starfire    = the side's Starfire level (+0.5 % Marksman damage per level, stacking every 5 turns)
Usage: py docs/svs_191v182_2026-10-10/features.py"""
import csv
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine_replay as E  # noqa: E402

DATA = E.DATA


def main():
    battles = {b["id"]: b for b in E.build()}
    skills = {}
    for r in E._csv("SKILLS.csv"):
        skills.setdefault((r["report_id"], r["side"]), {})[f"{r['hero']}{r['slot'][-1]}"] = (r["triggers"], r["kills"])
    specials = {}
    for r in E._csv("SPECIAL_BONUSES.csv"):
        specials.setdefault((r["report_id"], r["side"]), []).append((r["label"], r.get("value")))
    tot = {(r["report_id"], r["side"]): r for r in E._csv("SIDE_TOTALS.csv")}
    rows = []
    for bid, b in sorted(battles.items()):
        a, d = b["att"], b["def"]

        def off(s, c):
            p = s["panel"]
            return (1 + p[f"{c}|Attack"]) * (1 + p[f"{c}|Lethality"])

        def tough(s, c):
            p = s["panel"]
            return (1 + p[f"{c}|Defense"]) * (1 + p[f"{c}|Health"])
        edge = (off(a, "Marksman") / tough(d, "Infantry")) / (off(d, "Marksman") / tough(a, "Infantry"))
        sk_a, sk_d = skills.get((bid, "attacker"), {}), skills.get((bid, "defender"), {})
        ais = sk_a.get("Aisling2") or sk_d.get("Aisling2")
        turns = 3 * int(ais[0]) if ais and ais[0] not in ("", None) else None
        ta, td = tot[(bid, "attacker")], tot[(bid, "defender")]

        def pets(side):
            # 2026-10-13: the own pet rows ("Attack Bonus (Pet Skill)" ...) must carry a non-zero value; the first version
            # only checked that the label was present and read "yes" for six rallies whose pets were 0
            vals = [v for l, v in specials.get((bid, side), []) if "Pet Skill" in l and "Bonus" in l]
            if not vals or all(v in (None, "") for v in vals):
                return "unread"
            return "yes" if any(v not in (None, "") and float(v) != 0 for v in vals) else "no"

        def tier(s):
            n = sum(s["formation_counts"].values()) or 1
            return sum(s["quality"][c]["tier"] * s["formation_counts"][c] for c in E.CLASSES) / n

        def t12(s):
            return "/".join(str(s["quality"][c]["t12_stack"]) for c in E.CLASSES)

        def form(s):
            return "-".join(str(round(100 * s["formation"][c])) for c in E.CLASSES)
        rows.append({
            "id": bid, "winner": b["winner"],
            "att": f"{ta['state']} {ta['alliance']} rally", "def": f"{td['state']} {td['alliance']} garrison",
            "att_caps": "/".join(a["lead_heroes"].get(c, "-") for c in E.CLASSES),
            "def_caps": "/".join(d["lead_heroes"].get(c, "-") for c in E.CLASSES),
            "troops": f"{int(ta['troops'])/1e6:.2f}M v {int(td['troops'])/1e6:.2f}M",
            "surv": f"{int(ta['survivors'] or 0)/int(ta['troops'])*100:.0f} v {int(td['survivors'] or 0)/int(td['troops'])*100:.0f}",
            "form": f"{form(a)} v {form(d)}",
            "tier": f"{tier(a):.2f} v {tier(d):.2f}",
            "t12": f"{t12(a)} v {t12(d)}",
            "pets": f"{pets('attacker')} v {pets('defender')}",
            "edge": edge, "turns": turns,
        })
    hdr = ("| Battle | Winner | Attacker | Defender | Captains attacker | Captains defender | Troops | Survivors percent | "
           "Formation | Average tier | T12 levels IW/MP/SF | Pet skills on | Panel edge of attacker | Turns |")
    lines = [hdr, "|" + "---|" * 14]
    for r in rows:
        lines.append(f"| {r['id']} | {r['winner']} | {r['att']} | {r['def']} | {r['att_caps']} | {r['def_caps']} | "
                     f"{r['troops']} | {r['surv']} | {r['form']} | {r['tier']} | {r['t12']} | {r['pets']} | "
                     f"{r['edge']:.2f} | {r['turns'] if r['turns'] else ''} |")
    text = "\n".join(lines)
    io.open(Path(__file__).resolve().parent / "features_table.md", "w", encoding="utf-8").write(text + "\n")
    json.dump(rows, io.open(Path(__file__).resolve().parent / "features.json", "w", encoding="utf-8"), indent=1)
    print(text)


if __name__ == "__main__":
    main()
