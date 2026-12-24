"""Pin that the front-end and its assets carry the Generation-17 heroes.

Aiden (Infantry), Bertha (Lancer) and Eleanor (Marksman): roster entries, the
generation stat block, cache-busters, avatars + manifest, skill icons, the
skill-display and widget-effect data files, the copy-protection blocklist, and
agreement with the engine's supplemental hero table. Read-only; no network.
"""
import hashlib
import importlib.util
import json
import re
import struct
import unittest
from pathlib import Path

from wos_sim.hero_stats import GEN_STAT
from wos_sim.loader import _SUPPLEMENTAL_HEROES
from wos_sim.models import TroopType

ROOT = Path(__file__).resolve().parents[3]
PROTOTYPE = ROOT / "prototype"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
# name -> (slug, roster class code, troop name, widget context, widget attribute,
#          Expedition skill names)
HEROES = {
    "Aiden": ("aiden", "I", "Infantry", "Garrison", "Attack",
              ("Starfire Wall", "Scarlet Brigade", "Rush")),
    "Bertha": ("bertha", "L", "Lancer", "Garrison", "Lethality",
               ("Dissection", "Vengeance", "Lethal Precision")),
    "Eleanor": ("eleanor", "M", "Marksman", "Rally", "Lethality",
                ("Theoretical Advantage", "Pierce Caliber", "Trajectoids")),
}
# The three Expedition skill texts of each hero, word for word as the wiki printed
# them on 2026-12-09 (level ladders whole; level 5 is the last step). The engine rows
# in loader._SUPPLEMENTAL_SKILL_ROWS were coded from these words: when a new capture
# changes one, read the rows again before changing the text here.
EFFECTS = {
    "Aiden": (
        ("Infantry under Aiden\u2019s command have a 40% chance to activate a protective energy "
         "field, increasing troops' Defense by 10% / 20% / 30% / 40% / 50% for 1 turn."),
        ("Adapted versions of Aiden\u2019s arm technology increase troops\u2019 Attack by 3% / "
         "6% / 9% / 12% / 15% and Defense by 2% / 4% / 6% / 8% / 10%."),
        ("The fires of battle call out to Aiden through the fog of war. Every 2 turns, Aiden "
         "increases all troops\u2019 Attack by 10% / 20% / 30% / 40% / 50% for 1 turn."),
    ),
    "Bertha": (
        ("A surgeon in medicine and enemy vulnerability, Bertha's sense for weakness increases "
         "friendly Squad Lethality by 5% / 10% / 15% / 20% / 25%."),
        ("Bertha\u2019s hatred for humanity\u2019s enemies empowers every 2nd Lancer attack, "
         "increasing its damage by 25% / 50% / 75% / 100% / 125% and granting Marksmen 6% / 12% "
         "/ 18% / 24% / 30% Attack for 1 turn."),
        ("Bertha\u2019s knowledge of the human body lets her Lancers deal 12% / 24% / 36% / 48% "
         "/ 60% bonus damage per attack and inflict Weakness for 1 turn. Weakened targets take "
         "5% / 10% / 15% / 20% / 25% increased damage."),
    ),
    "Eleanor": (
        ("Eleanor's talent for deducing enemy objectives reduces enemy Defense by 5% / 10% / "
         "15% / 20% / 25%."),
        ("Eleanor's detective skills are second only to her aim, giving Marksmen a 50% chance "
         "of dealing 20% / 40% / 60% / 80% / 100% extra damage to targets with each attack and "
         "increasing Marksman damage inflicted by 8% / 16% / 24% / 32% / 40% for 1 turn."),
        ("Eleanor's instinct for ballistics allows her to quickly pinpoint enemy Marksmen, "
         "allowing her Marksmen to deal 12% / 24% / 36% / 48% / 60% increased damage to enemy "
         "Marksmen per 2 attacks."),
    ),
}
# file under prototype/ -> (width, height, SHA-1) of the image downloaded from the
# wiki on 2026-12-09 (the portraits were downloaded again on 2026-12-10, same bytes)
IMAGES = {
    "avatars/Aiden.png": (350, 350, "15b8902ccaad3f45f4e23dfd1a019dda8e2dc3e7"),
    "avatars/Bertha.png": (350, 350, "2be477f2d8d5a748e5e62b8ef01e70105b09eb6d"),
    "avatars/Eleanor.png": (350, 350, "9c22b2747dcb5b0e52792048c46cd38c56a41471"),
    "assets/hero_skills/aiden/skill_1.png": (128, 128, "d01869b6d44bf3d697f1647e60d889f6cd716924"),
    "assets/hero_skills/aiden/skill_2.png": (128, 128, "4117f256b3407abf8c1da9da43bd556c348a8117"),
    "assets/hero_skills/aiden/skill_3.png": (128, 128, "ee86cec6c387648addcb9658c9c582ad1e7a56b2"),
    "assets/hero_skills/bertha/skill_1.png": (128, 128, "a612b4e5b3eb64ac98e3ba46b0f4cd6c4f08d9a4"),
    "assets/hero_skills/bertha/skill_2.png": (128, 128, "420b0812af5a1c91c682b4b54c3e8b9f16e73c07"),
    "assets/hero_skills/bertha/skill_3.png": (128, 128, "72c583e16ab16f32d6fd01c2e07ab47aa36dd0e5"),
    "assets/hero_skills/eleanor/skill_1.png": (128, 128, "8e226aeb080a1122d22813c0cd9c3faf5703d454"),
    "assets/hero_skills/eleanor/skill_2.png": (128, 128, "294251fd77e88ffcd385f3ed7d4aee5dbfeb7c08"),
    "assets/hero_skills/eleanor/skill_3.png": (128, 128, "f76536fb0a8851f2e6e20414a66fa0fc3ae2ea0c"),
}
# The wiki numbers a hero's skill icons 1-6; 4, 5 and 6 are the Expedition skills
# (hero_skill_icon_<number>.png). The first of the three, per hero:
WIKI_ICON_NUMBERS = {"Aiden": 500624, "Bertha": 500634, "Eleanor": 500644}
SKILL_SLOTS = ("skill_1", "skill_2", "skill_3")


