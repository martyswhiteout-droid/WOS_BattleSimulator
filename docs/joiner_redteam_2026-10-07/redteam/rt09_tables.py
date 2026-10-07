"""rt09: write ROUND3_TABLES.md body sections from the rt06 / rt07 / rt08 result files (appended to a header)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    p = os.path.join(HERE, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def singles_table(r6, set_name):
    cols = [("stack", "X1", "divisor"), ("stack", "X1", "signed"), ("side", "X1", "divisor"), ("side", "X1", "signed"),
            ("stack", "X2", "divisor"), ("stack", "X2", "signed")]
    by = {(r["scope"], r["dd"]): r for r in r6 if r["set"] == set_name}
    groups = list(next(iter(by.values()))["singles"].keys())
    rows = []
    for g in groups:
        vals = [by[(sc, dd)]["singles"][g][cu]["mean"] for sc, dd, cu in cols]
        hero = by[("stack", "X1")]["singles"][g]["hero"]
        rows.append((min(vals[:4]), g, hero, vals))
    rows.sort(reverse=True)
    out = ["| joiner effect (hero used) | stack div | stack signed | side div | side signed | stack div X2 | stack signed X2 | worst of the four X1 |",
           "|---|---|---|---|---|---|---|---|"]
    for worst, g, hero, vals in rows:
        out.append(f"| {g} ({hero}) | " + " | ".join(f"{v:+.3f}" for v in vals) + f" | **{worst:+.3f}** |")
    return "\n".join(out)


def singles_table_x1(r6, set_name):
    cols = [("stack", "divisor"), ("stack", "signed"), ("side", "divisor"), ("side", "signed")]
    by = {r["scope"]: r for r in r6 if r["set"] == set_name and r["dd"] == "X1"}
    groups = list(next(iter(by.values()))["singles"].keys())
    rows = []
    for g in groups:
        vals = [by[sc]["singles"][g][cu]["mean"] for sc, cu in cols]
        rows.append((min(vals), g, by["stack"]["singles"][g]["hero"], vals))
    rows.sort(reverse=True)
    out = ["| joiner effect (hero used) | stack div | stack signed | side div | side signed | worst |", "|---|---|---|---|---|---|"]
    for worst, g, hero, vals in rows:
        out.append(f"| {g} ({hero}) | " + " | ".join(f"{v:+.3f}" for v in vals) + f" | **{worst:+.3f}** |")
    return "\n".join(out)


def best4_table(r6, set_name, tag=""):
    out = ["| scope | DD pools | objective | best four | gain if divisor | gain if signed |", "|---|---|---|---|---|---|"]
    for r in r6:
        if r["set"] != set_name:
            continue
        for obj, b in r["best4"].items():
            s = b["scores"]
            out.append(f"| {r['scope']} | {r['dd']} | {obj}{tag} | " + ", ".join(h for h, _ in b["joiners"]) +
                       f" | {s['divisor']['mean']:+.3f} | {s['signed']['mean']:+.3f} |")
    return "\n".join(out)


def draft_table(r8, set_name):
    out = ["| scope | DD pools | four | joiners | gain if divisor | gain if signed |", "|---|---|---|---|---|---|"]
    for x in r8:
        if x["set"] != set_name:
            continue
        out.append(f"| {x['scope']} | {x['dd']} | {x['label']} | " + ", ".join(h for h, _ in x["joiners"]) +
                   f" | {x['gain']['divisor']:+.3f} | {x['gain']['signed']:+.3f} |")
    return "\n".join(out)


def shape_table(r7, set_name):
    ens = ("5-1-4", "4-3-3", "3-5-2", "6-4-0")
    out = ["| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust (max-min B) | 5-1-4 worst B | 60-40-0 worst B |",
           "|---|---|---|---|---|---|"]
    for r in r7:
        if r["set"] != set_name:
            continue
        sh = r["shapes"]
        best = " / ".join(max(sh.items(), key=lambda kv: kv[1][e])[0] for e in ens)
        rob = max(sh.items(), key=lambda kv: min(kv[1].values()))
        lab = "captains only" if not r["joiners"] else ", ".join(h for h, _ in r["joiners"])
        out.append(f"| {r['scope']} | {lab} | {best} | {rob[0]} ({min(rob[1].values()):.3f}) | "
                   f"{min(sh['50-10-40'].values()):.3f} | {min(sh['60-40-0'].values()):.3f} |")
    return "\n".join(out)


if __name__ == "__main__":
    r6 = load("rt06_results.json")
    r6d = load("rt06_results_dominic_inert.json")
    r7 = load("rt07_results.json")
    r8 = load("rt08_results.json")
    parts = []
    for s in [r["set"] for r in r6 if r["scope"] == "stack" and r["dd"] == "X1"]:
        parts.append(f"\n## {s}\n\n### Single flags (mean ln B gain over the four enemy shapes; own 5-1-4)\n\n" +
                     singles_table(r6, s))
        parts.append("\n### Best four per reading\n\n" + best4_table(r6, s))
        if r8:
            parts.append("\n### The draft's four against the model's fours\n\n" + draft_table(r8, s))
        if r6d and s.startswith("set2"):
            parts.append("\n### Sensitivity: Dominic S2 inert (the army engine's reading)\n\n" +
                         singles_table(r6d, s) + "\n\n" + best4_table(r6d, s, " (Dominic S2 inert)"))
        r7a = load("rt07a_results.json")
        r7r = load("rt07a_redirect.json")
        r7k = load("rt07a_klaninf.json")
        if r7a:
            parts.append("\n### Formation, captains only (rt07a; divisor, X1; 10 % grid, Infantry >= 20 %; extra-attack ambush)\n\n"
                         + shape_table(r7a, s))
        if r7r:
            parts.append("\nSame, ambush read as a REDIRECT (reading R-g, second):\n\n" + shape_table(r7r, s))
        if r7k:
            parts.append("\nSame, K(Lan->Inf) = 111.29 (the ordinary-edge alternative cell):\n\n" + shape_table(r7k, s))
        r7d = load("rt07a_dominic_inert.json")
        if r7d and s.startswith("set2"):
            parts.append("\nSame, Dominic S2 inert (the army engine's reading):\n\n" + shape_table(r7d, s))
        r7b = load("rt07b_results.json")
        if r7b:
            parts.append("\n### Formation with a robust four (rt07b; divisor, X1)\n\n" + shape_table(r7b, s))
        if r7:
            parts.append("\n### Formation with the model's robust best four (rt07; divisor, X1)\n\n" + shape_table(r7, s))
        r10 = load("rt10_results.json")
        if r10 and s in r10:
            d = r10[s]
            top = sorted(d.items(), key=lambda kv: -min(kv[1].values()))[:10]
            parts.append("\n### Sensitivity: enemy = s.3.6 line a instead of line c (rt10; stack, X1)\n\n"
                         "| joiner effect | divisor | signed |\n|---|---|---|\n" +
                         "\n".join(f"| {k} | {v['divisor']:+.3f} | {v['signed']:+.3f} |" for k, v in top))
        r640 = load("rt06_results_set1_640.json")
        if r640 and s.startswith("set1"):
            parts.append("\n### Set 1 at its robust shape 6-4-0 (rt06 with OWN_SHAPE=60-40-0, X1)\n\n" +
                         singles_table_x1(r640, s) + "\n\n" + best4_table(r640, s, " (own 6-4-0)"))
    hdr = open(os.path.join(HERE, "ROUND3_TABLES_header.md"), encoding="utf-8").read()
    open(os.path.join(HERE, "ROUND3_TABLES.md"), "w", encoding="utf-8").write(hdr + "\n".join(parts) + "\n")
    print("written", len(hdr), sum(len(p) for p in parts))
