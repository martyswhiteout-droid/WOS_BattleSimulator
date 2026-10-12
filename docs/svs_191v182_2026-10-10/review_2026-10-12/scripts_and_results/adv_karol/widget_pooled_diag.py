"""DIAGNOSTIC ONLY (never a fit; nothing written into the project).

Re-runs the labswap widget diagnostic (lab_lancer_swap_widget.run, seeds 0..n-1, lab engine with
Options(beyond_table="t10_standin")) with ONE change: the widget's marginal factor is the POOLED value the batch's own
panels show for Hero Boy's account instead of a stand-alone x1.15:

  B00014 attacker (rally, Rally Troops' Attack 15) vs B00009 defender (garrison, no Attack widget), same city X:600 Y:592:
  Infantry Attack 4602.1 / 4115.7 -> 47.021 / 42.157 = 1.11538; Lancer 3761.7 / 3362.2 -> 1.11539;
  (1 + 0.20 items + 0.10 pet + 0.15 widget) / (1 + 0.20 + 0.10) = 1.45 / 1.30 = 1.11538.

Variants: rally (KRS attacker): Karol as recorded; Estrella_Wp / Flora_Wp = Karol's widget divided out at 1.45/1.30.
          garrison (KRS defender): Karol as recorded; Estrella_Wp = Attack x 1.45/1.30; Flora_Wp = Health x 1.45/1.30.
Usage: py widget_pooled_diag.py n B00024,B00026,...
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, r"E:/WOS/Battle Simulator")
import lab_lancer_swap as sw  # noqa: E402
import lab_lancer_swap_widget as lw  # noqa: E402

POOL = 1.45 / 1.30


def variants(role):
    if role == "def":
        return {"Karol": ("Karol", {}), "Estrella_Wp": ("Estrella", {"Attack": POOL}),
                "Flora_Wp": ("Flora", {"Health": POOL})}
    return {"Karol": ("Karol", {}), "Estrella_Wp": ("Estrella", {"Attack": 1 / POOL}),
            "Flora_Wp": ("Flora", {"Attack": 1 / POOL})}


def main():
    n = int(sys.argv[1])
    ids = sys.argv[2].split(",")
    battles = {b["id"]: b for b in sw.er.build()}
    out = {}
    for bid in ids:
        b = battles[bid]
        role = sw.krs_role(b)
        out[bid] = {}
        for name, (hero, factors) in variants(role).items():
            t0 = time.time()
            x = lw.run(b, role, hero, factors, n)
            out[bid][name] = x
            print(f"{bid} {role} {name:12s} win {x['win_share']:.2f} turns {x['median_turns']} killed "
                  f"{x['enemy_killed_mean']:,.0f} lost {x['krs_lost_mean']:,.0f} ({time.time() - t0:.1f}s)", flush=True)
        json.dump(out, open(HERE / f"widget_pooled_{n}_{ids[0]}.json", "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
