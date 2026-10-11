"""make_report: the owner's write-up of the 191 v 182 SvS reports (10-11 October 2026) from engine_replay_results.json and
features.json.  Report only; nothing fitted.  Writes SVS_191v182_ANALYSIS.md next to this file."""
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pct(x):
    return f"{x * 100:.0f}"


def main():
    res = {r["id"]: r for r in json.load(io.open(HERE / "engine_replay_results.json", encoding="utf-8"))}
    feat = {r["id"]: r for r in json.load(io.open(HERE / "features.json", encoding="utf-8"))}
    lines = ["| Battle | Matchup | Real winner | Real turns | Production engine, real winner's share | Production, no joiners | Lab engine, real winner's share | Lab engine turns |",
             "|---|---|---|---|---|---|---|---|"]
    imp_prod, imp_lab = [], []
    for bid in sorted(res):
        r, f = res[bid], feat[bid]
        p, pn, lab = r["prod"], r["prod_nojoin"], r.get("lab", {})
        lp = lab.get("real_frac")
        if p["real_frac"] == 0 and pn["real_frac"] == 0:
            imp_prod.append(bid)
        if lp == 0:
            imp_lab.append(bid)
        match = f"{f['att']} {f['att_caps']} vs {f['def']} {f['def_caps']}"
        lines.append(f"| {bid} | {match} | {r['winner']} | {f['turns'] or ''} | {pct(p['real_frac'])} | {pct(pn['real_frac'])} | "
                     f"{pct(lp) if lp is not None else 'error'} | {lab.get('median_turns', '')} |")
    text = "\n".join(lines)
    io.open(HERE / "engine_table.md", "w", encoding="utf-8").write(text + "\n")
    print(text)
    print("\nIMPOSSIBLE, production (0 of 200 with and without joiners):", imp_prod)
    print("IMPOSSIBLE, lab engine (0 of 50):", imp_lab)


if __name__ == "__main__":
    main()
