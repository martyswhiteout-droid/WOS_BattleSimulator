"""Offline tests for scripts/fetch_hero_skill_assets.py.

The wiki moved its hero pages to https://whiteoutsurvival.wiki/hero/<slug> with
new markup (2026-12-09); these pin the parsers on inline fixtures, and run the
fetch of one hero with the network replaced by a table of answers. Nothing here
touches the network; the only files written go to a temporary folder.
"""
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
_SCRIPT = ROOT / "scripts" / "fetch_hero_skill_assets.py"
_spec = importlib.util.spec_from_file_location("fetch_hero_skill_assets_under_test", _SCRIPT)
fetch = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fetch)


def _row(icon, name, effect):
    return (
        '<article class="hero-skill-row">\n'
        f'  <img src="{icon}" alt="">\n'
        f'  <div>\n    <h3>{name}</h3>\n    {effect}\n  </div>\n'
        '</article>\n'
    )


def _panel(name, body):
    return f'<section class="hero-data-panel" data-hero-panel="{name}">\n{body}</section>\n'


_EXPLORATION_ROW = _row("https://cdn.example/explore_1.png", "Exploration Only",
                        "<p>Explore text.</p>")
_EXPEDITION_ROWS = (
    _row("https://cdn.example/a_1.png?x=1&amp;y=2", "Starfire Wall",
         "<p>Troops&#39;  attack<br>up by <strong>15%</strong> /\n 20%.</p>")
    + _row("https://cdn.example/a_2.png", "Scarlet Brigade",
           "<div><span>Allies&rsquo; defense</span> <em>+10%</em></div>")
)
_PAGE = (
    '<html><head><meta property="og:image" content="https://cdn.example/og.png?a=1&amp;b=2">'
    "</head><body>"
    + _panel("exploration", _EXPLORATION_ROW)
    + _panel("expedition", _EXPEDITION_ROWS)
    + "</body></html>"
)


def _wiki_row(icon, name, body):
    return (f'<article class="hero-skill-row"><img src="https://cdn.example/{icon}" alt="">'
            f'<div><h3>{name}</h3>{body}</div></article>')


def _rich(text):
    return f'<div class="entry-richtext"><p>{text}</p></div>'


def _ladder(values):
    return f'<strong><span style="color:#00f183">{values}</span></strong>'


# The shape of a hero page on 2026-12-09 (whiteoutsurvival.wiki/hero/aiden, cut down): an
# identity card, then four panels. Exploration, expedition AND gear each hold three
# hero-skill-row articles; only the expedition panel's are battle skills.
_WIKI_PAGE = (
    '<html><head><meta property="og:image" content="https://cdn.example/og_50062.png">'
    '</head><body><div class="hero-layout"><aside class="hero-identity-card">\n'
    '      <div class="hero-detail-portrait"><img src="https://cdn.example/hero_headpic_50062.png"'
    ' alt="Aiden"></div>\n      <h1>Aiden</h1></aside>\n'
    '<section class="hero-data-panel" data-hero-panel="exploration"><h2>Exploration skills</h2>'
    + _wiki_row("explore_1.png", "Torch Shield", _rich("Shields the squad."))
    + _wiki_row("explore_2.png", "Fire Fist", _rich("Hits one foe."))
    + _wiki_row("explore_3.png", "Bloodlust", _rich("Raises Attack."))
    + '</section>\n      <section class="hero-data-panel" data-hero-panel="expedition">'
    '<h2>Expedition skills</h2>'
    + _wiki_row("hero_skill_icon_500624.png", "Starfire Wall", _rich(
        "Infantry under Aiden\u2019s command have a 40% chance to activate a protective energy "
        "field, increasing troops&#39; Defense by " + _ladder("10% / 20% / 30% / 40% / 50%")
        + " for 1 turn."))
    + _wiki_row("hero_skill_icon_500625.png", "Scarlet Brigade", _rich(
        "Adapted versions of Aiden\u2019s arm technology increase troops\u2019 Attack by "
        + _ladder("3% / 6% / 9% / 12% / 15%") + " and Defense by "
        + _ladder("2% / 4% / 6% / 8% / 10%") + "."))
    + _wiki_row("hero_skill_icon_500626.png", "Rush", _rich(
        "Every 2 turns, Aiden increases all troops\u2019 Attack by "
        + _ladder("10% / 20% / 30% / 40% / 50%") + " for 1 turn."))
    + '</section>\n      <section class="hero-data-panel" data-hero-panel="gear">'
    '<h2>Exclusive gear</h2>'
    + _wiki_row("equipment_icon_1050062.png", "Burning Fist",
                '<dl class="hero-gear-stats"><div><dt>Troop Lethality</dt><dd>575.00%</dd></div>'
                '<div><dt>Troop Health</dt><dd>575.00%</dd></div></dl>')
    + _wiki_row("hero_skill_icon_500627.png", "Fiery Rage", _rich("An Exploration gear skill."))
    + _wiki_row("hero_skill_icon_500628.png", "Guardians of Iron", _rich(
        "Guardians of Iron : Aiden\u2019s resolve boosts Defender troops\u2019 Attack by 15%."))
    + '</section>\n      <section class="hero-data-panel" data-hero-panel="sources">'
    '<h2>Shard sources</h2><ul class="hero-source-list"><li>Lucky Wheel</li></ul></section>'
    '</div></body></html>'
)


