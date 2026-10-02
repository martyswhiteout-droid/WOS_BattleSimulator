"""Lab-battle law extension (2026-10-02): what the deterministic Type-1 router ANSWERS for the Health ladder
(H01-H11) and the Ahmose Viper-Formation ladder (AV01-AV03), what it gives only as a CLOCK in an abstain note, and
what it does not call.

EVERY claim below goes through the production facade `wos_sim.predictor.api.predict`: the profile is built from the
report JSON (panels, tiers, counts, hero names and the RECORDED skill levels), the router classifies it, calls the frozen
law, and answers or abstains.  No test here calls a helper in place of the facade.

What the router does, battle by battle
  * DECIDED -- winner AND turns, |predicted - observed| <= 1: **H10 and H11 only** (one unit per side; the law's naive
    reverse clock is 9.4x / 10.4x the winner's; nothing for a Gatot shield to decide).  The observed value is a whole
    number of turns, the law's constants are frozen to 3-4 decimals, the panels are printed to 0.1 pp and the cell
    G_w(T10 FC2) was taken from H11's own band: H10 is +1, H11 exact.  The window convention of a timed cut moves a
    result by at most 1 turn.
  * A CLOCK IN AN ABSTAIN NOTE, NO WINNER CALLED --
      H01-H09: the target's death clock within 2 turns (observed +0..+2; out of sample, the cell was not fitted to
        them).  An Infantry dealer with a hero into a Gatot-shielded unit is `gatot_kit_unmeasured_inf_dealer`: the law's
        naive clocks name the DEFENDER and the attacker won; the Gatot shield ladder (EXPERIMENT_GATOT_SHIELD.md) is not
        fought.
      AV01-AV03 (and N01, FarSeer 1v18, A04): the target's death clock within 1 turn (AV: +1 / 0 / +1).  The LOSING side has
        several units, so the winner call would rest on its reverse clock -- sqrt(N) pooling measured on winners only,
        LINEAR in the Gatot-shield regime (`stage6_tables`), which flips N01 and FarSeer and cuts the AV margins to
        1.15 / 1.10 / 1.06x -- and Ahmose's S2 / S3 levels are not recorded (up to x4.0 offense at the catalog maximum).
        `loser_clock_unsupported`, no validated winner.
    OFFENSE GUARDS (QA round 3, `TestOffenseGuards`): the lab heroes' offense skills are not in the law, and their side's clock
    is the REVERSE clock when they lose and the ANSWERED turn count when they win; so a winning lab hero
    (`winner_offense_not_in_clock`) and a losing one whose offense levels are unrecorded or whose recorded offense could close
    the law's clock margin (`loser_offense_could_close_gap`) get no validated winner.  Five probes pin it; H10 (Patrick S2
    level 1 = x1.05 against 9.4) and H11 stay validated.
    Every winner call that is not made is a strict xfail naming why.  What the user sees on an abstain is the ARMY
    engine's forecast (H01-H09: 0.50-0.72 flagged coin flip, 65-96 turns against 605-1035; AV: 0.75, 12 turns).
  * every pre-existing router input is unchanged: a snapshot of 99 corpus rows recorded from HEAD 5a0a671.
  * mutation checks: a wrong divisor form, the tanking factors on a hero-less target, the old G_w, one divisor per cut,
    a dropped Health pile, a removed winner guard, a removed loser-offense bound and a removed winner-offense guard each make an
    assertion fail.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from wos_sim.formula_research import dt_pooled_divisor_wuming_20261002 as wuming
from wos_sim.formula_research import stage5_composition as comp
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.formula_research import stage6_tables as s6
from wos_sim.predictor import api, serialize, validate
from wos_sim.predictor import type1_router as router
from wos_sim.predictor.profiles import CLASSES, STATS, ClassQuality, Matchup, SideProfile

EXP = Path(__file__).resolve().parents[2] / "data" / "experiments"
HEALTH = EXP / "Health_Eleanora_Patrick_2026-10-01"
AHMOSE = EXP / "Ahmose_ViperFormation_2026-10-02"
SNAPSHOT = Path(__file__).with_name("router_head_snapshot.json")

H_PATHS = sorted(HEALTH.glob("H[0-9][0-9]_*.json"))
AV_PATHS = sorted(AHMOSE.glob("AV[0-9][0-9]_*.json"))
DECIDED = [p for p in H_PATHS if p.name[:3] in ("H10", "H11")]
LADDER_H01_H09 = [p for p in H_PATHS if p.name[:3] not in ("H10", "H11")]
CLOCK_ONLY = LADDER_H01_H09 + AV_PATHS

#: what the router answers today (recorded; every |value - observed| <= 1 is asserted separately)
EXPECTED_DECIDED = {"H10": 129, "H11": 117}
#: the law's clock for the target's death in the abstain note, recorded (H01-H09, AV01-AV03)
EXPECTED_CLOCK = {"H01": 606, "H02": 720, "H03": 788, "H04": 821, "H05": 880, "H06": 917, "H07": 957, "H08": 997,
                  "H09": 1037, "AV01": 265, "AV02": 277, "AV03": 288}
#: tolerance in turns, |clock - observed|: H01-H09 out of sample (+0..+2); AV (+1 / 0 / +1)
CLOCK_TOLERANCE = {"H": 2, "AV": 1}

GATOT_SHIELD_REASON = (
    "the winner of an Infantry dealer with a hero facing a Gatot-shielded unit is `gatot_kit_unmeasured_inf_dealer`: the "
    "law's naive clocks name the DEFENDER (222-281 turns vs 605-1035 observed) and the attacker won, so the Gatot "
    "S2 shield is worth at least 2.2x (H01) to 4.6x (H09) and grows with the defender's Lethality; the Gatot shield "
    "ladder (wos_sim/formula_research/EXPERIMENT_GATOT_SHIELD.md) is designed but not fought. No shield model, "
    "no forced call.")
UNMODELLED_REVERSE_CLOCK_REASON = (
    "unmodelled reverse clock: the LOSING side has several units, so the winner call would rest on its sqrt(N) dealer pooling "
    "(measured on winners only; stage6_tables records LINEAR pooling in the Gatot-shield regime, under which the AV01-AV03 "
    "margins fall to 1.15 / 1.10 / 1.06x and N01 / FarSeer 1v18 flip) and on the Gatot shield, which the law does not "
    "model; Ahmose S2 / S3 levels are not recorded in AV (up to x4.0 offense at the catalog maximum). "
    "`loser_clock_unsupported`: the router keeps the target's death clock and validates no winner.")


# --------------------------------------------------------------------------- report JSON -> SideProfile
def _tier_fc(display: str):
    m = re.search(r"(?:FC(\d+)\s+)?Lv\.?\s*([\d.]+)", display)
    return int(float(m.group(2))), (int(m.group(1)) if m.group(1) else 1)


def _profile(side: dict, role: str) -> SideProfile:
    """Everything the profile carries is read from the report: class, tier / FC from the troop icon,
    troop count, the displayed Stat Bonuses panel, every lead hero in ITS slot, and the skill levels the
    report records (a level the report does not show stays out of `hero_levels` as None)."""
    cls = side["deployed_class"]
    tier, fc = _tier_fc(side["tier_display"])
    n = side["troops"]
    leads = {slot: h["name"] for slot, h in (side.get("lead_heroes") or {}).items()}
    levels: dict = {}
    for s in side.get("hero_skills", []):
        lv = levels.setdefault(s["hero"], [None, None, None])
        lv[int(s["slot"].split()[-1]) - 1] = s.get("level")
    levels = {h: v for h, v in levels.items() if any(x is not None for x in v)}
    return SideProfile(
        role=role, troops_total=n, stats_mode="scouted",
        formation={c: (1.0 if c == cls else 0.0) for c in CLASSES},
        formation_counts={c: (float(n) if c == cls else 0.0) for c in CLASSES},
        quality={c: ClassQuality(tier=tier, fc=fc) for c in CLASSES},
        panel={(cls, s): side["stats_pct"][cls][s] / 100.0 for s in STATS},
        panel_is_final=True, lead_heroes=leads, hero_levels=levels)


def _load(path: Path):
    d = json.loads(path.read_text(encoding="utf-8"))
    return d, _profile(d["attacker"], "rally"), _profile(d["defender"], "garrison")


def _facade(path: Path):
    """(observed turns, Forecast) through api.predict -- the production facade."""
    d, own, enemy = _load(path)
    return d["turn_inference"]["turns"], api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})


def _turns(fc) -> int:
    return int(fc.rounds["win"].median)


def _bid(path: Path) -> str:
    return path.name[:4].rstrip("_")


def _death_clock(fc) -> int:
    """The law's clock for the TARGET's death (the defender army), read from the facade's abstain note."""
    m = re.search(r"defender army dead at turn (\d+)", fc.engine_note)
    assert m, fc.engine_note
    return int(m.group(1))


