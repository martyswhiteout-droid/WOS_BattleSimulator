"""winprob._joiner_mults -- Damage-Taken channel composition (QA fix, 2026-09-16).

Before this fix, _joiner_mults resolved a single JOINER skill's multiple
Damage-Taken rows by keeping whichever row had the largest |amount|,
regardless of which damage CHANNEL (Normal vs Skills vs Both) it applied to.
That overstated toughness whenever a skill's biggest reduction lived on the
Skills channel: Wu Ming S1 (-25% Normal, -30% Skills) folded as the -30% row
even though Wu Ming deals ordinary Normal damage every turn, not Skills
damage -- at 3 copies that was (1/0.70)**3 instead of the physically correct
Normal-channel figure, a ~23% overstatement that alone lifted a near-even
garrison to a 75% headline.

2026-10-02 (owner ruling "never apply fudge factors ever, use deterministic
algorithms"): Damage-Taken CUTS active on one (side, class) ADD inside ONE
divisor 1/(1 + sum x) - the form the engine uses (GAME_RULES.md s.6u: measured by
the Ahmose ladder, the Wu Ming recheck and Eleonora's pair) - so a cut of x makes
the class (1 + x) as tough, and three -25% cuts make it 1 + 0.75 = 1.75 as tough
(the product 1/(0.75)**3 = 2.37 this file used to pin is the rejected form).
The CHANNEL rule below (which rows count for a normal hit) is unchanged.

The fix: within one skill, a Normal hit is reduced by every row whose
category is Normal OR Both (they compound with each other -- a Both row
applies to every hit, so it stacks with a Normal row on the same skill); a
Skills-only row is used only as a FALLBACK when the skill has no Normal/Both
row at all for that (target, class). This mirrors the engine's own channel
split (pvp_turn_engine._stack_view / TURN_PARAMS) and the DT experiment's
measurement (wos_sim/formula_research/EXPERIMENT_DT_STACKING.md s.8): normal
attacks are the default channel, so the display's strength proxy follows it.
"""
import json
import os

import pytest

from wos_sim.models import (
    AffectingSide,
    CombatContext,
    DamageCategory,
    EffectReceiver,
    SkillAttribute,
    SkillCategory,
    SkillEffect,
    SkillMechanic,
    SkillSource,
)
from wos_sim.predictor import construct, winprob
from wos_sim.predictor.profiles import Matchup
from wos_sim.predictor.serialize import profile_from_dict
from wos_sim.pvp_turn_engine import SkillDef, skill_defs_from_matchup

_ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "..")
_GEN15_RALLY_WM = os.path.join(_ROOT, "Scenarios", "Gend15", "Gen15_Rally_WM.json")


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _dt_row(amount, category, receiver=EffectReceiver.INFANTRY,
           side=AffectingSide.FRIEND):
    """Minimal real SkillEffect row exercising only the fields _joiner_mults
    reads (attribute/side/receiver/amount/damage_category); every other
    column is irrelevant to a Damage-Taken passive row."""
    return SkillEffect(
        hero="Synthetic", source=SkillSource.SKILL_1, context=CombatContext.ALL,
        side=side, receiver=receiver, attribute=SkillAttribute.DAMAGE_TAKEN,
        amount=amount, mechanic=SkillMechanic.STATS_BASED,
        damage_category=category, category=SkillCategory.DAMAGE_TAKEN,
    )


def _joiner_skill(*rows, side="attacker", owner="Synthetic"):
    return SkillDef(owner=owner, side=side, slot="skill_1", role="joiner",
                    troop=None, rows=rows)


