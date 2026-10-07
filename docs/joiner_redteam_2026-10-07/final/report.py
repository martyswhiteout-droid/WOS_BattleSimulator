"""report: FINAL_TABLES.md + singles CSVs from results_p12*.json and results_p3*.json.  MODEL-BASED.
Proc-EV case first (PRIMARY since the owner decision 2026-10-08), no-proc as the sensitivity."""
import csv
import json
import math
import os

import fmodel as F

HERE = os.path.dirname(os.path.abspath(__file__))


def load(n):
    p = os.path.join(HERE, n)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


P12 = {"proc": load("results_p12_proc.json"), "noproc": load("results_p12.json")}
P3 = {"proc": load("results_p3_proc.json"), "noproc": load("results_p3.json")}
BASEKEYS = ["S1|dominic0.6", "S2|dominic0.6", "S2|dominic0.0", "S3|dominic0.6", "S4|dominic0.6", "S4|dominic0.0"]


def K(k, mode):
    return k + ("_proc" if mode == "proc" else "")


OWNER = [("Wu Ming", "Wu Ming Inf DT-25"), ("Ahmose", "Ahmose S1 (DT 2-in-5, pause)"),
         ("Renee (OPEN)", "Renee Lancer +200% every 2t (OPEN)"), ("Karol", "DT-20 Karol/Sergey/Bahiti (= Xura wording)"),
         ("Gordon (OPEN)", "Gordon Lancer +100%/2 + poison (OPEN)"),
         ("Xura, catalog (enemy DD -20)", "en-DD-20 Lumak Bokan/Xura (catalog)"),
         ("Xura, wording (own DT -20)", "DT-20 Karol/Sergey/Bahiti (= Xura wording)"),
         ("Gwen, all-enemy (OPEN)", "Gwen target +25 (all-enemy, OPEN)"), ("Gwen, negligible", None),
         ("Reina, pooled with DD", "Reina normal +30 (pooled with DD)"), ("Reina, own pool (OPEN)", "Reina normal +30 (own pool, OPEN)"),
         ("Hector", "DT-50 40%/turn Hector/Molly/Natalia"), ("Hendrik (= Ligeia row)", "en-Def-25 Ligeia/Hendrik/Estrella"),
         ("Ligeia", "en-Def-25 Ligeia/Hendrik/Estrella"), ("Mia", "Mia/Flora per-attack +50% p0.5")]


def f3(x):
    return "" if x is None else f"{x:+.3f}"


def rowtext(g):
    d = F.J[g]
    parts = []
    for r in d["rows"]:
        k = r["kind"]
        cls = r.get("cls", "")
        cls = "all" if cls == "ILM" else {"I": "Inf", "L": "Lan", "M": "MM", "IM": "Inf+MM", "LM": "Lan+MM"}.get(cls, cls)
        duty = f" ({r['duty']*100:.0f}% of turns)" if r["duty"] < 1 else ""
        if k == "stat":
            parts.append(f"{ {'A': 'Attack', 'D': 'Defense', 'L': 'Lethality', 'H': 'Health'}[r['stat']]} +{r['val']*100:.0f}% {cls}{duty}")
        elif k == "foestat":
            parts.append(f"enemy { {'A': 'Attack', 'D': 'Defense', 'L': 'Lethality', 'H': 'Health'}[r['stat']]} -{r['val']*100:.0f}%{duty}")
        elif k == "dd":
            parts.append(f"damage dealt +{r['val']*100:.0f}% {cls}{duty}")
        elif k in ("ddn", "ddnp"):
            parts.append(f"normal-attack damage +{r['val']*100:.0f}% ({'own pool' if k == 'ddn' else 'in the DD pile'})")
        elif k == "dt":
            parts.append(f"damage taken -{r['val']*100:.0f}% {cls}{duty}")
        elif k == "foedd":
            parts.append(f"enemy damage dealt -{r['val']*100:.0f}% {cls}{duty}")
        elif k == "burst":
            parts.append(f"{cls} burst EV +{r['ev']*100:.0f}%")
        elif k == "hit":
            parts.append(f"{r['p']*100:.0f}% per attack: struck target +{r['val']*100:.0f}% damage taken")
        elif k == "amp":
            parts.append(f"enemy damage taken +{r['val']*100:.0f}% all")
        elif k == "pause":
            parts.append(f"Inf attacks x{r['f']}")
    return "; ".join(parts)