# --------------------------------------------------------------------------- the checks (also used by the mutation tests)
def check_decided_battles():
    for p in DECIDED:
        obs, fc = _facade(p)
        assert fc.engine_path == "deterministic_law", (_bid(p), fc.engine_path, fc.engine_note)
        assert fc.p_win.p == 1.0 and fc.confidence == "validated", (_bid(p), fc.p_win.p, fc.confidence)
        assert abs(_turns(fc) - obs) <= 1, (_bid(p), _turns(fc), obs)


def check_death_clocks():
    for p in CLOCK_ONLY:
        obs, fc = _facade(p)
        tol = CLOCK_TOLERANCE["AV" if _bid(p).startswith("AV") else "H"]
        assert abs(_death_clock(fc) - obs) <= tol, (_bid(p), _death_clock(fc), obs)


def check_unsupported_winners_abstain():
    for p in AV_PATHS:
        _obs, fc = _facade(p)
        assert fc.engine_path != "deterministic_law", (_bid(p), fc.engine_path)
        assert "loser_clock_unsupported" in fc.engine_note, (_bid(p), fc.engine_note)


# ---- QA round 3 probes (T6, ONE unit per side, panels Defense / Lethality / Health +100 %, Attack varies): lab-hero offense
# that the law's clock does not contain.  (name, attacker panel Attack, attacker hero, its levels, defender hero, its levels,
# the abstain flag).  The attacker always wins; the margin of the law's clocks is about (1 + attacker Attack) / 2, a little
# less when the defender is Ahmose (his Viper Formation cut stretches the attacker's clock by 1.0377 at level 1).
OFFENSE_PROBES = [
    ("loser Ahmose [1,5,5], margin 1.18", 1.45, None, None, "Ahmose", [1, 5, 5], "loser_offense_could_close_gap"),
    ("loser Ahmose [1,5,5], margin 2.35", 3.88, None, None, "Ahmose", [1, 5, 5], "loser_offense_could_close_gap"),
    ("winner Ahmose [1,5,5]", 1.50, "Ahmose", [1, 5, 5], None, None, "winner_offense_not_in_clock"),
    ("winner Eleonora [4,4,4]", 1.50, "Eleonora", [4, 4, 4], None, None, "winner_offense_not_in_clock"),
    ("winner Ahmose [1,unrecorded,unrecorded]", 1.50, "Ahmose", [1, None, None], None, None,
     "winner_offense_not_in_clock"),
]


def _duel_side(role: str, attack: float, hero=None, levels=None) -> SideProfile:
    panel = {"Attack": attack, "Defense": 1.0, "Lethality": 1.0, "Health": 1.0}
    return SideProfile(
        role=role, troops_total=1, stats_mode="scouted",
        formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
        formation_counts={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
        quality={c: ClassQuality(tier=6, fc=1) for c in CLASSES},
        panel={("Infantry", s): v for s, v in panel.items()}, panel_is_final=True,
        lead_heroes=({"Infantry": hero} if hero else {}), hero_levels=({hero: list(levels)} if hero else {}))


def _duel(attack_att, hero_att=None, levels_att=None, hero_def=None, levels_def=None, attack_def=1.0):
    own = _duel_side("rally", attack_att, hero_att, levels_att)
    enemy = _duel_side("garrison", attack_def, hero_def, levels_def)
    assert router._type1_classifiable(Matchup(own, enemy))[0]
    return api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})


def _note_clocks(fc):
    """(defender army dead at turn, attacker army dead at turn) from an abstain note."""
    m = re.search(r"defender army dead at turn (\d+), attacker army dead at turn (\d+)", fc.engine_note)
    assert m, fc.engine_note
    return int(m.group(1)), int(m.group(2))


def check_offense_probes():
    for name, attack, hero_a, lv_a, hero_d, lv_d, flag in OFFENSE_PROBES:
        fc = _duel(attack, hero_a, lv_a, hero_d, lv_d)
        assert fc.engine_path != "deterministic_law" and fc.confidence != "validated", (name, fc.engine_path)
        assert flag in fc.engine_note, (name, flag, fc.engine_note)
        _note_clocks(fc)                                   # both clocks are in the note