def _index_html():
    return (PROTOTYPE / "index.html").read_text(encoding="utf-8-sig")


def _roster():
    line = next(ln for ln in _index_html().splitlines() if ln.startswith("const ROSTER = "))
    return json.loads(line[len("const ROSTER = "):].rstrip().rstrip(";"))


def _js_json(path, prefix):
    text = path.read_text(encoding="utf-8").strip()
    assert text.count(prefix) == 1, (path, prefix)
    # the file may hold further assignments after the first object: decode just one
    value, _end = json.JSONDecoder().raw_decode(text, text.index(prefix) + len(prefix))
    return value


def _skill_display_records():
    path = ROOT / "wos_sim" / "data" / "skill_display" / "hero_skills.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _blocklist_tool():
    spec = importlib.util.spec_from_file_location(
        "phash_blocklist_for_gen17_test", ROOT / "shell" / "tools" / "phash_blocklist.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestGen17FrontendAssets(unittest.TestCase):
    def test_roster_lists_the_three_heroes_once_each_with_generation_17(self):
        roster = _roster()
        by_name = {}
        for entry in roster:
            self.assertNotIn(entry["n"], by_name, f"{entry['n']} listed twice")
            by_name[entry["n"]] = entry
        for hero, (_slug, code, _troop, *_rest) in HEROES.items():
            self.assertEqual(by_name[hero], {"n": hero, "c": code, "f": f"{hero}.png", "g": "17"})
        self.assertEqual(sorted(e["n"] for e in roster if e["g"] == "17"), sorted(HEROES))

    def test_hero_gen_stat_in_the_page_matches_the_engine_table(self):
        html_text = _index_html()
        for generation in (17, 16):
            with self.subTest(generation=generation):
                match = re.search(
                    r"HERO_GEN_STAT=\{[^}]*?\b" + str(generation) + r":\[([0-9.]+),([0-9.]+)\]", html_text)
                self.assertIsNotNone(match)
                page = (float(match.group(1)), float(match.group(2)))
                self.assertEqual(page, GEN_STAT[generation])
        self.assertEqual(GEN_STAT[17], (23.0184, 5.75))

    def test_data_script_tags_carry_the_cache_buster(self):
        html_text = _index_html()
        self.assertIn("skill_display.js?v=20261209", html_text)
        self.assertIn("widget_effects.js?v=20261209", html_text)

    def test_avatars_are_real_pngs_recorded_in_the_manifest(self):
        manifest = json.loads((PROTOTYPE / "avatars" / "manifest.json").read_text(encoding="utf-8"))
        by_hero = {entry["hero"]: entry for entry in manifest}
        for hero, (_slug, _code, troop, *_rest) in HEROES.items():
            with self.subTest(hero=hero):
                data = (PROTOTYPE / "avatars" / f"{hero}.png").read_bytes()
                self.assertTrue(data.startswith(PNG_SIGNATURE))
                self.assertGreater(len(data), 50_000)
                entry = by_hero[hero]
                self.assertEqual(entry["generation"], "17")
                self.assertEqual(entry["troop_type"], troop)
                self.assertEqual(entry["file"], f"{hero}.png")
                self.assertEqual(entry["bytes"], len(data))
                self.assertEqual(entry["sha1"], hashlib.sha1(data).hexdigest())

    def test_portraits_and_skill_icons_are_the_images_downloaded_from_the_wiki(self):
        self.assertEqual(len(IMAGES), 12)
        for relative, (width, height, sha1) in IMAGES.items():
            with self.subTest(image=relative):
                data = (PROTOTYPE / relative).read_bytes()
                self.assertTrue(data.startswith(PNG_SIGNATURE))
                self.assertEqual(data[12:16], b"IHDR")
                self.assertEqual(struct.unpack(">II", data[16:24]), (width, height))
                self.assertEqual(hashlib.sha1(data).hexdigest(), sha1)
        # twelve different pictures: none stored twice under two names
        self.assertEqual(len({sha1 for _width, _height, sha1 in IMAGES.values()}), 12)
        for hero, (slug, *_rest) in HEROES.items():
            with self.subTest(hero=hero):
                folder = PROTOTYPE / "assets" / "hero_skills" / slug
                self.assertEqual(sorted(p.name for p in folder.iterdir()),
                                 [f"{slot}.png" for slot in SKILL_SLOTS])

    def test_skill_display_json_holds_the_wiki_text_word_for_word(self):
        data = _skill_display_records()
        self.assertFalse(data.get("errors"))
        for hero, (slug, _c, _t, _ctx, _attr, names) in HEROES.items():
            with self.subTest(hero=hero):
                record = data["heroes"][hero]
                self.assertEqual(sorted(record), ["avatar", "fetched_at", "skills", "source_url"])
                self.assertEqual(record["source_url"], f"https://whiteoutsurvival.wiki/hero/{slug}")
                self.assertEqual(record["avatar"], f"avatars/{hero}.png")
                skills = record["skills"]
                self.assertEqual([s["slot"] for s in skills], list(SKILL_SLOTS))
                self.assertEqual([s["name"] for s in skills], list(names))
                self.assertEqual([s["effect"] for s in skills], list(EFFECTS[hero]))
                self.assertEqual(
                    [s["icon"] for s in skills],
                    [f"assets/hero_skills/{slug}/{slot}.png" for slot in SKILL_SLOTS])
                first = WIKI_ICON_NUMBERS[hero]
                self.assertEqual(
                    [s["source_icon_url"].rsplit("/", 1)[-1] for s in skills],
                    [f"hero_skill_icon_{first + k}.png" for k in range(3)])

    def test_pinned_effect_texts_carry_no_scraping_artifacts(self):
        artifacts = (" .", " ,", " ;", " :", " !", " ?", "<", ">", "&#", "&amp;", "&nbsp;")
        for hero, effects in EFFECTS.items():
            self.assertEqual(len(effects), 3)
            for slot, effect in zip(SKILL_SLOTS, effects):
                with self.subTest(hero=hero, slot=slot):
                    # single spaces only, nothing left of the page's markup, and
                    # no space before a punctuation mark (a bold ladder used to leave one)
                    self.assertEqual(effect, " ".join(effect.split()))
                    for artifact in artifacts:
                        self.assertNotIn(artifact, effect)
                    self.assertTrue(effect.endswith("."))

    def test_copy_protection_blocklist_holds_the_twelve_images_as_they_are_now(self):
        blocklist = json.loads(
            (ROOT / "shell" / "tools" / "blocklist.json").read_text(encoding="utf-8"))
        hashes = {}
        for entry in blocklist["entries"]:
            hashes.setdefault(entry["source"], []).append(entry["hash"])
        tool = _blocklist_tool()
        for relative in IMAGES:
            with self.subTest(image=relative):
                self.assertEqual(hashes.get(relative),
                                 [str(tool.compute_phash(PROTOTYPE / relative))])

    def test_frontend_skill_display_script_equals_the_json_records(self):
        script = _js_json(PROTOTYPE / "assets" / "skill_display.js", "window.HERO_SKILL_DISPLAY = ")
        data = _skill_display_records()
        for hero in HEROES:
            with self.subTest(hero=hero):
                self.assertEqual(script["heroes"][hero], data["heroes"][hero])

    def test_widget_effects_script_lists_each_heros_garrison_or_rally_widget(self):
        effects = _js_json(PROTOTYPE / "assets" / "widget_effects.js",
                           "window.HERO_WIDGET_EFFECTS = ")
        for hero, (_slug, _c, _t, context, attribute, *_rest) in HEROES.items():
            with self.subTest(hero=hero):
                rows = effects[hero]
                self.assertEqual(
                    sorted(r["receiver"] for r in rows), ["Infantry", "Lancer", "Marksman"])
                for row in rows:
                    self.assertEqual(row["context"], context)
                    self.assertEqual(row["side"], "Friend")
                    self.assertEqual(row["attribute"], attribute)
                    self.assertAlmostEqual(row["amount"], 0.15, places=9)

    def test_hero_generations_json_maps_the_three_heroes(self):
        path = ROOT / "wos_sim" / "data" / "hero_generations.json"
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)
        table = data.get("heroes", data)
        for hero, (_slug, _c, troop, *_rest) in HEROES.items():
            self.assertEqual(table[hero], {"generation": 17, "troop": troop})

    def test_frontend_roster_agrees_with_the_engine_supplemental_table(self):
        by_name = {entry["n"]: entry for entry in _roster()}
        classes = {"I": TroopType.INFANTRY, "L": TroopType.LANCER, "M": TroopType.MARKSMAN}
        for hero, (_slug, code, troop, *_rest) in HEROES.items():
            with self.subTest(hero=hero):
                engine_troop, engine_generation = _SUPPLEMENTAL_HEROES[hero][:2]
                self.assertEqual(classes[by_name[hero]["c"]], engine_troop)
                self.assertEqual(engine_troop.value, troop)
                self.assertEqual(by_name[hero]["g"], engine_generation)
                self.assertEqual(engine_generation, "17")


if __name__ == "__main__":
    unittest.main()
