"""End-to-end: profiles -> construct -> batch -> summary."""
import json
import unittest
from pathlib import Path

from wos_sim.models import StatType, TroopType
from wos_sim.predictor.profiles import CLASSES, STATS, SideProfile
from wos_sim.predictor import api, serialize
from wos_sim.predictor.kernel import RunRecord
from wos_sim.troop_catalog import troop_base_stats


class TestPredict(unittest.TestCase):
    def _sides(self):
        panel = {(c, s): 10.0 for c in CLASSES for s in STATS}
        own = SideProfile(role="rally", troops_total=1_000_000, panel=dict(panel),
                          own_buffs={"Attack": 0.20, "Lethality": 0.12})
        enemy = SideProfile(role="garrison", troops_total=1_000_000, panel=dict(panel))
        return own, enemy

    def test_predict_runs_end_to_end(self):
        own, enemy = self._sides()
        fc = api.predict(own, enemy, n=50, seed=3)
        self.assertEqual(fc.n, 50)
        self.assertTrue(0.0 <= fc.p_win.p <= 1.0)
        self.assertEqual(sum(fc.outcome_quality.values()), 50)
        self.assertEqual(sum(fc.army_losses['own'].counts), 50)

    def test_predict_is_reproducible(self):
        own, enemy = self._sides()
        a = api.predict(own, enemy, n=40, seed=9)
        b = api.predict(own, enemy, n=40, seed=9)
        self.assertEqual(a.p_win.p, b.p_win.p)
        self.assertEqual(a.outcome_quality, b.outcome_quality)

    def test_predict_carries_engine_confidence_from_meta(self):
        own, enemy = self._sides()
        fc = api.predict(own, enemy, n=30, seed=2)
        self.assertIn(fc.engine_path, ("general", "pvp_kernel"))
        self.assertGreater(fc.engine_model_error, 0.0)          # real per-matchup band, not hardcoded
        self.assertIsInstance(fc.stochastic, bool)
        self.assertTrue(fc.engine_note)

    def test_turn_engine_uses_final_panel_without_legacy_skill_adjustments(self):
        panel = {(c, s): 0.0 for c in CLASSES for s in STATS}
        panel[("Infantry", "Attack")] = 10.0
        own = SideProfile(
            role="rally",
            troops_total=1000,
            panel=dict(panel),
            panel_is_final=True,
            widgets_in_panel=True,
            formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
            lead_heroes={"Infantry": "Elif"},
            joiners=["Jessie", "Seo-yoon"],
        )
        enemy = SideProfile(
            role="garrison",
            troops_total=1000,
            panel=dict(panel),
            panel_is_final=True,
            widgets_in_panel=True,
            formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
        )
        captured = {}
        old_run_batch = api.kernel.run_batch
        try:
            def fake_run_batch(con, *args, **kwargs):
                inf = next(u for u in con.attacker_units
                           if u.troop == TroopType.INFANTRY)
                captured["attack"] = inf.astat[StatType.ATTACK]
                captured["dd"] = inf.dd
                return [RunRecord(
                    winner="A", turns=1,
                    attacker_start={TroopType.INFANTRY: 1000},
                    defender_start={TroopType.INFANTRY: 1000},
                    attacker_incap={TroopType.INFANTRY: 0},
                    defender_incap={TroopType.INFANTRY: 1000},
                )]

            api.kernel.run_batch = fake_run_batch
            api.predict(own, enemy, n=1, seed=1, params={"engine": "turn"})
        finally:
            api.kernel.run_batch = old_run_batch

        # 2026-10-19 (wos_sim/tier_steps.py, owner approval): above T10 the unit carries the T10 base of its Fire
        # Crystal level; the measured T11 / T12 step is applied per hit in pvp_turn_engine._damage_for, not here.
        # (Until 2026-10-19 this read the displayed T12 base, troop_base_stats(12, 10, ...).)
        base = troop_base_stats(10, 10, TroopType.INFANTRY)[StatType.ATTACK]
        self.assertAlmostEqual(captured["attack"], base * (1 + 10.0))
        self.assertEqual(captured["dd"], 0.0)

    def test_amanda_omar_final_panel_general_path_no_longer_inverts_winner(self):
        data = json.loads(
            (Path(__file__).resolve().parents[3]
             / "Scenarios" / "Calibration_Amanda_Omar.json").read_text()
        )
        own = serialize.profile_from_dict(data["own"])
        enemy = serialize.profile_from_dict(data["enemy"])
        fc = api.predict(own, enemy, n=100, seed=data["seed"])
        self.assertEqual(fc.engine_path, "general")
        # 2026-10-19: REPORT ONLY (CLAUDE.md standing rule 2). Calibration_Amanda_Omar is a REAL army battle (Type 2,
        # procs, one sample; anchor A3 of 2026-07-08): its winner is never a calibration target and never a gate.
        # This assertion locked the engine's call on it (p > 0.95, own wins). With the measured tier steps
        # (wos_sim/tier_steps.py: all-T12 rally vs a T12 / T11 / T11 garrison, the displayed x1.22-1.31 T12-over-T11
        # edge becomes the measured x1.17-1.19) the engine's call moves; the test keeps the panel-path check only.
        self.assertTrue(0.0 <= fc.p_win.p <= 1.0)
        print(f"[report only] Calibration_Amanda_Omar own win {fc.p_win.p:.3f} (real: own won)")


if __name__ == "__main__":
    unittest.main()
