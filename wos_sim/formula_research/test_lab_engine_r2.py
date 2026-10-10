"""Stage 8R / R2 -- every hero through the measured channels (lab_engine.heroes).  Not wired: nothing here
reaches the router or the app; the default and router paths are pinned elsewhere (R0 scoreboard identity,
test_r1_lab_engine_router.py)."""
from __future__ import annotations

import json
import os

import pytest

from wos_sim import lab_gate
from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.formula_research import stage8r_scoreboard as sb
from wos_sim.formula_research.lab_engine import Options, adapters, heroes, simulate
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim.loader import load_skill_book
from wos_sim.models import SkillSource, StatType, TroopType

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments", "_corpus", "TYPE1_CORPUS.json"))
INF = TroopType.INFANTRY


@pytest.fixture(scope="module")
def rows():
    with open(CORPUS, encoding="utf-8") as fh:
        return json.load(fh)["rows"]


def unit(cls="Infantry", tier=1, count=1, A=1.0, D=1.0, L=1.0, H=1.0):
    return {"cls": cls, "tier": tier, "count": count, "eff": {"A": A, "D": D, "L": L, "H": H}}


def spec(*entries, role="garrison", **kw):
    return heroes.SideSpec(role=role, entries=tuple(entries), **kw)


def captain(hero, cls="Infantry", levels=(None, None, None), slots=(1, 2, 3)):
    return heroes.HeroEntry(hero, "captain", cls, tuple(levels), tuple(slots))


def joiner(hero, level=None):
    return heroes.HeroEntry(hero, "joiner", None, (level, None, None), (1,))


def channels(def_spec, att_spec=None, att=None, dfn=None, seed=0):
    prov = Provenance()
    ch = heroes.Channels({"att": att_spec, "def": def_spec}, att or {"Infantry": 1}, dfn or {"Infantry": 1},
                         prov, seed=seed)
    return ch, prov


def live(att=None, dfn=None):
    return {"att": att or {"Infantry": 1}, "def": dfn or {"Infantry": 1}}


# =========================================================================== levels from the skill text
def test_a_level_is_the_ladder_value_in_the_skill_text():
    book = load_skill_book()
    ahmose = [r for r in book.for_hero("Ahmose") if r.source == SkillSource.SKILL_1]
    inf = next(r for r in ahmose if r.receiver.value == "Infantry")
    for level in (1, 2, 3):
        row, note = heroes.level_row("Ahmose", "skill_1", inf, level)
        assert pte._row_amount(row) == -lab.SKILLS[("ahmose", 1)].ladder[level - 1] and note is None
    lan = next(r for r in ahmose if r.receiver.value == "Lancer")            # the other ladder of the same text
    assert pte._row_amount(heroes.level_row("Ahmose", "skill_1", lan, 2)[0]) == -0.15
    ele = next(r for r in book.for_hero("Eleonora") if r.source == SkillSource.SKILL_1)
    assert heroes.level_row("Eleonora", "skill_1", ele, 4)[0].amount == lab.SKILLS[("eleonora", 1)].ladder[3]
    assert heroes.level_row("Eleonora", "skill_1", ele, 5)[0] is ele              # level 5 = the catalog row


def test_a_decimal_ladder_and_a_fixed_chance():
    book = load_skill_book()
    vs2 = next(r for r in book.for_hero("Vulcanus") if r.source == SkillSource.SKILL_2 and r.side.value == "Foe")
    assert heroes.level_row("Vulcanus", "skill_2", vs2, 2)[0].amount_per_proc == 0.075       # "5%/7.5%/10%..."
    nora2 = next(r for r in book.for_hero("Nora") if r.source == SkillSource.SKILL_2)
    assert heroes.level_probability("Nora", "skill_2", nora2.probability, 1) == nora2.probability  # "a 20% chance"
    assert heroes.level_row("Nora", "skill_2", nora2, 1)[0].amount_per_proc == 0.2              # 20/40/.../100


