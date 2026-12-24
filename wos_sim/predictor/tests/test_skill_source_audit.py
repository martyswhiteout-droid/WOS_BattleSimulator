"""Offline tests for wos_sim/skill_source_audit.py.

The wiki moved its hero pages to https://whiteoutsurvival.wiki/hero/<slug> with
new markup (2026-12-09): each kind of skill sits in its own
<section data-hero-panel="...">. These pin how the live audit cuts a page into
skill texts, and run the cached audit for the Gen-17 heroes. Nothing here
touches the network or writes a file.
"""
import importlib.util
import json
import unittest
from pathlib import Path
from unittest import mock

from wos_sim import skill_source_audit as audit

ROOT = Path(__file__).resolve().parents[3]
# the scraper is a script, not a package module: load it by path (its import has no side effect)
_spec = importlib.util.spec_from_file_location(
    "fetch_hero_skill_assets_beside_the_audit", ROOT / "scripts" / "fetch_hero_skill_assets.py")
fetch = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fetch)
ROSTER = sorted(json.loads((ROOT / "wos_sim" / "data" / "hero_generations.json").read_text(encoding="utf-8")))


def _ladder(values):
    return f'<strong><span style="color:#00f183">{values}</span></strong>'


def _row(title, body):
    return ('<article class="hero-skill-row"><img src="https://cdn.example/icon.png" alt="">'
            f'<div><h3>{title}</h3><div class="entry-richtext"><p>{body}</p></div></div></article>')


def _panel(name, heading, rows):
    return (f'<section class="hero-data-panel" data-hero-panel="{name}"><h2>{heading}</h2>'
            + "".join(rows) + "</section>\n")


# Aiden's three Expedition skills as the wiki printed them on 2026-12-09.
_STARFIRE_WALL = _row(
    "Starfire Wall",
    "Infantry under Aiden\u2019s command have a 40% chance to activate a protective energy "
    "field, increasing troops&#39; Defense by " + _ladder("10% / 20% / 30% / 40% / 50%")
    + " for 1 turn.")
_SCARLET_BRIGADE = _row(
    "Scarlet Brigade",
    "Adapted versions of Aiden\u2019s arm technology increase troops\u2019 Attack by "
    + _ladder("3% / 6% / 9% / 12% / 15%") + " and Defense by "
    + _ladder("2% / 4% / 6% / 8% / 10%") + ".")
_RUSH = _row(
    "Rush",
    "The fires of battle call out to Aiden through the fog of war. Every 2 turns, Aiden "
    "increases all troops\u2019 Attack by " + _ladder("10% / 20% / 30% / 40% / 50%")
    + " for 1 turn.")
_AIDEN_ROWS = (_STARFIRE_WALL, _SCARLET_BRIGADE, _RUSH)


def _page(expedition_rows):
    """A hero page in the wiki's shape: Exploration, Expedition and gear panels,
    each holding hero-skill-row articles with figures of their own."""
    return (
        '<html><body><div class="hero-layout">'
        + _panel("exploration", "Exploration skills", [
            _row("Torch Shield", "Shields the squad for 4 turns, absorbing "
                 + _ladder("70% / 77% / 84% / 91% / 98%") + " of damage."),
            _row("Fire Fist", "Strikes one foe every 3 attacks."),
            _row("Bloodlust", "A 65% chance to raise Attack."),
        ])
        + _panel("expedition", "Expedition skills", expedition_rows)
        + _panel("gear", "Exclusive gear", [
            ('<article class="hero-skill-row"><img src="https://cdn.example/gear.png" alt="">'
             '<div><h3>Burning Fist</h3><dl class="hero-gear-stats"><div><dt>Troop Lethality</dt>'
             '<dd>575.00%</dd></div></dl></div></article>'),
            _row("Guardians of Iron", "Aiden\u2019s resolve boosts Defender troops\u2019 Attack by "
                 + _ladder("5% / 7.5% / 10% / 12.5% / 16%") + " for 7 turns, every 9 turns."),
        ])
        + "</div></body></html>")