class TestFetchHeroSkillAssets(unittest.TestCase):
    def test_module_loads_and_has_main_and_slugify(self):
        self.assertTrue(callable(fetch.main))
        self.assertEqual(fetch.slugify("Aiden"), "aiden")

    def test_base_url_points_at_the_new_hero_pages(self):
        self.assertEqual(fetch.BASE_URL.format(slug="aiden"),
                         "https://whiteoutsurvival.wiki/hero/aiden")

    def test_page_url_uses_the_heros_slug_at_the_new_address(self):
        self.assertEqual(fetch.page_url("Aiden"), "https://whiteoutsurvival.wiki/hero/aiden")
        self.assertEqual(fetch.page_url("Hank"), "https://whiteoutsurvival.wiki/hero/hank-2")
        self.assertEqual(fetch.page_url("Ling Xue"),
                         "https://whiteoutsurvival.wiki/hero/ling-shuang")

    def test_noras_page_moved_to_a_new_slug_but_her_icon_folder_did_not(self):
        # the old /heroes/gwen/ redirects to /hero/norah; /hero/gwen is a 404
        self.assertEqual(fetch.page_url("Nora"), "https://whiteoutsurvival.wiki/hero/norah")
        self.assertEqual(fetch.slugify("Nora"), "gwen")
        self.assertEqual(fetch.page_url("Gwen"), "https://whiteoutsurvival.wiki/hero/gwen-2")

    def test_clean_text_collapses_whitespace_and_unescapes_entities(self):
        self.assertEqual(
            fetch.clean_text("  A&#39;s <b>big</b>\n\n  hit<br/>now &amp; then  "),
            "A's big hit now & then")

    def test_clean_text_gives_inline_markup_no_width_and_separates_blocks(self):
        # a level ladder in the wiki's own markup, then the sentence's full stop
        self.assertEqual(
            fetch.clean_text("<p>Defense by " + _ladder("2% / 4% / 6% / 8% / 10%") + ".</p>"),
            "Defense by 2% / 4% / 6% / 8% / 10%.")
        self.assertEqual(
            fetch.clean_text("dealing +<strong>10%/20%</strong> more, <em>then</em>, stops"),
            "dealing +10%/20% more, then, stops")
        # block tags and line breaks still separate words
        self.assertEqual(fetch.clean_text("<p>One.</p><p>Two.</p>"), "One. Two.")
        self.assertEqual(fetch.clean_text("<div>first</div>second<br>third"),
                         "first second third")
        # a tag whose name only starts like an inline one is a block
        self.assertEqual(fetch.clean_text("a<section>b</section>c<ul><li>d</li></ul>"),
                         "a b c d")

    def test_hero_panel_returns_only_the_requested_panel(self):
        expedition = fetch.hero_panel(_PAGE, "expedition")
        self.assertIn("Starfire Wall", expedition)
        self.assertNotIn("Exploration Only", expedition)
        exploration = fetch.hero_panel(_PAGE, "exploration")
        self.assertIn("Exploration Only", exploration)
        self.assertNotIn("Starfire Wall", exploration)
        self.assertIsNone(fetch.hero_panel(_PAGE, "gear"))

    def test_extract_expedition_skills_reads_name_effect_and_icon_in_order(self):
        skills = fetch.extract_expedition_skills(_PAGE)
        self.assertEqual([s["name"] for s in skills], ["Starfire Wall", "Scarlet Brigade"])
        self.assertEqual([s["slot"] for s in skills], ["skill_1", "skill_2"])
        self.assertEqual(skills[0]["effect"], "Troops' attack up by 15% / 20%.")
        self.assertEqual(skills[1]["effect"], "Allies\u2019 defense +10%")
        self.assertEqual([s["source_icon_url"] for s in skills],
                         ["https://cdn.example/a_1.png?x=1&y=2",
                          "https://cdn.example/a_2.png"])

    def test_extract_expedition_skills_ignores_rows_outside_the_expedition_panel(self):
        only_exploration = "<body>" + _panel("exploration", _EXPLORATION_ROW) + "</body>"
        self.assertEqual(fetch.extract_expedition_skills(only_exploration), [])
        for skill in fetch.extract_expedition_skills(_PAGE):
            self.assertNotEqual(skill["name"], "Exploration Only")

    def test_wiki_page_shape_yields_only_the_three_expedition_skills(self):
        skills = fetch.extract_expedition_skills(_WIKI_PAGE)
        self.assertEqual([(s["slot"], s["name"]) for s in skills],
                         [("skill_1", "Starfire Wall"), ("skill_2", "Scarlet Brigade"),
                          ("skill_3", "Rush")])
        self.assertEqual(
            skills[0]["effect"],
            "Infantry under Aiden\u2019s command have a 40% chance to activate a protective "
            "energy field, increasing troops' Defense by 10% / 20% / 30% / 40% / 50% for 1 turn.")
        # the level ladder is kept whole (the engine takes its last value) and
        # the full stop after it stays tight ...
        self.assertEqual(
            skills[1]["effect"],
            "Adapted versions of Aiden\u2019s arm technology increase troops\u2019 Attack by "
            "3% / 6% / 9% / 12% / 15% and Defense by 2% / 4% / 6% / 8% / 10%.")
        self.assertTrue(skills[2]["effect"].startswith("Every 2 turns, Aiden increases all"))
        self.assertEqual([s["source_icon_url"].rsplit("/", 1)[-1] for s in skills],
                         ["hero_skill_icon_500624.png", "hero_skill_icon_500625.png",
                          "hero_skill_icon_500626.png"])
        # ... and neither the Exploration rows before the panel nor the exclusive
        # gear's rows after it (its stats block, its two skills) leak in
        names = {s["name"] for s in skills}
        for outside in ("Torch Shield", "Fire Fist", "Bloodlust", "Burning Fist",
                        "Fiery Rage", "Guardians of Iron"):
            self.assertNotIn(outside, names)
        self.assertEqual(fetch.extract_profile_image(_WIKI_PAGE),
                         "https://cdn.example/hero_headpic_50062.png")

    def test_two_skill_heroes_placeholder_row_is_skipped(self):
        # an SR hero's expedition panel on 2026-12-10 (whiteoutsurvival.wiki/hero/bahiti):
        # two skills, then an empty third row with no icon and no title
        page = ('<section class="hero-data-panel" data-hero-panel="expedition">'
                '<h2>Expedition skills</h2>'
                + _wiki_row("hero_skill_icon_500064.png", "Sixth Sense", _rich("Reduces damage."))
                + _wiki_row("hero_skill_icon_500065.png", "Fluorescence", _rich("A 50% chance."))
                + '<article class="hero-skill-row"><div><h3></h3>'
                '<div class="entry-richtext"></div></div></article></section>')
        skills = fetch.extract_expedition_skills(page)
        self.assertEqual([(s["slot"], s["name"]) for s in skills],
                         [("skill_1", "Sixth Sense"), ("skill_2", "Fluorescence")])

    def test_extract_profile_image_prefers_the_portrait_div(self):
        page = ('<meta property="og:image" content="https://cdn.example/og.png">'
                '<div class="hero-detail-portrait">\n'
                '  <img src="https://cdn.example/p.png?a=1&amp;b=2" alt="">\n</div>')
        self.assertEqual(fetch.extract_profile_image(page), "https://cdn.example/p.png?a=1&b=2")

    def test_extract_profile_image_falls_back_to_og_image(self):
        self.assertEqual(fetch.extract_profile_image(_PAGE), "https://cdn.example/og.png?a=1&b=2")

    def test_extract_profile_image_returns_none_without_either_source(self):
        self.assertIsNone(fetch.extract_profile_image("<html><body>nothing</body></html>"))