@pytest.mark.skipif(not os.path.exists(_GEN15_RALLY_WM), reason="Gen15_Rally_WM fixture absent")
def test_three_wu_ming_tough_multiplier_follows_normal_channel():
    """3x Wu Ming S1 on Gen15_Rally_WM's garrison Infantry must fold as
    1 + 3 x 0.25 -- the Normal-channel cuts inside one divisor -- not the old
    strongest-|amount| rule's figure (which picked the Skills -30% row over the
    Normal -25% row), and not the rejected product (1/0.75)**3.

    The fixture's enemy joiners are cleared: the stock enemy lineup (Nora,
    Jessie, Blanchette, Hendrik) includes Hendrik's real "Foe Infantry
    Defense -25%" row, which folds into the SAME mult[defender][Infantry]
    [tough] bucket through the ordinary (non-DT) stat path and would
    otherwise confound this test's isolation of Wu Ming's DT-channel
    composition -- that contribution is real game data, untouched by this
    fix, and is exercised on its own by the other tests in this module."""
    d = _load(_GEN15_RALLY_WM)
    own = profile_from_dict(d["own"])
    own.joiners = ["Wu Ming"] * 3
    # 2026-10-02: the garrison's own CAPTAINS are cleared too. The fold now counts
    # captains' stat skills (hero skills are in no panel, GAME_RULES.md s.6t), and the
    # fixture's Gen-15 captains carry stat rows that fold into this very
    # [defender][Infantry][tough] bucket, which would confound the isolation of the
    # Damage-Taken composition this test is about.
    own.lead_heroes = {}
    enemy = profile_from_dict(d["enemy"])
    enemy.joiners = []
    con = construct.build(Matchup(own, enemy), apply_legacy_skills=False)
    # own is the garrison in this fixture, so it maps to the "defender" side key.
    assert con.own_is_attacker is False, "expected own (garrison) to map to defender"
    mult = winprob._joiner_mults(skill_defs_from_matchup(con))
    expected = 1.0 + 3 * 0.25
    assert mult["defender"]["Infantry"]["tough"] == pytest.approx(expected, abs=1e-9)


def test_skills_only_row_is_a_fallback_when_no_normal_or_both_row_exists():
    """A synthetic skill whose only DT row is Skills-category -30% (no
    Normal/Both row at all) must fall back to the Skills channel: 1 + 0.30."""
    skill = _joiner_skill(_dt_row(-0.30, DamageCategory.SKILLS))
    mult = winprob._joiner_mults([skill])
    assert mult["attacker"]["Infantry"]["tough"] == pytest.approx(1.0 + 0.30, abs=1e-9)


def test_normal_and_both_rows_on_one_skill_compound_with_each_other():
    """Normal -10% and Both -20% on the same class in ONE skill both apply to
    a normal hit, so both count - and, as cuts, they add inside one divisor:
    1 + 0.10 + 0.20 (the latent Both+Normal case the old strongest-row rule
    also got wrong)."""
    skill = _joiner_skill(
        _dt_row(-0.10, DamageCategory.NORMAL),
        _dt_row(-0.20, DamageCategory.BOTH),
    )
    mult = winprob._joiner_mults([skill])
    expected = 1.0 + 0.10 + 0.20
    assert mult["attacker"]["Infantry"]["tough"] == pytest.approx(expected, abs=1e-9)


def test_normal_row_present_ignores_a_sibling_skills_row_on_the_same_skill():
    """The exact Wu Ming shape in isolation: one skill with BOTH a Normal
    -25% row and a Skills -30% row must use only the Normal row (1 + 0.25), not
    the Skills row and not both together -- a hit is either a
    Normal hit or a Skills hit, never both, so once a Normal/Both row exists
    the Skills-only row for the same skill is inert."""
    skill = _joiner_skill(
        _dt_row(-0.25, DamageCategory.NORMAL),
        _dt_row(-0.30, DamageCategory.SKILLS),
    )
    mult = winprob._joiner_mults([skill])
    assert mult["attacker"]["Infantry"]["tough"] == pytest.approx(1.0 + 0.25, abs=1e-9)


def test_multiple_copies_of_the_same_joiner_add_inside_one_divisor():
    """Copies of the same joiner remain separate SkillDefs and each adds its own
    cut to the one divisor (2026-10-02; they used to multiply) -- 3 independent
    -25%-Normal skills fold as 1 + 3 x 0.25, same shape as the real Wu Ming case."""
    skills = [_joiner_skill(_dt_row(-0.25, DamageCategory.NORMAL)) for _ in range(3)]
    mult = winprob._joiner_mults(skills)
    expected = 1.0 + 3 * 0.25
    assert mult["attacker"]["Infantry"]["tough"] == pytest.approx(expected, abs=1e-9)
