"""Plain tables (whole-number percent) from results_lancer_slot_20261012.json.  MODEL-BASED."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results_lancer_slot_20261012.json"), encoding="utf-8"))
M, S, A = d["main"], d["sweep"], d["ablation"]
X4 = ["Dominic", "Ursar", "Estrella", "Flora"]
def w(v): return f"{v:+.0f}" if round(v) != 0 else "0"
def g(role, own, jl, block, x):
    return [r for r in M if r["role"] == role and r["own"] == own and r["joiners"] == jl and r["block"] == block and r["x"] == x][0]
for role, shapes in (("garrison", ["64-0-36", "55-6-39", "5-1-4", "4-2-4"]), ("rally", ["55-5-40", "5-1-4", "4-2-4"])):
    print(f"\n{role.upper()}: percent vs Karol (robust)")
    print("| Formation | Stat blocks | Joiners | Karol break-even B | Dominic | Ursar | Estrella | Flora |")
    print("|---|---|---|---|---|---|---|---|")
    for own in shapes:
        for block in ("g15", "own"):
            for jl in ("none", "182 four"):
                k = g(role, own, jl, block, "Karol")
                print(f"| {own} | {'all generation 15' if block=='g15' else 'own generation'} | {jl} | {math.exp(k['robust']):.2f} | "
                      + " | ".join(w(g(role, own, jl, block, x)["pct_vs_karol"]) for x in X4) + " |")
print("\nSENSITIVITY (182 four): percent vs the primary Karol")
print("| Role | Formation | Stat blocks | Karol S2 separate factor on Infantry | Karol S2 lab reading | Flora S2 as Lancer damage dealt (vs Flora primary) |")
print("|---|---|---|---|---|---|")
for role, shapes in (("garrison", ["64-0-36", "55-6-39"]), ("rally", ["55-5-40"])):
    for own in shapes:
        for block in ("g15", "own"):
            fl = g(role, own, "182 four", block, "Flora")["robust"]; fd = g(role, own, "182 four", block, "FloraDD")["robust"]
            print(f"| {role} | {own} | {block} | {g(role, own, '182 four', block, 'KarolTamp')['pct_vs_karol']:+.1f} | "
                  f"{g(role, own, '182 four', block, 'KarolLab')['pct_vs_karol']:+.1f} | {(math.exp(fd - fl) - 1) * 100:+.1f} |")
print("\nSWEEP (182 four): percent vs Karol")
for role in ("garrison", "rally"):
    for block in ("g15", "own"):
        print(f"\n{role} {block}")
        print("| Formation | Lancer share | Dominic | Ursar | Estrella | Flora |")
        print("|---|---|---|---|---|---|")
        for own in ["60-0-40", "57-5-38", "54-10-36", "51-15-34", "48-20-32", "42-30-28", "36-40-24"]:
            rs = {r["x"]: r for r in S if r["role"] == role and r["own"] == own and r["block"] == block}
            print(f"| {own} | {own.split('-')[1]} percent | " + " | ".join(w(rs[x]["pct_vs_karol"]) for x in X4) + " |")
print("\nABLATION (generation 15)")
print("| Role | Formation | Joiners | Lancer captain | Over an empty slot | Loss without S1 | Loss without S2 | Loss without S3 | Loss without widget |")
print("|---|---|---|---|---|---|---|---|---|")
for r in A:
    print(f"| {r['role']} | {r['own']} | {r['joiners']} | {r['x']} | {r['full_vs_empty']:.0f} | " +
          " | ".join(f"{r[f'loss_without_{a}']:.0f}" for a in ("S1", "S2", "S3", "widget")) + " |")