def test_an_ambiguous_ladder_is_resolved_by_the_attribute_and_the_text_is_followed():
    # Gordon S3: "Damage Taken by 6/12/18/24/30" and "Damage Dealt by 6/12/15/24/30" (the text's own 15)
    book = load_skill_book()
    s3 = [r for r in book.for_hero("Gordon") if r.source == SkillSource.SKILL_3]
    dt = next(r for r in s3 if r.attribute.value == "Damage Taken")
    dd = next(r for r in s3 if r.attribute.value == "Damage Dealt")
    assert heroes.level_row("Gordon", "skill_3", dt, 3)[0].amount_per_proc == 0.18
    assert heroes.level_row("Gordon", "skill_3", dd, 3)[0].amount_per_proc == -0.15


# =========================================================================== the channels
def test_an_unrecorded_level_is_level_5_assumed():
    ch, prov = channels(spec(captain("Elif")))
    assert all(b.level == 5 for b in ch.built)
    assert any(k.endswith("level not recorded, level 5 used (the catalog's rows)") and v["status"] == "ASSUMED"
               for k, v in prov.rules.items())


def test_the_misencoded_rows_are_carried_as_coded_and_labelled():
    book = load_skill_book()
    for hero, slot in heroes.MISENCODED:
        name = {"gatot": "Gatot", "elif": "Elif", "lloyd": "Lloyd", "sonya": "Sonya", "rufus": "Rufus",
                "cara": "Cara"}[hero]
        assert any(pte._slot_from_source(r.source) == slot for r in book.for_hero(name)), (hero, slot)
    ch, prov = channels(spec(captain("Elif", levels=(1, 1, 1))))
    mis = {k: v for k, v in prov.rules.items() if v["status"] == "MISENCODED"}
    assert mis and all("skill_3" in k and "no absorb" in k for k in mis)
    # applied exactly as coded: Elif S3 is a 1-turn Infantry Defense +6 % (L1) on every Infantry strike, in the
    # same pile as her S2's passive +2 % Defense (L1); no shield absorb exists anywhere
    ch.begin_turn(1, live())
    base = pte._stat_multiplier(ch.base, "defender", INF, StatType.DEFENSE)
    now = pte._stat_multiplier(ch.mods, "defender", INF, StatType.DEFENSE)
    assert base == pytest.approx(1.02) and now == pytest.approx(1.08)


def test_a_joiner_fires_skill_1_only_and_at_most_four_join():
    ch, prov = channels(spec(*[joiner("Nora", 1) for _ in range(5)]))
    assert len(ch.built) == 4 and all(b.skill.slot == "skill_1" and b.skill.role == "joiner" for b in ch.built)
    assert any("beyond 4 joiners" in f for f in prov.flags)


def test_passive_copies_stack():
    # Nora S1 L1 (Infantry damage taken -3 %): captain + joiner = two copies in one divisor 1/(1 + 0.06)
    ch, _ = channels(spec(captain("Nora", levels=(1, None, None), slots=(1,)), joiner("Nora", 1)))
    assert ch.base.dt_factor("defender", INF) == 1.0 / (1.0 + 0.03 + 0.03)


def test_ahmose_first_trigger_turn_4_and_the_window_is_that_turn_and_the_next():
    ch, prov = channels(spec(captain("Ahmose", levels=(3, None, None), slots=(1,))))
    on = []
    for t in range(1, 16):
        ch.begin_turn(t, live())
        if ch.mods.dt_factor("defender", INF) != 1.0:
            on.append(t)
        ch.end_turn(live())
    first, period = lab.SKILLS[("ahmose", 1)].first, lab.SKILLS[("ahmose", 1)].period
    assert on == [t for t in range(1, 16) if t >= first and (t - first) % period < 2]
    assert ch.mods is not None and any(v["status"] == "MEASURED" and "first trigger turn 4" in k
                                       for k, v in prov.rules.items())


def test_copies_of_a_timed_skill_share_one_status_at_the_highest_level():
    # MEASURED: an L2 Ahmose captain with two L1 joiners = the L2 captain alone (705 turns)
    ch, _ = channels(spec(captain("Ahmose", levels=(2, None, None), slots=(1,)), joiner("Ahmose", 1),
                          joiner("Ahmose", 1)))
    for t in range(1, 5):
        ch.begin_turn(t, live())
        ch.end_turn(live())
    assert len(ch.active) == 1
    assert ch.mods.dt_factor("defender", INF) == 1.0 / (1.0 + lab.SKILLS[("ahmose", 1)].ladder[1])


