"""probe04: what do the lab law's per-cell constants say about the formula?

(a) re-derive the frozen K / G_w / G_l cells from the corpus with the repo's own
    derive functions (stage5_law, stage6_tables) -- frozen vs derived drift.
(b) K factorisation K(d,t) = f(d) * g(t): residuals WITHOUT and WITH the game's
    +10 % counter passive (Master Brawler / Charge / Ranged Strike: Inf->Lan,
    Lan->MM, MM->Inf) treated as a damage multiplier that is NOT in f*g.
(c) "hidden base" reading: effective offense O(c,tier) = A*L(table) / G_w and
    effective toughness T(c,tier) = D*H(table) * G_l, each relative to T1, for
    every measured cell, per class.  If the displayed table entered the formula
    multiplicatively these ratios would equal the table products; they do not.
(d) T1 class constants: Tough(t) = g'(t)*D*H(T1), Off(d) = A*L(T1)/f'(d) with the
    passive-corrected f', g' -- and their product per class.
Read-only; prints only.
"""
import math

from wos_sim.formula_research import stage5_law as s5
from wos_sim.formula_research import stage6_tables as s6
from wos_sim.formula_research.stage4_common import base_stats

C = ("Infantry", "Lancer", "Marksman")
COUNTER = {("Infantry", "Lancer"), ("Lancer", "Marksman"), ("Marksman", "Infantry")}


def AL(c, t, fc=1):
    a, d, l, h = base_stats(c, t, fc)
    return a * l


def DH(c, t, fc=1):
    a, d, l, h = base_stats(c, t, fc)
    return d * h


def part_a():
    print("(a) frozen vs corpus-derived (repo derive functions)")
    d5 = s5.derive_from_corpus()
    for cell, v in sorted(d5["K"].items()):
        f = s6.K_CELLS.get(cell, {}).get("value") or s5.K_MEASURED.get(cell)
        print(f"   K{cell}: derived(stage5 rule) {v:8.3f}   frozen(stage6) {f}")
    print("   anchor rows (Inf->Inf within-tier):", d5["anchor_n"], "spread", tuple(round(x, 2) for x in d5["anchor_spread"]))
    print("   G_w(Inf) derived:", {t: round(v, 3) for t, v in sorted(d5["G_W"].items())})
    print("   G_l(Inf) derived:", {t: round(v, 3) for t, v in sorted(d5["G_L"].items())})
    d6 = s6.derive_from_corpus()
    print("   G_w(Lan) derived:", {t: round(v, 4) for t, v in sorted(d6["G_W_Lancer"].items())})
    print("   G_l(MM)  derived:", {t: round(v, 4) for t, v in sorted(d6["G_L_Marksman"].items())})


def Kval(d, t):
    return s6.K(d, t)


def part_b():
    print("\n(b) factorisation K(d,t) = f(d) g(t) [/1.10 on the three counter cells]")
    meas = {k: v["value"] for k, v in s6.K_CELLS.items()}
    for use_passive in (False, True):
        pas = (lambda d, t: 1.10 if (use_passive and (d, t) in COUNTER) else 1.0)
        # g(t) from the Infantry-dealer row (f(Inf) = 1 by definition)
        g = {t: meas[("Infantry", t)] * pas("Infantry", t) for t in C}
        fs = {}
        for (d, t), k in meas.items():
            if d == "Infantry":
                continue
            fs.setdefault(d, []).append((t, k * pas(d, t) / g[t]))
        tag = "WITH +10% passive" if use_passive else "no passive term "
        for d, lst in fs.items():
            vals = [v for _, v in lst]
            spread = (max(vals) / min(vals) - 1) * 100 if len(vals) > 1 else float("nan")
            print(f"   {tag}: f({d[:3]}) from " + ", ".join(f"{d[:3]}->{t[:3]} {v:.3f}" for t, v in lst)
                  + f"   spread {spread:.1f}%")
    print("   (Lan->Inf is the stage-6.6 edge-implied cell, 90.38 [90.38, 91.04]; MM->Inf band [88.71, 91.16])")