def singles_md_csv(key, R):
    rows = R["singles"]
    vlabs = list(next(iter(rows.values()))["per_divisor"].keys())
    fn = os.path.join(HERE, f"singles_{key.replace('|', '_')}.csv")
    with open(fn, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["flag", "hero", "tier", "cat", "robust_div", "robust_signed", "mean_div", "mean_signed"]
                   + [f"div:{v}" for v in vlabs] + [f"signed:{v}" for v in vlabs])
        for g, r in sorted(rows.items(), key=lambda kv: -kv[1]["robust_divisor"]):
            w.writerow([g, r["hero"], r["tier"], r["cat"], f"{r['robust_divisor']:.5f}", f"{r['robust_signed']:.5f}",
                        f"{r['mean_divisor']:.5f}", f"{r['mean_signed']:.5f}"]
                       + [f"{r['per_divisor'][v]:.5f}" for v in vlabs] + [f"{r['per_signed'][v]:.5f}" for v in vlabs])
    short = [v.replace("|own ", " own ").replace("G_S3@", "gar ").replace("R_S1@", "S1r ").replace("R_S2@", "S2r ") for v in vlabs]
    out = [f"| flag (hero) | tier | robust div | robust signed | " + " | ".join(short) + " |",
           "|---|---|---|---|" + "---|" * len(short)]
    for g, r in sorted(rows.items(), key=lambda kv: -kv[1]["robust_divisor"]):
        out.append(f"| {g} ({r['hero']}) | {r['tier']} | **{r['robust_divisor']:+.3f}** | {r['robust_signed']:+.3f} | "
                   + " | ".join(f"{r['per_divisor'][v]:+.3f}" for v in vlabs) + " |")
    return "\n".join(out), fn


def four_md(a, lab, singles=None):
    hs = ", ".join(h for h, g in a["four"])
    s = [f"**{lab}: {hs}** — robust gain divisor {a['gain_divisor']:+.3f} / signed {a['gain_signed']:+.3f} "
         f"(robust value {a['four_divisor']:+.3f}; captains-only {a['base_divisor']:+.3f})", "",
         "| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |", "|---|---|---|---|---|"]
    for (h, g) in a["four"]:
        k = f"{h} [{g}]"
        md = a["marginal_divisor"].get(k)
        ms = a["marginal_signed"].get(k)
        sv = singles.get(g) if singles else None
        s.append(f"| {h} | {rowtext(g)} | {f3(md) if md is not None else 'fixed'} | {f3(ms) if ms is not None else 'fixed'} | "
                 + (f"{sv['robust_divisor']:+.3f} / {sv['robust_signed']:+.3f}" if sv else "") + " |")
    ru = a.get("runner_ups", [])[:12]
    if ru:
        s += ["", "Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):", ""]
        s += [f"- {r['slot']} -> {r['replace_with']} ({r['tier']}): {r['delta_div']:+.3f} / {r['delta_signed']:+.3f}" for r in ru]
    return "\n".join(s)


def owner_table(mode):
    P = P12[mode]
    keys = [K(k, mode) for k in BASEKEYS if K(k, mode) in P]
    out = ["| owner-named hero | " + " | ".join(k.replace("_proc", "") for k in keys) + " |", "|---|" + "---|" * len(keys)]
    for lab, g in OWNER:
        cells = []
        for k in keys:
            if g is None:
                cells.append("0 / 0")
            elif k.startswith("S4") and lab == "Mia":
                cells.append("fixed")
            else:
                r = P[k]["singles"][g]
                cells.append(f"{r['robust_divisor']:+.3f} / {r['robust_signed']:+.3f}")
        out.append(f"| {lab} | " + " | ".join(cells) + " |")
    out.append("| **chosen (primary tier)** | " + " | ".join(", ".join(h for h, _ in P[k]["primary"]["four"]) for k in keys) + " |")
    for idx in range(4):
        cells = []
        for k in keys:
            fo = P[k]["primary"]["four"]
            h, g = fo[idx]
            r = P[k]["singles"].get(g)
            cells.append(f"{h} {r['robust_divisor']:+.3f} / {r['robust_signed']:+.3f}" if (r and not (k.startswith('S4') and idx == 0)) else f"{h} (fixed)")
        out.append(f"| pick #{idx + 1}, single value | " + " | ".join(cells) + " |")
    return "\n".join(out)


def best_shape(sweep_list):
    return sweep_list[0] if sweep_list else None


