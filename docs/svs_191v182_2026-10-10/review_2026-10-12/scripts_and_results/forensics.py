"""Proc and counter forensics for the 25 SvS reports (191 v 182, 10-11 Oct 2026). REPORT ONLY, reads CSVs, fits nothing.
Run: py forensics.py  (from anywhere)."""
import csv, io, json, math, sys
from collections import defaultdict, OrderedDict
from pathlib import Path

ROOT = Path(r"E:/WOS/Battle Simulator")
DATA = ROOT / "wos_sim" / "data" / "experiments" / "191v182 SvS"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "docs" / "svs_191v182_2026-10-10"))


def rd(name):
    return list(csv.DictReader(io.open(DATA / name, encoding="utf-8-sig")))


def num(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None


idx = {r["report_id"]: r for r in rd("REPORT_INDEX.csv")}
tot = {(r["report_id"], r["side"]): r for r in rd("SIDE_TOTALS.csv")}
skills = defaultdict(dict)
for r in rd("SKILLS.csv"):
    skills[(r["report_id"], r["side"])][(r["hero"], r["slot"][-1])] = (num(r["triggers"]), num(r["kills"]))
troops = defaultdict(dict)
for r in rd("TROOP_SKILL_COUNTERS.csv"):
    nm = r["name"] or r["skill"]
    troops[(r["report_id"], r["side"])][nm] = (num(r["triggers"]), num(r["kills"]), r["level"], r["status"])
pc = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))
for r in rd("PARTICIPANT_CLASS_ROWS.csv"):
    k = (r["report_id"], r["side"])
    c = r["troop_type"]
    f = lambda x: num(x) or 0
    pc[k][c][0] += f(r["losses"]) + f(r["injured"]) + f(r["lightly_injured"]) + f(r["survivors"])
    pc[k][c][1] += f(r["survivors"])
    pc[k][c][2] += f(r["kills"])

import engine_replay  # noqa: E402  (build(): class counts, read only)
B = {b["id"]: b for b in engine_replay.build()}

IDS = sorted(idx)
SIDES = ("attacker", "defender")
OTHER = {"attacker": "defender", "defender": "attacker"}


def inter(ivs):
    lo = max(a for a, b in ivs)
    hi = min(b for a, b in ivs)
    return (lo, hi)


def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def p_two(k, n, p):
    """two-sided-ish: min(P(X<=k), P(X>=k)) for Bin(n,p)"""
    n = int(round(n))
    if n <= 0:
        return 0.0 if k > 0 else 1.0
    if k > n:
        return 0.0
    lo = binom_cdf(k, n, p)
    hi = 1 - binom_cdf(k - 1, n, p) if k > 0 else 1.0
    return min(lo, hi)


def cadence_iv(k, n):
    """k fires of an every-n-turns (end of cycle) clock -> turns in [n k, n k + n - 1]"""
    return (n * k, n * k + n - 1)


rows_out = []
battle_T = {}
for bid in IDS:
    ivs, src = [], []
    for side in SIDES:
        sk = skills[(bid, side)]
        if ("Aisling", "2") in sk and sk[("Aisling", "2")][0] is not None:
            k = sk[("Aisling", "2")][0]
            ivs.append(cadence_iv(k, 3)); src.append(f"{side[:3]} Aisling S2={k} -> {cadence_iv(k, 3)}")
        if ("Ursar", "2") in sk and sk[("Ursar", "2")][0] is not None:
            k = sk[("Ursar", "2")][0]
            ivs.append(cadence_iv(k, 2)); src.append(f"{side[:3]} Ursar S2={k} -> {cadence_iv(k, 2)}")
        if ("Hank", "3") in sk and sk[("Hank", "3")][0] is not None:
            k = sk[("Hank", "3")][0]
            ivs.append(cadence_iv(k, 4)); src.append(f"{side[:3]} Hank S3={k} -> {cadence_iv(k, 4)}")
    T = inter(ivs) if ivs else None
    battle_T[bid] = T
    print(f"{bid} win={idx[bid]['winner'][:3]} T={T}  " + "; ".join(src))

