import sys
sys.path.insert(0, r"E:/WOS/Battle Simulator")
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10")
import engine_replay as er
bs = er.build()
for b in bs:
    if b["id"] in ("B00008","B00009","B00010","B00011","B00012","B00013","B00017","B00002","B00004"):
        for s in ("att","def"):
            c = b[s]["formation_counts"]
            tot = b[s]["troops_total"]
            q = b[s]["quality"]
            print(b["id"], s, {k: int(round(v)) for k,v in c.items()}, "shares", {k[:3]: round(v/tot,3) for k,v in c.items()},
                  "tiers", {k[:3]: q[k]["tier"] for k in q}, "t12", {k[:3]: q[k]["t12_stack"] for k in q}, "joiners", b[s]["joiners"])
