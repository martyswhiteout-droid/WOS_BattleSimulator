"""Summarise the diagnostic matrix against the OBSERVED report fields (nothing fitted)."""
import json, statistics, sys
from collections import defaultdict
D = r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/"
tag = sys.argv[1] if len(sys.argv) > 1 else "mxall"
res = json.load(open((D + tag if tag.endswith(".json") else D + f"diag_results_{tag}.json")))
obs = json.load(open(D + "mx_observed.json"))
RALLY = ["B00009", "B00013", "B00014", "B00016", "B00022", "B00023", "B00024", "B00025", "B00026"]
CTRL = ["B00002", "B00005", "B00012", "B00021"]
C3 = ("Infantry", "Lancer", "Marksman")
SIDE = {"attacker": "att", "defender": "def"}


def turn_window(bid):
    o = obs[bid]
    for side in ("defender", "attacker"):
        s = o[side]["skills"].get("Aisling:skill_2")
        if s:
            n = int(s[0])
            return (3 * n, 3 * n + 2)
    return None


def loser_mm_window(bid, winner):
    loser = "defender" if winner == "attacker" else "attacker"
    s2 = obs[bid][loser]["skills"].get("Aisling:skill_2")
    s3 = obs[bid][loser]["skills"].get("Aisling:skill_3")
    if s2 and s3 and int(s3[0]) < int(s2[0]):
        return (3 * int(s3[0]), 3 * int(s3[0]) + 2)
    return None


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


by = {(r["id"], r["variant"]): r for r in res}
variants = []
for r in res:
    if r["variant"] not in variants:
        variants.append(r["variant"])
order = sys.argv[2].split(",") if len(sys.argv) > 2 else variants

# ---------------------------------------------------------------- table 1: real winner's share per battle and variant
print("TABLE 1: real winner wins k of n (uncertain answers in brackets)")
print("variant".ljust(24) + "".join(b[-3:].rjust(7) for b in RALLY + CTRL) + "   rally sum   ctrl sum")
for v in order:
    line = v.ljust(24)
    rs = cs = rn = cn = 0
    for b in RALLY + CTRL:
        r = by.get((b, v))
        if not r:
            line += "     --"
            continue
        ok = [x for x in r["runs"] if "error" not in x]
        k = sum(x["winner"] == r["real_winner"] for x in ok)
        u = sum(x["raw_winner"] == "uncertain" for x in ok)
        cell = f"{k}/{len(ok)}" + (f"[{u}]" if u else "")
        line += cell.rjust(7)
        if b in RALLY and b != "B00013":
            rs += k; rn += len(ok)
        elif b in CTRL:
            cs += k; cn += len(ok)
    line += f"   {rs:>4}/{rn:<4}  {cs:>4}/{cn:<4}"
    print(line)

# ---------------------------------------------------------------- table 2: turns
print("\nTABLE 2: median turns (all runs) vs the report's window from Aisling S2 (n triggers -> 3n .. 3n+2)")
print("variant".ljust(24) + "".join(b[-3:].rjust(8) for b in RALLY + CTRL))
line = "REPORT".ljust(24)
for b in RALLY + CTRL:
    w = turn_window(b)
    line += (f"{w[0]}-{w[1]}" if w else "?").rjust(8)
print(line)
for v in order:
    line = v.ljust(24)
    for b in RALLY + CTRL:
        r = by.get((b, v))
        if not r:
            line += "      --"
            continue
        line += str(med([x["turns"] for x in r["runs"] if "error" not in x])).rjust(8)
    print(line)

# ---------------------------------------------------------------- table 3: per-class survivors of the REAL WINNER
print("\nTABLE 3: real winner's survivors per class, percent of its start (median over runs; report = visible participant rows)")
for b in RALLY + CTRL:
    if b == "B00013":
        continue
    rw = by[(b, "default")]["real_winner"]
    side = SIDE[rw]
    oc = obs[b][rw]["classes"]
    rep = " ".join(f"{c[:3]} {oc[c]['surv_frac'] * 100:5.1f}" if c in oc else f"{c[:3]}    --" for c in C3)
    print(f"{b} winner {rw:8s} REPORT {rep}")
    for v in order:
        r = by.get((b, v))
        if not r:
            continue
        ok = [x for x in r["runs"] if "error" not in x]
        cells = []
        for c in C3:
            m = med([x[side][c] for x in ok])
            cells.append(f"{c[:3]} {m * 100:5.1f}" if m is not None else f"{c[:3]}    --")
        print(f"        {v:22s} {' '.join(cells)}")

