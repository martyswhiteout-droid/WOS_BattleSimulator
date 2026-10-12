"""Scratch, read-only diagnostics on lancer_groups.json + the CSVs: Ursar counters vs clock and Lancer life, kills shares,
joiner first heroes for the candidate pairs.  No fitting."""
import csv, io, json
from collections import defaultdict, Counter
from pathlib import Path

D = Path(r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS")
rows = json.load(io.open(Path(__file__).with_name("lancer_groups.json"), encoding="utf-8"))
def rd(n):
    return list(csv.DictReader(io.open(D / n, encoding="utf-8-sig")))

# participant kills vs enemy losses+injured (definition check)
pk = defaultdict(float); pvis = defaultdict(float)
for r in rd("PARTICIPANT_CLASS_ROWS.csv"):
    k = (r["report_id"], r["side"])
    pk[k] += float(r["kills"] or 0)
    vals = [r[x] for x in ("losses", "injured", "lightly_injured", "survivors")]
    if all(v not in ("", None) for v in vals):
        pvis[k] += sum(float(v) for v in vals)
tot = {(r["report_id"], r["side"]): r for r in rd("SIDE_TOTALS.csv")}
print("== kills definition check: visible participant kills vs enemy (losses+injured) and (all casualties)")
for (bid, side), v in sorted(pk.items()):
    o = "defender" if side == "attacker" else "attacker"
    t = tot[(bid, o)]
    li = int(t["losses"] or 0) + int(t["injured"] or 0)
    allc = li + int(t["lightly_injured"] or 0)
    vis = pvis[(bid, side)] / int(tot[(bid, side)]["troops"])
    print(f"{bid} {side[:3]} visible {vis:5.0%} kills_vis {v:10.0f}  enemy L+I {li:9d}  ratio {v/li if li else float('nan'):.3f}  enemy all {allc:9d} ratio {v/allc if allc else float('nan'):.3f}")

print("\n== Ursar sides: S2 / S3 counters, clock proxy, own Lancers, S3 kill share")
for r in rows:
    if r["lancer_cap"] != "Ursar":
        continue
    s2 = r["lancer_skills"]["S2"]; s3 = r["lancer_skills"]["S3"]
    lr = r["lancer_rows_visible"]
    vr = r["visible_rows"]
    allk = sum(v[2] for v in vr.values()) if vr else 0
    print(f"{r['id']} {r['side'][:3]} {r['role'][:4]} {r['alliance']} {'W' if r['won'] else 'L'} turns~{r['turns_aisling']} S2 {s2[0]:>3} S3 {s3[0]:>2} S3kills {s3[1]:>6} "
          f"enemyL+I {r['enemy_kills']:8d} S3share {int(s3[1])/r['enemy_kills'] if r['enemy_kills'] else float('nan'):6.1%} "
          f"lancers {r['lancer_count']:7d} ({r['form']}) visLancer start/surv/kills {lr and [round(x) for x in lr]} "
          f"Lancer kills share of visible {lr[2]/allk if lr and allk else float('nan'):.1%}")

print("\n== Non-Ursar sides: own Lancer visible rows and Lancer kill share")
for r in rows:
    if r["lancer_cap"] == "Ursar":
        continue
    lr = r["lancer_rows_visible"]; vr = r["visible_rows"]
    allk = sum(v[2] for v in vr.values()) if vr else 0
    print(f"{r['id']} {r['side'][:3]} {r['role'][:4]} {r['alliance']} {r['lancer_cap']:8s} {'W' if r['won'] else 'L'} lancers {r['lancer_count']:7d} ({r['form']}) "
          f"visLancer {lr and [round(x) for x in lr]} share {lr[2]/allk if lr and allk else float('nan'):.1%}")

print("\n== Joiner first heroes per side (identified only)")
j = defaultdict(list)
for r in rd("JOINER_SKILLS.csv"):
    j[(r["report_id"], r["side"])].append(r["flaghero"] or "?")
for k in [("B00010", "attacker"), ("B00018", "attacker"), ("B00019", "attacker"), ("B00010", "defender"), ("B00018", "defender"),
          ("B00019", "defender"), ("B00015", "defender"), ("B00011", "defender"), ("B00017", "defender"), ("B00016", "defender"),
          ("B00015", "attacker"), ("B00016", "attacker"), ("B00011", "attacker"), ("B00002", "attacker"), ("B00021", "attacker"),
          ("B00012", "attacker"), ("B00012", "defender"), ("B00014", "attacker"), ("B00022", "attacker"), ("B00004", "defender")]:
    c = Counter(j.get(k, []))
    print(k, len(j.get(k, [])), dict(c))
