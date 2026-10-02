"""probe09: frozen predictions for the proposed lab tests (STAGE8R_DESIGN.md s6).

T1  unequal-count hero-free Infantry battle 3:2 (same two accounts), at
    N_b = 200 / 2,000 / 20,000: attacker survivor fraction under
    p = 1 (linear pooling) and p = 1/2 (sqrt pooling, with or without C-normalisation),
    for r = 1.000 and for the NanoMart fit r = 0.997.
T2  N Gatot-led dealers (ordinary T6 Infantry, AV01 attacker panel) vs ONE naked-H
    T1 Infantry target (AV01 defender panel, no hero): turns to the kill for
    N = 1..32 under sqrt(N) and N pooling (stage6 law, ceil).
T4  Gatot-led T6 Infantry dealer (AV01 panel) vs ONE naked Lancer target at T2/T3/T6:
    G_l(Lancer) = Infantry fallback (today) vs the class-independent hidden-base
    reading (G_l = m(tier) / [D*H(tier)/D*H(T1)], m from the Infantry toughness column).
T5  naked T1 Lancer -> naked T1 Lancer and naked T1 Marksman -> naked T1 Lancer, 1v1:
    clock with today's factorised cells vs the passive-corrected cells (probe08).
Read-only.
"""
import math

from wos_sim.formula_research import stage6_tables as t6
from wos_sim.formula_research.stage4_common import base_stats


def frac(A0, B0, r, p):
    lhs = A0 ** (1 + p) - r * B0 ** (1 + p)
    return (lhs ** (1 / (1 + p))) / A0 if lhs > 0 else 0.0


def t1():
    print("T1  3:2 unequal counts, attacker survivor fraction (scale-free in the continuum)")
    for r in (1.000, 0.997):
        print(f"    r={r}: p=1 (linear) {frac(3, 2, r, 1.0):.4f}   p=1/2 (sqrt) {frac(3, 2, r, 0.5):.4f}")
    for nb in (200, 2000, 20000):
        na = nb * 3 // 2
        print(f"    {na} v {nb}: survivors p=1 {frac(na, nb, 0.997, 1.0)*na:8.0f}   p=1/2 {frac(na, nb, 0.997, 0.5)*na:8.0f}")


def t2():
    print("\nT2  N Gatot-led T6 Infantry dealers vs ONE T1 Infantry target (no hero), turns (ceil)")
    dealer = {"cls": "Infantry", "tier": 6, "fc": 1, "panel": {"Attack": 172.8, "Defense": 170.8, "Lethality": 10.0, "Health": 2.0}}
    target = {"cls": "Infantry", "tier": 1, "fc": 1, "panel": {"Attack": 155.2, "Defense": 145.2, "Lethality": 0.0, "Health": 0.0}}
    t, meta = t6.predict_turns_1v1(dealer, target)
    print(f"    1v1 clock t_unit = {t:.2f} (K={meta['K']}, G_w={meta['G_w']:.3f}, G_l={meta['G_l']})")
    for n in (1, 2, 4, 8, 16, 32):
        print(f"    N={n:>2}: sqrt(N) pooling {math.ceil(t / math.sqrt(n)):4d}   linear pooling {math.ceil(t / n):4d}")


def t4():
    print("\nT4  Gatot-led T6 Infantry dealer vs ONE naked Lancer target, turns (ceil)")
    dealer = {"cls": "Infantry", "tier": 6, "fc": 1, "panel": {"Attack": 172.8, "Defense": 170.8, "Lethality": 10.0, "Health": 2.0}}
    m_inf = {t: (base_stats("Infantry", t)[1] * base_stats("Infantry", t)[3]) / 24.0 * t6.G_L["Infantry"][t]["value"]
             for t in (1, 2, 3, 6)}
    for tier in (2, 3, 6):
        target = {"cls": "Lancer", "tier": tier, "fc": 1, "panel": {}}
        t_now, meta = t6.predict_turns_1v1(dealer, target)
        a, d, l, h = base_stats("Lancer", tier)
        a1, d1, l1, h1 = base_stats("Lancer", 1)
        gl_hidden = m_inf[tier] / ((d * h) / (d1 * h1))
        t_hid = t_now / meta["G_l"] * gl_hidden
        print(f"    T{tier}: today G_l={meta['G_l']:.3f} ({meta['G_l_status']}) -> {math.ceil(t_now):4d} turns;   "
              f"hidden-base G_l={gl_hidden:.3f} -> {math.ceil(t_hid):4d} turns")


def t5():
    print("\nT5  naked T1 1v1 clocks (no panel), K x D*H/(A*L), turns (ceil)")
    meas = {k: v["value"] for k, v in t6.K_CELLS.items()}
    g_lan = meas[("Infantry", "Lancer")] * 1.10
    f_lan = math.sqrt((meas[("Lancer", "Marksman")] * 1.10 / meas[("Infantry", "Marksman")]) *
                      (meas[("Lancer", "Infantry")] / meas[("Infantry", "Infantry")]))
    f_mm = math.sqrt((meas[("Marksman", "Infantry")] * 1.10 / meas[("Infantry", "Infantry")]) *
                     (meas[("Marksman", "Marksman")] / meas[("Infantry", "Marksman")]))
    for d, f in (("Lancer", f_lan), ("Marksman", f_mm)):
        a, _, l, _ = base_stats(d, 1)
        _, dd, _, hh = base_stats("Lancer", 1)
        k_now = t6.K(d, "Lancer")[0]
        k_new = f * g_lan
        print(f"    {d[:3]}->Lan: today K={k_now:7.2f} -> {math.ceil(k_now*dd*hh/(a*l)):3d} turns;   "
              f"passive-corrected K={k_new:7.2f} -> {math.ceil(k_new*dd*hh/(a*l)):3d} turns")


if __name__ == "__main__":
    t1()
    t2()
    t4()
    t5()
