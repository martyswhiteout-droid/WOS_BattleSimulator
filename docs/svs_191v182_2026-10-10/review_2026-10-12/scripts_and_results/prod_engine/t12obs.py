"""OBSERVED: T12 skill counters in TROOP_SKILL_COUNTERS.csv next to the class-average tier build() feeds the engine and
whether construct.t12_levels' tier >= 12 gate lets the skill through."""
import sys, csv, io
sys.path.insert(0, r"E:/WOS/Battle Simulator")
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10")
import engine_replay as er
B = {b["id"]: b for b in er.build()}
T12 = {"Indomitable Wall": "Infantry", "Meridian Phalanx": "Lancer", "Starfire": "Marksman"}
rows = [r for r in csv.DictReader(io.open(er.DATA / "TROOP_SKILL_COUNTERS.csv", encoding="utf-8-sig")) if r["name"] in T12]
for r in rows:
    b = B[r["report_id"]]
    s = b["att"] if r["side"] == "attacker" else b["def"]
    c = T12[r["name"]]
    tier = s["quality"][c]["tier"]
    print(f"{r['report_id']} {r['side'][:3]} {s['role']:8s} {r['name']:16s} level {r['level']:>3} triggers {r['triggers']:>3} kills {r['kills']:>7} | class avg tier {tier} -> engine {'ON' if tier >= 12 else 'GATED OFF'}")
