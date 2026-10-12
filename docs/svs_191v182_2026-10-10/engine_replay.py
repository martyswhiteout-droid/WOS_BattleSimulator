"""engine_replay: the 25 SvS reports of 10-11 October 2026 (state 191 vs state 182, folder
wos_sim/data/experiments/191v182 SvS, Codex OCR, Type 2) through BOTH engines, REPORT ONLY, the same way the 13 reference
real battles are replayed (lab_gate.real_battle_rows for the production engine, stage8r_scoreboard.real_battles for the
lab engine).  Nothing here is fitted, scored or ratcheted.  A battle is IMPOSSIBLE for an engine when the real winner
wins 0 of the runs (the 2026-07-09 rule).

Input reading, per side (every assumption printed in the output's `notes`):
  * class counts: the report's Composition counts when all three are known (B00014-B00025); the shares x total
    (B00026); the Troop Power Comparison groups with the class read from the matched T12 icon (B00008-B00013; fixed
    2026-10-13, the first run scaled the visible participants instead); the three groups in screen order Infantry /
    Lancer / Marksman (B00002-B00007: the groups sum exactly to the side's total, the class icons were cropped: ASSUMED
    order, corroborated by the class-labelled participant rows); the visible participants' class rows scaled to the
    total only as a last resort (ASSUMED representative).
  * tiers: the displayed class average (Lv 11.x = a T11 / T12 mix); FC from the badge (10 when unread).
  * T12 levels as recorded (Indomitable Wall -> Infantry, Meridian Phalanx -> Lancer, Starfire -> Marksman).
  * panel: the displayed Stat Bonuses (final: specials and widgets inside), as every reference battle.
  * captains: the three recorded lead heroes; joiners: the first four IDENTIFIED joiner flag heroes in screen order
    (the game's choice among more than four is not shown), and a no-joiner variant for the production engine.
Usage: py docs/svs_191v182_2026-10-10/engine_replay.py [n_prod] [n_lab]"""
from __future__ import annotations

import csv
import glob
import io
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
DATA = ROOT / "wos_sim" / "data" / "experiments" / "191v182 SvS"
OUT = Path(__file__).resolve().parent
CLASSES = ("Infantry", "Lancer", "Marksman")
STATS = ("Attack", "Defense", "Lethality", "Health")
T12KEY = {"Infantry": "indomitable_wall", "Lancer": "meridian_phalanx", "Marksman": "starfire"}


def _csv(name):
    return list(csv.DictReader(io.open(DATA / name, encoding="utf-8-sig")))


def _tiers_from_display(text, present):
    """Per-class tiers from a tier display string.  Explicit 'Infantry Lv.12.0; ...' wins; otherwise the numbers are
    taken in screen order over the classes present."""
    out = {}
    if not text:
        return out
    for c in CLASSES:
        m = re.search(c + r"[^0-9]*Lv\.?\s*([0-9]+\.[0-9])", text)
        if m:
            out[c] = float(m.group(1))
    if out:
        return out
    nums = [float(x) for x in re.findall(r"Lv\.?\s*([0-9]+\.[0-9])", text)]
    for c, v in zip([c for c in CLASSES if present.get(c)], nums):
        out[c] = v
    return out


