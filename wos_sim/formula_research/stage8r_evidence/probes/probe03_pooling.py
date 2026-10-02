"""probe03: which dealer-count pooling law do the multi-unit Type-1 battles obey?

Family (continuum, one class per side, equal per-unit clocks up to a ratio r):
    dA/dt = -beta  * B**p        dB/dt = -alpha * A**p
  => A**(1+p) - A0**(1+p) = r * (B**(1+p) - B0**(1+p)),   r = beta/alpha
  p = 1   : Lanchester square law ("linear pooling", the army router's law)
  p = 1/2 : the lab law's sqrt(N_dealer) pooling taken literally

Part 1  NanoMart 100/200/250/300 v 200 T6 Infantry, NO heroes (survivor counts):
        fit (p, r) jointly; report each p's best r and residuals.
Part 2  army-scale rows (exp1/2/7 same-class; exp4/4b, exp5/X2, exp3a/X1 cross-
        class pairs): implied class-pair constant R = (1 - f**(1+p)) / S under p=1
        and p=1/2, where S is the PANEL ratio (bases cancel within a pair).
Part 3  NanoMart Vulcanus-clocked series: turn counts vs the continuum duration
        under p=1 and under p=1/2 with fixed per-unit normalisation.
All inputs are read from the corpus JSON / the exp*.json files; nothing is fitted
to real (Type-2) battles.
"""
import json
import math
import os

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))  # the repo root (path only; was a hard-coded checkout path)
EXP = os.path.join(REPO, "wos_sim", "data", "experiments")
CORPUS = os.path.join(EXP, "_corpus", "TYPE1_CORPUS.json")


def final_survivors(A0, B0, r, p):
    """continuum end state: returns (winner, survivors)."""
    lhs = A0 ** (1 + p) - r * B0 ** (1 + p)
    if lhs > 0:
        return "A", lhs ** (1 / (1 + p))
    return "B", (B0 ** (1 + p) - A0 ** (1 + p) / r) ** (1 / (1 + p))


def part1(rows):
    print("PART 1  NanoMart N v 200 T6 Infantry, no heroes (survivor counts)")
    data = []
    for r in rows:
        if r["folder"] == "NanoMart" and r["id"] in (
                "NanoMart_100_NoHero", "NanoMart_200_NoHero", "NanoMart_250_NoHero",
                "NanoMart_300_NoHero"):
            A0 = r["attacker"]["classes"][0]["count"]
            B0 = r["defender"]["classes"][0]["count"]
            w = "A" if r["outcome"]["winner"] == "attacker" else "B"
            s = (r["attacker"] if w == "A" else r["defender"])["casualties"]["survivors"]
            data.append((A0, B0, w, s))
    data.sort()
    print("  observed:", data)
    best = None
    for pi in range(20, 151):
        p = pi / 100
        for ri in range(800, 1301):
            rr = ri / 1000
            err = 0.0
            for A0, B0, w, s in data:
                ww, ss = final_survivors(A0, B0, rr, p)
                if ww != w:
                    err += 1e6
                err += (ss - s) ** 2
            if best is None or err < best[0]:
                best = (err, p, rr)
    print(f"  joint best: p={best[1]:.2f} r={best[2]:.3f}  rms={math.sqrt(best[0]/len(data)):.2f} troops")
    for p in (0.5, 1.0):
        bb = None
        for ri in range(500, 2001):
            rr = ri / 1000
            err = sum((final_survivors(A0, B0, rr, p)[1] - s) ** 2 +
                      (1e6 if final_survivors(A0, B0, rr, p)[0] != w else 0)
                      for A0, B0, w, s in data)
            if bb is None or err < bb[0]:
                bb = (err, rr)
        preds = [(A0, B0, w, s, *final_survivors(A0, B0, bb[1], p)) for A0, B0, w, s in data]
        print(f"  p={p}: best r={bb[1]:.3f}: " + "; ".join(
            f"{A0}v{B0} obs {w}{s} pred {pw}{ps:.1f}" for A0, B0, w, s, pw, ps in preds))
    # r implied separately by each row under p=1 (should be one number if p=1 holds)
    print("  r implied row by row under p=1 (one r if the square law held):")
    for A0, B0, w, s in data:
        if w == "A":
            r1 = (A0 ** 2 - s ** 2) / B0 ** 2
        else:
            r1 = A0 ** 2 / (B0 ** 2 - s ** 2)
        print(f"     {A0}v{B0}: r = {r1:.3f}")


def load(name):
    return json.load(open(os.path.join(EXP, name), encoding="utf-8"))


def pan(d, side, cls):
    x = d[side]
    st = x.get("stats_pct")
    if st is None:
        st = d[side].get("stats_pct_LEFT_side") or d[side].get("stats_pct_RIGHT_side")
    p = st[cls]
    return [1 + p[k] / 100 for k in ("Attack", "Lethality", "Defense", "Health")]


def S_ratio(att, de):
    """beta/alpha from panels only: (A_d L_d D_d H_d)/(A_a L_a D_a H_a)"""
    return (de[0] * de[1] * de[2] * de[3]) / (att[0] * att[1] * att[2] * att[3])