def sens_table():
    out = ["| set / case | proc-EV four (PRIMARY) | no-proc four | same? | proc-EV robust shape(s) | no-proc robust shape(s) |",
           "|---|---|---|---|---|---|"]
    for k in BASEKEYS:
        a = P12["proc"].get(K(k, "proc"))
        b = P12["noproc"].get(k)
        if not a or not b:
            continue
        fa = [h for h, _ in a["primary"]["four"]]
        fb = [h for h, _ in b["primary"]["four"]]
        same = "yes" if sorted(fa) == sorted(fb) else "NO"
        def shapes(mode):
            if k.startswith("S4"):
                R = P12[mode][K(k, mode)]
                sw = R[[x for x in R if x.startswith("sweep_four_iter")][-1]]["sweep"]
                top = list(sw.items())[:3]
                return f"**{R['shape']}**; top " + ", ".join(f"{s} {v:+.3f}" for s, v in top)
            sw = P3[mode].get("sweeps", {})
            cells = []
            for sc in (("both", "stack", "side") if not k.startswith("S3") else ("stack", "side")):
                key = f"{K(k, mode)}|final|{sc}"
                if key in sw:
                    s0 = sw[key][0]
                    cells.append(f"{sc}: {s0[0]} ({s0[1]:+.3f})")
            return "; ".join(cells)
        out.append(f"| {k} | {', '.join(fa)} | {', '.join(fb)} | {same} | {shapes('proc')} | {shapes('noproc')} |")
    return "\n".join(out)


def sweep_md(mode):
    sw = P3[mode].get("sweeps", {})
    out = ["| sweep (set / four / scope) | top shapes (robust ln B) | named shapes |", "|---|---|---|"]
    for k, lst in sw.items():
        top = [x for x in lst[:8]]
        named = [x for x in lst[8:] if x[1] is not None]
        out.append(f"| {k} | " + ", ".join(f"{s} {v:+.3f}" for s, v in top[:5]) + " | " + ", ".join(f"{s} {v:+.3f}" for s, v in named) + " |")
    return "\n".join(out)


def winddown_md(mode):
    wd = P3[mode].get("winddown_B1.5", [])
    if not wd:
        return ""
    out = ["| set | four | garrison | scope | reading | garrison left after rally 1 / rally 2 | wiped? |", "|---|---|---|---|---|---|---|"]
    for m in wd:
        s = m["seq"]
        rem = " / ".join(f"{x['garr_rem']:.3f}" for x in s)
        out.append(f"| {m['set']} | {m['four']} ({', '.join(m['joiners'])}) | {m['garrison']} | {m['scope']} | {m['reading']} | {rem} | {'yes' if s[-1]['wiped'] else 'no'} |")
    return "\n".join(out)


def s3surv_md(mode):
    sv = P3[mode].get("s3_survival_B1.0", [])
    if not sv:
        return ""
    out = ["| four | garrison shape | scope | rally | reading | garrison left after rally 1 / 2 | survives two? |", "|---|---|---|---|---|---|---|"]
    for m in sv:
        s = m["seq"]
        rem = " / ".join(f"{x['garr_rem']:.3f}" for x in s)
        out.append(f"| {m['four']} ({', '.join(m['joiners'])}) | {m['garrison_shape']} | {m['scope']} | {m['rally']}@{m['rally_shape']} | "
                   f"{m['reading']} | {rem} | {'NO (wiped)' if s[-1]['wiped'] else 'yes'} |")
    return "\n".join(out)


def s4seq_md(mode):
    sq = P3[mode].get("s4_then_s1_B1.5", [])
    if not sq:
        return ""
    agg = {}
    for m in sq:
        k = (m["dominic"], m["label"], m["reading"])
        agg.setdefault(k, []).append(m)
    out = ["| Dominic S2 | sequence | reading | garrison left at the end: worst (max) / best (min) over 3 shapes x 2 scopes | wiped in how many of 6 |",
           "|---|---|---|---|---|"]
    for (dom, lab, rd), ms in agg.items():
        rems = [x["seq"][-1]["garr_rem"] for x in ms]
        wiped = sum(1 for x in ms if x["seq"][-1]["wiped"])
        out.append(f"| {dom} | {lab} | {rd} | {max(rems):.3f} / {min(rems):.3f} | {wiped} |")
    return "\n".join(out)


