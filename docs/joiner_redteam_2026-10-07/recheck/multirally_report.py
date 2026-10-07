import json, collections
d = json.load(open("multirally_results.json"))
OWN = ["60-40-0", "70-30-0", "50-10-40", "50-20-30", "40-30-30", "60-20-20", "40-20-40"]
ENS = ["5-1-4", "4-3-3", "3-5-2", "6-4-0"]
SETS = ["set1 rally Seigel/Ursar/Viveca", "set2 rally Seigel/Dominic/Viveca"]
RULES = ("rearmost", "none", "front")
REQ_B = (1.0, 1.5, 2.0)
EXTRA_B = (0.5, 0.75)
idx = {(x["set"], x["scope"], x["rule"], x["en"], x["rebuild"]): x["res"] for x in d}


def seq(s, sc, ru, es, rb, o, B):
    return idx[(s, sc, ru, es, rb)][f"{o}|{B}"]


def wipe_at(sq):
    for r in sq:
        if r["win"]:
            return r["rally"]
    return None


def rank_key(sq, k):
    r = sq[k - 1]
    w = wipe_at(sq[:k])
    # smaller remaining first; ties: earlier wipe, then larger own survivors at the wipe rally
    own_at = sq[w - 1]["own_surv"] if w else 0.0
    return (round(r["garr_rem"], 6), w if w else 99, -own_at)


def short(o):
    return o


lines = []
P = lines.append


def best_block(s, sc, ru, rb, B):
    P(f"== {s.split()[0]} | scope {sc} | ambush {ru} | B = {B}" + ("  [EXTRA B]" if B in EXTRA_B else ""))
    cnt = {k: collections.Counter() for k in (1, 2, 3)}
    worst = {k: {} for k in (1, 2, 3)}
    wwipe = {k: {} for k in (1, 2, 3)}
    ownat = {k: {} for k in (1, 2, 3)}
    for es in ENS:
        sqs = {o: seq(s, sc, ru, es, rb, o, B) for o in OWN}
        parts = []
        for k in (1, 2, 3):
            order = sorted(OWN, key=lambda o: rank_key(sqs[o], k))
            b = order[0]
            cnt[k][b] += 1
            parts.append(f"after rally {k}: {b} {sqs[b][k-1]['garr_rem']:.3f} (next {order[1]} {sqs[order[1]][k-1]['garr_rem']:.3f}; worst {order[-1]} {sqs[order[-1]][k-1]['garr_rem']:.3f})")
        wins = {kk: [o for o in OWN if wipe_at(sqs[o][:kk])] for kk in (1, 2, 3)}
        P(f"   vs {es}: " + " | ".join(parts))
        def cl(l):
            return "-" if not l else ("all 7" if len(l) == len(OWN) else ",".join(l))
        P(f"        garrison wiped by rally 1: {cl(wins[1])} ; by 2: {cl(wins[2])} ; by 3: {cl(wins[3])}")
        ex = [o for o in OWN if wipe_at(sqs[o]) is not None]
        if ex:
            e1 = min(ex, key=lambda o: (wipe_at(sqs[o]), -sqs[o][wipe_at(sqs[o]) - 1]['own_surv']))
            P(f"        earliest wipe: " + ", ".join(f"{o}@{wipe_at(sqs[o])}(own left {sqs[o][wipe_at(sqs[o])-1]['own_surv']:.2f})" for o in OWN if wipe_at(sqs[o]) is not None))
        for k in (1, 2, 3):
            for o in OWN:
                worst[k].setdefault(o, 0.0)
                worst[k][o] = max(worst[k][o], sqs[o][k - 1]["garr_rem"])
                w = wipe_at(sqs[o][:k])
                wwipe[k][o] = max(wwipe[k].get(o, 0), w if w else 99)
                ownat[k].setdefault(o, []).append(sqs[o][w - 1]["own_surv"] if w else 0.0)
    rb_line = []
    for k in (1, 2, 3):
        bo = sorted(OWN, key=lambda o: (round(worst[k][o], 6), wwipe[k][o], -sum(ownat[k][o]) / len(ownat[k][o])))
        rb_line.append(f"k={k}: {bo[0]} {worst[k][bo[0]]:.3f}" + (f" [wiped by rally {wwipe[k][bo[0]]} vs all 4]" if worst[k][bo[0]] < 1e-6 else "") + f" (60-40-0 {worst[k]['60-40-0']:.3f}" + (f" wipe@{wwipe[k]['60-40-0']}" if worst[k]['60-40-0'] < 1e-6 else "") + f", 5-1-4 {worst[k]['50-10-40']:.3f}" + (f" wipe@{wwipe[k]['50-10-40']}" if worst[k]['50-10-40'] < 1e-6 else "") + ")")
    P("   robust (minimise the WORST garrison remainder over the 4 enemy shapes): " + " | ".join(rb_line))
    P("   best-shape counts over 4 enemy shapes: " + " | ".join(f"k={k}: " + ", ".join(f"{o} x{n}" for o, n in cnt[k].most_common()) for k in (1, 2, 3)))