print()
print("=== per side, class-tied counters -> class alive spans (turns or strikes) ===")
for bid in IDS:
    T = battle_T[bid]
    Tm = (T[0] + T[1]) / 2 if T and T[0] <= T[1] else None
    for side in SIDES:
        sk = skills[(bid, side)]; tr = troops[(bid, side)]
        win = idx[bid]["winner"] == side
        out = []
        if ("Aisling", "3") in sk:
            k = sk[("Aisling", "3")][0]; k2 = sk[("Aisling", "2")][0]
            out.append(f"AisS3={k}(MM attacks {cadence_iv(k, 3)}) vs S2={k2}")
        if ("Ursar", "3") in sk:
            k = sk[("Ursar", "3")][0]
            out.append(f"UrsS3={k}(Lan attacks {cadence_iv(k, 2)})")
        if ("Hank", "2") in sk:
            k = sk[("Hank", "2")][0]
            out.append(f"HankS2={k}(Inf attacks {cadence_iv(k, 5)})")
        if ("Viveca", "2") in sk:
            k = sk[("Viveca", "2")][0]
            out.append(f"VivS2={k}(~{k / 0.2:.0f} MM strikes)")
        for nm, p in (("Crystal Gunpowder", 0.30), ("Volley", 0.10), ("Ambusher", 0.20), ("Crystal Lance", 0.15)):
            v = tr.get(nm)
            k = v[0] if v else 0
            if v and v[0] is None:
                out.append(f"{nm}=null")
                continue
            out.append(f"{nm}={k}(~{k / p:.0f})")
        print(f"{bid} {side[:3]} {'WIN ' if win else 'lose'} T~{Tm}: " + "; ".join(out))

print()
print("=== T12 member counters (count, level, level/count) ===")
for bid in IDS:
    line = []
    for side in SIDES:
        tr = troops[(bid, side)]
        seg = []
        for nm in ("Indomitable Wall", "Meridian Phalanx", "Starfire"):
            v = tr.get(nm)
            if not v:
                seg.append(f"{nm[:2]}=absent"); continue
            k, _, lv, st = v
            lv = num(lv)
            seg.append(f"{nm[:2]}={k}" + (f"/L{lv}({lv / k:.2f})" if lv and k else ""))
        line.append(side[:3] + " " + " ".join(seg))
    T = battle_T[bid]
    print(bid, f"T={T}", " | ".join(line))

print()
print("=== pooled tests ===")
# GP and Volley on winners vs losers; per-turn rates
def T_mid(bid):
    T = battle_T[bid]; return (T[0] + T[1]) / 2
uniq = [b for b in IDS if b not in ("B00013", "B00017")]
gp_w = v_w = t_w = 0
for bid in uniq:
    for side in SIDES:
        tr = troops[(bid, side)]
        g = (tr.get("Crystal Gunpowder") or (0,))[0] or 0
        v = (tr.get("Volley") or (0,))[0]
        win = idx[bid]["winner"] == side
        print(f"{bid} {side[:3]} {'W' if win else 'L'} T={T_mid(bid):5.1f} GP={g:3d} ({g / T_mid(bid):.2f}/t) Volley={v} ({(v or 0) / T_mid(bid):.2f}/t) Shield={(tr.get('Crystal Shield') or (0,))[0]} ({((tr.get('Crystal Shield') or (0,))[0] or 0) / T_mid(bid):.2f}/t)")