# ---------------------------------------------------------------- table 4: the loser's Marksmen
print("\nTABLE 4: the REAL LOSER's Marksmen: turn they were wiped (median of runs where wiped, wiped k/n) vs the report window "
      "from the loser's Aisling S3 stopping early; and the real winner's Lancers wiped (k/n, median turn)")
for b in RALLY + CTRL:
    if b == "B00013":
        continue
    rw = by[(b, "default")]["real_winner"]
    ls = "def" if rw == "attacker" else "att"
    ws = "att" if rw == "attacker" else "def"
    win = loser_mm_window(b, rw)
    print(f"{b} REPORT loser MM gone by turn {win if win else '(no S3 gap / no Aisling)'}")
    for v in order:
        r = by.get((b, v))
        if not r:
            continue
        ok = [x for x in r["runs"] if "error" not in x]
        mmw = [x[ls + "_wipe"]["Marksman"] for x in ok if x[ls + "_wipe"].get("Marksman")]
        lw = [x[ws + "_wipe"]["Lancer"] for x in ok if x[ws + "_wipe"].get("Lancer")]
        inf_left_at_mm = None
        print(f"        {v:22s} loser MM wiped {len(mmw):2d}/{len(ok)} median turn {med(mmw)} | winner Lancers wiped "
              f"{len(lw):2d}/{len(ok)} median turn {med(lw)} | median battle turns {med([x['turns'] for x in ok])}")

# ---------------------------------------------------------------- table 5: class pattern of whichever side WINS in the lab
print("\nTABLE 5: per-class survivors (percent) of the side that wins IN THE LAB, median over those runs; and of the real "
      "winner over the runs it won (k)")
for b in RALLY + CTRL:
    if b == "B00013":
        continue
    rw = by[(b, "default")]["real_winner"]
    oc = obs[b][rw]["classes"]
    rep = " ".join(f"{c[:3]} {oc[c]['surv_frac'] * 100:5.1f}" if c in oc else f"{c[:3]}    --" for c in C3)
    print(f"{b} REPORT real winner {rw}: {rep}")
    for v in order:
        r = by.get((b, v))
        if not r:
            continue
        ok = [x for x in r["runs"] if "error" not in x]
        won = [x for x in ok if x["winner"] == rw]
        lost = [x for x in ok if x["winner"] != rw and x["raw_winner"] != "uncertain"]
        def cells(rs, side):
            out = []
            for c in C3:
                m = med([x[side][c] for x in rs])
                out.append(f"{c[:3]} {m * 100:5.1f}" if m is not None else f"{c[:3]}    --")
            return " ".join(out)
        s1 = f"real winner won {len(won):2d}: {cells(won, SIDE[rw])}" if won else "real winner won  0" + " " * 31
        other = "def" if SIDE[rw] == "att" else "att"
        s2 = f"| real LOSER won {len(lost):2d}: {cells(lost, other)}" if lost else ""
        print(f"        {v:24s} {s1} {s2}")

# ---------------------------------------------------------------- table 6: lab Aisling S2 / S3 counts of the real loser
print("\nTABLE 6: the real loser's Aisling S2 / S3 firings in the lab (median) vs the report")
for b in RALLY + CTRL:
    if b == "B00013":
        continue
    rw = by[(b, "default")]["real_winner"]
    loser = "defender" if rw == "attacker" else "attacker"
    s2 = obs[b][loser]["skills"].get("Aisling:skill_2"); s3 = obs[b][loser]["skills"].get("Aisling:skill_3")
    if not s2:
        continue
    print(f"{b} REPORT loser ({loser}) Aisling S2 {s2[0]} S3 {s3[0]}")
    for v in order:
        r = by.get((b, v))
        if not r:
            continue
        ok = [x for x in r["runs"] if "error" not in x]
        k2 = med([x["trig"].get(f"{loser[:3]}:Aisling:skill_2", 0) for x in ok])
        k3 = med([x["trig"].get(f"{loser[:3]}:Aisling:skill_3", 0) for x in ok])
        gap = sum(x["trig"].get(f"{loser[:3]}:Aisling:skill_3", 0) < x["trig"].get(f"{loser[:3]}:Aisling:skill_2", 0) for x in ok)
        print(f"        {v:24s} S2 {k2} S3 {k3}  runs with S3 < S2: {gap}/{len(ok)}")

