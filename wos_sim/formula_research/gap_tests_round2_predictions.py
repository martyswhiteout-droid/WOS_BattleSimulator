"""Frozen predictions for round 2 of the gap tests (sheet EXPERIMENT_GAP_TESTS_2026-10-12.md, version 10, 2026-10-17).

Reads the recorded reports only (no engine, no fitted number):
  * the standard battle on 9 October (M05), 10 October (E02) and 17 October (S0), to size the 9 -> 10 October jump;
  * 17 October S0 and 8A (Mia level 3, the two-class case), for test 8D (Mia with one Lancer added: three classes).

Conventions (GAME_RULES 6v): turns = the defender Gatot's second-skill count; a "kill" is an INJURED troop and the
5,000 attackers always split 1,750 injured / 3,250 lightly injured, so a skill's kills / 0.35 = troops it removed;
Aisling's third skill fires every 3 turns; the defender never takes damage, so its damage per turn is constant and
turns are inversely proportional to it.  Run:  py wos_sim/formula_research/gap_tests_round2_predictions.py
"""
from __future__ import annotations

import glob
import io
import json
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "data", "experiments")
KILL_SHARE = 1750 / 5000          # injured share of every removed attacker (all reports of this instrument)


def load(pattern: str) -> dict:
    hits = glob.glob(os.path.join(ROOT, pattern))
    assert len(hits) == 1, (pattern, hits)
    return json.load(io.open(hits[0], encoding="utf-8"))


def observe(d: dict) -> dict:
    de = d["defender"]
    turns = d["turn_inference"]["turns"]
    s3 = [h for h in de["hero_skills"] if h["hero"] == "Aisling" and h["slot"] == "Skill 3"][0]
    removed = d["attacker"]["troops"]
    burst_removed = s3["kills"] / KILL_SHARE
    kills = {str(p["player"]).replace("[RTS]", ""): p.get("kills") for p in de.get("participants") or []}
    return {
        "turns": turns,
        "firings": s3["triggers"],
        "per_firing": s3["kills"] / s3["triggers"],
        "normal_per_turn": (removed - burst_removed) / turns,       # troops removed per turn by normal hits
        "mm_lethality": de["stats_pct"]["Marksman"]["Lethality"],
        "kills": kills,
    }


def main() -> None:
    m05 = observe(load("More_Joiner_Tests_2026-10-09/M05_*.json"))
    e02 = observe(load("TestE_Hendrik_2026-10-10/E02_*.json"))
    s0 = observe(load("Lab tests for the eight open gaps/S0-1_*.json"))
    a8 = observe(load("Lab tests for the eight open gaps/8A_*.json"))

    print("== 1. The 9 -> 10 October jump (standard battle, no hero on the attacker)")
    for label, x in (("9 Oct M05", m05), ("10 Oct E02", e02), ("17 Oct S0", s0)):
        print(f"  {label:10s} turns {x['turns']:4d}  normal removed/turn {x['normal_per_turn']:6.2f}  Aisling kills "
              f"per firing {x['per_firing']:.3f}  Marksman Lethality {x['mm_lethality']}")
    for a, b, label in ((m05, e02, "9 -> 10 Oct"), (e02, s0, "10 -> 17 Oct")):
        panel = (100 + b["mm_lethality"]) / (100 + a["mm_lethality"])
        normal = b["normal_per_turn"] / a["normal_per_turn"]
        burst = b["per_firing"] / a["per_firing"]
        print(f"  {label}: turns x{a['turns'] / b['turns']:.3f}; normal hits x{normal:.3f}; bursts x{burst:.3f}; "
              f"the stat screen explains x{panel:.4f}; beyond it: normal x{normal / panel:.3f}, bursts "
              f"x{burst / panel:.3f}, bursts over normal x{burst / normal:.3f}")
    print("  Aisling third skill level 4 -> 5 (32 -> 40 percent): bursts over normal x1.250")
    ks = m05["kills"], s0["kills"]
    inf9 = sum(v for k, v in ks[0].items() if k != "minimart")
    inf17 = sum(v for k, v in ks[1].items() if k != "minimart")
    print(f"  three Infantry kills per turn: 9 Oct {inf9}/{m05['turns']} = {inf9 / m05['turns']:.4f}; 17 Oct "
          f"{inf17}/{s0['turns']} = {inf17 / s0['turns']:.4f} (x{inf17 / s0['turns'] / (inf9 / m05['turns']):.2f}, "
          f"small counts); minimart's Marksmen normal kills per turn x"
          f"{(ks[1]['minimart'] - 237) / s0['turns'] / ((ks[0]['minimart'] - 189) / m05['turns']):.3f}")

    print("\n== 2. Mia level 3 (50 percent chance, target takes 30 percent more damage)")
    p, x = 0.5, 0.30

    def coverage(classes_rolling: int) -> float:
        return 1 + x * (1 - (1 - p) ** classes_rolling)

    print(f"  17 Oct 8A measured: turns x{s0['turns'] / a8['turns']:.3f}, Aisling kills per firing "
          f"x{a8['per_firing'] / s0['per_firing']:.3f}")
    print(f"  own class only (the Marksmen's own roll): x{coverage(1):.4f}")
    print(f"  every earlier class's roll covers the Marksmen (Infantry + Marksmen): x{coverage(2):.4f}")
    print(f"  plus one Lancer attacking before the Marksmen: x{coverage(3):.4f}")
    inf_k = sum(v for k, v in s0["kills"].items() if k != "minimart")
    mm_k = s0["kills"]["minimart"] - 237
    mm_share = mm_k / (mm_k + inf_k)                 # Marksmen share of the normal hits (17 Oct per-player kills)

    def turns_factor(mm_rolls: int) -> float:
        # the Infantry attack first: only their own roll covers their hits; the Marksmen's hits are covered by
        # `mm_rolls` rolls (the Lancer of 8D adds a small share of its own, read from its kills in Battle Details)
        return mm_share * coverage(mm_rolls) + (1 - mm_share) * coverage(1)

    print(f"  8D (Mia with one Lancer added), Aisling kills per firing against the day's standard battle: "
          f"x{coverage(3):.4f} if the Lancer's roll also covers the Marksmen; x{coverage(2):.3f} (as 8A) if it does not "
          f"(the turns need the Lancer's own kills from Battle Details: Marksmen x{turns_factor(3):.3f} or "
          f"x{turns_factor(2):.3f} before the Lancer's share)")


if __name__ == "__main__":
    main()
