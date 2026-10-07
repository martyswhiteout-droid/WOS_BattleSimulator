"""rt04b: the 300-troop version of the pooling-SCOPE ladder (R2.2), G = 480 hero-less T1 Infantry garrison.
Same model and reference panels as rt04 (edit rt04.PANELS to the captured panels before reading results)."""
import rt04_scope_ladder as m
from wos_sim.formula_research.lab_engine import Options, simulate
m.RUNGS = ((300, 0), (270, 30), (210, 90), (150, 150))
G = 480
print(f"garrison {G} T1 Infantry; attacker 300 T1 (Inf/MM); hp_limited; reference panels {m.PANELS}")
for (nI, nM), (s, d) in m.run(G):
    print(f"  {nI}/{nM}: per-stack {s[0]} t={s[1]} att_left={s[2]} def_left={s[3]} (Inf lost {s[4]}, MM lost {s[5]}) | "
          f"per-side {d[0]} t={d[1]} att_left={d[2]} def_left={d[3]} (Inf lost {d[4]}, MM lost {d[5]})")
r = simulate(m.army_att(300, 0), m.army_def(G), None, None, Options(composition="hp_limited", pooling_branch="L"))
print("  300/0 under L (linear pooling, refuted diagnostic):", r.winner, r.turns, r.survivors)