# ---------------------------------------------------------------- table 7: average kills per turn, each side, report vs lab
import csv, io
tot = {(r["report_id"], r["side"]): r for r in csv.DictReader(io.open(
    r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/SIDE_TOTALS.csv", encoding="utf-8-sig"))}
print("\nTABLE 7: troops killed per turn, averaged over the battle (report: troops - survivors over the S2 window's middle "
      "turn; lab: median over runs)")
for b in RALLY + CTRL:
    if b == "B00013":
        continue
    w = turn_window(b)
    ta, td = tot[(b, "attacker")], tot[(b, "defender")]
    lost_a = int(ta["troops"]) - int(ta["survivors"] or 0)
    lost_d = int(td["troops"]) - int(td["survivors"] or 0)
    if w:
        mid = (w[0] + w[1]) / 2
        rep = f"rally kills {lost_d / mid:8,.0f}/turn, garrison kills {lost_a / mid:8,.0f}/turn (turn {mid:.0f})"
    else:
        rep = f"(no turn count) rally killed {lost_d:,} garrison killed {lost_a:,}"
    print(f"{b} REPORT {rep}")
    for v in order:
        r = by.get((b, v))
        if not r:
            continue
        ok = [x for x in r["runs"] if "error" not in x]
        st = r["start"]
        ka, kd = [], []
        for x in ok:
            dead_d = sum(st["def"][c] * (1 - (x["def"][c] or 0)) for c in st["def"])
            dead_a = sum(st["att"][c] * (1 - (x["att"][c] or 0)) for c in st["att"])
            kd.append(dead_d / x["turns"]); ka.append(dead_a / x["turns"])
        print(f"        {v:24s} rally kills {med(kd):8,.0f}/turn, garrison kills {med(ka):8,.0f}/turn (median turns {med([x['turns'] for x in ok])})")

# ---------------------------------------------------------------- table 4b: Marksmen-before-Infantry, both sides
print("\nTABLE 4b: does a side's Marksman class die while its Infantry still stands?  Per run: the REAL LOSER's Marksmen wiped "
      "before its Infantry (k/n) and the median of (that wipe turn / battle end); REPORT: loser Aisling S3 stop turn / end")
for b in RALLY + CTRL:
    if b == "B00013":
        continue
    rw = by[(b, "default")]["real_winner"]
    ls = "def" if rw == "attacker" else "att"
    win = loser_mm_window(b, rw)
    tw = turn_window(b)
    rep = f"{(win[0] + 1) / ((tw[0] + tw[1]) / 2):.2f}" if (win and tw) else "n/a"
    print(f"{b} REPORT loser MM gone at ~{rep} of the battle")
    for v in order:
        r = by.get((b, v))
        if not r:
            continue
        ok = [x for x in r["runs"] if "error" not in x]
        k, fr = 0, []
        for x in ok:
            mm = x[ls + "_wipe"].get("Marksman")
            inf = x[ls + "_wipe"].get("Infantry")
            if mm is not None and (inf is None or mm < inf):
                k += 1
                fr.append(mm / x["turns"])
        print(f"        {v:24s} loser MM before its Infantry {k:2d}/{len(ok)}  median wipe/end {med(fr) if fr else '--'}")

# ---------------------------------------------------------------- table 8: class-pattern distance (no fit: a read-out)
print("\nTABLE 8: mean absolute difference, in percentage points, between the real winner's per-class survivors in the lab "
      "(median over the runs it WON) and the report's visible rows; per class present; '-' = the real winner never won")
hdr = "variant".ljust(26) + "controls Inf   Lan   Mar  | rally wins Inf   Lan   Mar   (battles scored)"
print(hdr)
for v in order:
    acc = {"c": defaultdict(list), "r": defaultdict(list)}
    nb = {"c": 0, "r": 0}
    for b in RALLY + CTRL:
        if b == "B00013":
            continue
        r = by.get((b, v))
        if not r:
            continue
        rw = r["real_winner"]
        ok = [x for x in r["runs"] if "error" not in x and x["winner"] == rw]
        if not ok:
            continue
        g = "c" if b in CTRL else "r"
        nb[g] += 1
        oc = obs[b][rw]["classes"]
        for c in C3:
            if c in oc:
                m = med([x[SIDE[rw]][c] for x in ok])
                if m is not None:
                    acc[g][c].append(abs(m - oc[c]["surv_frac"]) * 100)
    def f(g, c):
        xs = acc[g][c]
        return f"{statistics.mean(xs):5.1f}" if xs else "    -"
    print(v.ljust(26) + "         " + " ".join(f("c", c) for c in C3) + "  |            " + " ".join(f("r", c) for c in C3)
          + f"   ({nb['c']} ctrl, {nb['r']} rally)")