def build():
    comp = defaultdict(dict)
    for r in _csv("COMPOSITION.csv"):
        comp[(r["report_id"], r["side"])][r["class"]] = r
    groups = defaultdict(dict)
    icon_groups = defaultdict(dict)
    parts = defaultdict(lambda: defaultdict(float))
    for r in _csv("TROOP_GROUPS.csv"):
        key = (r["report_id"], r["side"])
        if r.get("visible_position") and r.get("displayed_count"):
            groups[key][int(r["visible_position"])] = (int(r["displayed_count"]), r.get("average_tier_display") or "",
                                                       r.get("displayed_fc_badge") or "")
        # 2026-10-13 fix: B00008-B00013 carry the Troop Power Comparison groups as display_position / count with the
        # class read from the matched T12 icon (t12_skill_class); the first build() missed them and fell back to the
        # visible participants (B00008 garrison 64-0-36 instead of the report's 46-0-54).
        if r.get("display_position") and r.get("count") and r.get("t12_skill_class") in CLASSES:
            icon_groups[key][r["t12_skill_class"]] = (int(r["count"]), r.get("tier_display") or "",
                                                      r.get("fc_badge") or "")
        if r.get("class_name") and r.get("observed_start_from_complete_casualty_row"):
            parts[key][r["class_name"]] += float(r["observed_start_from_complete_casualty_row"])
    joiners = defaultdict(list)
    for r in _csv("JOINER_SKILLS.csv"):
        if r.get("flaghero"):
            joiners[(r["report_id"], r["side"])].append(r["flaghero"])
    battles = []
    for f in sorted(glob.glob(str(DATA / "PvP_*.json")), key=lambda x: x[-11:]):
        d = json.load(io.open(f, encoding="utf-8"))
        bid = f[-11:-5]
        winner = d["outcome"] if isinstance(d["outcome"], str) else d["outcome"].get("winner")
        sides, notes = {}, []
        for side in ("attacker", "defender"):
            s = d[side]
            total = int(s["troops"])
            key = (bid, side)
            counts, tiers, fcs, how = {}, {}, {}, None
            c = comp.get(key, {})
            known = {k: float(c[k]["count"]) for k in CLASSES if c and (c.get(k) or {}).get("count")}
            if c and all((c.get(k) or {}).get("count") for k in CLASSES):
                counts = {k: float(c[k]["count"]) for k in CLASSES}
                how = "composition counts"
            elif known and abs(sum(known.values()) - total) < 1:
                counts = dict(known)
                how = f"composition counts; {[k for k in CLASSES if k not in known]} absent (known classes sum to the total)"
            elif c and all((c.get(k) or {}).get("share") not in (None, "") for k in CLASSES):
                counts = {k: float(c[k]["share"]) * total for k in CLASSES}
                how = "composition shares x total"
            elif icon_groups.get(key) and sum(v[0] for v in icon_groups[key].values()) == total:
                for cls, (n, tdisp, fc) in icon_groups[key].items():
                    counts[cls] = float(n)
                    m = re.search(r"([0-9]+\.[0-9])", tdisp or "")
                    if m:
                        tiers[cls] = float(m.group(1))
                    if fc:
                        fcs[cls] = int(fc)
                how = "troop groups, class from the matched T12 icon (sum = total)"
            elif groups.get(key) and sum(v[0] for v in groups[key].values()) == total:
                for pos, (n, tdisp, fc) in groups[key].items():
                    cls = CLASSES[pos - 1]
                    counts[cls] = float(n)
                    m = re.search(r"([0-9]+\.[0-9])", tdisp or "")
                    if m:
                        tiers[cls] = float(m.group(1))
                    if fc:
                        fcs[cls] = int(fc)
                how = "troop groups in screen order Inf / Lan / MM (sum = total; ASSUMED order)"
            elif parts.get(key):
                p = parts[key]
                tp = sum(p.values())
                counts = {k: p.get(k, 0.0) / tp * total for k in CLASSES}
                how = f"visible participants' class rows scaled to the total ({tp:,.0f} of {total:,} visible; ASSUMED representative)"
            else:
                how = "UNKNOWN composition"
            counts = {k: counts.get(k, 0.0) for k in CLASSES}
            present = {k: counts[k] > 0 for k in CLASSES}
            if not tiers:
                tiers = _tiers_from_display(json.dumps(s.get("tier_display"), ensure_ascii=False) if not isinstance(
                    s.get("tier_display"), str) else s.get("tier_display"), present)
            for k in CLASSES:
                cc = (c.get(k) or {}) if c else {}
                if cc.get("fc_badge") and k not in fcs:
                    try:
                        fcs[k] = int(float(cc["fc_badge"]))
                    except ValueError:
                        pass
            t12 = s.get("t12_skill_levels") or {}
            panel = {}
            sp = s.get("stats_pct") or {}
            for k in CLASSES:
                for st in STATS:
                    v = (sp.get(k) or {}).get(st)
                    panel[f"{k}|{st}"] = (float(v) / 100.0) if v is not None else 0.0
            leads = {k: (v or {}).get("name") for k, v in (s.get("lead_heroes") or {}).items() if v}
            j = joiners.get(key, [])[:4]
            sides[side] = {
                "role": "rally" if s.get("role") == "rally" else "garrison",
                "troops_total": total, "stats_mode": "scouted",
                "formation": {k: counts[k] / total for k in CLASSES},
                "formation_counts": counts,
                "quality": {k: {"fc": int(fcs.get(k, 10)), "tier": float(tiers.get(k, 11.0)),
                                "t12_stack": int(t12.get(T12KEY[k]) or 0)} for k in CLASSES},
                "panel": panel, "panel_is_final": True, "widgets_in_panel": True,
                "own_buffs": {}, "debuffs_on_enemy": {}, "lead_heroes": leads, "joiners": j,
            }
            notes.append(f"{side}: counts from {how}; tiers {dict((k, tiers.get(k)) for k in CLASSES)}; "
                         f"joiners used {j} of {len(joiners.get(key, []))} identified")
        battles.append({"id": bid, "winner": winner, "state_att": d["attacker"].get("state"),
                        "state_def": d["defender"].get("state"), "att": sides["attacker"], "def": sides["defender"],
                        "notes": notes, "surv_att": d["attacker"].get("survivors"),
                        "surv_def": d["defender"].get("survivors")})
    return battles


