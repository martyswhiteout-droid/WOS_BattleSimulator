"""DIAGNOSTIC: the production damage kernel's effective stat exponents at SvS panel levels (B00021 units, as built):
damage ratio when one stat of the source (A, L) or of the target front (D, H) is multiplied by 1.25."""
import sys, math
from dataclasses import replace
sys.path.insert(0, r"E:/WOS/Battle Simulator")
from wos_sim import pvp_turn_engine as pte
from wos_sim.pvp_engine import base_strike_damage, Unit
from wos_sim.models import TroopType, StatType
P = dict(pte.BEST_PARAMS); P.update(pte.TURN_PARAMS)
A_, D_, L_, H_ = StatType.ATTACK, StatType.DEFENSE, StatType.LETHALITY, StatType.HEALTH
# B00021 garrison Marksman (source) vs rally Infantry (target), astat as built by construct (printed by deep.py)
src = Unit(TroopType.MARKSMAN, 11.9, 246816.0, {A_: 1353, D_: 1100, L_: 1112, H_: 759}, base_atk=32.7)
tgt = Unit(TroopType.INFANTRY, 11.4, 792410.0, {A_: 728, D_: 964, L_: 557, H_: 725}, base_atk=20.2)
inf_src = Unit(TroopType.INFANTRY, 11.9, 587491.0, {A_: 938, D_: 1488, L_: 813, H_: 1048}, base_atk=21.7)
base = base_strike_damage(src, tgt, P, own_front=None)
for st, who in ((A_, "src"), (L_, "src"), (D_, "tgt"), (H_, "tgt")):
    s2 = replace(src, astat={**src.astat, st: src.astat[st] * 1.25}) if who == "src" else src
    t2 = replace(tgt, astat={**tgt.astat, st: tgt.astat[st] * 1.25}) if who == "tgt" else tgt
    r = base_strike_damage(s2, t2, P, own_front=None) / base
    print(f"{st.value:9s} x1.25 on {who}: damage x{r:.3f}  effective exponent {math.log(r)/math.log(1.25):+.2f}")
# per-troop damage of a garrison Infantry vs a garrison Marksman (same target), Infantry as the own front
di = base_strike_damage(inf_src, tgt, P, own_front=inf_src) / inf_src.n
dm = base_strike_damage(src, tgt, P, own_front=inf_src) / src.n
print(f"per-troop damage, garrison Marksman / garrison Infantry (B00021 stats, same target): {dm/di:.2f}")
print("kernel constants:", {k: P[k] for k in ("ki", "kl", "km", "qd", "qh", "q_def", "so", "pin", "pc", "cm", "rate", "def_k", "K_skill", "fire_mode")})