class TestReplayThroughTheFacade:
    def test_inputs_are_what_the_reports_record(self):
        # the profile builder reads the recorded levels; AV does not record Ahmose S2/S3 or Gatot's levels
        _, own, enemy = _load(AV_PATHS[0])
        assert enemy.hero_levels == {"Ahmose": [1, None, None]}
        assert own.hero_levels == {}
        _, own, enemy = _load([p for p in H_PATHS if p.name.startswith("H09")][0])
        assert own.hero_levels == {"Gatot": [3, 2, 2]}
        assert enemy.hero_levels == {"Eleonora": [4, 4, 4], "Patrick": [2, 1, None]}
        assert enemy.lead_heroes == {"Infantry": "Eleonora", "Lancer": "Patrick"}   # Patrick read from the Lancer slot

    @pytest.mark.parametrize("path", DECIDED, ids=_bid)
    def test_decided_battles_winner_and_turns(self, path):
        obs, fc = _facade(path)
        assert fc.engine_path == "deterministic_law", fc.engine_note
        assert fc.stochastic is False and fc.calibrated is True
        assert fc.p_win.p == 1.0 and fc.p_win.se == 0.0 and fc.confidence == "validated"
        turns = _turns(fc)
        assert abs(turns - obs) <= 1, (turns, obs)
        assert turns == EXPECTED_DECIDED[_bid(path)], (_bid(path), turns)   # drift guard
        assert "Lab extension 2026-10-02" in fc.engine_note
        # serializes through the unchanged wire contract
        d = serialize.forecast_to_dict(fc)
        json.dumps(d)
        assert d["engine"]["path"] == "deterministic_law"

    @pytest.mark.parametrize("path", LADDER_H01_H09, ids=_bid)
    def test_h01_h09_target_death_clock_in_the_abstain_note(self, path):
        obs, fc = _facade(path)
        assert fc.engine_path != "deterministic_law"            # the router abstains: see the xfail below
        assert "gatot_kit_unmeasured_inf_dealer" in fc.engine_note
        clock = _death_clock(fc)
        assert abs(clock - obs) <= CLOCK_TOLERANCE["H"], (clock, obs)
        assert clock == EXPECTED_CLOCK[_bid(path)], (_bid(path), clock)   # drift guard

    @pytest.mark.parametrize("path", AV_PATHS, ids=_bid)
    def test_av_target_death_clock_in_the_abstain_note(self, path):
        obs, fc = _facade(path)
        assert fc.engine_path != "deterministic_law"
        assert "loser_clock_unsupported" in fc.engine_note and "no winner is validated" in fc.engine_note
        clock = _death_clock(fc)
        assert abs(clock - obs) <= CLOCK_TOLERANCE["AV"], (clock, obs)
        assert clock == EXPECTED_CLOCK[_bid(path)], (_bid(path), clock)   # drift guard
        # MEASURED: Ahmose's counter reads floor((turns + 1) / 5) (53 / 55 / 57); the law's clock gives the same
        d, _own, _enemy = _load(path)
        counter = [s["triggers"] for s in d["defender"]["hero_skills"]
                   if s["hero"] == "Ahmose" and s["slot"] == "Skill 1"][0]
        assert (clock + 1) // 5 == counter, (_bid(path), clock, counter)

    @pytest.mark.parametrize("path", [pytest.param(p, marks=pytest.mark.xfail(strict=True, reason=GATOT_SHIELD_REASON))
                                      for p in LADDER_H01_H09], ids=_bid)
    def test_h01_h09_winner_is_called_by_the_router(self, path):
        _obs, fc = _facade(path)
        assert fc.engine_path == "deterministic_law" and fc.p_win.p == 1.0

    @pytest.mark.parametrize("path", [pytest.param(p, marks=pytest.mark.xfail(strict=True,
                                                                               reason=UNMODELLED_REVERSE_CLOCK_REASON))
                                      for p in AV_PATHS], ids=_bid)
    def test_av_winner_is_called_by_the_router(self, path):
        _obs, fc = _facade(path)
        assert fc.engine_path == "deterministic_law" and fc.p_win.p == 1.0


# --------------------------------------------------------------------------- mutation checks: each breakage must be caught
class TestMutationChecks:
    def test_the_checks_pass_on_the_real_code(self):
        check_decided_battles()
        check_death_clocks()
        check_unsupported_winners_abstain()

    def test_literal_one_minus_x_divisor_is_caught(self, monkeypatch):
        monkeypatch.setattr(lab.DamageTakenSchedule, "pass_at", lambda self, turn: 1.0 - self.x_at(turn))
        with pytest.raises(AssertionError):
            check_death_clocks()

    def test_one_divisor_per_cut_instead_of_one_per_turn_is_caught(self, monkeypatch):
        def each(self, turn):
            out = 1.0
            for c in self.cuts:
                if c["first"] is None or (turn >= c["first"] and (turn - c["first"]) % c["period"] < c["length"]):
                    out /= 1.0 + c["x"]
            return out
        monkeypatch.setattr(lab.DamageTakenSchedule, "pass_at", each)
        with pytest.raises(AssertionError):
            check_death_clocks()

    def test_tanking_factors_on_a_hero_less_target_are_caught(self, monkeypatch):
        # Stage 8R R1: the router's law call is api.predict_lab_battle (the lab engine); the mutation targets it
        real = api.predict_lab_battle
        monkeypatch.setattr(api, "predict_lab_battle",
                            lambda a, d, **kw: real(a, d, **{**kw, "count_law": "legacy"}))
        with pytest.raises(AssertionError):
            check_death_clocks()

    def test_the_old_extrapolated_g_w_is_caught(self, monkeypatch):
        monkeypatch.setattr(s6, "g_w_pair", lambda *a, **k: None)
        with pytest.raises(AssertionError):
            check_decided_battles()
        with pytest.raises(AssertionError):
            check_death_clocks()

    def test_the_health_pile_dropped_is_caught(self, monkeypatch):
        monkeypatch.setattr(lab, "apply_health_pile", lambda eff, kit: eff)
        with pytest.raises(AssertionError):
            check_decided_battles()          # H10 (Patrick +10 %) leaves the band

    def test_a_removed_winner_guard_is_caught(self, monkeypatch):
        monkeypatch.setattr(router, "_unsupported_winner", lambda *a, **k: None)
        with pytest.raises(AssertionError):
            check_unsupported_winners_abstain()     # AV would be answered "validated"

    def test_a_removed_loser_offense_bound_is_caught(self, monkeypatch):
        monkeypatch.setattr(lab, "offense_multiplier_bound", lambda heroes: 1.0)
        with pytest.raises(AssertionError):
            check_offense_probes()                  # loser Ahmose [1,5,5] at margins 1.18 / 2.34 would be validated

    def test_a_removed_winner_offense_guard_is_caught(self, monkeypatch):
        monkeypatch.setattr(lab, "offense_skills_present", lambda heroes: [])
        with pytest.raises(AssertionError):
            check_offense_probes()                  # a lab-hero winner would be validated
        monkeypatch.undo()
        check_offense_probes()                      # and the real guard passes


# --------------------------------------------------------------------------- damage-taken readings: the Wu Ming recheck
class TestDamageTakenReadingsOnTheWuMingLadder:
    """The 2026-09-11 ladder (captain + joiner Wu Ming, five rungs), re-read with cuts as DIVIDERS.  Independent of the
    Health and Ahmose ladders; its cuts are permanent, so it supports the pooled divisor but does not measure a timed
    cut overlapping a permanent one (Eleonora's pair does)."""

    def test_the_five_observed_multiples(self):
        obs = [o for _n, o, _p in wuming.rungs()]
        assert obs == pytest.approx([1.143, 1.085, 1.123, 1.044, 1.036], abs=6e-4)     # (e) is 1.0355

    def test_pooled_divisor_fits_one_divisor_per_cut_and_the_product_do_not(self):
        w = wuming.worst_errors()
        assert w["pooled"] < 0.010                      # 0.7 %
        assert 0.020 < w["per cut"] < 0.030             # 2.4 %
        assert w["literal"] > 0.040                     # 4.8 %: the product of (1 - x) GAME_RULES s.3 called measured
        assert w["pooled"] < w["per cut"] < w["literal"]