class TestExpeditionSkillTexts(unittest.TestCase):
    def test_gives_one_text_per_expedition_skill_in_slot_order(self):
        texts = audit.expedition_skill_texts(_page(_AIDEN_ROWS))
        self.assertEqual(list(texts), ["skill_1", "skill_2", "skill_3"])
        self.assertTrue(texts["skill_1"].startswith("Starfire Wall"))
        self.assertTrue(texts["skill_2"].startswith("Scarlet Brigade"))
        self.assertTrue(texts["skill_3"].startswith("Rush"))

    def test_each_slot_holds_its_own_figures_and_nothing_from_another_panel(self):
        texts = audit.expedition_skill_texts(_page(_AIDEN_ROWS))
        self.assertEqual(audit.wiki_tokens(texts["skill_1"]),
                         {"40% chance", "40%", "10%", "50%", "for 1 turn"})
        self.assertEqual(audit.wiki_tokens(texts["skill_2"]), {"3%", "15%", "2%", "10%"})
        # the last Expedition skill ends where its panel ends: nothing of the
        # exclusive gear that follows (575%, 16%, "for 7 turns", "every 9 turns")
        self.assertEqual(audit.wiki_tokens(texts["skill_3"]),
                         {"10%", "50%", "every 2 turns", "for 1 turn"})
        everything = set().union(*(audit.wiki_tokens(text) for text in texts.values()))
        for foreign in ("98%", "65% chance", "every 3 attacks", "for 4 turns",
                        "575%", "16%", "for 7 turns", "every 9 turns"):
            self.assertNotIn(foreign, everything)

    def test_empty_third_row_of_a_two_skill_hero_is_skipped(self):
        # an SR hero's panel on 2026-12-10 (whiteoutsurvival.wiki/hero/bahiti)
        placeholder = ('<article class="hero-skill-row"><div><h3></h3>'
                       '<div class="entry-richtext"></div></div></article>')
        texts = audit.expedition_skill_texts(
            _page([_row("Sixth Sense", "Reduces damage taken by 20%."),
                   _row("Fluorescence", "A 50% chance of 50% more damage."), placeholder]))
        self.assertEqual(list(texts), ["skill_1", "skill_2"])
        self.assertTrue(texts["skill_2"].startswith("Fluorescence"))

    def test_page_without_an_expedition_panel_gives_no_text(self):
        self.assertEqual(audit.expedition_skill_texts("<html><body>moved</body></html>"), {})
        only_exploration = _panel("exploration", "Exploration skills", [_RUSH])
        self.assertEqual(audit.expedition_skill_texts(only_exploration), {})


class TestWikiTokens(unittest.TestCase):
    def test_level_ladder_counts_as_its_first_and_last_step_however_it_is_spaced(self):
        expected = {"10%", "50%", "for 1 turn"}
        # the older pages print the ladder tight, the 2026-12 pages spaced
        self.assertEqual(audit.wiki_tokens("Defense by 10%/20%/30%/40%/50% for 1 turn."),
                         expected)
        self.assertEqual(audit.wiki_tokens("Defense by 10% / 20% / 30% / 40% / 50% for 1 turn."),
                         expected)
        self.assertEqual(audit.wiki_tokens("equal to Attack*6 / 12 / 18 / 24 / 30% for 1 turn"),
                         audit.wiki_tokens("equal to Attack*6/12/18/24/30% for 1 turn"))

    def test_middle_step_of_a_spaced_ladder_is_not_taken_for_the_level_5_figure(self):
        tokens = audit.wiki_tokens("increasing troops' Defense by 10% / 20% / 30% / 40% / 50%")
        for middle in ("20%", "30%", "40%"):
            self.assertNotIn(middle, tokens)