def part2():
    print("\nPART 2  army-scale lab battles (hero-free / skill-free)")
    cases = [
        ("exp1  Inf->Inf 20k", "exp1_mirror_20k.json", "Infantry", "Infantry", 4837 / 20000),
        ("exp2  Inf->Inf  2k", "exp2_mirror_2k.json", "Infantry", "Infantry", 484 / 2000),
        ("exp7  Inf->Inf 20k garrison", "exp7_alliance_garrison_mirror_20k.json", "Infantry", "Infantry", 6043 / 20000),
        ("exp4  Inf->Lan 10k", "exp4_inf_vs_lancer.json", "Infantry", "Lancer", 4536 / 10000),
        ("exp4b Inf->Lan 10k", "exp4b_inf_vs_lancer_mueller_updated.json", "Infantry", "Lancer", 4282 / 10000),
        ("exp5  Inf->MM  10k", "exp5_inf_vs_marksman.json", "Infantry", "Marksman", 488 / 10000),
        ("X2    Inf->MM  10k", "expX2_inf_vs_mm_10k.json", "Infantry", "Marksman", 9841 / 10000),
        ("exp3a Lan->MM  10k", "exp3a_lancer.json", "Lancer", "Marksman", 4205 / 10000),
        ("X1    Lan->MM  10k", "expX1_lan_vs_mm_10k.json", "Lancer", "Marksman", 3013 / 10000),
    ]
    out = {}
    print(f"  {'battle':30} {'S(panels)':>9} {'f obs':>7} | {'R p=1':>7} {'R p=1/2':>8}")
    for label, fn, ca, cd, f in cases:
        d = load(fn)
        if fn == "exp3a_lancer.json":
            att = [1 + d["attacker"]["stats_pct_LEFT_side"][ca][k] / 100 for k in ("Attack", "Lethality", "Defense", "Health")]
            de = [1 + d["defender"]["stats_pct_RIGHT_side"][cd][k] / 100 for k in ("Attack", "Lethality", "Defense", "Health")]
        else:
            att, de = pan(d, "attacker", ca), pan(d, "defender", cd)
        S = S_ratio(att, de)
        R1 = (1 - f ** 2) / S
        R5 = (1 - f ** 1.5) / S
        out[label.split()[0]] = (S, f, R1, R5)
        print(f"  {label:30} {S:9.4f} {f:7.4f} | {R1:7.4f} {R5:8.4f}")
    print("\n  same-class rows: R should be exactly 1 if the law and the panels are complete")
    for k in ("exp1", "exp2", "exp7"):
        S, f, R1, R5 = out[k]
        print(f"    {k}: R(p=1) = {R1:.4f}   R(p=1/2) = {R5:.4f}   "
              f"(pred f with R=1: p=1 {math.sqrt(max(0, 1 - S)):.4f}, p=1/2 {max(0, 1 - S) ** (2 / 3):.4f}; obs {f:.4f})")
    print("\n  cross-class pairs: the two battles of a pair should give the SAME R")
    for a, b in (("exp4", "exp4b"), ("exp5", "X2"), ("exp3a", "X1")):
        Sa, fa, R1a, R5a = out[a]
        Sb, fb, R1b, R5b = out[b]
        print(f"    {a:5}/{b:5}: p=1 {R1a:.4f}/{R1b:.4f} (diff {100 * (R1a / R1b - 1):+.2f}%)   "
              f"p=1/2 {R5a:.4f}/{R5b:.4f} (diff {100 * (R5a / R5b - 1):+.2f}%)")
    # same-class factor under p = 1/2: is it the same for exp1 and exp7?
    print("\n  attacker-side factor F needed under p=1/2 (r_needed = S / F):")
    for k in ("exp1", "exp7"):
        S, f, R1, R5 = out[k]
        print(f"    {k}: F = {1 / R5:.4f}")
    return out


def part3(rows):
    print("\nPART 3  NanoMart Vulcanus-clocked N v 200 series: observed turns")
    keep = ("NanoMart_100_Vulcanus", "NanoMart_200_Vulcanus", "NanoMart_250_Vulcanus",
            "NanoMart_300_Vulcanus", "NanoMart_10v10_SeoYoonlvl3_Vulcanus",
            "NanoMart_100_SeoYoonlvl3_Vulcanus")
    for r in rows:
        if r["id"] in keep:
            A0 = r["attacker"]["classes"][0]["count"]
            B0 = r["defender"]["classes"][0]["count"]
            sa = r["attacker"]["casualties"]["survivors"]
            sb = r["defender"]["casualties"]["survivors"]
            tr = r["outcome"]["turns_range"]
            print(f"  {r['id']:42} {A0}v{B0} winner={r['outcome']['winner'][:3]} surv A={sa} B={sb} turns={tr}")
    print("  1v1 T6 Inf mirror in the same regime (NanoMart): see corpus rows below")
    for r in rows:
        if r["folder"] == "NanoMart" and "1v1_T6" in r["id"]:
            print(f"    {r['id']:60} turns={r['outcome']['turns_range']} winner={r['outcome']['winner']}")

    def duration(A0, B0, r, p, t1, dt=0.01):
        """continuum time until one side is gone; alpha = 1/t1 (A kills B),
        beta = r/t1. N**p pooling with f(1)=1 normalisation (1v1 lasts t1)."""
        A, B, t = float(A0), float(B0), 0.0
        while A > 0 and B > 0 and t < 1e6:
            dA = -(r / t1) * B ** p * dt
            dB = -(1 / t1) * A ** p * dt
            A += dA
            B += dB
            t += dt
        return t
    print("\n  continuum durations in units of the 1v1 clock t1 (r chosen from Part 1 fits):")
    for p, rr in ((1.0, 1.0), (0.5, 1.0)):
        for A0, B0 in ((100, 200), (250, 200), (300, 200)):
            print(f"    p={p} r={rr} {A0}v{B0}: T = {duration(A0, B0, rr, p, 1.0, dt=0.0005 if p == 1 else 0.01):8.3f} t1")


def main():
    rows = json.load(open(CORPUS, encoding="utf-8"))["rows"]
    part1(rows)
    part2()
    part3(rows)


if __name__ == "__main__":
    main()