# --------------------------------------------------------------------------- the cell
class TestTheT10Fc2Cell:
    def test_frozen_value_is_what_the_derivation_gives(self):
        d = lab.derive_pair_cell()
        cell = s6.PAIR_CELLS[("Infantry", 10, 2, "Infantry", 9)]
        assert d["source"] == "H11"                      # the joint band over all eleven is EMPTY
        assert d["joint_empty"] and 0 < d["joint_gap"] < 0.01
        assert d["value"] == pytest.approx(cell["value"], abs=5e-4)
        assert d["band"][0] == pytest.approx(cell["band"][0], abs=1e-3)
        assert d["band"][1] == pytest.approx(cell["band"][1], abs=1e-3)
        assert cell["status"] == "measured_pair"

    def test_the_cell_replaces_the_extrapolation_only_for_its_own_configuration(self):
        t10 = {"cls": "Infantry", "tier": 10, "fc": 2, "count": 1}
        t9 = {"cls": "Infantry", "tier": 9, "fc": None, "count": 1}
        kit = {"gatot": True, "gatot_levels": (3, 2, 2)}
        assert s6.g_w_pair(t10, t9, kit) == (16.658, "measured_pair")
        assert s6.g_w_pair(t10, t9, {"gatot": True}) is None                         # levels not declared
        assert s6.g_w_pair(t10, t9, {"gatot": True, "gatot_levels": (3, 2, 1)}) is None
        assert s6.g_w_pair(t10, t9, None) is None
        assert s6.g_w_pair({**t10, "fc": 1}, t9, kit) is None                        # FC1 dealer
        assert s6.g_w_pair({**t10, "tier": 9}, t9, kit) is None                      # T9 dealer
        assert s6.g_w_pair({**t10, "count": 2}, t9, kit) is None
        assert s6.g_w_pair(t10, {**t9, "tier": 8}, kit) is None
        assert s6.g_w_pair(t10, {**t9, "fc": 2}, kit) is None
        assert s6.g_w_pair(t10, {**t9, "cls": "Lancer"}, kit) is None
        # the table itself is untouched: T8-T10 Infantry keep the T6-anchored extrapolation
        assert s6.g_w("Infantry", 10) == (pytest.approx(20.6895, abs=1e-3), "extrapolated")
        assert s6.g_w("Infantry", 9)[1] == "extrapolated" and s6.g_w("Infantry", 8)[1] == "extrapolated"

    def test_default_law_funcs_callers_never_see_the_cell(self):
        # predict_battle without the router's kit descriptor (the validators) is exactly the old extrapolation
        att = [{"cls": "Infantry", "tier": 10, "fc": 2, "count": 1,
                "panel": {"Attack": 549.5, "Defense": 545.5, "Lethality": 106.4, "Health": 111.6}}]
        dfn = [{"cls": "Infantry", "tier": 9, "fc": 1, "count": 1,
                "panel": {"Attack": 179.5, "Defense": 164.9, "Lethality": 114.4, "Health": 152.7}}]
        res = api.predict_deterministic_battle(att, dfn, att_kit={"gatot": True})
        assert res["turns"] == 145                               # H11 observed 117: the extrapolation, unchanged
        res = api.predict_deterministic_battle(att, dfn, att_kit={"gatot": True, "gatot_levels": (3, 2, 2)})
        assert res["turns"] == 117


# --------------------------------------------------------------------------- the kits and the schedule
class TestLabKits:
    def test_ahmose_first_trigger_is_turn_4_and_counter_is_floor_turns_plus_1_over_5(self):
        kit = lab.build_kit({"ahmose": (3, None, None)}, "Infantry")
        sched = lab.schedule_from_kit(kit)
        assert [t for t in range(1, 16) if sched.x_at(t)] == [4, 5, 9, 10, 14, 15]
        for turns in range(1, 400):
            triggers = sum(1 for t in range(1, turns + 1) if t >= 4 and (t - 4) % 5 == 0)
            assert triggers == (turns + 1) // 5

    def test_eleonora_s3_counter_is_floor_turns_over_5(self):
        kit = lab.build_kit({"eleonora": (4, 4, 4)}, "Infantry")
        s3 = [c for c in kit["dt_cuts"] if c["who"] == "eleonora S3"][0]
        for turns in range(1, 400):
            triggers = sum(1 for t in range(1, turns + 1) if t >= s3["first"] and (t - s3["first"]) % s3["period"] == 0)
            assert triggers == turns // 5

    def test_a_cut_x_passes_one_over_one_plus_x_and_overlapping_cuts_add_in_one_divisor(self):
        kit = lab.build_kit({"eleonora": (4, 4, 4), "patrick": (2, 1, None)}, "Infantry")
        assert kit["health_pile"] == pytest.approx(0.30)                 # Health skills ADD (GAME_RULES 6t)
        sched = lab.schedule_from_kit(kit)
        assert sched.pass_at(4) == pytest.approx(1 / 1.08)               # S2 alone
        assert sched.pass_at(5) == pytest.approx(1 / (1 + 0.08 + 0.20))  # S2 + S3 on the same turn: ONE divisor
        assert sched.pass_at(7) == pytest.approx(1 / 1.08)
        av = lab.schedule_from_kit(lab.build_kit({"ahmose": (3, None, None)}, "Infantry"))
        assert av.pass_at(4) == pytest.approx(1 / 1.40)                  # NOT 1 - 0.40
        assert av.pass_at(3) == 1.0 and av.pass_at(6) == 1.0

    def test_unmeasured_or_unrecorded_levels_are_declined_never_filled_in(self):
        for heroes, why in (
                ({"eleonora": (4, 4, None)}, "not recorded"),
                ({"eleonora": (5, 5, 5)}, "no recorded battle"),
                ({"eleonora": (None, None, None)}, "not recorded"),
                ({"patrick": (3, None, None)}, "no recorded battle"),
                ({"patrick": (None, 1, None)}, "not recorded"),
                ({"ahmose": (4, None, None)}, "no recorded battle"),
                ({"ahmose": (5, 5, 5)}, "no recorded battle"),
                ({"ahmose": [9]}, "malformed")):
            with pytest.raises(lab.LabKitDecline, match=why):
                lab.build_kit(heroes, "Infantry")
        with pytest.raises(lab.LabKitDecline, match="Infantry only"):
            lab.build_kit({"ahmose": (1, None, None)}, "Lancer")

    def test_schedule_without_cuts_is_the_plain_ceiling_and_survives_float_noise(self):
        assert lab.ceil_turns(458.00000000000006) == 458 and lab.ceil_turns(458.1) == 459
        assert lab.schedule_from_kit({}) is None and lab.schedule_from_kit(None) is None
        sched = lab.DamageTakenSchedule([])
        assert sched.advance(0, 12.3) == 13 and sched.advance(5, 0) == 5

    def test_health_pile_never_mutates_its_input(self):
        eff = {"A": 1.0, "D": 2.0, "L": 3.0, "H": 10.0}
        out = lab.apply_health_pile(eff, {"health_pile": 0.30})
        assert out["H"] == pytest.approx(13.0) and eff["H"] == 10.0
        assert lab.apply_health_pile(eff, {}) is eff and lab.apply_health_pile(eff, None) is eff