def run_production(b, n, joiners=True):
    from wos_sim import lab_gate
    from wos_sim.predictor import api, serialize
    own = dict(b["att"])
    enemy = dict(b["def"])
    if not joiners:
        own = {**own, "joiners": []}
        enemy = {**enemy, "joiners": []}
    fc = api.predict(serialize.profile_from_dict(own), serialize.profile_from_dict(enemy), n=n, seed=4471,
                     params=dict(lab_gate.FACADE_PARAMS))
    hold = fc.sim_hold_rate.p if getattr(fc, "sim_hold_rate", None) is not None else fc.p_win.p
    real_frac = hold if b["winner"] == "attacker" else 1.0 - hold
    dist = fc.rounds.get("win") if b["winner"] == "attacker" else fc.rounds.get("loss")
    return {"real_frac": real_frac, "displayed": fc.p_win.p, "median_turns": dist.median if dist else None,
            "confidence": str(getattr(fc, "confidence", ""))}


def run_lab(b, n):
    from wos_sim.formula_research.lab_engine import Options, adapters, simulate
    from wos_sim.predictor import serialize
    from wos_sim.predictor.profiles import Matchup
    m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
    bb = adapters.battle_from_real(m)
    wins, turns = 0, []
    for s in range(n):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"],
                     Options(seed=s, beyond_table="t10_standin"))
        wins += r.scored_winner == b["winner"]
        turns.append(r.turns)
    turns.sort()
    return {"real_frac": wins / n, "median_turns": turns[len(turns) // 2], "n": n, "notes": bb["notes"]}


def main():
    n_prod = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    n_lab = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    battles = build()
    res = []
    for b in battles:
        rec = {k: b[k] for k in ("id", "winner", "state_att", "state_def", "notes", "surv_att", "surv_def")}
        rec["att_formation"] = {k: round(v, 3) for k, v in b["att"]["formation"].items()}
        rec["def_formation"] = {k: round(v, 3) for k, v in b["def"]["formation"].items()}
        rec["prod"] = run_production(b, n_prod)
        rec["prod_nojoin"] = run_production(b, n_prod, joiners=False)
        try:
            rec["lab"] = run_lab(b, n_lab)
        except Exception as e:  # report, never hide
            rec["lab"] = {"error": f"{type(e).__name__}: {e}"}
        res.append(rec)
        lab = rec["lab"]
        print(f"{b['id']} real {b['winner']:8s} | prod {rec['prod']['real_frac']:.2f} (no joiners "
              f"{rec['prod_nojoin']['real_frac']:.2f}) turns {rec['prod']['median_turns']} | lab "
              f"{lab.get('real_frac', float('nan')):.2f} turns {lab.get('median_turns')} {lab.get('error', '')}",
              flush=True)
    json.dump(res, io.open(OUT / "engine_replay_results.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