print()
print("=== winners: per-class survivors (visible rows) vs enemy bursts, enemy Lancer share, enemy Ambusher ===")
CL3 = ("Infantry", "Lancer", "Marksman")
for bid in uniq:
    side = idx[bid]["winner"]; en = OTHER[side]
    p = pc[(bid, side)]
    surv = {c: (p[c][1] / p[c][0] * 100 if p[c][0] else None) for c in CL3}
    form = B[bid][side[:3]]["formation"]; eform = B[bid][en[:3]]["formation"]
    esk = skills[(bid, en)]; etr = troops[(bid, en)]
    ais3 = esk.get(("Aisling", "3"), (None,))[0]; viv2 = esk.get(("Viveca", "2"), (None,))[0]
    eamb = (etr.get("Ambusher") or (0,))[0]
    dead = [c for c in CL3 if surv[c] == 0]
    alive = [c for c in CL3 if surv[c] and surv[c] > 0]
    s = " ".join(f"{c[:3]} {form[c]*100:4.1f}% -> " + ("n/v" if surv[c] is None else f"{surv[c]:5.1f}%") for c in CL3)
    print(f"{bid} {side[:3]} {s} | wiped={','.join(x[:3] for x in dead) or '-'} | enemy AisS3={ais3} VivS2={viv2} Amb={eamb} enemyLan={eform['Lancer']*100:.1f}%")

print()
print("=== kills: skill and proc share of each side's kills (kills = enemy losses + injured) ===")
for bid in uniq:
    for side in SIDES:
        en = OTHER[side]
        et = tot[(bid, en)]
        kills = (num(et["losses"]) or 0) + (num(et["injured"]) or 0)
        sk = skills[(bid, side)]; tr = troops[(bid, side)]
        capk = sum((v[1] or 0) for v in sk.values())
        cap_detail = ", ".join(f"{h} S{s}={v[1]}" for (h, s), v in sk.items() if v[1])
        prock = {nm: (tr.get(nm) or (0, 0))[1] or 0 for nm in ("Crystal Gunpowder", "Crystal Lance")}
        pk = sum(prock.values())
        p = pc[(bid, side)]
        vk = sum(p[c][2] for c in CL3)
        cls = " ".join(f"{c[:3]}={p[c][2] / vk * 100:4.1f}%" for c in CL3 if vk) if vk else "n/v"
        print(f"{bid} {side[:3]} {'W' if idx[bid]['winner']==side else 'L'} kills={kills:7d} captain={capk:7d} ({capk/kills*100:4.1f}%) [{cap_detail}] GP={prock['Crystal Gunpowder']} CL={prock['Crystal Lance']} ({pk/kills*100:4.1f}%) skills+procs={(capk+pk)/kills*100:4.1f}% | visible kills by class: {cls}")

print()
print("=== Crystal Shield ceiling: one 37.5% roll per enemy class attack on own Infantry ===")
def bin_sf(k, n, p):
    n = int(round(n));
    return 1 - binom_cdf(k - 1, n, p) if k > 0 else 1.0
for bid in uniq:
    Tm = T_mid(bid)
    for side in SIDES:
        en = OTHER[side]
        sh = (troops[(bid, side)].get("Crystal Shield") or (0,))[0] or 0
        ef = B[bid][en[:3]]["formation"]
        ncls = sum(1 for c in CL3 if ef[c] > 0)
        etr = troops[(bid, en)]; esk = skills[(bid, en)]
        ev = (etr.get("Volley") or (0,))[0] or 0
        eb = (esk.get(("Aisling", "3"), (0,))[0] or 0) + (esk.get(("Viveca", "2"), (0,))[0] or 0)
        mx = ncls * Tm + ev + eb
        ratio = sh / (0.375 * mx)
        flag = "EXCEEDS" if ratio > 1 else ""
        print(f"{bid} {side[:3]} Shield={sh:3d} T={Tm:5.1f} enemyClasses={ncls} max events={mx:6.1f} -> expected<= {0.375*mx:5.1f}  ratio={ratio:4.2f} P(X>=obs|max)={bin_sf(sh, mx, 0.375):.3g} {flag}")

