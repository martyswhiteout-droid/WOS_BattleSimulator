"""Overfit guardrail (pytest mirror of regression check #13).

Locks in every real battle whose winner the engine currently predicts
correctly. A calibration change that fits one report but breaks a
previously-correct battle fails HERE. See wos_sim/data/golden_baseline.json.
"""
import unittest

from wos_sim.eval_reports import golden_regression


class TestGoldenAnchors(unittest.TestCase):
    def test_locked_battles_do_not_regress(self):
        v = golden_regression(n=20)
        self.assertEqual(
            v["broken"], [],
            f"Calibration regressed previously-correct battles: {v['broken']}. "
            f"A change may FIX known misses, never BREAK a locked battle.")

    def test_no_new_silent_wrong_winners(self):
        v = golden_regression(n=20)
        self.assertEqual(
            v["new_silent"], [],
            f"Change introduced NEW silent wrong-winners (confident + no "
            f"coin-flip flag): {v['new_silent']}.")

    def test_match_count_at_or_above_baseline(self):
        v = golden_regression(n=20)
        self.assertGreaterEqual(
            v["match_count"], v["baseline_count"],
            f"Winner-match count {v['match_count']} dropped below baseline "
            f"{v['baseline_count']}.")




class TestSilentMissDetector(unittest.TestCase):
    """Guard for the 2026-09-28 fix in eval_reports.evaluate: the near-even flag
    must come from the Forecast's own flag fields (near_even / confidence ==
    "coin_flip"), NOT from the engine-note text. Before the fix the directional
    note ("... this battle is not near-even") matched the substring "near-even",
    so every miss counted as flagged and the silent-miss gate could never fail
    (Gen-16 QA gate, Round 2 R2-MAJOR-1). Synthetic forecasts keep this fast.
    RAW_01 is used because it is a real loss that is NOT in silent_miss_baseline
    (RAW_05 joined that baseline with the 2026-09-28 refresh-window fix)."""

    def _run(self, near_even, confidence, note):
        from types import SimpleNamespace
        from unittest import mock
        from wos_sim import eval_reports

        anchors = list(eval_reports.golden_anchors())
        it = iter(anchors)

        def fake_predict(own, enemy, n, seed, params=None):
            aid, _scen, exp = next(it)
            real = exp["real_winner"]
            if aid == "RAW_01":                        # force a CONFIDENT miss on a real loss that is NOT in silent_miss_baseline
                p, ne, conf, nt = 0.99, near_even, confidence, note
            else:                                      # everyone else: right winner, decisive
                p, ne, conf, nt = (0.9 if real == "own" else 0.1), False, "directional", "directional"
            return SimpleNamespace(
                p_win=SimpleNamespace(p=p),
                army_losses={"own": SimpleNamespace(median=50.0)},
                engine_note=nt, near_even=ne, confidence=conf)

        with mock.patch.object(eval_reports.api, "predict", fake_predict):
            return eval_reports.golden_regression(n=1)

    def test_confident_unflagged_miss_is_a_new_silent_miss(self):
        v = self._run(near_even=False, confidence="directional",
                      note="Turn-by-turn skill engine; this battle is not near-even.")
        self.assertIn("RAW_01", v["silent_misses"])
        self.assertIn("RAW_01", v["new_silent"])
        self.assertFalse(v["ok"])

    def test_flagged_coin_flip_miss_is_honest(self):
        v = self._run(near_even=True, confidence="coin_flip",
                      note="Near-even armies -- a coin flip either side can take.")
        self.assertNotIn("RAW_01", v["silent_misses"])
        self.assertEqual(v["new_silent"], [])
        self.assertTrue(v["ok"])

if __name__ == "__main__":
    unittest.main()