# --------------------------------------------------------------------------- the count rule at the law level
class TestCountLaw:
    PANEL_ATT = {"Attack": 172.8, "Defense": 170.8, "Lethality": 10.0, "Health": 2.0}
    PANEL_DEF = {"Attack": 155.2, "Defense": 145.2, "Lethality": 0.0, "Health": 0.0}

    def _army(self, tier, n, panel):
        return [{"cls": "Infantry", "tier": tier, "fc": 1, "count": n, "panel": panel}]

    def test_default_keeps_the_sequential_tanking_factors_byte_for_byte(self):
        res = api.predict_deterministic_battle(self._army(6, 1, self.PANEL_ATT), self._army(1, 4, self.PANEL_DEF),
                                               att_kit={"gatot": True})
        assert res["def_deaths"] == [(27, "Infantry"), (72, "Infantry"), (117, "Infantry"), (164, "Infantry")]

    def test_linear_count_law_for_a_target_that_is_not_gatot_led(self):
        res = api.predict_deterministic_battle(self._army(6, 1, self.PANEL_ATT), self._army(1, 4, self.PANEL_DEF),
                                               att_kit={"gatot": True}, count_law="linear_unless_gatot")
        assert [t for t, _ in res["def_deaths"]] == [64, 128, 192, 255]        # ceil(k x 63.676)
        assert res["winner"] == "attacker" and res["turns"] == 255

    def test_a_gatot_led_target_keeps_the_tanking_factors_under_either_setting(self):
        att, dfn = self._army(6, 1, self.PANEL_ATT), self._army(1, 4, self.PANEL_DEF)
        legacy = api.predict_deterministic_battle(att, dfn, att_kit={"gatot": True}, def_kit={"gatot": True})
        new = api.predict_deterministic_battle(att, dfn, att_kit={"gatot": True}, def_kit={"gatot": True},
                                               count_law="linear_unless_gatot")
        assert new["def_deaths"] == legacy["def_deaths"]

    def test_single_unit_results_do_not_depend_on_the_count_law(self):
        att, dfn = self._army(6, 1, self.PANEL_ATT), self._army(1, 1, self.PANEL_DEF)
        a = api.predict_deterministic_battle(att, dfn, att_kit={"gatot": True})
        b = api.predict_deterministic_battle(att, dfn, att_kit={"gatot": True}, count_law="linear_unless_gatot")
        assert a["def_deaths"] == b["def_deaths"] and a["turns"] == b["turns"]


# --------------------------------------------------------------------------- the router's domain
def _h_pair():
    d, own, enemy = _load([p for p in H_PATHS if p.name.startswith("H11")][0])
    return own, enemy


def _av():
    d, own, enemy = _load(AV_PATHS[0])
    return own, enemy


def _classify(own, enemy):
    return router._type1_classifiable(Matchup(own, enemy))


class TestRouterDomain:
    def test_the_measured_pairing_classifies(self):
        own, enemy = _h_pair()
        ok, why = _classify(own, enemy)
        assert ok, why

    @pytest.mark.parametrize("mutate", [
        "no_levels", "gatot_322_to_321", "dealer_fc1", "dealer_t9", "target_t8", "target_fc2", "target_count2",
        "dealer_lancer"])
    def test_everything_else_above_infantry_t7_stays_declined(self, mutate):
        own, enemy = _h_pair()
        if mutate == "no_levels":
            own.hero_levels = {}
        elif mutate == "gatot_322_to_321":
            own.hero_levels = {"Gatot": [3, 2, 1]}
        elif mutate == "dealer_fc1":
            own.quality["Infantry"] = ClassQuality(tier=10, fc=1)
        elif mutate == "dealer_t9":
            own.quality["Infantry"] = ClassQuality(tier=9, fc=2)
        elif mutate == "target_t8":
            enemy.quality["Infantry"] = ClassQuality(tier=8, fc=1)
        elif mutate == "target_fc2":
            enemy.quality["Infantry"] = ClassQuality(tier=9, fc=2)
        elif mutate == "target_count2":
            enemy.troops_total = 2
            enemy.formation_counts["Infantry"] = 2.0
        elif mutate == "dealer_lancer":
            own.formation_counts = {"Infantry": 0.0, "Lancer": 1.0, "Marksman": 0.0}
            own.formation = {"Infantry": 0.0, "Lancer": 1.0, "Marksman": 0.0}
            own.panel = {("Lancer", s): v for (_c, s), v in own.panel.items()}
        ok, why = _classify(own, enemy)
        assert not ok and ("tier/fc" in why or "count" in why or "hero" in why), why

    def test_the_pairing_works_with_roles_swapped(self):
        own, enemy = _h_pair()
        own.role, enemy.role = "garrison", "rally"
        ok, why = _classify(own, enemy)
        assert ok, why

    def test_a_non_gatot_infantry_target_of_2_to_18_units_classifies(self):
        own, enemy = _av()
        assert _classify(own, enemy)[0]
        for n, expect in ((2, True), (18, True), (19, False), (50, False)):
            enemy.troops_total = n
            enemy.formation_counts["Infantry"] = float(n)
            ok, why = _classify(own, enemy)
            assert ok == expect, (n, why)
            if not expect:
                assert "count" in why

    def test_count_rule_refuses_gatot_led_multi_sides_both_multi_and_other_classes(self):
        own, enemy = _av()
        enemy.lead_heroes = {"Infantry": "Gatot"}
        enemy.hero_levels = {}
        ok, why = _classify(own, enemy)
        assert not ok and "count" in why
        own, enemy = _av()
        own.troops_total = 2
        own.formation_counts["Infantry"] = 2.0
        ok, why = _classify(own, enemy)
        assert not ok and "count" in why                        # both sides multi-unit
        own, enemy = _av()
        enemy.formation_counts = {"Infantry": 0.0, "Lancer": 4.0, "Marksman": 0.0}
        enemy.formation = {"Infantry": 0.0, "Lancer": 1.0, "Marksman": 0.0}
        enemy.panel = {("Lancer", s): v for (_c, s), v in enemy.panel.items()}
        ok, why = _classify(own, enemy)
        assert not ok and "count" in why                        # the linear rule is measured on Infantry targets

    @staticmethod
    def _plain_side(role, tier, n, panel):
        return SideProfile(role=role, troops_total=n, stats_mode="scouted",
                           formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
                           formation_counts={"Infantry": float(n), "Lancer": 0.0, "Marksman": 0.0},
                           quality={c: ClassQuality(tier=tier, fc=1) for c in CLASSES},
                           panel={("Infantry", s): v for s, v in panel.items()}, panel_is_final=True)

    STRONG = {"Attack": 5.0, "Defense": 5.0, "Lethality": 1.0, "Health": 1.0}
    WEAK = {"Attack": 0.1, "Defense": 0.1, "Lethality": 0.0, "Health": 0.0}

    def test_a_multi_unit_side_that_would_win_gets_no_validated_winner(self):
        # 4 x T6 Infantry (big panel) against ONE T1 Infantry: the 4-unit side wins; its clock is the sqrt(N) dealer law,
        # measured on winners only -> abstain with both clocks, fall through to the army engine
        own = self._plain_side("rally", 1, 1, self.WEAK)
        enemy = self._plain_side("garrison", 6, 4, self.STRONG)
        assert _classify(own, enemy)[0]
        fc = api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})
        assert fc.engine_path != "deterministic_law"
        assert "count_dealer_clock_unvalidated" in fc.engine_note
        assert "defender army dead at turn" in fc.engine_note and "attacker army dead at turn" in fc.engine_note

    def test_a_multi_unit_side_that_would_lose_gets_no_validated_winner_either(self):
        # the mirror image: ONE strong T6 Infantry beats 4 weak T1 Infantry, but the call rests on the 4 units' reverse
        # clock (sqrt(N) pooling measured on winners only; linear in the Gatot-shield regime): no validated winner,
        # the target's death clock stays in the note
        own = self._plain_side("rally", 6, 1, self.STRONG)
        enemy = self._plain_side("garrison", 1, 4, self.WEAK)
        assert _classify(own, enemy)[0]
        fc = api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})
        assert fc.engine_path != "deterministic_law"
        assert "loser_clock_unsupported" in fc.engine_note and "4 units" in fc.engine_note
        assert "defender army dead at turn" in fc.engine_note


