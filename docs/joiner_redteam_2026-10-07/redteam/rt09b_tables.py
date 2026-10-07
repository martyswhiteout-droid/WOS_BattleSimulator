"""rt09b: assemble ROUND3_TABLES.md = header (hand-written sections) + generated sections from:
  rt06_results.json (first full run: singles for every set x scope x cut x DD pooling; one copy each, so the later
  one-status fix does not touch them; Gwen's X1 values in sets 1-2 predate the amplifier-pool fix and are replaced),
  rt12b / rt11 / rt12 (short-list greedy fours, fixed model), rt07a* / rt07b (formation), rt10 (enemy line a)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GWEN = "Gwen target +25 (OPEN: ALL reading)"
GWEN_FIX = {("set1", "X1"): 0.134, ("set2", "X1"): 0.122}      # corrected single values (amp X1 pool), both cut readings


def load(name):
    p = os.path.join(HERE, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def singles_full(r6, set_name):
    cols = [(sc, dd, cu) for dd in ("X1", "X2") for sc in ("stack", "side") for cu in ("divisor", "signed")]
    by = {(r["scope"], r["dd"], r["cut"]): r for r in r6 if r["set"] == set_name}
    groups = list(by[("stack", "X1", "divisor")]["singles"].keys())
    rows = []
    for g in groups:
        vals = []
        for sc, dd, cu in cols:
            v = by[(sc, dd, cu)]["singles"][g]["mean"]
            if g == GWEN and (set_name[:4], dd) in GWEN_FIX:
                v = GWEN_FIX[(set_name[:4], dd)]
            vals.append(v)
        rows.append((min(vals[:4]), g, by[("stack", "X1", "divisor")]["singles"][g]["hero"], vals))
    rows.sort(reverse=True)
    hdr = ("| joiner effect (hero used) | X1 stack div | X1 stack signed | X1 side div | X1 side signed | X2 stack div | "
           "X2 stack signed | X2 side div | X2 side signed | worst of the X1 four |")
    out = [hdr, "|" + "---|" * 10]
    for worst, g, hero, vals in rows:
        out.append(f"| {g} ({hero}) | " + " | ".join(f"{v:+.3f}" for v in vals) + f" | **{worst:+.3f}** |")
    return "\n".join(out)


def fours_table(res, set_name):
    out = ["| own shape | scope | objective | best four | gain if divisor | gain if signed |", "|---|---|---|---|---|---|"]
    for r in res:
        if r["set"] != set_name:
            continue
        for obj, b in r["best"].items():
            s = b["scores"]
            out.append(f"| {r['own']} | {r['scope']} | {obj} | " + ", ".join(h for h, _ in b["joiners"]) +
                       f" | {s['divisor']:+.3f} | {s['signed']:+.3f} |")
    return "\n".join(out)


def shape_table(r7, set_name):
    ens = ("5-1-4", "4-3-3", "3-5-2", "6-4-0")
    out = ["| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |",
           "|---|---|---|---|---|---|---|"]
    for r in r7:
        if r["set"] != set_name:
            continue
        sh = r["shapes"]
        best = " / ".join(max(sh.items(), key=lambda kv: kv[1][e])[0] for e in ens)
        rob = max(sh.items(), key=lambda kv: min(kv[1].values()))
        lab = "captains only" if not r["joiners"] else ", ".join(h for h, _ in r["joiners"])
        out.append(f"| {r['scope']} | {lab} | {best} | {rob[0]} ({min(rob[1].values()):.3f}) | "
                   f"{min(sh['50-10-40'].values()):.3f} | {min(sh['60-40-0'].values()):.3f} | {min(sh['40-0-60'].values()):.3f} |")
    return "\n".join(out)


if __name__ == "__main__":
    r6 = load("rt06_results.json")
    r12b = load("rt12b_results.json") or []
    r12 = load("rt12_results.json") or []
    r12c = load("rt12c_results.json") or []
    for r in r12c:
        r["own"] = r["own"] + " (+Reina, Mia/Flora in the short-list)"
    r11 = load("rt11_results.json")
    r7 = {k: load(f) for k, f in (("extra", "rt07a_results.json"), ("redirect", "rt07a_redirect.json"),
                                  ("klaninf", "rt07a_klaninf.json"), ("dominic_inert", "rt07a_dominic_inert.json"),
                                  ("four", "rt07b_results.json"))}
    r10 = load("rt10_results.json") or {}
    sets = ["set1 rally Seigel/Ursar/Viveca", "set2 rally Seigel/Dominic/Viveca", "set3 garrison Seigel/Estrella/Aisling"]
    parts = ["\n# Generated sections\n"]
    for s in sets:
        parts.append(f"\n## {s}\n")
        parts.append("\n### Every single flag (own 5-1-4; mean ln B gain over the four enemy shapes; sorted by the worst X1 value)\n\n"
                     + singles_full(r6, s))
        fr = [r for r in r12b + r12c + r12 if r["set"] == s]
        if fr:
            parts.append("\n### Best fours (short-list greedy, one-status model; stack unless stated)\n\n" + fours_table(fr, s))
        if r11 and s.startswith("set1"):
            parts.append("\nSet 1 at 6-4-0 (rt11): " + "; ".join(
                f"[{obj}] " + ", ".join(h for h, _ in b["joiners"]) + f" {b['scores']['divisor']:+.3f} / {b['scores']['signed']:+.3f}"
                for obj, b in r11["best"].items()))
        for key, lab in (("extra", "captains only, extra-attack ambush"), ("redirect", "captains only, ambush as a REDIRECT"),
                         ("klaninf", "captains only, K(Lan->Inf) = 111.29"), ("dominic_inert", "captains only, Dominic S2 inert"),
                         ("four", "with a robust four")):
            if r7[key] and (key != "dominic_inert" or s.startswith("set2")):
                parts.append(f"\n### Formation: {lab} (10 % grid, Infantry >= 20 %; divisor, X1)\n\n" + shape_table(r7[key], s))
        if s in r10:
            d = r10[s]
            top = sorted(d.items(), key=lambda kv: -min(kv[1].values()))[:12]
            parts.append("\n### Sensitivity: enemy = s.3.6 line a (Hank-led) instead of line c (stack, X1)\n\n"
                         "| joiner effect | divisor | signed |\n|---|---|---|\n" +
                         "\n".join(f"| {k} | {v['divisor']:+.3f} | {v['signed']:+.3f} |" for k, v in top))
    hdr = open(os.path.join(HERE, "ROUND3_TABLES_header.md"), encoding="utf-8").read()
    note = ("\n\n> Run log: the 24-variant greedy (`rt06_rank.py` v2, all objectives, X2 and per-side) was stopped at its "
            "60-minute background limit; the fours above come from the short-list greedy runs rt11 / rt12 / rt12b "
            "(fixed one-status model; rt12c adds Reina, whose normal-attack row is modelled in its own pool, optimistic) plus the fixed-four checks in the R3.3 table (per side, X2, line a). The single-flag "
            "table comes from the first full run (`rt06_results.json`, 02:26), which scored one copy of each flag, so the "
            "later one-status fix does not change it; Gwen's X1 values in sets 1-2 are the corrected ones.\n")
    open(os.path.join(HERE, "ROUND3_TABLES.md"), "w", encoding="utf-8").write(hdr + note + "\n".join(parts) + "\n")
    print("written")