def test_the_target_rows_hit_the_struck_front_class():
    # Ursar S3 (every 2 Lancer strikes: the target takes +25 % for 1 turn) -- on the enemy FRONT class
    ch, _ = channels(None, att_spec=spec(captain("Ursar", cls="Lancer", slots=(3,)), role="rally"),
                     att={"Lancer": 1}, dfn={"Infantry": 1, "Marksman": 1})
    seen = []
    for t in range(1, 7):
        ch.begin_turn(t, {"att": {"Lancer": 1}, "def": {"Infantry": 1, "Marksman": 1}})
        seen.append((ch.mods.dt_factor("defender", INF), ch.mods.dt_factor("defender", TroopType.MARKSMAN)))
        ch.end_turn({"att": {"Lancer": 1}, "def": {"Infantry": 1, "Marksman": 1}})
    assert any(inf > 1.0 for inf, _ in seen) and all(mm == 1.0 for _, mm in seen)


def test_a_damage_packet_is_the_skill_percent_of_the_stacks_law_damage_with_no_k_skill():
    # Sonya S3 at level 5 ("Her Lancers deal 250 % damage every 5 turns"): every 5 turns a Lancer packet of 250 % of its
    # own law damage.  (Until 2026-10-10 this test used Gordon S2, "increasing Lancer's Damage Dealt by 150 % for 1 turn,
    # every 3 turns": the wording sweep reads that row in the damage-dealt pile -- FAMILY 2 -- and, alone, it gives the
    # same clock as the packet did: checked below.)
    args = ([unit("Lancer", A=1.0, L=1.0)], [unit(D=2.0, H=2.0)])
    plain = simulate(*args, None, None, Options(directions=("att",)))
    t_unit = plain.t_cross["def"]
    for hero_name, slot, every, x in (("Sonya", 3, 5, 2.5), ("Gordon", 2, 3, 1.5)):
        kit = {"hero_channels": spec(captain(hero_name, cls="Lancer", slots=(slot,)), role="rally")}
        hero = simulate(*args, kit, None, Options(directions=("att",)))
        # damage per turn: 1, and 1 + x on every `every`-th turn
        acc, t = 0.0, 0
        while acc < t_unit - 1e-9:
            t += 1
            acc += 1.0 + (x if t % every == 0 else 0.0)
        assert hero.wipe_turn["def"] == t and t < plain.wipe_turn["def"], hero_name
        rules = hero.provenance.rules
        if hero_name == "Sonya":
            assert any("no K_skill" in k and v["status"] == "ASSUMED" for k, v in rules.items())
        else:
            assert not any("no K_skill" in k for k in rules)
            assert any("Gordon skill_2" in k and "damage-dealt increase by wording (FAMILY 2)" in k
                       and v["status"] == "ADOPTED" for k, v in rules.items())


def test_chance_procs_are_crn_seeded_and_give_a_distribution():
    # Lloyd S3: a 40 % chance per TURN (MEASURED stream, STAGE7A s.4.2) of +50 % Lethality at level 5
    args = ([unit(A=1.0, L=1.0)], [unit(D=5.0, H=5.0)])
    kit = {"hero_channels": spec(captain("Lloyd", cls="Infantry", slots=(3,)), role="rally")}
    turns = {simulate(*args, kit, None, Options(directions=("att",), seed=s)).wipe_turn["def"] for s in range(12)}
    assert len(turns) > 1                                                    # procs: a distribution
    a = simulate(*args, kit, None, Options(directions=("att",), seed=7))
    b = simulate(*args, kit, None, Options(directions=("att",), seed=7))
    assert a.wipe_turn == b.wipe_turn                                        # CRN: same seed, same run
    assert any(v["status"] == "MEASURED" and "per turn" in k for k, v in a.provenance.rules.items())
    deterministic = {"hero_channels": spec(captain("Elif", levels=(1, 1, 1)), role="rally")}
    assert len({simulate(*args, deterministic, None, Options(directions=("att",), seed=s)).wipe_turn["def"]
                for s in range(5)}) == 1


