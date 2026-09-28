"""Catalog-wide refresh-window guard (2026-09-28, QA Round 4 N5).

Runs scripts/refresh_window_sweep.py for a set of heroes that covers every
window pattern (cadence == duration, cadence < duration, per-strike rows,
attack-pause start, chance procs on consecutive turns, mark companions) and
asserts that no timed modifier row is DARK (applied on fewer turns than its
declared windows) or OVER (applied outside them). Reverting the
_add_active_effect fix (min instead of max on starts_at) turns Ursar S2,
Vulcanus S3, Dominic S2, Rufus S2/S3, Elif S3, Ahmose S3 and Logan S1 DARK.
"""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SWEEP = ROOT / "scripts" / "refresh_window_sweep.py"
HEROES = ["Ursar", "Vulcanus", "Dominic", "Rufus", "Elif", "Ahmose", "Logan",
          "Greg", "Reina", "Flora", "Gisela", "Renee", "Lynn", "Hank", "Aisling"]


class TestRefreshWindowSweep(unittest.TestCase):
    def test_no_timed_row_is_dark_or_over(self):
        proc = subprocess.run(
            [sys.executable, str(SWEEP), str(ROOT), *HEROES],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            cwd=str(ROOT), timeout=600,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr[-2000:])
        out = proc.stdout
        lines = out.splitlines()
        dark = [l for l in lines if l.startswith("DARK")]
        over = [l for l in lines if l.startswith("OVER")]
        ok = [l for l in lines if l.startswith("OK ")]
        self.assertGreaterEqual(len(ok), 30, out[-3000:])
        self.assertEqual(dark, [], "\n".join(dark))
        self.assertEqual(over, [], "\n".join(over))
        self.assertIn("(DARK) = 0", out)
        self.assertIn("(OVER) = 0", out)


if __name__ == "__main__":
    unittest.main()