def main():
    parts = ["# Final joiner re-run (2026-10-08) — generated tables (MODEL-BASED, not an engine result)\n",
             "S1-S3 values = ln break-even B (robust = worst over the enemy variants, both scopes); S4 = ln(enemy Infantry "
             "killed), robust = worst over garrison shape x scope x B in {1.5, 2.0}. 'div / signed' = the two cut readings. "
             "PRIMARY = troop-proc expected values ON for both sides (owner decision 2026-10-08); no-proc = sensitivity.\n",
             "## Proc-EV vs no-proc: fours and robust shapes\n", sens_table()]
    for mode in ("proc", "noproc"):
        P = P12[mode]
        if not P:
            continue
        parts.append(f"\n# {'PRIMARY: troop-proc EV ON' if mode == 'proc' else 'SENSITIVITY: no troop procs'}\n")
        parts.append("## Owner-named heroes, single-flag robust gain (divisor / signed)\n\n" + owner_table(mode))
        for k0 in BASEKEYS:
            k = K(k0, mode)
            if k not in P:
                continue
            R = P[k]
            parts.append(f"\n## {k}\n")
            if k.startswith("S4"):
                parts.append(f"Softener shape: **{R['shape']}** (history {R['shape_history']}); captains+Mia sweep top: "
                             + ", ".join(f"{s} {v:+.3f}" for s, v in list(R['sweep_captains_mia'].items())[:5]) + "\n")
                fr = R["primary"]
                for lab, a in (("final", fr), ("only_def", R.get("only_def")), ("only_off", R.get("only_off"))):
                    if not a:
                        continue
                    raw = a["raw_divisor"]
                    rb = a["raw_base_divisor"]
                    for B in ("1.5", "2.0"):
                        ks = [x for x in raw if x.endswith(f"B{B}")]
                        parts.append(f"- {lab} ({', '.join(h for h, _ in a['four'])}) B={B}: enemy Inf killed min/max "
                                     f"{min(raw[x]['inf_killed'] for x in ks):.4f}/{max(raw[x]['inf_killed'] for x in ks):.4f} "
                                     f"(captains+Mia {min(rb[x]['inf_killed'] for x in ks):.4f}/{max(rb[x]['inf_killed'] for x in ks):.4f}); "
                                     f"total killed min {min(raw[x]['tot_killed'] for x in ks):.4f}; model time min/max "
                                     f"{min(raw[x]['t'] for x in ks):.2f}/{max(raw[x]['t'] for x in ks):.2f} (captains+Mia "
                                     f"{min(rb[x]['t'] for x in ks):.2f}/{max(rb[x]['t'] for x in ks):.2f})")
                parts.append("")
            parts.append(four_md(R["primary"], "Primary four (robust, both scopes)", R["singles"]))
            for nm in ("primary_stack", "primary_side", "open_tier", "signed_objective", "only_def", "only_off"):
                if nm in R:
                    a = R[nm]
                    parts.append(f"\n- {nm}: {', '.join(h for h, _ in a['four'])} — gain div {a['gain_divisor']:+.3f} / signed {a['gain_signed']:+.3f}")
            md, fn = singles_md_csv(k, R)
            parts.append(f"\n### Single flags ({os.path.basename(fn)})\n\n" + md)
        Q = P3[mode]
        if Q:
            parts.append(f"\n## Formation sweeps ({mode})\n\n" + sweep_md(mode))
            if "check_433" in Q:
                parts.append(f"\n## 4-3-3 check ({mode})\n\n| case | robust ln B div | signed | gain div | better swaps at that shape |\n|---|---|---|---|---|")
                for k, v in Q["check_433"].items():
                    parts.append(f"| {k} | {v['robust_lnB_div']:+.3f} | {v['robust_lnB_signed']:+.3f} | {f3(v.get('gain_div'))} | "
                                 + "; ".join(f"{r['slot']}->{r['replace_with'].split(' [')[0]} {r['delta_div']:+.3f}" for r in v.get("better_swaps", [])[:3]) + " |")
            parts.append(f"\n## Two-rally wind-down at B = 1.5 ({mode})\n\n" + winddown_md(mode))
            parts.append(f"\n## S3 garrison vs two sequential rallies at B = 1.0 ({mode})\n\n" + s3surv_md(mode))
            parts.append(f"\n## S4 then S1 at B = 1.5 ({mode})\n\n" + s4seq_md(mode))
            if "hank_s2_duty_0.4" in Q:
                parts.append(f"\n## Hank S2 read as 2 turns (duty 0.4) ({mode})\n\n```\n{json.dumps(Q['hank_s2_duty_0.4'], default=str)[:1500]}\n```")
            if "attribution_line_c" in Q:
                parts.append(f"\n## Attribution: the round-3 enemies (line c) ({mode})\n\n```\n{json.dumps(Q['attribution_line_c'], indent=1, default=str)}\n```")
    open(os.path.join(HERE, "FINAL_TABLES.md"), "w", encoding="utf-8").write("\n".join(parts) + "\n")
    print("written FINAL_TABLES.md")


if __name__ == "__main__":
    main()
