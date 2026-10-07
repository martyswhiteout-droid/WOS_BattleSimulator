"""rt03: probe the lab engine on a multi-class attacker vs a hero-less single-class garrison (timing + API)."""
import time
from dataclasses import replace
from wos_sim.formula_research.lab_engine import Options, simulate

def army(nI, nM, panelI, panelM, tier=1):
    a = []
    if nI: a.append({"cls": "Infantry", "tier": tier, "count": nI, "panel": panelI})
    if nM: a.append({"cls": "Marksman", "tier": tier, "count": nM, "panel": panelM})
    return a

PI = {"Attack": 12.0, "Defense": 10.0, "Lethality": 10.0, "Health": 2.0}
PM = {"Attack": 12.0, "Defense": 10.0, "Lethality": 10.0, "Health": 4.0}
PG = {"Attack": 12.0, "Defense": 10.0, "Lethality": 10.0, "Health": 2.0}
for nI, nM, G in ((100, 0, 100), (90, 10, 100)):
    for scope in ("stack", "side"):
        t0 = time.time()
        opt = Options(composition="hp_limited", pool_scope=scope)
        r = simulate(army(nI, nM, PI, PM), army(G, 0, PG, PG), None, None, opt)
        print(nI, nM, G, scope, r.winner, r.turns, r.survivors, r.abstain, f"{time.time()-t0:.1f}s")