class TestHeroSlug(unittest.TestCase):
    def test_plain_names_become_lower_case_slugs(self):
        self.assertEqual(audit.hero_slug("Aiden"), "aiden")
        self.assertEqual(audit.hero_slug("Wu Ming"), "wu-ming")
        self.assertEqual(audit.hero_slug("Seo-yoon"), "seo-yoon")

    def test_pages_whose_slug_is_not_the_plain_name(self):
        # each answered 200 at https://whiteoutsurvival.wiki/hero/<slug> on 2026-12-10;
        # /hero/gwen (Nora's page before the move) answers 404
        self.assertEqual(audit.hero_slug("Gwen"), "gwen-2")
        self.assertEqual(audit.hero_slug("Hank"), "hank-2")
        self.assertEqual(audit.hero_slug("Ling Xue"), "ling-shuang")
        self.assertEqual(audit.hero_slug("Nora"), "norah")
        self.assertEqual(audit.hero_slug("Seigel"), "seigel-6")
        self.assertEqual(audit.hero_slug("Viveca"), "viveca-2")

    def test_audit_and_scraper_ask_for_the_same_page_for_every_hero(self):
        # the slugs live in two tables (this module's and the scraper's): a page that
        # moves has to be corrected in both, or the audit reads another address than
        # the one the display text was captured from. The address compared is the one
        # the audit really requests: urlopen is replaced, nothing reaches the network.
        self.assertEqual(len(ROSTER), 60)
        asked = []

        class Answer:
            def __enter__(self):
                return self

            def __exit__(self, *_exc):
                return False

            def read(self):
                return b"<html>the page</html>"

        def answer(request, timeout=None):
            asked.append(request.full_url)
            return Answer()

        with mock.patch.object(audit.urllib.request, "urlopen", answer):
            for hero in ROSTER:
                with self.subTest(hero=hero):
                    self.assertEqual(audit.fetch_hero_page(hero), "<html>the page</html>")
                    self.assertEqual(asked[-1], fetch.page_url(hero))
        self.assertEqual(len(asked), 60)


class TestAuditHero(unittest.TestCase):
    def _statuses(self, findings):
        return [(finding.slot, finding.status) for finding in findings]

    def test_cached_audit_finds_the_gen17_rows_in_the_captured_text(self):
        for hero in ("Aiden", "Bertha", "Eleanor"):
            with self.subTest(hero=hero):
                self.assertEqual(self._statuses(audit.audit_hero(hero)),
                                 [("skill_1", "ok"), ("skill_2", "ok"), ("skill_3", "ok")])

    def test_live_audit_judges_the_page_it_fetched(self):
        with mock.patch.object(audit, "fetch_hero_page",
                               return_value=_page(_AIDEN_ROWS)) as fetch:
            findings = audit.audit_hero("Aiden", live=True)
        fetch.assert_called_once_with("Aiden")
        self.assertEqual(self._statuses(findings),
                         [("skill_1", "ok"), ("skill_2", "ok"), ("skill_3", "ok")])

    def test_live_audit_flags_a_page_that_no_longer_says_what_the_rows_say(self):
        slower_rush = _row("Rush", "Every 3 turns, Aiden increases all troops\u2019 Attack by "
                           + _ladder("10% / 20% / 30% / 40% / 50%") + " for 1 turn.")
        page = _page([_STARFIRE_WALL, _SCARLET_BRIGADE, slower_rush])
        with mock.patch.object(audit, "fetch_hero_page", return_value=page):
            findings = audit.audit_hero("Aiden", live=True)
        self.assertEqual(self._statuses(findings),
                         [("skill_1", "ok"), ("skill_2", "ok"), ("skill_3", "mismatch")])
        self.assertIn("every 2 turns", findings[2].detail)

    def test_live_audit_does_not_fall_back_to_the_cache_when_the_page_has_no_skills(self):
        with mock.patch.object(audit, "fetch_hero_page",
                               return_value="<html><body>moved</body></html>"):
            findings = audit.audit_hero("Aiden", live=True)
        self.assertEqual(self._statuses(findings),
                         [("skill_1", "missing_source"), ("skill_2", "missing_source"),
                          ("skill_3", "missing_source")])


if __name__ == "__main__":
    unittest.main()