def detail_block(s, sc, ru, rb, B):
    P(f"-- detail {s.split()[0]} | {sc} | {ru} | B={B}:  garrison remaining fraction after rally 1 / 2 / 3 (W = garrison wiped & rally survived, * = rally army wiped) ; own survivors")
    for es in ENS:
        P(f"   enemy {es}")
        for o in OWN:
            sq = seq(s, sc, ru, es, rb, o, B)
            P(f"      {o:8s} " + "  ".join(f"{r['garr_rem']:.3f}{'W' if r['win'] else ('*' if not r['own_alive'] else ' ')}" for r in sq) +
              "   own " + " ".join(f"{r['own_surv']:.2f}" for r in sq))


P("# Multi-rally recheck (model-based, rt06_model copy; captains only; divisor reading, X1).")
P("# Rally i fights the garrison's survivors of rally i-1 (absolute numbers); own army fresh each rally (total 1).")
P("# B = garrison size / rally size. 'wiped' = garrison total <= 1e-9 with the rally army alive. Extra B 0.5 / 0.75 added for context.")
P("# Own shapes: " + ", ".join(OWN) + " (I-L-M, 10 % units)")
for rb in (False, True):
    P("")
    P("#" * 100)
    P("# SECTION " + ("A: Mo/Me fixed from the initial garrison shape (as specified)" if not rb else
                      "B: SENSITIVITY: Mo/Me recomputed every rally for the garrison that is left (class-presence 'needs' rows switch off)"))
    P("#" * 100)
    for s in SETS:
        for sc in ("stack", "side"):
            for ru in RULES:
                for B in REQ_B + EXTRA_B:
                    best_block(s, sc, ru, rb, B)
    if not rb:
        P("")
        P("#" * 100)
        P("# DETAIL TABLES (section A)")
        P("#" * 100)
        for s in SETS:
            for sc in ("stack", "side"):
                for ru in RULES:
                    for B in REQ_B:
                        detail_block(s, sc, ru, rb, B)

# ---------------------------------------------------------------- wipe-index section (A only)
P("")
P("#" * 100)
P("# WIPE INDEX (section A): rally number at which the garrison is first wiped with the rally army still alive ('-' = not within 3 rallies)")
P("# columns = enemy garrison shape 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 ; also: rally-1 remainder in brackets")
P("#" * 100)
for s_ in SETS:
    for sc in ("stack", "side"):
        for ru in RULES:
            for B in REQ_B:
                P(f"-- {s_.split()[0]} | {sc} | {ru} | B={B}")
                for o in OWN:
                    cells = []
                    for es in ENS:
                        sq = seq(s_, sc, ru, es, False, o, B)
                        w = wipe_at(sq)
                        cells.append(f"{(str(w) if w else '-'):>1} [{sq[0]['garr_rem']:.2f}]")
                    P(f"   {o:8s} " + "   ".join(cells))


# ---------------------------------------------------------------- compact robust table (A only)
P("")
P("#" * 100)
P("# COMPACT ROBUST TABLE (section A): per (set, scope, ambush rule): robust-best own shape for each B and k, as  best[worst-case garrison remainder | 6-4-0's | 5-1-4's]")
P("# (worst case = max over the 4 garrison shapes; 0.00 = wiped by that rally in all 4 cases; ties broken by earlier wipe, then own survivors)")
P("#" * 100)
def robust_cell(s_, sc, ru, B, k):
    worst = {}; wwipe = {}; ownat = {}
    for es in ENS:
        for o in OWN:
            sq = seq(s_, sc, ru, es, False, o, B)
            worst[o] = max(worst.get(o, 0.0), sq[k - 1]["garr_rem"])
            w = wipe_at(sq[:k])
            wwipe[o] = max(wwipe.get(o, 0), w if w else 99)
            ownat.setdefault(o, []).append(sq[w - 1]["own_surv"] if w else 0.0)
    bo = sorted(OWN, key=lambda o: (round(worst[o], 6), wwipe[o], -sum(ownat[o]) / len(ownat[o])))
    return bo[0], worst[bo[0]], worst["60-40-0"], worst["50-10-40"]
for s_ in SETS:
    for sc in ("stack", "side"):
        for ru in RULES:
            P(f"{s_.split()[0]} | {sc:5s} | {ru:8s}")
            for B in REQ_B:
                cells = []
                for k in (1, 2, 3):
                    b, wv, w640, w514 = robust_cell(s_, sc, ru, B, k)
                    cells.append(f"k{k}: {b}[{wv:.2f}|{w640:.2f}|{w514:.2f}]")
                P(f"     B={B}:  " + "  ".join(cells))

# sensitivity A vs B
P("")
P("# Sensitivity of section A vs section B: max |difference| in garrison remainder, and cases where the best shape changes")
chg = 0; tot = 0; mx = 0.0
for s in SETS:
    for sc in ("stack", "side"):
        for ru in RULES:
            for B in REQ_B + EXTRA_B:
                for es in ENS:
                    for k in (1, 2, 3):
                        a = {o: seq(s, sc, ru, es, False, o, B) for o in OWN}
                        b = {o: seq(s, sc, ru, es, True, o, B) for o in OWN}
                        ba = min(OWN, key=lambda o: rank_key(a[o], k)); bb = min(OWN, key=lambda o: rank_key(b[o], k))
                        tot += 1; chg += (ba != bb)
                        for o in OWN:
                            mx = max(mx, abs(a[o][k-1]["garr_rem"] - b[o][k-1]["garr_rem"]))
P(f"  best-shape changes in {chg} of {tot} (set, scope, rule, B, enemy shape, k) cells; max |dRemainder| = {mx:.3f}")
open("multirally.out.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines[:60]))