class TestNoValidatedWinnerWithoutASupportedReverseClock:
    @staticmethod
    def _lone_ahmose(levels):
        own, enemy = _av()                                  # T6 Gatot attacker; Ahmose defender
        enemy.troops_total = 1
        enemy.formation_counts["Infantry"] = 1.0
        enemy.hero_levels = {"Ahmose": levels}
        return own, enemy

    def test_unrecorded_offense_levels_of_the_loser_abstain(self):
        own, enemy = self._lone_ahmose([1, None, None])    # Ahmose S2 / S3 levels not recorded, as in AV01-AV03
        assert _classify(own, enemy)[0]
        fc = api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})
        assert fc.engine_path != "deterministic_law"
        assert "loser_offense_unrecorded" in fc.engine_note and "ahmose S2" in fc.engine_note
        assert "defender army dead at turn" in fc.engine_note

    def test_recorded_offense_levels_leave_the_winner_validated(self):
        own, enemy = self._lone_ahmose([1, 1, 1])          # all three levels recorded; one unit per side
        fc = api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})
        assert fc.engine_path == "deterministic_law" and fc.confidence == "validated" and fc.p_win.p == 1.0

    def test_offense_missing_names_what_is_unrecorded(self):
        assert lab.offense_missing({"ahmose": (1, None, None)}) == ["ahmose S2", "ahmose S3"]
        assert lab.offense_missing({"ahmose": (1, 1, None)}) == ["ahmose S3"]
        assert lab.offense_missing({"patrick": (2, 1, None)}) == []          # H10: Patrick S2 recorded
        assert lab.offense_missing({"eleonora": (4, 4, 4)}) == []
        assert lab.offense_missing({}) == []

    def test_h10_and_h11_stay_validated(self):
        # one unit per side and every offense level of the loser recorded (H10) / no hero (H11): winner called
        for p in DECIDED:
            _obs, fc = _facade(p)
            assert fc.engine_path == "deterministic_law" and fc.confidence == "validated", _bid(p)


class TestOffenseGuards:
    """QA round 3 (2026-10-02): through `api.predict`, one T6 unit per side, the law answered `validated` while a lab hero's
    UNMODELLED offense skills could change the answer: a losing Ahmose [1,5,5] (up to x4.0) at margins 1.18 / 2.34, and a
    winning Ahmose / Eleonora whose own clock is the answered turn count.  The guard only turns an answer into an abstain."""

    @pytest.mark.parametrize("probe", OFFENSE_PROBES, ids=lambda p: p[0])
    def test_each_qa_probe_abstains_with_both_clocks(self, probe):
        name, attack, hero_a, lv_a, hero_d, lv_d, flag = probe
        fc = _duel(attack, hero_a, lv_a, hero_d, lv_d)
        assert fc.engine_path != "deterministic_law"
        assert flag in fc.engine_note
        t_def_dead, t_att_dead = _note_clocks(fc)
        assert t_att_dead > t_def_dead                     # the law's winner is the attacker in every probe
        if flag == "loser_offense_could_close_gap":
            assert "4.00x" in fc.engine_note               # (1 + 0.20 x 5)(1 + 0.12 x 5)(1 + 0.05 x 5) = 4.0
            margin = t_att_dead / t_def_dead
            assert margin == pytest.approx(1.18 if "1.18" in name else 2.35, abs=0.03)
        else:
            assert "own offense is not in the clock" in fc.engine_note

    def test_the_loser_bound_is_a_comparison_not_a_verdict(self):
        # recorded levels [1,1,1]: bound 1.2 x 1.12 x 1.05 = 1.411.  Margin 1.18 -> abstain; margin 1.50 -> validated.
        assert lab.offense_multiplier_bound({"ahmose": (1, 1, 1)}) == pytest.approx(1.2 * 1.12 * 1.05)
        low = _duel(1.45, None, None, "Ahmose", [1, 1, 1])
        assert low.engine_path != "deterministic_law" and "loser_offense_could_close_gap" in low.engine_note
        assert "1.41x" in low.engine_note
        high = _duel(2.0, None, None, "Ahmose", [1, 1, 1])
        assert high.engine_path == "deterministic_law" and high.confidence == "validated" and high.p_win.p == 1.0

    def test_patrick_s2_level_1_against_a_wide_margin_stays_validated(self):
        # the H10 shape: Patrick [2,1,None] loses with margin >> 1.05
        for p in DECIDED:
            _obs, fc = _facade(p)
            assert fc.engine_path == "deterministic_law" and fc.confidence == "validated", _bid(p)
        assert lab.offense_multiplier_bound({"patrick": (2, 1, None)}) == pytest.approx(1.05)

    def test_the_guard_never_changes_a_clock(self):
        # the clocks in an abstain note are the law's own clocks, identical to a direct call of the law for the same input
        for args in ((1.45, None, None, "Ahmose", [1, 5, 5]), (1.5, "Eleonora", [4, 4, 4], None, None)):
            own = _duel_side("rally", args[0], args[1], args[2])
            enemy = _duel_side("garrison", 1.0, args[3], args[4])
            (att_unit, _c1, _n1, att_kit), (def_unit, _c2, _n2, def_kit) = (router._army_for_side(own),
                                                                         router._army_for_side(enemy))
            res = api.predict_deterministic_battle([att_unit], [def_unit], att_kit=att_kit or None,
                                                   def_kit=def_kit or None, count_law="linear_unless_gatot")
            fc = api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})
            assert fc.engine_path != "deterministic_law"
            assert _note_clocks(fc) == (res["def_deaths"][-1][0], res["att_deaths"][-1][0])

    def test_bound_and_presence_helpers(self):
        assert lab.offense_multiplier_bound({"ahmose": (1, 5, 5)}) == pytest.approx(4.0)
        assert lab.offense_multiplier_bound({"eleonora": (4, 4, 4)}) == pytest.approx(1.2)        # S3 peak; S2 is Marksman-only
        assert lab.offense_multiplier_bound({"eleonora": (4, 4, 4), "patrick": (2, 1, None)}) == pytest.approx(1.2 * 1.05)
        assert lab.offense_multiplier_bound({"ahmose": (1, None, None)}) is None                    # unrecorded
        assert lab.offense_multiplier_bound({}) == 1.0
        assert lab.offense_skills_present({"ahmose": (1, None, 5)}) == ["ahmose S2 (unrecorded)", "ahmose S3 (level 5)"]
        assert lab.offense_skills_present({}) == []

    def test_the_offense_ladders_are_the_catalog_rows(self):
        # traceability: every ladder is re-parsed from wos_sim/data/skill_display/hero_skills.json
        cat = json.loads((Path(__file__).resolve().parents[2] / "data" / "skill_display" / "hero_skills.json")
                         .read_text(encoding="utf-8"))["heroes"]

        def ladders(hero, slot):
            text = [s["effect"] for s in cat[hero]["skills"] if s["slot"] == f"skill_{slot}"][0]
            out = []
            for m in re.finditer(r"(\d+)%/(\d+)%/(\d+)%/(\d+)%/(\d+)%", text):
                out.append((text[:m.start()].rsplit(" ", 6)[-6:], tuple(int(g) / 100 for g in m.groups())))
            return out

        p2 = ladders("Patrick", 2)
        assert len(p2) == 1 and "Attack" in " ".join(p2[0][0]) and p2[0][1] == lab.OFFENSE_LADDERS[("patrick", 2)][0]
        e3 = ladders("Eleonora", 3)
        assert e3[0][1] == lab.OFFENSE_LADDERS[("eleonora", 3)][0] and "damage dealt" in cat["Eleonora"]["skills"][2]["effect"]
        a2 = ladders("Ahmose", 2)
        assert len(a2) == 1 and a2[0][1] == lab.OFFENSE_LADDERS[("ahmose", 2)][0]
        a3 = ladders("Ahmose", 3)
        assert [g for _w, g in a3] == [tuple(l) for l in lab.OFFENSE_LADDERS[("ahmose", 3)]]
        assert "damage per attack" in cat["Ahmose"]["skills"][2]["effect"]


