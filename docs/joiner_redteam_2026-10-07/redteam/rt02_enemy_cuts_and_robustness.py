"""Red team round 1, check rt02 (uses rt01's model): (a) value of a cut to the ENEMY's damage dealt per enemy
class (P6 says the enemy FRONT class matters most for cuts to enemy offense); (b) robustness of the P4
back-line numbers to the contested K(Lan->Inf) cell (90.38 FITTED-conditional vs 111.29 ordinary edge) and
to the pooling scope; (c) the per-class protection ranking under side scope."""
import math
import rt01_backline_and_shape as m

CUT = 1 / 1.2 - 1   # a 20% cut as a divisor, applied to the enemy class's damage dealt


def run(label):
    print(f"--- {label}  K(Lan->Inf) = {m.K[('Lan','Inf')]:.1f}")
    for own_s, en_s in (("5-1-4", "4-3-3"), ("5-1-4", "3-5-2"), ("4-3-3", "5-1-4")):
        own, en = m.shape(own_s), m.shape(en_s)
        for scope in ("stack", "side"):
            b0 = m.breakeven(own, en, scope=scope)
            cuts = []
            for c in m.CL:
                b = m.breakeven(own, en, en_mod={"dd": {c: CUT}}, scope=scope)
                cuts.append(f"cut-en-{c} {math.log(b / b0):+.3f}")
            prot = []
            for c in m.CL:
                b = m.breakeven(own, en, own_mod={"dt": {c: 0.2}}, scope=scope)
                prot.append(f"dt-own-{c} {math.log(b / b0):+.3f}")
            w, a, e, T, mmw = m.sim(own, {c: v * b0 * 0.999 for c, v in en.items()}, scope=scope)
            print(f"  own {own_s} vs {en_s} [{scope:5}] MM lost at wall {mmw:.0%} | " + " | ".join(cuts) +
                  " || " + " | ".join(prot))


if __name__ == "__main__":
    run("frozen cell")
    m.K[("Lan", "Inf")] = 111.29 * 24 / 20
    run("ordinary-edge alternative")
