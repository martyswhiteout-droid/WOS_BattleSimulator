"""Layer 3 — the FastAPI predict endpoint.

Skips cleanly when fastapi/uvicorn aren't installed (e.g. the engine env), so it
never breaks test collection there — the other predictor tests are dep-free.
"""
import json
import unittest
from pathlib import Path

try:
    from fastapi.testclient import TestClient
    from wos_sim.models import TroopType
    from wos_sim.predictor import server, summary
    from wos_sim.predictor.kernel import RunRecord
    from wos_sim.predictor.server import app
    client = TestClient(app)
    _HAS_FASTAPI = True
except Exception:
    client = None
    _HAS_FASTAPI = False

_FLAT = {"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0}   # pure-infantry -> deterministic, fast


@unittest.skipUnless(_HAS_FASTAPI, "fastapi/uvicorn not installed")
class TestServer(unittest.TestCase):
    def test_health(self):
        r = client.get("/api/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["status"], "ok")

    def test_predict_returns_forecast_json(self):
        body = {
            "own": {"role": "rally", "troops_total": 1_000_000, "formation": _FLAT,
                    "panel": {"Infantry|Attack": 5.0}, "joiners": ["Seo-yoon"]},
            "enemy": {"role": "garrison", "troops_total": 1_000_000, "formation": _FLAT},
            "n": 10, "seed": 1,
        }
        r = client.post("/api/predict", json=body)
        self.assertEqual(r.status_code, 200)
        d = r.json()
        self.assertEqual(d["n"], 10)
        self.assertIn("win", d["verdict"])
        self.assertEqual(len(d["outcome_quality"]), 8)
        self.assertIn("own", d["army_losses"])

    def test_bad_profile_returns_clean_400_not_500(self):
        body = {
            "own": {"role": "rally", "troops_total": 0, "formation": _FLAT},   # 0 troops -> invalid
            "enemy": {"role": "garrison", "formation": _FLAT},
            "n": 10, "seed": 1,
        }
        r = client.post("/api/predict", json=body)
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["error"], "invalid_input")
        self.assertTrue(any("troops" in p.lower() for p in r.json()["problems"]))

    def test_malformed_panel_key_returns_clean_400_not_500(self):
        # Evaluator-2 C3: a panel key without the "Class|Stat" pipe crashed
        # serialize.profile_from_dict (unguarded k.split("|")) into a 500 —
        # previously masked because the probe suite's burst contamination hid
        # the endpoint's true response. Deserialization now passes malformed
        # entries through for validate.py's bad-panel-key check to 400.
        for bad_key, bad_value in (
                ("InfantryAttack", 5.0),          # no pipe
                ("Infantry|Attack|extra", 5.0),   # too many pipes
                ("Infantry|Attack", "not-a-number")):   # unparseable value
            body = {
                "own": {"role": "rally", "troops_total": 1_000_000, "formation": _FLAT,
                        "panel": {bad_key: bad_value}},
                "enemy": {"role": "garrison", "troops_total": 1_000_000, "formation": _FLAT},
                "n": 10, "seed": 1,
            }
            r = client.post("/api/predict", json=body)
            self.assertEqual(r.status_code, 400, f"{bad_key!r}/{bad_value!r} -> {r.status_code}")
            self.assertEqual(r.json()["error"], "invalid_input")
            self.assertTrue(any("bad panel key" in p for p in r.json()["problems"]),
                            r.json()["problems"])

    def test_predict_rejects_runs_above_ceiling(self):
        body = {
            "own": {"role": "rally", "troops_total": 1_000, "formation": _FLAT},
            "enemy": {"role": "garrison", "troops_total": 1_000, "formation": _FLAT},
            "n": server.MAX_RUNS + 1, "seed": 1,
        }
        r = client.post("/api/predict", json=body)
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["error"], "invalid_input")
        self.assertTrue(any(f"{server.MAX_RUNS:,}" in p for p in r.json()["problems"]))

    def test_predict_defaults_to_default_runs(self):
        captured = {}
        old_predict = server.api.predict
        try:
            def fake_predict(*args, **kwargs):
                captured["n"] = kwargs["n"]
                return summary.summarize([RunRecord(
                    winner="A", turns=1,
                    attacker_start={TroopType.INFANTRY: 10},
                    defender_start={TroopType.INFANTRY: 10},
                    attacker_incap={TroopType.INFANTRY: 0},
                    defender_incap={TroopType.INFANTRY: 10},
                )], own_is_attacker=True)
            server.api.predict = fake_predict
            body = {
                "own": {"role": "rally", "troops_total": 1_000, "formation": _FLAT},
                "enemy": {"role": "garrison", "troops_total": 1_000, "formation": _FLAT},
            }
            r = client.post("/api/predict", json=body)
        finally:
            server.api.predict = old_predict
        self.assertEqual(r.status_code, 200)
        self.assertEqual(captured["n"], server.DEFAULT_RUNS)
        self.assertEqual(r.json()["n"], 1)

    def test_predict_uses_default_engine_params(self):
        captured = {}
        old_predict = server.api.predict
        try:
            def fake_predict(*args, **kwargs):
                captured["params"] = kwargs.get("params")
                return summary.summarize([RunRecord(
                    winner="A", turns=1,
                    attacker_start={TroopType.INFANTRY: 10},
                    defender_start={TroopType.INFANTRY: 10},
                    attacker_incap={TroopType.INFANTRY: 0},
                    defender_incap={TroopType.INFANTRY: 10},
                )], own_is_attacker=True)
            server.api.predict = fake_predict
            body = {
                "own": {"role": "rally", "troops_total": 1_000, "formation": _FLAT},
                "enemy": {"role": "garrison", "troops_total": 1_000, "formation": _FLAT},
                "n": 1, "seed": 1,
            }
            r = client.post("/api/predict", json=body)
        finally:
            server.api.predict = old_predict
        self.assertEqual(r.status_code, 200)
        self.assertEqual(captured["params"], server.DEFAULT_ENGINE_PARAMS)

    def test_predict_serializes_skill_telemetry_for_frontend(self):
        rec = RunRecord(
            winner="A", turns=10,
            attacker_start={TroopType.INFANTRY: 100, TroopType.LANCER: 100},
            defender_start={TroopType.INFANTRY: 100, TroopType.LANCER: 100},
            attacker_incap={TroopType.INFANTRY: 10, TroopType.LANCER: 20},
            defender_incap={TroopType.INFANTRY: 30, TroopType.LANCER: 40},
            skill_telemetry={
                "attacker": {
                    "heroes": [
                        {"hero": "Elif", "role": "captain", "troop": "Infantry",
                         "skills": [{"slot": "skill_1", "triggers": 1, "kills": 0}]},
                        {"hero": "Dominic", "role": "captain", "troop": "Lancer",
                         "skills": [{"slot": "skill_1", "triggers": 1, "kills": 0}]},
                        {"hero": "Flora", "role": "joiner", "troop": None,
                         "skills": [{"slot": "skill_1", "triggers": 3, "kills": 25}]},
                    ],
                    "troop_skills": [
                        {"name": "Incandescent Field II", "troop": "Lancer",
                         "triggers": 4, "kills": 0},
                    ],
                },
                "defender": {"heroes": [], "troop_skills": []},
            },
        )
        forecast = summary.summarize([rec], own_is_attacker=True)
        old_predict = server.api.predict
        try:
            server.api.predict = lambda *args, **kwargs: forecast
            body = {
                "own": {"role": "rally", "troops_total": 100, "formation": _FLAT},
                "enemy": {"role": "garrison", "troops_total": 100, "formation": _FLAT},
                "n": 1, "seed": 9,
            }
            r = client.post("/api/predict", json=body)
        finally:
            server.api.predict = old_predict

        self.assertEqual(r.status_code, 200)
        tel = r.json()["skill_telemetry"]["own"]
        lancer = next(row for row in tel if row["hero"] == "Dominic")
        troop_skill = next(s for s in lancer["skills"] if s["source"] == "troop")
        self.assertEqual(troop_skill["name"], "Incandescent Field")
        self.assertEqual(troop_skill["troop"], "Lancer")
        self.assertEqual(troop_skill["icon"], "assets/troop_skills/Incandescent Field.png")
        self.assertIn("15% chance", troop_skill["effect"])
        self.assertEqual(troop_skill["triggers"]["median"], 4.0)
        self.assertEqual(troop_skill["kills"]["median"], 0.0)

        joiner = next(row for row in tel if row["role"] == "joiner")
        self.assertEqual(joiner["hero"], "Flora")
        self.assertEqual(len(joiner["skills"]), 1)
        self.assertEqual(joiner["skills"][0]["source"], "hero")

    def test_skill_display_assets_are_served_by_static_mount(self):
        bundle = client.get("/assets/skill_display.js")
        self.assertEqual(bundle.status_code, 200)
        self.assertIn("HERO_SKILL_DISPLAY", bundle.text)
        self.assertIn("TROOP_SKILL_DISPLAY", bundle.text)
        self.assertIn("Incandescent Field", bundle.text)

        icon = client.get("/assets/troop_skills/Incandescent%20Field.png")
        self.assertEqual(icon.status_code, 200)
        self.assertTrue(icon.content.startswith(b"\x89PNG"))

    def test_gen17_trio_runs_through_predict_battle_and_the_static_mount(self):
        """Aiden / Bertha / Eleanor through the real HTTP layer and the real engine
        (nothing stubbed): captains on both sides, the trio again as rally joiners."""
        leads = {"Infantry": "Aiden", "Lancer": "Bertha", "Marksman": "Eleanor"}
        formation = {"Infantry": 0.5, "Lancer": 0.2, "Marksman": 0.3}
        own = {"role": "rally", "troops_total": 600_000, "formation": formation,
               "lead_heroes": leads, "widgets_in_panel": False,
               "joiners": ["Aiden", "Bertha", "Eleanor", "Bertha"]}
        enemy = {"role": "garrison", "troops_total": 600_000, "formation": formation,
                 "lead_heroes": leads, "widgets_in_panel": False}
        kit = {   # hero -> (troop, icon folder, the three expedition skill names)
            "Aiden": ("Infantry", "aiden", ("Starfire Wall", "Scarlet Brigade", "Rush")),
            "Bertha": ("Lancer", "bertha", ("Dissection", "Vengeance", "Lethal Precision")),
            "Eleanor": ("Marksman", "eleanor",
                        ("Theoretical Advantage", "Pierce Caliber", "Trajectoids")),
        }
        # the exclusive-gear skill is bound to a role: Eleanor's to a rally,
        # Aiden's and Bertha's to a garrison
        widget_owners = {"own": {"Eleanor"}, "enemy": {"Aiden", "Bertha"}}
        # the nine effect texts as the display cache holds them, read from the file itself
        cache_path = (Path(__file__).resolve().parents[3] / "wos_sim" / "data" / "skill_display"
                      / "hero_skills.json")
        cached = json.loads(cache_path.read_text(encoding="utf-8"))["heroes"]
        cached_effect = {hero: [next(s["effect"] for s in cached[hero]["skills"]
                                     if s["slot"] == f"skill_{number}")
                                for number in (1, 2, 3)]
                         for hero in kit}

        r = client.post("/api/predict", json={"own": own, "enemy": enemy, "n": 3, "seed": 7})
        self.assertEqual(r.status_code, 200)
        telemetry = r.json()["skill_telemetry"]
        for which in ("own", "enemy"):
            captains = {row["hero"]: row for row in telemetry[which]
                        if row["role"] == "captain"}
            self.assertEqual(set(captains), set(kit))
            for hero, (troop, folder, names) in kit.items():
                with self.subTest(side=which, hero=hero):
                    self.assertEqual(captains[hero]["troop"], troop)
                    by_slot = {s["slot"]: s for s in captains[hero]["skills"]
                               if s["source"] == "hero"}
                    for number, name in enumerate(names, start=1):
                        skill = by_slot[f"skill_{number}"]
                        self.assertEqual(skill["name"], name)
                        self.assertEqual(
                            skill["icon"], f"assets/hero_skills/{folder}/skill_{number}.png")
                        self.assertTrue(skill["effect"].strip())
                        self.assertNotIn("\ufffd", skill["effect"])
                        # word for word the display cache's text (the server passes it on)
                        self.assertEqual(skill["effect"], cached_effect[hero][number - 1])
                    self.assertEqual("widget" in by_slot, hero in widget_owners[which])
        joiners = [row for row in telemetry["own"] if row["role"] == "joiner"]
        self.assertEqual([row["hero"] for row in joiners], own["joiners"])
        for row in joiners:           # a joiner brings Skill 1 and nothing else
            self.assertEqual([s["slot"] for s in row["skills"]], ["skill_1"])
            self.assertEqual(row["skills"][0]["name"], kit[row["hero"]][2][0])
        self.assertEqual([row for row in telemetry["enemy"] if row["role"] == "joiner"], [])

        r = client.post("/api/battle", json={"own": own, "enemy": enemy, "seed": 7, "index": 0})
        self.assertEqual(r.status_code, 200)
        timeline = r.json()
        self.assertGreaterEqual(len(timeline["turns"]), 2)
        self.assertEqual(len(timeline["procs"]), len(timeline["turns"]))
        icon_of = {name: f"assets/hero_skills/{folder}/skill_{number}.png"
                   for _troop, folder, names in kit.values()
                   for number, name in enumerate(names, start=1)}
        fired = {}
        for turn, procs in zip(timeline["turns"], timeline["procs"]):
            for proc in procs:
                if proc["name"] in icon_of:
                    self.assertEqual(proc["icon"], icon_of[proc["name"]])
                    fired.setdefault((proc["side"], proc["name"]), set()).add(turn)
        # the every-2 skills fire on turn 2 for both sides and never on turn 1
        for side in ("own", "enemy"):
            for name in ("Rush", "Vengeance", "Trajectoids"):
                with self.subTest(side=side, skill=name):
                    self.assertIn(2, fired.get((side, name), set()))
                    self.assertNotIn(1, fired.get((side, name), set()))

        # the portraits and icons the page asks for are served by the same app
        for hero, (_troop, folder, _names) in kit.items():
            portrait = client.get(f"/avatars/{hero}.png")
            self.assertEqual(portrait.status_code, 200)
            self.assertTrue(portrait.content.startswith(b"\x89PNG"))
            for number in (1, 2, 3):
                icon = client.get(f"/assets/hero_skills/{folder}/skill_{number}.png")
                self.assertEqual(icon.status_code, 200)
                self.assertTrue(icon.content.startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
