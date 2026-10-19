"""Stage 8R / R4 -- troop skills and the T12 tier-3 skills in lab_engine (lab_engine/troops.py).

  * passives on the clock, each once (ratchet rule 2: never re-applied to a cell whose source rows carried it):
    the T1 counters ride in their measured K cells (no battle gets x1.21); Bands of Steel = Infantry Defense against
    a LANCER attacker; Body of Light = Infantry only; Flame Charge read as Marksman Attack (ADOPTED);
  * troop procs as chance events per CLASS attack event (split-invariant), CRN-seeded: Ambusher (owner rule: an
    extra whole-stack attack on the Marksmen; the redirect branch), Volley (a second event), Crystal Lance /
    Gunpowder (+ Flame Charge's extra), Crystal Shield (36 DAMAGE converted by the law's own clock, ASSUMED; Body of
    Light's extra cut pooled), Incandescent Field (half; the divisor branch);
  * T12 rows pooled: damage-taken cuts in the one divisor, damage-dealt rows with the hero channels' sums;
  * the army-scale bulk landing equals R3's per-troop landing exactly;
  * pins: no lab row changes; the router path stays troop-skill-free (R1 identity); tiers above T10 are refused
    unless the report-only stand-in is asked for; the real-battle adapter.
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import copy
import json
import os
import random
from dataclasses import replace
from fractions import Fraction

import pytest

from wos_sim import lab_gate
from wos_sim.formula_research import stage6_tables as t6
from wos_sim.formula_research import stage8r_scoreboard as sb
from wos_sim.formula_research.lab_engine import Options, adapters, bridge, cells, heroes, simulate, troops
from wos_sim.formula_research.lab_engine import engine as eng
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim.troop_catalog import TROOP_SKILL_CATALOG

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments", "_corpus", "TYPE1_CORPUS.json"))
CLASSES = ("Infantry", "Lancer", "Marksman")
CAT = {s.name: s for s in TROOP_SKILL_CATALOG}


@pytest.fixture(scope="module")
def rows():
    with open(CORPUS, encoding="utf-8") as fh:
        return json.load(fh)["rows"]


def unit(cls="Infantry", tier=1, count=1, A=1.0, D=1.0, L=1.0, H=1.0, fc=None):
    return {"cls": cls, "tier": tier, "count": count, "fc": fc, "eff": {"A": A, "D": D, "L": L, "H": H}}


def _key(res):
    return (res.winner, res.turns, res.capped, tuple(sorted(res.survivors.items())), tuple(res.att_deaths),
            tuple(res.def_deaths), (res.abstain or {}).get("flag"))


def forced(monkeypatch, **chances):
    """Every stack's proc of the named families fires with the given chance (the catalog's otherwise)."""
    orig = troops.stack_skills

    def patched(cls, tier, fc):
        return [replace(s, proc_chance=chances[troops.family(s.name)])
                if troops.family(s.name) in chances and not s.requires else s for s in orig(cls, tier, fc)]
    monkeypatch.setattr(troops, "stack_skills", patched)


def capture(monkeypatch):
    """[(turn, target side, packet)] of every damage application, every turn stepped (no exact jump)."""
    log = []
    orig = eng._apply
    monkeypatch.setattr(eng, "_fast_forward", lambda d, Y, turn, packet, limit: 0)

    def spy(Y, d, turn, packet, alive):
        log.append((turn, Y.name, packet))
        return orig(Y, d, turn, packet, alive)
    monkeypatch.setattr(eng, "_apply", spy)
    return log


def directions(monkeypatch):
    """The _Direction objects of the next simulate call(s)."""
    out = []
    orig = eng._Direction.setup

    def spy(self):
        out.append(self)
        return orig(self)
    monkeypatch.setattr(eng._Direction, "setup", spy)
    return out


def incs(log, side="def"):
    """{turn: the exact incoming Fraction} of the single / linear regime packets onto `side`."""
    return {t: p[2] for t, s, p in log if s == side and p is not None}


def _factor(d_cls, t_cls, d_tier=1, t_tier=1, fc=None):
    A = eng._Side("att", [unit(d_cls, tier=d_tier, fc=fc)], None)
    D = eng._Side("def", [unit(t_cls, tier=t_tier, fc=fc)], None)
    layer = troops.TroopLayer({"att": A, "def": D}, {}, Provenance())
    return layer.passive_clock_factor("att", A.stacks[0], D.stacks[0], (
        f"K {d_cls[:3]}->{t_cls[:3]}", f"G_w {d_cls} T{d_tier}", f"G_l {t_cls} T{t_tier}"))


# =========================================================================== passives: each once
def test_the_counters_ride_in_their_measured_k_cells_and_no_battle_gets_x1_21():
    reg = troops.cell_passives()
    counters = {name for name, _p in troops.COUNTERS.values()}
    for d_cls, (name, prey) in troops.COUNTERS.items():
        assert t6.K(d_cls, prey)[1] == "measured"                    # every counter pair has a MEASURED K cell ...
        assert name in reg[f"K {d_cls[:3]}->{prey[:3]}"]          # ... whose own source rows carried the counter
    for key, names in troops.cell_passive_conflicts().items():
        # a mixed cell the layer reads holds only T1 counters, in a TIER cell (they cancel against the K cell)
        assert set(names) <= counters, key
        assert not key.startswith("K "), key
        if key.startswith(("G_w", "G_l")):
            assert key.startswith("G_w Infantry"), key
    bands, bol1, bol2 = CAT["Bands of Steel"], CAT["Body of Light I"], CAT["Body of Light II"]
    fl1, fl2 = CAT["Flame Charge I"], CAT["Flame Charge II"]
    for tier in range(1, 11):
        for fc in (None, 2, 3, 5, 8, 10):
            for d in CLASSES:
                for t in CLASSES:
                    want = 1.0
                    if d == "Lancer" and t == "Infantry" and tier >= 7:
                        want *= 1.0 + bands.proc_amount
                    if t == "Infantry" and (fc or 0) >= 8:
                        want *= 1.0 + (bol2 if fc >= 10 else bol1).proc_amount
                    if d == "Marksman" and (fc or 0) >= 8:
                        want /= 1.0 + (fl2 if fc >= 10 else fl1).proc_amount
                    assert _factor(d, t, tier, tier, fc) == pytest.approx(want, rel=1e-12), (d, t, tier, fc)


def test_a_counter_whose_k_cell_did_not_carry_it_would_enter_once(monkeypatch):
    reg, conf = troops.cell_passives(), troops.cell_passive_conflicts()
    stripped = {k: (v - {"Master Brawler"} if k == "K Inf->Lan" else v) for k, v in reg.items()}
    monkeypatch.setattr(troops, "_CELL_PASSIVES", (stripped, conf))
    assert _factor("Infantry", "Lancer") == pytest.approx(1.0 / (1.0 + CAT["Master Brawler"].proc_amount))
    assert _factor("Lancer", "Marksman") == 1.0 and _factor("Marksman", "Infantry") == 1.0


def test_bands_of_steel_is_infantry_defense_against_a_lancer_attacker_not_a_lancer_buff():
    assert _factor("Lancer", "Infantry", d_tier=6, t_tier=7) == pytest.approx(1.10)
    assert _factor("Lancer", "Infantry", d_tier=10, t_tier=6) == 1.0                  # T6 Infantry: no Bands
    assert _factor("Infantry", "Infantry", 10, 10) == 1.0 and _factor("Marksman", "Infantry", 10, 10) == 1.0
    assert _factor("Infantry", "Lancer", 10, 10) == 1.0 and _factor("Lancer", "Lancer", 10, 10) == 1.0


def test_body_of_light_is_infantry_only_and_flame_charge_is_read_as_marksman_attack():
    for t in ("Lancer", "Marksman"):
        assert _factor("Infantry", t, 1, 1, fc=10) == 1.0
    assert _factor("Infantry", "Infantry", 1, 1, fc=8) == pytest.approx(1.04)
    assert _factor("Lancer", "Infantry", 1, 1, fc=10) == pytest.approx(1.06)
    assert _factor("Marksman", "Lancer", 1, 1, fc=8) == pytest.approx(1 / 1.04)
    assert _factor("Lancer", "Lancer", 1, 1, fc=10) == 1.0


def test_a_passive_lengthens_the_clock_in_a_battle_and_is_recorded(monkeypatch):
    log = capture(monkeypatch)
    att, dfn = [unit("Lancer", tier=6, A=2.0, L=2.0)], [unit("Infantry", tier=7, D=3.0, H=3.0)]
    on = simulate(att, dfn, options=Options(apply_kits=False, directions=("att",), turn_limit=3))
    r_on = log[-1][2][1]
    simulate(att, dfn, options=Options(apply_kits=False, directions=("att",), turn_limit=3, troop_skills=False))
    r_off = log[-1][2][1]
    assert r_on == pytest.approx(r_off / 1.10, rel=1e-12)
    assert any("Bands of Steel" in name for name in on.provenance.rules)


def test_no_lab_row_changes(rows):
    """Every corpus row with a T7+ class or FC >= 3 (the troop-skill unlocks), both paths, R3's default and the R2
    reading: R4 == troop_skills=False.  Every other row has no troop skill beyond the counters (no layer)."""
    sel = sb.troop_rows(rows)
    n, same, diff = sb.r4_identity(sel)
    assert n >= 70 and same == n and not diff
    sel_ids = {r["id"] for r in sel}
    for r in rows:
        if r["id"] in sel_ids or lab_gate.is_relative_only(r):
            continue
        for k in ("attacker", "defender"):
            for c in r[k].get("classes") or []:
                assert {troops.family(s.name) for s in troops.stack_skills(c["cls"], c.get("tier"), c.get("fc"))} <= {
                    name for name, _p in troops.COUNTERS.values()}, r["id"]


def test_the_router_path_stays_troop_skill_free_and_every_r1_input_is_unchanged(monkeypatch):
    from wos_sim.predictor import type1_router as router
    from wos_sim.predictor.tests.test_r1_lab_engine_router import INPUTS, _fields
    assert bridge.router_options().troop_skills is False
    off = [_fields(*router._try_deterministic(m)) for _, m in INPUTS]
    monkeypatch.setattr(bridge, "router_options", lambda count_law="linear_unless_gatot": Options(
        count_law=count_law, gatot_unresolved="frozen"))
    on = [_fields(*router._try_deterministic(m)) for _, m in INPUTS]
    assert on == off and len(INPUTS) > 250


# =========================================================================== procs
def test_any_unlocked_proc_makes_the_battle_move_turn_by_turn_and_a_passive_alone_does_not():
    passive_only = troops.TroopLayer({"att": eng._Side("att", [unit("Infantry", tier=8)], None),
                                      "def": eng._Side("def", [unit("Lancer", tier=6)], None)}, {}, Provenance())
    assert not passive_only.dynamic
    with_proc = troops.TroopLayer({"att": eng._Side("att", [unit("Lancer", tier=7)], None),
                                   "def": eng._Side("def", [unit("Infantry", tier=1)], None)}, {}, Provenance())
    assert with_proc.dynamic


def test_the_stacks_of_a_class_share_its_attack_events_so_a_split_side_fights_the_same_battle():
    st = dict(tier=8, A=2.0, L=2.0, D=1.5, H=1.5)
    for fc in (None, 5, 10):
        merged = [unit("Lancer", count=5, fc=fc, **st), unit("Marksman", count=4, fc=fc, **st)]
        split = [unit("Lancer", count=2, fc=fc, **st), unit("Lancer", count=3, fc=fc, **st),
                 unit("Marksman", count=1, fc=fc, **st), unit("Marksman", count=3, fc=fc, **st)]
        opp = [unit("Infantry", tier=8, count=6, A=1.5, L=1.5, D=2.0, H=2.0, fc=fc),
               unit("Marksman", tier=8, count=3, A=1.8, L=1.8, D=1.2, H=1.2, fc=fc)]
        for seed in range(4):
            opt = Options(apply_kits=False, seed=seed)
            a, b = simulate(merged, opp, options=opt), simulate(split, opp, options=opt)
            assert _key(a) == _key(b) and a.troop_triggers == b.troop_triggers, (fc, seed)
            assert a.troop_triggers                                       # procs did roll


def test_same_seed_same_battle_and_the_seed_moves_the_rolls():
    att = [unit("Lancer", tier=9, count=4, A=2.0, L=2.0, fc=5), unit("Marksman", tier=9, count=4, A=2.0, L=2.0, fc=5)]
    dfn = [unit("Infantry", tier=9, count=6, D=2.0, H=2.0, fc=5), unit("Marksman", tier=9, count=3, fc=5)]
    runs = [simulate(att, dfn, options=Options(apply_kits=False, seed=s)) for s in (0, 0, 1, 2, 3)]
    assert _key(runs[0]) == _key(runs[1]) and runs[0].troop_triggers == runs[1].troop_triggers
    assert len({tuple(sorted(r.troop_triggers.items())) for r in runs[1:]}) > 1


def test_ambusher_is_an_extra_whole_stack_attack_on_the_marksmen_and_redirect_is_the_branch(monkeypatch):
    forced(monkeypatch, Ambusher=1.0)
    att = [unit("Lancer", tier=8, count=3, A=30.0, L=30.0)]
    dfn = [unit("Infantry", tier=1, count=400, A=0.01, L=0.01, D=0.5, H=0.5),
           unit("Marksman", tier=1, count=600, A=0.01, L=0.01, D=1.0, H=1.0)]
    one = dict(apply_kits=False, directions=("att",), turn_limit=4)

    def by_cls(res, cls):
        return sum(1 for _t, c in res.def_deaths if c == cls)
    base = simulate(att, dfn, options=Options(troop_skills=False, **one))
    extra = simulate(att, dfn, options=Options(**one))
    redir = simulate(att, dfn, options=Options(ambusher="redirect", **one))
    assert by_cls(base, "Marksman") == 0 < by_cls(extra, "Marksman")
    assert by_cls(extra, "Infantry") == by_cls(base, "Infantry") > 0           # the normal attack still lands
    assert by_cls(redir, "Infantry") == 0 and by_cls(redir, "Marksman") == by_cls(extra, "Marksman")
    assert extra.troop_triggers[("att", "Lancer", "Ambusher")] == 4
    assert extra.ambush_strikes[("att", "Marksman")][0] == 4 and extra.ambush_strikes[("att", "Marksman")][1] > 0


def _by_cls(res, cls, side="def"):
    return sum(1 for _t, c in (res.def_deaths if side == "def" else res.att_deaths) if c == cls)


def test_with_no_marksmen_the_ambush_lands_on_the_rearmost_standing_class(monkeypatch):
    """eval-R4 condition 1 (DECIDED): Infantry + Lancers, no Marksmen -> the strike lands on the Lancers (rearmost),
    on the front under "front", nowhere under "none" (the reading RAW_07 contradicts)."""
    forced(monkeypatch, Ambusher=1.0)
    att = [unit("Lancer", tier=8, count=3, A=30.0, L=30.0)]
    dfn = [unit("Infantry", tier=1, count=1000, A=0.01, L=0.01, D=0.5, H=0.5),
           unit("Lancer", tier=1, count=600, A=0.01, L=0.01, D=0.5, H=0.5)]
    one = dict(apply_kits=False, directions=("att",), turn_limit=4)
    base = simulate(att, dfn, options=Options(troop_skills=False, **one))
    rear = simulate(att, dfn, options=Options(**one))
    front = simulate(att, dfn, options=Options(ambusher_no_mm="front", **one))
    none = simulate(att, dfn, options=Options(ambusher_no_mm="none", **one))
    assert Options().ambusher_no_mm == "rearmost"
    assert _by_cls(base, "Lancer") == 0 < _by_cls(rear, "Lancer")                   # rearmost: the Lancers
    assert _by_cls(rear, "Infantry") == _by_cls(base, "Infantry") > 0               # ... and the front as before
    assert _by_cls(front, "Lancer") == 0 and _by_cls(front, "Infantry") > _by_cls(base, "Infantry")
    assert none.def_deaths == base.def_deaths                                       # nowhere
    assert set(rear.ambush_strikes) == {("att", "Lancer")} and rear.ambush_strikes[("att", "Lancer")][0] == 4
    assert set(front.ambush_strikes) == {("att", "Infantry")} and none.ambush_strikes == {}
    assert any("rearmost standing class" in name for name in rear.provenance.rules)
    assert any("no target" in name for name in none.provenance.rules)
    # redirect: the attack moves to the rearmost class; under "front" / "none" it stays on its normal target
    rd = simulate(att, dfn, options=Options(ambusher="redirect", **one))
    assert _by_cls(rd, "Infantry") == 0 and _by_cls(rd, "Lancer") == _by_cls(rear, "Lancer")
    for branch in ("front", "none"):
        r = simulate(att, dfn, options=Options(ambusher="redirect", ambusher_no_mm=branch, **one))
        assert r.def_deaths == base.def_deaths, branch
    # only Infantry standing: the rearmost class IS the front
    solo = [unit("Infantry", tier=6, count=3000, D=0.5, H=0.5)]
    a = simulate(att, solo, options=Options(**one))
    b = simulate(att, solo, options=Options(ambusher_no_mm="front", **one))
    c = simulate(att, solo, options=Options(troop_skills=False, **one))
    assert a.def_deaths == b.def_deaths and len(a.def_deaths) > len(c.def_deaths)


def test_the_rearmost_reading_is_split_invariant():
    st = dict(tier=8, A=2.0, L=2.0, D=1.5, H=1.5)
    for split_side in ("dealer", "target"):
        lan = [unit("Lancer", count=5, fc=5, **st)]
        lan_split = [unit("Lancer", count=2, fc=5, **st), unit("Lancer", count=3, fc=5, **st)]
        opp = [unit("Infantry", tier=8, count=6, A=1.5, L=1.5, D=2.0, H=2.0, fc=5),
               unit("Lancer", tier=8, count=5, A=1.8, L=1.8, D=1.2, H=1.2, fc=5)]
        opp_split = [opp[0], unit("Lancer", tier=8, count=2, A=1.8, L=1.8, D=1.2, H=1.2, fc=5),
                     unit("Lancer", tier=8, count=3, A=1.8, L=1.8, D=1.2, H=1.2, fc=5)]
        for seed in range(4):
            opt = Options(apply_kits=False, seed=seed)
            merged = simulate(lan, opp, options=opt)
            split = (simulate(lan_split, opp, options=opt) if split_side == "dealer"
                     else simulate(lan, opp_split, options=opt))
            assert _key(merged) == _key(split) and merged.troop_triggers == split.troop_triggers, (split_side, seed)
            assert merged.troop_triggers.get(("att", "Lancer", "Ambusher"))


def test_volley_is_a_second_attack_event(monkeypatch):
    forced(monkeypatch, Volley=1.0)
    log = capture(monkeypatch)
    att, dfn = [unit("Marksman", tier=7, A=2.0, L=2.0)], [unit("Infantry", tier=1, count=50, D=3.0, H=3.0)]
    one = dict(apply_kits=False, directions=("att",), turn_limit=3)
    res = simulate(att, dfn, options=Options(**one))
    on = incs(log)
    log.clear()
    simulate(att, dfn, options=Options(troop_skills=False, **one))
    off = incs(log)
    assert on and all(on[t] == 2 * off[t] for t in on)
    assert res.troop_triggers[("att", "Marksman", "Volley")] == 3


@pytest.mark.parametrize("fam,cls,fc,mult", [
    ("Crystal Lance", "Lancer", 3, 1 + CAT["Crystal Lance I"].proc_amount),
    ("Crystal Gunpowder", "Marksman", 5, 1 + CAT["Crystal Gunpowder II"].proc_amount),
    ("Crystal Gunpowder", "Marksman", 10, (1 + CAT["Crystal Gunpowder II"].proc_amount)
     * (1 + CAT["Flame Charge II (extra)"].proc_amount)),
])
def test_crystal_lance_and_gunpowder_multiply_the_attack_event(monkeypatch, fam, cls, fc, mult):
    log = capture(monkeypatch)
    att, dfn = [unit(cls, tier=1, A=2.0, L=2.0, fc=fc)], [unit("Infantry", tier=1, count=50, D=3.0, H=3.0)]
    one = dict(apply_kits=False, directions=("att",), turn_limit=3)
    forced(monkeypatch, **{fam: 1.0})
    simulate(att, dfn, options=Options(**one))
    on = incs(log)
    log.clear()
    forced(monkeypatch, **{fam: 0.0})
    simulate(att, dfn, options=Options(**one))
    off = incs(log)
    assert on and all(on[t] == off[t] * Fraction(mult) for t in on)


def test_crystal_shield_offsets_36_damage_converted_by_the_laws_own_clock(monkeypatch):
    log = capture(monkeypatch)
    dirs = directions(monkeypatch)
    att, dfn = [unit("Lancer", tier=1, A=20.0, L=20.0)], [unit("Infantry", tier=1, count=500, D=1.0, H=1.0, fc=3)]
    one = dict(apply_kits=False, directions=("att",), turn_limit=3)
    forced(monkeypatch, **{"Crystal Shield": 1.0})
    simulate(att, dfn, options=Options(**one))
    on, d = incs(log), dirs[-1]
    log.clear()
    forced(monkeypatch, **{"Crystal Shield": 0.0})
    simulate(att, dfn, options=Options(**one))
    off = incs(log)
    clock = Fraction(d.clock[(0, 0)])
    off36 = Fraction(CAT["Crystal Shield I"].flat_offset) / (clock * Fraction(20.0) * Fraction(20.0))
    assert on and all(on[t] == off[t] - off36 > 0 for t in on)
    # the offset in troops does not depend on the dealer's stats: 36 / (K D_t H_t G_w G_l)
    k, gw, gl = t6.K("Lancer", "Infantry")[0], t6.g_w("Lancer", 1)[0], t6.g_l("Infantry", 1)[0]
    assert float(off36) == pytest.approx(36.0 / (k * 1.0 * 1.0 * gw * gl), rel=1e-12)
    log.clear()
    forced(monkeypatch, **{"Crystal Shield": 1.0})
    weak = simulate([unit("Lancer", tier=1, A=2.0, L=2.0)], dfn, options=Options(**one))
    assert all(v == 0 for v in incs(log).values()) and not weak.def_deaths   # the hit cannot go below 0


def test_body_of_lights_extra_cut_pools_into_the_one_divisor_while_the_shield_fires(monkeypatch):
    log = capture(monkeypatch)
    dirs = directions(monkeypatch)
    att = [unit("Lancer", tier=1, A=20.0, L=20.0)]
    dfn = [unit("Infantry", tier=1, count=500, D=1.0, H=1.0, fc=8)]
    kit = {"dt_cuts": [{"x": 0.2, "first": None}]}
    one = dict(directions=("att",), turn_limit=2)
    forced(monkeypatch, **{"Crystal Shield": 1.0})
    simulate(att, dfn, None, kit, options=Options(**one))
    on, d = incs(log), dirs[-1]
    log.clear()
    forced(monkeypatch, **{"Crystal Shield": 0.0})
    simulate(att, dfn, None, kit, options=Options(**one))
    off = incs(log)
    cut = -CAT["Body of Light I (reduction)"].proc_amount
    off36 = Fraction(CAT["Crystal Shield II"].flat_offset) / (Fraction(d.clock[(0, 0)]) * Fraction(20.0) ** 2)
    assert on
    for t in on:
        raw = off[t] / Fraction(1.0 / 1.2)                       # the R0 pass form, undone
        assert on[t] == raw / (1 + Fraction(0.2) + Fraction(cut)) - off36 > 0


def test_incandescent_field_halves_the_hit_and_the_divisor_reading_is_a_branch(monkeypatch):
    log = capture(monkeypatch)
    att, dfn = [unit("Infantry", tier=1, A=2.0, L=2.0)], [unit("Lancer", tier=1, count=50, D=3.0, H=3.0, fc=8)]
    one = dict(apply_kits=False, directions=("att",), turn_limit=3)
    out = {}
    for name, chance, branch in (("half", 1.0, "half"), ("divisor", 1.0, "divisor"), ("off", 0.0, "half")):
        log.clear()
        forced(monkeypatch, **{"Incandescent Field": chance})
        simulate(att, dfn, options=Options(incandescent=branch, **one))
        out[name] = incs(log)
    for t in out["off"]:
        assert out["half"][t] == out["off"][t] / 2
        assert out["divisor"][t] == out["off"][t] / Fraction(3, 2)
    # the DEFAULT is the text's half (eval-R4 condition 3: a switch to the divisor branch must be caught)
    assert Options().incandescent == "half"
    log.clear()
    forced(monkeypatch, **{"Incandescent Field": 1.0})
    simulate(att, dfn, options=Options(**one))
    assert incs(log) == out["half"]


def test_a_received_hit_proc_rolls_only_for_the_class_the_event_strikes(monkeypatch):
    forced(monkeypatch, **{"Incandescent Field": 1.0})
    att = [unit("Infantry", tier=1, count=2, A=2.0, L=2.0)]
    dfn = [unit("Infantry", tier=1, count=30, D=5.0, H=5.0, fc=8), unit("Lancer", tier=1, count=5, fc=8)]
    res = simulate(att, dfn, options=Options(apply_kits=False, directions=("att",), turn_limit=6))
    assert all(c == "Infantry" for _t, c in res.def_deaths)                 # the Infantry front stood throughout
    assert ("def", "Lancer", "Incandescent Field") not in res.troop_triggers   # the Lancers behind are never struck
    small = [unit("Infantry", tier=1, count=1, D=0.05, H=0.05, fc=8), unit("Lancer", tier=1, count=5, fc=8)]
    res = simulate(att, small, options=Options(apply_kits=False, directions=("att",), turn_limit=6))
    assert res.troop_triggers.get(("def", "Lancer", "Incandescent Field"), 0) > 0   # struck once they are the front


# =========================================================================== T12
def test_t12_rows_are_read_from_wos_sim_t12_and_injected_into_the_channels_sums():
    A = eng._Side("att", [unit("Infantry"), unit("Marksman")], None)
    D = eng._Side("def", [unit("Infantry")], None)
    layer = troops.TroopLayer({"att": A, "def": D}, {"att": {"meridian_phalanx": 10, "starfire": 4},
                                                    "def": {"indomitable_wall": 30}}, Provenance())
    assert layer.t12["def"]["indomitable_wall"] == 24                      # the owner's clamp

    class Rec:
        def __init__(self):
            self.calls = []

        def add_dd(self, side, cls, v):
            self.calls.append(("dd", side, cls, round(v, 12)))

        def add_dt(self, side, cls, v):
            self.calls.append(("dt", side, cls, round(v, 12)))
    r1, r6 = Rec(), Rec()
    layer.inject(r1, 1)
    layer.inject(r6, 6)
    S, C = heroes.SIDE, heroes.CLS
    assert ("dt", S["att"], C["Infantry"], -0.1) in r1.calls                  # MP: own Infantry DT -1 % x L
    assert ("dd", S["att"], C["Marksman"], 0.1) in r1.calls                   # MP: own Marksman DD +1 % x L
    assert ("dd", S["att"], C["Marksman"], 0.02) in r1.calls                  # Starfire 0.5 % x L, tick 1
    assert all(("dd", S["att"], C[c], -0.144) in r1.calls for c in CLASSES)    # IW 0.6 % x 24 on the ENEMY
    assert r6.calls == [("dd", S["att"], C["Marksman"], 0.04)]                # turn 6: only Starfire, tick 2


def test_t12_damage_taken_cut_pools_with_the_lab_kit_cuts_in_one_divisor(monkeypatch):
    log = capture(monkeypatch)
    att, dfn = [unit("Infantry", tier=1, A=2.0, L=2.0)], [unit("Infantry", tier=1, count=80, D=3.0, H=3.0)]
    kit = {"dt_cuts": [{"x": 0.2, "first": None}], "t12_levels": {"meridian_phalanx": 10}}
    simulate(att, dfn, None, kit, options=Options(directions=("att",), turn_limit=7))
    on = incs(log)
    log.clear()
    simulate(att, dfn, None, {"dt_cuts": kit["dt_cuts"]}, options=Options(directions=("att",), turn_limit=7))
    off = incs(log)
    for t in on:
        ratio = float(on[t] / off[t])
        if t <= 5:                                                          # the battle-start window
            assert ratio == pytest.approx(1.2 / 1.3, rel=1e-12)             # 1/(1+0.2+0.1), not 1/(1.2 x 1.1)
        else:
            assert on[t] == off[t]


def test_t12_enemy_damage_cut_and_starfire_ramp_without_channels(monkeypatch):
    log = capture(monkeypatch)
    att = [unit("Marksman", tier=1, A=2.0, L=2.0, D=500.0, H=500.0)]
    dfn = [unit("Infantry", tier=1, count=200, A=0.01, L=0.01, D=3.0, H=3.0)]
    akit = {"t12_levels": {"starfire": 8}}
    dkit = {"t12_levels": {"indomitable_wall": 5}}
    simulate(att, dfn, akit, dkit, options=Options(turn_limit=11))
    on = {t: p[2] for t, s, p in log if s == "def"}
    log.clear()
    simulate(att, dfn, options=Options(turn_limit=11))
    off = {t: p[2] for t, s, p in log if s == "def"}
    for t in on:
        tick = (t - 1) // 5 + 1
        want = (1 + 0.005 * 8 * tick) / ((1 + 0.006 * 5) if t <= 5 else 1)
        assert float(on[t] / off[t]) == pytest.approx(want, rel=1e-12), t


def test_t12_rows_reach_the_hero_channels_and_pool_with_their_cuts(rows, monkeypatch):
    row = next(r for r in rows if r["id"].startswith("LabRat_1v1_T1InfvT1Inf_NoAttackerHero_Eliflvl1"))
    b = adapters.battle_from_corpus(row, channels=True)
    assert "hero_channels" in b["def_kit"]
    got = []
    orig = eng._hero_channels

    def spy(*a, **k):
        got.append(orig(*a, **k))
        return got[-1]
    monkeypatch.setattr(eng, "_hero_channels", spy)
    log = capture(monkeypatch)
    kit = {**b["def_kit"], "t12_levels": {"meridian_phalanx": 24}}
    on = simulate(b["att_army"], b["def_army"], b["att_kit"], kit, Options(turn_limit=1))
    on_cut, on_inc = got[-1].dt_cut("def", "Infantry"), incs(log)[1]
    log.clear()
    simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(turn_limit=1))
    off_cut, off_inc = got[-1].dt_cut("def", "Infantry"), incs(log)[1]
    assert on_cut == pytest.approx(off_cut + 0.24, rel=1e-12)                 # in the channels' one divisor
    assert float(on_inc / off_inc) == pytest.approx((1 + off_cut) / (1 + off_cut + 0.24), rel=1e-12)
    assert any("T12 damage-taken cut" in name for name in on.provenance.rules)


# =========================================================================== army scale and the real battles
def test_the_bulk_landing_equals_the_per_troop_landing_exactly():
    rng = random.Random(11)
    bulk = 0
    for _case in range(400):
        stacks = [unit("Infantry", tier=rng.randint(1, 10), count=rng.randint(1, 300))
                  for _ in range(rng.choice([1, 2, 2, 3]))]
        Y = eng._Side("def", stacks, None)
        for s in Y.stacks:
            s.cum = Fraction(rng.randint(0, s.n0 - 1)) + (Fraction(rng.randint(0, 999), 1000)
                                                          if rng.random() < 0.6 else 0)
        normal = {s.idx: (rng.choice([0.5, 1.0, 3.7, rng.uniform(0.01, 40)]),
                          Fraction(rng.uniform(0.01, 60)).limit_denominator(10 ** 6)) for s in Y.stacks}
        guard = {i: eng._EPS * Fraction(r) for i, (r, _x) in normal.items()}
        if rng.random() < 0.5:
            Y.focus["Infantry"] = rng.choice(Y.stacks)
        Y2 = copy.deepcopy(Y)
        if Y.focus.get("Infantry") is not None:
            Y2.focus["Infantry"] = Y2.stacks[Y.focus["Infantry"].idx]
        left = Fraction(rng.choice([1, Fraction(1, 3)]))
        c, *_ = eng._bulk_cycles(Y, "Infantry", eng._Stream("Infantry", normal), left, normal, guard)
        bulk += c > 0
        a = eng._land_class(Y, "Infantry", eng._Stream("Infantry", normal), left, normal, guard)
        b = eng._land_class_ref(Y2, "Infantry", eng._Stream("Infantry", normal), left, normal, guard)
        assert a == b and [s.cum for s in Y.stacks] == [s.cum for s in Y2.stacks]
        fa, fb = Y.focus.get("Infantry"), Y2.focus.get("Infantry")
        assert (fa is None) == (fb is None) and (fa is None or fa.idx == fb.idx)
    assert bulk > 100


def test_the_held_g_l_counterfactual_holds_a_class_above_its_last_measured_rung():
    top = cells.last_measured_g_l("Marksman")
    assert top == 6 and t6.g_l("Marksman", 7)[1] == "extrapolated"
    held = t6.g_l("Marksman", top)[0]
    for tier in (7, 10, 12):
        prov = Provenance()
        v, st = cells.g_l_cell({"cls": "Marksman", "tier": tier}, prov, beyond="t10_standin", hold=("Marksman",))
        assert (v, st) == (held, "extrapolated") and any("held" in f for f in prov.flags)
    assert cells.g_l_cell({"cls": "Marksman", "tier": 6}, Provenance(), hold=("Marksman",))[0] == held
    assert cells.g_l_cell({"cls": "Marksman", "tier": 8}, Provenance())[0] == t6.g_l("Marksman", 8)[0]
    assert cells.g_l_cell({"cls": "Infantry", "tier": 8}, Provenance(), hold=("Marksman",))[0] == t6.g_l("Infantry", 8)[0]
    assert Options().g_l_hold == ()


def test_tiers_above_the_laws_tables_are_refused_unless_the_report_only_stand_in_is_asked():
    top = cells.TABLE_TOP_TIER
    assert top == 10
    t11, tgt = {"cls": "Infantry", "tier": 11, "eff": {}}, {"cls": "Infantry", "tier": 11, "eff": {}}
    with pytest.raises(ValueError):
        cells.g_w_cell(t11, tgt, None, Provenance())
    with pytest.raises(ValueError):
        cells.g_l_cell(tgt, Provenance())
    prov = Provenance()
    assert cells.g_w_cell(t11, tgt, None, prov, beyond="t10_standin") == (t6.g_w("Infantry", top)[0], "extrapolated")
    assert cells.g_l_cell(tgt, prov, beyond="t10_standin") == (t6.g_l("Infantry", top)[0], "extrapolated")
    assert any("above the law's tables" in f for f in prov.flags)


def _anchor(aid):
    from wos_sim.normalize_reports import golden_anchors
    from wos_sim.predictor import serialize
    from wos_sim.predictor.profiles import Matchup
    for a, scen, exp in golden_anchors():
        if a == aid:
            return Matchup(serialize.profile_from_dict(scen["own"]), serialize.profile_from_dict(scen["enemy"])), exp
    raise KeyError(aid)


def test_the_real_battle_adapter_splits_mixed_tiers_and_reads_t12_levels_as_recorded():
    from wos_sim.formula_research.stage4_common import base_stats
    m, _exp = _anchor("T12_05")
    b = adapters.battle_from_real(m)
    dfn = m.enemy if m.own_is_attacker else m.own
    inf = [u for u in b["def_army"] if u["cls"] == "Infantry"]
    n = round(dfn.formation_counts["Infantry"])
    assert [u["tier"] for u in inf] == [10, 11] and sum(u["count"] for u in inf) == n
    assert inf[1]["count"] == round(0.5 * n)
    q = dfn.quality["Infantry"]
    pct = dfn.panel[("Infantry", "Attack")] * 100.0
    assert inf[0]["eff"]["A"] == pytest.approx(base_stats("Infantry", 10, q.fc)[0] * (1 + pct / 100.0))
    # 2026-10-20: above T10 the base is held at T10 (the measured tier step is in the cells: cells.py "ABOVE T10");
    # until then the T11 stack took troop_catalog's displayed T11 base
    assert inf[1]["eff"]["A"] == pytest.approx(base_stats("Infantry", 10, q.fc)[0] * (1 + pct / 100.0))
    assert inf[1]["note"] == "T11: base held at T10, the measured step carries the tier"
    m1, _ = _anchor("T12_01")
    b1 = adapters.battle_from_real(m1)
    assert b1["att_kit"]["t12_levels"] and any("read as recorded" in x for x in b1["notes"])


def test_a_real_battle_runs_through_the_report_only_path_as_a_distribution():
    m, exp = _anchor("RAW_03")
    b = adapters.battle_from_real(m)
    with pytest.raises(ValueError):
        simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(seed=0, beyond_table="refuse"))
    # 2026-10-20: the default carries T11 / T12 by the measured tier steps (cells.py "ABOVE T10")
    runs = [simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(seed=s)) for s in range(3)]
    assert all(r.troop_triggers and r.damage_by_source for r in runs)
    assert len({(r.winner, r.turns) for r in runs} | {tuple(sorted(r.troop_triggers.items())) for r in runs}) > 1
