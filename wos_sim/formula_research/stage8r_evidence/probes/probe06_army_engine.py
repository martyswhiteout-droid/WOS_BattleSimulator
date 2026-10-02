"""probe06: run the PRODUCTION army engine (pvp_turn_engine.simulate_turns, the
damage path base_strike_damage) on lab-shaped inputs, read-only.

(1) the single-troop clock: 1 naked T1 Infantry vs 1 naked T1 Infantry, and the
    T1 mirror at N = 1, 10, 1000, 100000 per side (how the engine scales).
    Lab law: one unit kills one unit in 12.524 * D*H/(A*L) = 300.6 turns.
(2) the counter passive counted twice: Inf -> Lan damage with (a) nothing,
    (b) the Master Brawler troop-skill row in the mods, (c) cm forced to 1.0.
(3) Ambusher: does a proc ADD a packet on top of the Lancer's normal attack?
(4) role asymmetry: the same 1000 v 1000 mirror, sides swapped.
"""
import random

from wos_sim.models import StatType, TroopType
from wos_sim.pvp_engine import Unit, base_strike_damage, BEST_PARAMS
from wos_sim import pvp_turn_engine as te
from wos_sim.troop_catalog import TROOP_SKILL_CATALOG

A, D, L, H = StatType.ATTACK, StatType.DEFENSE, StatType.LETHALITY, StatType.HEALTH
INF, LAN, MAR = TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN


def unit(troop, tier, n, a, d, l, h):
    return Unit(troop=troop, tier=tier, n=float(n), astat={A: a, D: d, L: l, H: h}, base_atk=a)


def part1():
    print("(1) single-troop clock and count scaling, naked T1 Infantry mirror")
    for n in (1, 10, 1000, 100000):
        r = te.simulate_turns([unit(INF, 1, n, 1, 4, 1, 6)], [unit(INF, 1, n, 1, 4, 1, 6)], [],
                              rng=random.Random(0))
        print(f"    N={n:>6}: winner={r.winner:6} turns={r.turns:5}  "
              f"att left={sum(r.a_survivors.values()):10.2f}  def left={sum(r.d_survivors.values()):10.2f}")
    print("    lab law: 1v1 mirror clock 300.6 turns (12.524 x 24); the mirror is a draw by symmetry")
    r = te.simulate_turns([unit(INF, 1, 1, 1, 4, 1, 6)], [unit(INF, 1, 1, 1, 4, 1, 6)], [],
                          params={"def_k": 1.0}, rng=random.Random(0))
    print(f"    N=1 with def_k=1.0: winner={r.winner} turns={r.turns}")
    # one-sided clock: strong attacker that cannot die (huge D,H) vs naked T1
    r = te.simulate_turns([unit(INF, 1, 1, 1, 400, 1, 600)], [unit(INF, 1, 1, 1, 4, 1, 6)], [],
                          rng=random.Random(0))
    print(f"    one-sided clock (attacker cannot die): engine kills 1 naked T1 Inf in {r.turns} turns; "
          f"lab 301")


def part2():
    print("\n(2) counter passive: Infantry -> Lancer damage per turn (engine units)")
    p = dict(BEST_PARAMS)
    p.update(te.TURN_PARAMS)
    src = te.TypeStack(INF, 1, 1.0, 1.0, {A: 1, D: 4, L: 1, H: 6}, 1.0)
    tgt = te.TypeStack(LAN, 1, 1.0, 1.0, {A: 4, D: 2, L: 5, H: 2}, 4.0)
    mb = next(s for s in TROOP_SKILL_CATALOG if s.name == "Master Brawler")
    sd = te._make_troop_skill(mb, "attacker", 0)
    a = {INF: src}
    d = {LAN: tgt}
    mods_none = te._Mods()
    mods_mb = te._passive_mods([sd], a, d)
    d0 = te._damage_for(src, tgt, src, "attacker", "defender", mods_none, p, 1.0)
    d1 = te._damage_for(src, tgt, src, "attacker", "defender", mods_mb, p, 1.0)
    p_nocm = dict(p, cm=1.0)
    d2 = te._damage_for(src, tgt, src, "attacker", "defender", mods_mb, p_nocm, 1.0)
    d3 = te._damage_for(src, tgt, src, "attacker", "defender", mods_none, p_nocm, 1.0)
    print(f"    no troop skill, cm=1.10 : {d0:.6f}")
    print(f"    Master Brawler + cm=1.10: {d1:.6f}   ratio to bare {d1/d3:.4f}  (x1.21 = counted twice)")
    print(f"    Master Brawler, cm=1.0  : {d2:.6f}   ratio to bare {d2/d3:.4f}")
    print(f"    MB dd row in mods: {dict(mods_mb.normal_dd_target_mult) or dict(mods_mb.normal_dd_target)}")


def part3():
    print("\n(3) Ambusher packet: Lancer stack vs Inf front + MM backline, proc forced")
    amb = next(s for s in TROOP_SKILL_CATALOG if s.name == "Ambusher")
    sd = te._make_troop_skill(amb, "attacker", 0)
    a_units = [unit(LAN, 7, 1000, 10, 8, 11, 8)]
    d_units = [unit(INF, 7, 1000, 7, 10, 7, 12), unit(MAR, 7, 1000, 11, 7, 12, 7)]
    for prob, tag in ((0.0, "never procs"), (1.0, "always procs")):
        r = te.simulate_turns(a_units, d_units, [sd], params={"ambush_proc": prob, "def_k": 1.0},
                              rng=random.Random(0), max_turns=1)
        rec = r.turn_log[0]
        print(f"    {tag:13}: turn-1 defender casualties {dict((k.value, round(v, 3)) for k, v in rec.casualties['defender'].items())}")
    print("    (game text: 'Attacks have a 20% chance to strike Marksmen behind Infantry' = a redirect,"
          " not an extra full-strength attack)")


def part4():
    print("\n(4) role asymmetry (def_k): identical 1000 v 1000 T6 Infantry")
    u = lambda: unit(INF, 6, 1000, 6, 9, 6, 11)
    r = te.simulate_turns([u()], [u()], [], rng=random.Random(0))
    print(f"    attacker survivors {sum(r.a_survivors.values()):.1f}, defender {sum(r.d_survivors.values()):.1f}, "
          f"winner {r.winner}, turns {r.turns}  (a symmetric game rule gives a draw)")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