print()
print("=== pooled chance-proc tests ===")
# Volley vs GP pooled on all sides
V = G = 0
for bid in uniq:
    for side in SIDES:
        tr = troops[(bid, side)]
        V += (tr.get("Volley") or (0,))[0] or 0
        G += (tr.get("Crystal Gunpowder") or (0,))[0] or 0
print(f"all sides: Volley {V}, Gunpowder {G}, ratio {V / G:.3f} (both per own Marksman strike: 0.10/0.30 = 0.333; with volley strikes re-rolling GP 0.303)")
# Aisling-S3-dated losing sides
dated = []
for bid in uniq:
    for side in SIDES:
        sk = skills[(bid, side)]
        if ("Aisling", "3") in sk and sk[("Aisling", "3")][0] < sk[("Aisling", "2")][0]:
            k3 = sk[("Aisling", "3")][0]; span = 3 * k3 + 1
            tr = troops[(bid, side)]
            dated.append((bid, side, span, T_mid(bid), (tr.get("Crystal Gunpowder") or (0,))[0] or 0, (tr.get("Volley") or (0,))[0] or 0))
gs = sum(d[4] for d in dated); vs = sum(d[5] for d in dated); sp = sum(d[2] for d in dated); tt = sum(d[3] for d in dated)
print("Aisling-S3-dated losing sides:", [(d[0], d[1][:3], d[2], d[3], d[4], d[5]) for d in dated])
print(f"  GP {gs}: per MM-alive turn {gs/sp:.3f} (span {sp}), per battle turn {gs/tt:.3f} (T {tt}); z(span,0.30)={(gs-0.3*sp)/math.sqrt(sp*0.21):.2f}, z(T,0.30)={(gs-0.3*tt)/math.sqrt(tt*0.21):.2f}")
print(f"  Volley {vs}: per MM-alive turn {vs/sp:.3f}, per battle turn {vs/tt:.3f}; z(span,0.10)={(vs-0.1*sp)/math.sqrt(sp*0.09):.2f}, z(T,0.10)={(vs-0.1*tt)/math.sqrt(tt*0.09):.2f}")
for d in dated:
    bid, side, span, Tm, g, v = d
    print(f"   {bid} {side[:3]}: GP {g} P(GP|span)={p_two(g, span, 0.3):.3f} P(GP|T)={p_two(g, Tm, 0.3):.3g}; Volley {v} P(V|span)={p_two(v, span, 0.1):.3g} P(V|T)={p_two(v, Tm, 0.1):.3g}")
# Ursar-S3-dated Lancer sides
print("Ursar S3 dated sides (S3 < S2): Ambusher and Crystal Lance vs the S3 span and vs T")
A = Cn = spn = TT = 0
for bid in uniq:
    for side in SIDES:
        sk = skills[(bid, side)]
        if ("Ursar", "3") in sk:
            k3 = sk[("Ursar", "3")][0]; k2 = sk[("Ursar", "2")][0]
            tr = troops[(bid, side)]
            a = (tr.get("Ambusher") or (0,))[0] or 0
            c = (tr.get("Crystal Lance") or (0,))[0]
            span = 2 * k3 + 0.5
            Tm = T_mid(bid)
            tag = "S3<S2" if k3 < k2 else "S3=S2"
            print(f"   {bid} {side[:3]} {tag} UrsS3={k3} span={span} T={Tm} Ambusher={a} P|span={p_two(a, span, 0.2):.3g} P|T={p_two(a, Tm, 0.2):.3g}  CrystalLance={c}" + (f" P|span={p_two(c, span, 0.15):.3g} P|T={p_two(c, Tm, 0.15):.3g}" if c is not None else ""))
            if k3 < k2:
                A += a; spn += span; TT += Tm; Cn += (c or 0)
print(f"  pooled (S3<S2 sides): Ambusher {A} vs span {spn} (exp {0.2*spn:.1f}) vs T {TT} (exp {0.2*TT:.1f}); Crystal Lance {Cn} (exp span {0.15*spn:.1f}, T {0.15*TT:.1f})")
