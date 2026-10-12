"""DIAGNOSTIC ONLY (never a fit): as swap_diag.py, but the swap also moves the WIDGET, using the measured widget rule
(register row 15, MEASURED: a captain's widget is a factor (1 + w) on the whole stat of all three classes, role-gated,
already inside a final panel).  Catalog widgets (kits.md): Karol rally Attack, Ursar rally Attack, Dominic rally
Lethality, Estrella garrison Attack, Flora garrison Health; w = 0.15 for the new hero (ASSUMED: max level, as the KRS
lines show 15).  The recorded hero's widget is divided out only when the report's special line shows it (value read
from SPECIAL_BONUSES).  The Lancer stat block is NOT changed (the Lancer row keeps the recorded hero's block).
Usage: py swap_full.py N side B00024 [B00002 ...]   (side = att or def)"""
import sys, time, copy, csv, io
from pathlib import Path
ROOT = Path(r"E:/WOS/Battle Simulator")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "docs" / "svs_191v182_2026-10-10"))
import engine_replay as E  # noqa
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

WID = {"Karol": ("rally", "Attack"), "Ursar": ("rally", "Attack"), "Dominic": ("rally", "Lethality"),
       "Estrella": ("garrison", "Attack"), "Flora": ("garrison", "Health")}
LINE = {("rally", "Attack"): "Rally Troops' Attack", ("rally", "Lethality"): "Rally Troops' Lethality",
        ("garrison", "Attack"): "Defender Troops' Attack", ("garrison", "Health"): "Defender Troops' Health"}
SPEC = {}
for r in csv.DictReader(io.open(E.DATA / "SPECIAL_BONUSES.csv", encoding="utf-8-sig")):
    SPEC[(r["report_id"], r["side"], r["label"])] = r["value"]


def swapped(bid, s, side, cap):
    s = copy.deepcopy(s)
    role = s["role"]
    rec = s["lead_heroes"]["Lancer"]
    notes = []
    r_role, r_stat = WID[rec]
    if r_role == role:
        v = SPEC.get((bid, side, LINE[(r_role, r_stat)]))
        if v not in (None, ""):
            w_old = float(v) / 100
            # Ursar and Viveca/Dominic share a rally line with another captain only for Lethality (Viveca); Attack lines
            # are the Lancer captain's alone in these trios (Karol, Ursar): divide the observed value out.
            if r_stat == "Attack":
                for c in E.CLASSES:
                    k = f"{c}|{r_stat}"
                    s["panel"][k] = (1 + s["panel"][k]) / (1 + w_old) - 1
                notes.append(f"-{rec} widget {r_stat} {w_old:+.3f}")
    n_role, n_stat = WID[cap]
    if n_role == role:
        for c in E.CLASSES:
            k = f"{c}|{n_stat}"
            s["panel"][k] = (1 + s["panel"][k]) * 1.15 - 1
        notes.append(f"+{cap} widget {n_stat} +0.150")
    s["lead_heroes"] = {**s["lead_heroes"], "Lancer": cap}
    return s, notes


def run(b, n, att, dfn):
    m = Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(dfn))
    bb = adapters.battle_from_real(m)
    wins, turns, sa, sd = 0, [], 0.0, 0.0
    for seed in range(n):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=seed, beyond_table="t10_standin"))
        wins += r.scored_winner == b["winner"]
        turns.append(r.turns)
        sa += r.survivors["attacker"] / b["att"]["troops_total"] / n
        sd += r.survivors["defender"] / b["def"]["troops_total"] / n
    turns.sort()
    return wins / n, turns[len(turns) // 2], sa, sd


def main():
    n = int(sys.argv[1]); side_key = sys.argv[2]; ids = sys.argv[3:]
    battles = {b["id"]: b for b in E.build()}
    for bid in ids:
        b = battles[bid]
        side = "attacker" if side_key == "att" else "defender"
        rec = b[side_key]["lead_heroes"]["Lancer"]
        print(f"{bid} real winner {b['winner']}; {side} ({b[side_key]['role']}) Lancer captain {rec}", flush=True)
        for cap in ("Karol", "Estrella", "Ursar", "Dominic", "Flora"):
            if cap == rec:
                continue
            s, notes = swapped(bid, b[side_key], side, cap)
            att, dfn = (s, b["def"]) if side_key == "att" else (b["att"], s)
            f, t, sa, sd = run(b, n, att, dfn)
            print(f"   {rec} -> {cap:8s} skills + widget {notes}: real-winner fraction {f:.2f}, median turns {t}, "
                  f"mean survivors att {sa:.1%} def {sd:.1%}", flush=True)


if __name__ == "__main__":
    main()