def part_c():
    print("\n(c) hidden-base reading: effective offense / toughness relative to T1 (docs FC1 table)")
    print("    offense O(t)/O(1) = [A*L(t)/A*L(1)] / G_w(t);  toughness T(t)/T(1) = [D*H(t)/D*H(1)] * G_l(t)")
    rows = []
    for c in C:
        for t, cell in sorted(s6.G_W[c].items()):
            if cell["status"] not in ("measured",) or t == 1:
                continue
            ratio = AL(c, t) / AL(c, 1)
            rows.append(("offense", c, t, ratio, cell["value"], ratio / cell["value"]))
        for t, cell in sorted(s6.G_L.get(c, {}).items()):
            if cell["status"] not in ("measured",) or t == 1:
                continue
            ratio = DH(c, t) / DH(c, 1)
            rows.append(("toughness", c, t, ratio, cell["value"], ratio * cell["value"]))
    # Marksman dealer G_w bounded [1, 1.17]
    for t in (3, 6):
        ratio = AL("Marksman", t) / AL("Marksman", 1)
        rows.append(("offense(MM, G_w in [1,1.17])", "Marksman", t, ratio, 1.0, ratio))
    for kind, c, t, tab, g, eff in sorted(rows, key=lambda r: (r[2], r[1], r[0])):
        print(f"    T{t:<2} {c:9} {kind:30} table x{tab:7.2f}   G={g:7.4f}   effective x{eff:6.2f}")
    # the measured T10-FC2 pair cell
    gl9 = s6.G_L["Infantry"][9]["value"]
    o10 = (AL("Infantry", 10, 2) / AL("Infantry", 1)) / s6.PAIR_CELLS[("Infantry", 10, 2, "Infantry", 9)]["value"]
    t9 = DH("Infantry", 9) / DH("Infantry", 1) * gl9
    print(f"    T10FC2 Infantry offense (pair cell 16.658, G_l(9)={gl9}) effective x{o10:.2f};  "
          f"T9 Infantry toughness effective x{t9:.2f}")


def part_d():
    print("\n(d) T1 class constants with the passive-corrected factorisation")
    meas = {k: v["value"] for k, v in s6.K_CELLS.items()}
    g = {"Infantry": meas[("Infantry", "Infantry")],
         "Lancer": meas[("Infantry", "Lancer")] * 1.10,
         "Marksman": meas[("Infantry", "Marksman")]}
    f = {"Infantry": 1.0,
         "Lancer": math.sqrt((meas[("Lancer", "Marksman")] * 1.10 / g["Marksman"]) *
                             (meas[("Lancer", "Infantry")] / g["Infantry"])),
         "Marksman": math.sqrt((meas[("Marksman", "Infantry")] * 1.10 / g["Infantry"]) *
                               (meas[("Marksman", "Marksman")] / g["Marksman"]))}
    for c in C:
        tough = g[c] * DH(c, 1)
        off = AL(c, 1) / f[c]
        print(f"    {c:9} Tough = g*DH = {g[c]:7.3f} x {DH(c,1):3} = {tough:7.2f}   "
              f"Off = AL/f = {AL(c,1):3} / {f[c]:.3f} = {off:6.3f}   Off*Tough = {off*tough:7.1f}")
    print("    per-unit 1v1 clock (equal panels, T1) = Tough(target)/Off(dealer) [/1.10 if counter]:")
    for d in C:
        print("     " + "  ".join(
            f"{d[:3]}->{t[:3]} {g[t]*DH(t,1)/(AL(d,1)/f[d])/(1.10 if (d,t) in COUNTER else 1):6.1f}"
            f" (K-table {Kval(d,t)[0]*DH(t,1)/AL(d,1):6.1f})" for t in C))


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