def test_until_wiped_clocks_are_refused_with_channels():
    kit = {"hero_channels": spec(captain("Elif"), role="rally")}
    with pytest.raises(ValueError):
        simulate([unit()], [unit()], kit, None, Options(directions=("att",), until_wiped=True))


def test_negation_and_the_channel_statuses():
    book = load_skill_book()
    reina = [r for r in book.for_hero("Reina") if pte._row_amount(r) <= -1.0]
    assert reina                                                              # the catalog's one -100 % row
    sk = pte._make_hero_skill("Reina", reina[0].source, tuple(r for r in book.for_hero("Reina")
                                                               if r.source == reina[0].source), "defender",
                              "captain", INF, 0)
    assert heroes.channel_of(sk, reina[0]) == ("negation (row at -100 % or below): the channel is x0", "STRUCTURAL")
    assert pte._cut_split(-1.0) == (0.0, 0.0)


# =========================================================================== the frozen kits against the channels
def test_the_lab_kits_through_the_channels_give_the_frozen_answers(rows):
    n, same = sb.channel_identity(rows, {"eleonora", "patrick", "ahmose"},
                                  dict(only_lab_kit_rows=True, pause=False, seoyoon_via_channels=False))
    assert n >= 28 and same == n


def test_seoyoon_through_the_channels_gives_the_frozen_answers(rows):
    n, same = sb.channel_identity(rows, {"seoyoon"}, dict(seoyoon_via_channels=True))
    assert n >= 100 and same == n


def test_vulcanus_and_gatot_stay_on_their_frozen_kits(rows):
    n, changed, rep0, rep1, _ = sb._count_changes(rows, {"vulcanus"}, ("gatot",))
    assert n > 50 and changed > 0 and rep1 < rep0
    n, changed, _, _, _ = sb._count_changes(rows, {"gatot"}, ("vulcanus",))
    assert n > 100 and changed > 0
    b = adapters.battle_from_corpus(next(r for r in rows if r["id"].startswith("N02_")), channels=True)
    assert b["att_kit"].get("gatot") and "hero_channels" not in b["att_kit"]          # Gatot: the frozen kit


# =========================================================================== nothing else moves
def test_the_default_and_router_paths_never_build_channels(rows, monkeypatch):
    def boom(*a, **k):
        raise AssertionError("hero channels built outside channel mode")
    monkeypatch.setattr(heroes, "Channels", boom)
    for r in rows[:60]:
        try:
            b = adapters.battle_from_corpus(r)
        except adapters.CorpusInputMissing:
            continue
        simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
    from wos_sim.predictor.tests import test_r1_lab_engine_router as t1
    from wos_sim.predictor import type1_router as router
    for _k, m in t1.INPUTS[:80]:
        router._try_deterministic(m)


def test_the_new_rows_are_answered_and_tagged(rows):
    # every row the R0/R1 engine left with an UNMODELLED hero or joiner is answered (or abstains) through the channels
    sel = [r for r in rows if sb._r0_unmodelled(r)]
    assert len(sel) >= 20
    for r in sel:
        try:
            b = adapters.battle_from_corpus(r, channels=True)
        except adapters.CorpusInputMissing:
            continue
        assert not any(u.startswith(("hero ", "joiner ")) for v in b["unmodelled"].values() for u in v), r["id"]
        res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
        assert res.winner in ("attacker", "defender", "mutual", "uncertain")
    assert lab_gate.load_baseline() is not None                              # untouched, read only


# =========================================================================== eval-R2 conditions
def _abs_rows(rows):
    return [r for r in rows if not lab_gate.is_relative_only(r)]


def test_copies_share_one_status_is_measured_only_for_ahmose_s1_and_flora_s1():
    _, prov = channels(spec(captain("Ahmose", levels=(2, None, None), slots=(1,)), joiner("Ahmose", 1)))
    shared = {k: v["status"] for k, v in prov.rules.items() if "copies share ONE status" in k}
    assert shared and all(s == "MEASURED" for s in shared.values())
    highest = {k: v["status"] for k, v in prov.rules.items() if "highest level" in k}
    assert highest and all(s == "ADOPTED" for s in highest.values())          # captain-wins fits the 705 too
    _, prov = channels(spec(captain("Gordon", cls="Lancer", slots=(1,)), joiner("Gordon")))
    shared = {k: v["status"] for k, v in prov.rules.items() if "copies share ONE status" in k}
    assert shared and all(s == "ADOPTED" for s in shared.values())            # generalised, not measured
    assert set(heroes.SHARED_STATUS_MEASURED) == {("ahmose", "skill_1"), ("flora", "skill_1")}


