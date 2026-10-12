import sys, importlib.util
from pathlib import Path
ROOT = Path(r"E:/WOS/Battle Simulator"); sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("er", ROOT/"docs/svs_191v182_2026-10-10/engine_replay.py"); er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
ids = "B00002 B00003 B00005 B00006 B00007 B00008 B00009 B00010 B00018 B00019 B00020 B00021 B00014 B00022 B00023 B00024 B00025 B00026".split()
bs = {b["id"]: b for b in er.build()}
for i in ids:
    b = bs[i]
    role = "att" if "Karol" in b["att"]["lead_heroes"].values() else "def"
    s = b[role]; e = b["def" if role == "att" else "att"]
    fc = {k: round(v) for k, v in s["formation_counts"].items()}
    q = {k: (v["tier"], v["t12_stack"]) for k, v in s["quality"].items()}
    pl = {k: round(s["panel"][f"{k}|Attack"]*100) for k in ("Infantry","Lancer","Marksman")}
    print(i, b["winner"], role, "KRS", s["troops_total"], fc, "tier/t12", q, "AtkPanel%", pl, "joiners", s["joiners"], "| enemy", e["lead_heroes"], e["troops_total"], {k: round(v,3) for k, v in e["formation"].items()})
    print("    notes:", [n for n in b["notes"] if n.startswith("attacker" if role=="att" else "defender")])
