"""rt05b: 5 % grid, extra-attack ambush, both scopes (refines rt05)."""
import rt05_wall_optimum as w
for scope in ("stack", "side"):
    res = w.best(scope, "extra", 5)
    print(f"=== scope {scope}, ambush extra, grid 5% (Infantry >= 20%)")
    allshapes = {}
    for e, scores in res.items():
        ref = dict((s, b) for b, s in scores)
        top = ", ".join(f"{s} {b:.3f}" for b, s in scores[:3])
        print(f"  vs {e}: best {top} | 50-10-40 {ref['50-10-40']:.3f} | 60-40-0 {ref['60-40-0']:.3f} | 50-20-30 {ref['50-20-30']:.3f}")
        for b, s in scores:
            allshapes.setdefault(s, []).append(b)
    robust = sorted(((min(v), s) for s, v in allshapes.items()), reverse=True)[:5]
    print("  max-min over the five enemies: " + ", ".join(f"{s} {b:.3f}" for b, s in robust))