class TestFetchHero(unittest.TestCase):
    """fetch_hero from end to end: the network is a table of answers, and the portrait
    folder, its manifest and the icon folder are in a temporary folder."""

    PAGE = "https://whiteoutsurvival.wiki/hero/aiden"
    PORTRAIT = "https://cdn.example/hero_headpic_50062.png"
    ICONS = tuple(f"https://cdn.example/hero_skill_icon_50062{n}.png" for n in (4, 5, 6))

    def _fetch(self, hero, answers):
        asked = []

        def answer(url, **_options):
            asked.append(url)
            if url not in answers:
                raise RuntimeError(f"fetch failed for {url}: HTTP Error 404: Not Found")
            return answers[url]

        meta = json.loads(fetch.HERO_GENERATIONS.read_text(encoding="utf-8"))[hero]
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch)
            with (mock.patch.object(fetch, "fetch_bytes", answer),
                  mock.patch.object(fetch, "AVATAR_DIR", out / "avatars"),
                  mock.patch.object(fetch, "AVATAR_MANIFEST", out / "avatars" / "manifest.json"),
                  mock.patch.object(fetch, "ASSET_DIR", out / "hero_skills")):
                record, error = fetch.fetch_hero(hero, meta)
            written = {path.relative_to(out).as_posix(): path.read_bytes()
                       for path in sorted(out.rglob("*")) if path.is_file()}
        return record, error, asked, written

    def _answers(self, page_address):
        answers = {page_address: _WIKI_PAGE.encode("utf-8"), self.PORTRAIT: b"portrait bytes"}
        answers.update({icon: f"icon {n}".encode("ascii") for n, icon in enumerate(self.ICONS, start=1)})
        return answers

    def test_asks_for_the_heros_page_then_saves_the_portrait_and_the_three_icons(self):
        record, error, asked, written = self._fetch("Aiden", self._answers(self.PAGE))
        self.assertIsNone(error)
        self.assertEqual(asked, [self.PAGE, self.PORTRAIT, *self.ICONS])
        self.assertEqual(record["source_url"], self.PAGE)
        self.assertEqual(record["avatar"], "avatars/Aiden.png")
        self.assertEqual(
            [(skill["slot"], skill["name"], skill["icon"]) for skill in record["skills"]],
            [("skill_1", "Starfire Wall", "assets/hero_skills/aiden/skill_1.png"),
             ("skill_2", "Scarlet Brigade", "assets/hero_skills/aiden/skill_2.png"),
             ("skill_3", "Rush", "assets/hero_skills/aiden/skill_3.png")])
        self.assertEqual(sorted(written), [
            "avatars/Aiden.png", "avatars/manifest.json", "hero_skills/aiden/skill_1.png",
            "hero_skills/aiden/skill_2.png", "hero_skills/aiden/skill_3.png"])
        self.assertEqual(written["avatars/Aiden.png"], b"portrait bytes")
        self.assertEqual([written[f"hero_skills/aiden/skill_{n}.png"] for n in (1, 2, 3)],
                         [b"icon 1", b"icon 2", b"icon 3"])
        self.assertEqual(json.loads(written["avatars/manifest.json"]), [{
            "hero": "Aiden", "troop_type": "Infantry", "generation": "17", "file": "Aiden.png",
            "source_media": self.PORTRAIT, "sha1": hashlib.sha1(b"portrait bytes").hexdigest(),
            "bytes": len(b"portrait bytes")}])

    def test_noras_page_is_asked_for_at_its_new_slug_and_her_icons_stay_in_her_old_folder(self):
        page = "https://whiteoutsurvival.wiki/hero/norah"
        record, error, asked, written = self._fetch("Nora", self._answers(page))
        self.assertIsNone(error)
        self.assertEqual(asked[0], page)
        self.assertEqual(record["source_url"], page)
        self.assertEqual([skill["icon"] for skill in record["skills"]],
                         [f"assets/hero_skills/gwen/skill_{n}.png" for n in (1, 2, 3)])
        self.assertEqual(sorted(written), [
            "avatars/Nora.png", "avatars/manifest.json", "hero_skills/gwen/skill_1.png",
            "hero_skills/gwen/skill_2.png", "hero_skills/gwen/skill_3.png"])

    def test_a_page_that_does_not_answer_is_reported_and_nothing_is_written(self):
        record, error, asked, written = self._fetch("Aiden", {})
        self.assertIsNone(record)
        self.assertEqual(error, f"fetch failed for {self.PAGE}: HTTP Error 404: Not Found")
        self.assertEqual(asked, [self.PAGE])
        self.assertEqual(written, {})

    def test_a_page_without_expedition_skills_is_reported_and_nothing_is_written(self):
        record, error, asked, written = self._fetch(
            "Aiden", {self.PAGE: b"<html><body>the old markup, or none</body></html>"})
        self.assertIsNone(record)
        self.assertEqual(error, f"found no expedition skills at {self.PAGE}")
        self.assertEqual(asked, [self.PAGE])
        self.assertEqual(written, {})

    def test_a_fresh_cache_is_headed_with_the_address_the_pages_come_from(self):
        fresh = fetch._empty_output()
        self.assertEqual(fresh["source"], fetch.BASE_URL.format(slug=""))
        self.assertEqual((fresh["heroes"], fresh["errors"]), ({}, {}))


if __name__ == "__main__":
    unittest.main()