class TestHeroLevelRules:
    def test_a_lab_hero_without_recorded_levels_is_declined_as_before(self):
        own, enemy = _av()
        enemy.hero_levels = {}
        ok, why = _classify(own, enemy)
        assert not ok and why.startswith("hero:") and "levels" in why

    @pytest.mark.parametrize("levels", [[4, 4, None], [5, 5, 5], [None, None, None]])
    def test_eleonora_needs_all_three_recorded_measured_levels(self, levels):
        d, own, enemy = _load([p for p in H_PATHS if p.name.startswith("H01")][0])
        enemy.hero_levels = {"Eleonora": levels}
        ok, why = _classify(own, enemy)
        assert not ok and why.startswith("hero:")

    def test_a_lab_hero_cannot_share_a_side_with_another_kit_hero(self):
        own, enemy = _av()
        enemy.lead_heroes = {"Infantry": "Ahmose", "Lancer": "Vulcanus"}
        ok, why = _classify(own, enemy)
        assert not ok and "unmeasured" in why

    def test_lab_heroes_are_measured_on_infantry_only(self):
        own, enemy = _av()
        enemy.troops_total = 1
        enemy.formation_counts = {"Infantry": 0.0, "Lancer": 1.0, "Marksman": 0.0}
        enemy.formation = {"Infantry": 0.0, "Lancer": 1.0, "Marksman": 0.0}
        enemy.panel = {("Lancer", s): v for (_c, s), v in enemy.panel.items()}
        ok, why = _classify(own, enemy)
        assert not ok and why.startswith("hero:") and "Infantry only" in why

    def test_gatot_and_seoyoon_levels(self):
        own, _enemy = _av()
        assert router._kit_for_side(own, "Infantry") == {"gatot": True}                 # no levels: exactly as before
        own.hero_levels = {"Gatot": [3, 2, 2]}
        assert router._kit_for_side(own, "Infantry") == {"gatot": True, "gatot_levels": (3, 2, 2)}
        sy = SideProfile(role="rally", troops_total=1, formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
                         formation_counts={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
                         quality={c: ClassQuality(tier=1, fc=1) for c in CLASSES}, lead_heroes={"Infantry": "Seo-yoon"})
        assert router._kit_for_side(sy, "Infantry") == {"seoyoon": 3}                   # no level recorded: default L3
        sy.hero_levels = {"Seo-yoon": [2, None, None]}
        assert router._kit_for_side(sy, "Infantry") == {"seoyoon": 2}
        sy.hero_levels = {"Seo-yoon": [5, None, None]}
        ok, why = router._lab_side_check(sy, "own", "Infantry")
        assert not ok and "Seo-yoon" in why

    def test_lab_kit_is_read_from_any_class_slot(self):
        d, own, enemy = _load([p for p in H_PATHS if p.name.startswith("H10")][0])
        assert enemy.lead_heroes == {"Lancer": "Patrick"}
        kit = router._kit_for_side(enemy, "Infantry")
        assert kit["health_pile"] == pytest.approx(0.10) and kit["dt_cuts"] == []


# --------------------------------------------------------------------------- the wire format
class TestProfileField:
    def test_absent_field_serializes_exactly_as_before(self):
        d = serialize.profile_to_dict(SideProfile())
        assert "hero_levels" not in d
        assert set(d) == {"label", "role", "troops_total", "stats_mode", "formation", "formation_counts", "quality",
                          "panel", "panel_is_final", "own_buffs", "debuffs_on_enemy", "widgets_in_panel",
                          "lead_heroes", "joiners"}
        back = serialize.profile_from_dict(d)
        assert back.hero_levels == {}

    def test_round_trip_and_validation(self):
        p = SideProfile(lead_heroes={"Infantry": "Eleonora", "Lancer": "Patrick"},
                        hero_levels={"Eleonora": [4, 4, 4], "Patrick": [2, 1, None]})
        d = serialize.profile_to_dict(p)
        assert d["hero_levels"] == {"Eleonora": [4, 4, 4], "Patrick": [2, 1, None]}
        json.dumps(d)
        back = serialize.profile_from_dict(json.loads(json.dumps(d)))
        assert back.hero_levels == p.hero_levels
        assert validate.profile_problems(back, "own") == []

    @pytest.mark.parametrize("levels, fragment", [
        ({"Nobody": [1]}, "unknown hero"),
        ({"Ahmose": [1]}, "not a lead hero or joiner"),
        ({"Eleonora": [6]}, "1-3 skill levels"),
        ({"Eleonora": [0, 1, 1]}, "1-3 skill levels"),
        ({"Eleonora": [1, 1, 1, 1]}, "1-3 skill levels"),
        ({"Eleonora": 4}, "1-3 skill levels"),
        ({"Eleonora": [True]}, "1-3 skill levels"),
        ({"Eleonora": ["4"]}, "1-3 skill levels")])
    def test_bad_levels_are_reported(self, levels, fragment):
        p = SideProfile(lead_heroes={"Infantry": "Eleonora"}, hero_levels=levels)
        problems = validate.profile_problems(p, "own")
        assert any(fragment in x for x in problems), problems

    def test_the_field_is_inert_for_the_army_engine(self):
        # documented limit: construct / pvp_turn_engine ignore hero_levels (catalog rows are level 5)
        from wos_sim.predictor import construct
        base = SideProfile(lead_heroes={"Infantry": "Gatot"})
        with_levels = SideProfile(lead_heroes={"Infantry": "Gatot"}, hero_levels={"Gatot": [1, 1, 1]})
        a = construct.build(Matchup(base, SideProfile(role="garrison")), apply_legacy_skills=False)
        b = construct.build(Matchup(with_levels, SideProfile(role="garrison")), apply_legacy_skills=False)
        assert a.engine_params == b.engine_params


# --------------------------------------------------------------------------- nothing that was served before has moved
def _snapshot():
    return json.loads(SNAPSHOT.read_text(encoding="utf-8"))


def _side_from_snapshot(role, d):
    cls = d["cls"]
    return SideProfile(
        role=role, troops_total=d["count"], stats_mode="scouted",
        formation={k: (1.0 if k == cls else 0.0) for k in CLASSES},
        formation_counts={k: (float(d["count"]) if k == cls else 0.0) for k in CLASSES},
        quality={k: ClassQuality(tier=d["tier"], fc=d["fc"]) for k in CLASSES},
        panel={(cls, s): v for s, v in d["panel"].items()}, panel_is_final=True,
        lead_heroes=dict(d["lead_heroes"]))


NEW_ROWS = _snapshot()["new_count_domain"]
COUNT_ROWS_REASON = (UNMODELLED_REVERSE_CLOCK_REASON + " Rows that abstain earlier do so by "
                     "`gatot_kit_unmeasured_inf_dealer`: the multi-unit side's naive clock is the shorter one, the Gatot "
                     "shield again.")


class TestEveryExistingRouterInputIsUnchanged:
    """The 99 corpus rows the router handled at HEAD 5a0a671 (46 answered, 53 abstained), inputs and the HEAD outputs
    recorded in router_head_snapshot.json by running HEAD's own code (no levels, no new kwargs).  The
    classification, the answer, the confidence, p_win and the note must all be byte-identical."""

    ROWS = _snapshot()["rows"]

    def test_the_snapshot_has_what_it_says(self):
        assert len(self.ROWS) == 99
        kinds = [r["head"]["result"] for r in self.ROWS]
        assert kinds.count("forecast") == 46 and kinds.count("abstain") == 53

    @pytest.mark.parametrize("rec", ROWS, ids=lambda r: r["id"][:64])
    def test_row(self, rec):
        own = _side_from_snapshot("rally", rec["attacker"])
        enemy = _side_from_snapshot("garrison", rec["defender"])
        m = Matchup(own, enemy)
        ok, _why = router._type1_classifiable(m)
        head = rec["head"]
        assert ok is head["classifiable"]
        fc, note = router._try_deterministic(m)
        if head["result"] == "forecast":
            assert fc is not None
            assert fc.p_win.p == head["winner_p"] and fc.confidence == head["confidence"]
            assert fc.engine_note == head["note"]
        else:
            assert fc is None and note == head["note"]
        assert "Lab extension" not in (fc.engine_note if fc is not None else note)

    @pytest.mark.parametrize("rec", _snapshot()["rejected_at_head"], ids=lambda r: r["id"][:64])
    def test_rejected_rows_stay_rejected_unless_they_are_the_new_count_domain(self, rec):
        a, d = rec["attacker"], rec["defender"]

        def new_domain(multi, single):
            return (multi["cls"] == "Infantry" and 2 <= multi["count"] <= 18 and single["count"] == 1
                    and "Gatot" not in multi["lead_heroes"].get("Infantry", ""))
        if (a["count"] != 1 and new_domain(a, d)) or (d["count"] != 1 and new_domain(d, a)):
            pytest.skip("inside the new linear-count domain (asserted below)")
        own, enemy = _side_from_snapshot("rally", a), _side_from_snapshot("garrison", d)
        ok, why = router._type1_classifiable(Matchup(own, enemy))
        assert not ok and why.split(":")[0] == rec["head"]["reason_tag"], why

    @pytest.mark.parametrize("rec", NEW_ROWS, ids=lambda r: r["id"][:60])
    def test_rows_the_linear_count_rule_opens_give_a_target_death_clock_and_no_winner(self, rec):
        # one single-unit side against a hero-less Infantry side of 2-18 units (FarSeer 1v18 beasts, A04, N01).
        # Before 2026-10-02 these fell through to the army engine (rejected: count).  Now the router gives the TARGET's
        # death clock (the linear count law) in an abstain note and validates NO winner.
        own = _side_from_snapshot("rally", rec["attacker"])
        enemy = _side_from_snapshot("garrison", rec["defender"])
        m = Matchup(own, enemy)
        ok, why = router._type1_classifiable(m)
        assert ok, why
        fc, note = router._try_deterministic(m)
        assert fc is None                                              # never a validated forecast
        assert "loser_clock_unsupported" in note or "gatot_kit_unmeasured_inf_dealer" in note, note
        if rec["obs_winner"] == "attacker":
            clock = int(re.search(r"defender army dead at turn (\d+)", note).group(1))
            tol = 1 if "loser_clock_unsupported" in note else 2        # N01 281 and the T6 beast 487 vs 486; the rest +1 / +2
            assert abs(clock - rec["obs_turns"]) <= tol, (clock, rec["obs_turns"])

    @pytest.mark.parametrize("rec", [pytest.param(r, marks=pytest.mark.xfail(strict=True, reason=COUNT_ROWS_REASON))
                                     for r in NEW_ROWS if r["obs_winner"] == "attacker"],
                             ids=lambda r: r["id"][:60])
    def test_rows_the_linear_count_rule_opens_winner_call(self, rec):
        own = _side_from_snapshot("rally", rec["attacker"])
        enemy = _side_from_snapshot("garrison", rec["defender"])
        fc, _note = router._try_deterministic(Matchup(own, enemy))
        assert fc is not None and fc.confidence == "validated"

    def test_the_fixtures_of_test_type1_router_still_answer_identically(self):
        from wos_sim.predictor.tests import test_type1_router as old
        att, dfn = old._farseer_confident()
        fc = api.predict(att, dfn, n=1, seed=0, params={"engine": "turn"})
        assert fc.engine_note == ("Deterministic Type-1 law (stage6.7): exact result -- attacker wins at turn 105.")
        att, dfn = old._near_mirror_coin_flip()
        fc = api.predict(att, dfn, n=1, seed=0, params={"engine": "turn"})
        assert fc.confidence == "coin_flip" and fc.p_win.p == 0.5 and "Lab extension" not in fc.engine_note


# --------------------------------------------------------------------------- over HTTP, exactly as the browser would send it
def _client():
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient
    from wos_sim.predictor.server import app
    return TestClient(app)


class TestOverTheWire:
    def test_hero_levels_travel_through_the_api_and_the_law_answers(self):
        d, own, enemy = _load([p for p in H_PATHS if p.name.startswith("H10")][0])   # H10: Patrick S1 level 2
        body = {"own": serialize.profile_to_dict(own), "enemy": serialize.profile_to_dict(enemy), "n": 5, "seed": 0}
        assert body["enemy"]["hero_levels"] == {"Patrick": [2, 1, None]}
        r = _client().post("/api/predict", json=body)
        assert r.status_code == 200, r.text
        out = r.json()
        assert out["engine"]["path"] == "deterministic_law" and out["engine"]["confidence"] == "validated"
        assert out["verdict"]["win"]["p"] == 1.0
        assert abs(out["rounds"]["win"]["median"] - d["turn_inference"]["turns"]) <= 1

    def test_an_abstain_travels_as_the_army_engines_forecast_with_the_clock_in_the_note(self):
        d, own, enemy = _load(AV_PATHS[2])                       # AV03: Ahmose Viper Formation level 3, 4 defenders
        body = {"own": serialize.profile_to_dict(own), "enemy": serialize.profile_to_dict(enemy), "n": 5, "seed": 0}
        assert body["enemy"]["hero_levels"] == {"Ahmose": [3, None, None]}
        r = _client().post("/api/predict", json=body)
        assert r.status_code == 200, r.text
        out = r.json()
        assert out["engine"]["path"] != "deterministic_law"
        assert "loser_clock_unsupported" in out["engine"]["note"]
        clock = int(re.search(r"defender army dead at turn (\d+)", out["engine"]["note"]).group(1))
        assert abs(clock - d["turn_inference"]["turns"]) <= 1

    def test_malformed_levels_are_a_clean_400(self):
        _d, own, enemy = _load(AV_PATHS[0])
        body = {"own": serialize.profile_to_dict(own), "enemy": serialize.profile_to_dict(enemy), "n": 5, "seed": 0}
        body["enemy"]["hero_levels"] = {"Ahmose": [9]}
        r = _client().post("/api/predict", json=body)
        assert r.status_code == 400