def test_vulcanus_at_level_1_gives_19_of_the_frozen_kits_20(rows):
    # the claim, independent of how many Vulcanus rows the corpus holds (20 / 19 at R2; 21 / 20 once the True Strike
    # ladder V01-V06 is in): at level 1 the channels reproduce every frozen-kit row but one, and that one is an abstain
    n, changed, rep0, rep1, moved = sb._count_changes(_abs_rows(rows), {"vulcanus"}, ("gatot",), vulcanus_level=1)
    assert rep0 >= 20 and rep1 == rep0 - 1 and len(moved) == 1 and "abstain" in moved[0]
    assert len(heroes.VULCANUS_CATALOG_DISCREPANCIES) == 4
    assert "level 5" in heroes.FROZEN_CAPTAINS["vulcanus"] and "all but one" in heroes.FROZEN_CAPTAINS["vulcanus"]


def test_section_9_tags_non_discriminating_construction_and_the_out_of_sample_rows(rows):
    reg = {"cells": sb.sources.build(rows), "construction": sb.sources.construction(rows)}
    derived = lab_gate._derived(rows)
    by_row = {r["id"]: sb._row_heroes(r) for r in rows}

    def one(prefix):
        r = next(x for x in rows if x["id"].startswith(prefix))
        return sb._r2_one(r, adapters.battle_from_corpus(r, channels=True), reg, rows, derived, by_row)
    elif_, ursar = one("LabRat_1v1_T1InfvT1Inf_NoAttackerHero_Eliflvl1"), one("FarSeer_1v1_T1InfvT1Inf_Ursarlvl2")
    assert elif_["status"] == ursar["status"] == "REPRODUCED"
    assert not elif_["discriminating"] and not ursar["discriminating"]       # hero-free answers reproduce too
    assert any("Ursar S2 report 139 / engine 139" in t for t in ursar["triggers"])
    for prefix in ("N03_", "N04_"):
        assert one(prefix)["tag"] == "CONSTRUC"
    for prefix in ("N02_", "LabRat_1v1_T1InfvT1Inf_NoAttackerHero_Gordonlvl1"):
        p = one(prefix)
        assert p["status"] == "REPRODUCED" and p["tag"] == "EVIDENCE" and p["discriminating"]
    assert one("N02_")["tolerance"] and one("N03_")["tolerance"]             # one turn slow: +/-1 only


def test_a_packet_in_the_mop_up_phase_is_flagged_not_dropped_silently():
    # 3 Infantry with Vulcanus S2 (an Infantry packet every 5 strikes) against a Gatot-led Infantry + Marksman duo:
    # once the Infantry front is down, the Marksman dies on the mop-up cadence; a packet fired then is flagged.
    # R3: the mop-up cadence runs only in the measured duo regime, so this battle has one only in the stage-5
    # composition reading; under R3's front absorption the Marksman takes HP damage and the packet lands on it
    att_kit = {"hero_channels": spec(captain("Vulcanus", cls="Infantry", slots=(2,)), role="rally")}
    args = ([unit(count=3, A=3.0, L=3.0)], [unit(D=2.0, H=2.0), unit("Marksman", D=20.0, H=20.0)],
            att_kit, {"gatot": True})
    res = simulate(*args, Options(directions=("att",), composition="stage5"))
    assert res.regimes["def"] == "tanking"
    assert any("mop-up phase" in f for f in res.provenance.flags)
    r3 = simulate(*args, Options(directions=("att",)))
    assert r3.regimes["def"] == "front" and not any("mop-up phase" in f for f in r3.provenance.flags)
    assert r3.def_deaths and r3.def_deaths[-1][1] == "Marksman"
