"""rt05 (R2.4): wall-constrained optimum shape under each pooling scope, rt01's model (lab-law T1 cells, absorption
order, simultaneous fire, rule C, ambush as the owner's extra packet), equal total sizes ("5-1-4-sized armies").
Grid: Infantry 20-90 %, Lancers / Marksmen in 5 % steps.  Score = break-even enemy size B against each enemy shape.
Also: the offense-only optimum (no wall) for reference, and the robust (max-min over enemies) shape."""
import math, sys
import rt01_backline_and_shape as m

ENEMIES = ("5-1-4", "4-3-3", "3-5-2", "6-4-0", "5-0-5")


def grid(step=5):
    out = []
    for i in range(20, 95, step):
        for l in range(0, 100 - i + 1, step):
            mm = 100 - i - l
            out.append((i, l, mm))
    return out


def best(scope, ambush="extra", step=5):
    res = {}
    for e in ENEMIES:
        en = m.shape(e)
        scores = []
        for (i, l, mm) in grid(step):
            own = {"Inf": i / 100, "Lan": l / 100, "MM": mm / 100}
            b = m.breakeven(own, en, scope=scope, ambush=ambush)
            scores.append((b, f"{i}-{l}-{mm}"))
        scores.sort(reverse=True)
        res[e] = scores
    return res


if __name__ == "__main__":
    step = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for scope in ("stack", "side"):
        for amb in ("extra", "redirect"):
            res = best(scope, amb, step)
            print(f"=== scope {scope}, ambush {amb}, grid {step}% (Infantry >= 20%)")
            allshapes = {}
            for e, scores in res.items():
                ref = dict((s, b) for b, s in scores)
                top = ", ".join(f"{s} {b:.3f}" for b, s in scores[:4])
                print(f"  vs {e}: best {top} | 5-1-4 scores {ref.get('50-10-40', float('nan')):.3f}")
                for b, s in scores:
                    allshapes.setdefault(s, []).append(b)
            robust = sorted(((min(v), s) for s, v in allshapes.items()), reverse=True)[:4]
            print("  max-min over the five enemies: " + ", ".join(f"{s} {b:.3f}" for b, s in robust))
