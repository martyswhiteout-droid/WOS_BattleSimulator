"""Red team round 1, check rt01: back-line exposure (P4), class-scoped value (P3) and formation (P9)
under the hypothesis's OWN premises: the lab law's T1 cells (stage5/6 K cells, equal tiers and panels on
both sides), absorption Inf -> Lan -> MM, simultaneous fire, rule C pooling P = sqrt(n * min(N_A0, N_B0))
(stack scope by default, side scope as the branch), the Lancer ambush as an EXTRA packet with p = 0.2
(owner rule) or as a REDIRECT (rules-doc reading R-g).

Continuous casualties (army scale), small time step. Not the army engine (no fitted factor is used).
Metric: break-even enemy size B (bisection on the enemy multiplier until the winner flips); ln B differences.
"""
import math

# turns for ONE dealer unit to kill ONE target unit, T1 bases, panel 0 (K x DH_t / AL_d), counters included
K = {("Inf", "Inf"): 12.524 * 24 / 1, ("Inf", "Lan"): 22.43 * 4 / 1, ("Inf", "MM"): 73.16 * 1 / 1,
     ("Lan", "Inf"): 90.38 * 24 / 20,  # FITTED-conditional (L3); alt 111.29
     ("Lan", "Lan"): 6.680 * 22.43 * 4 / 20,  # factorised
     ("Lan", "MM"): 488.71 * 1 / 20,
     ("MM", "Inf"): 90.11 * 24 / 30, ("MM", "Lan"): 7.472 * 22.43 * 4 / 30, ("MM", "MM"): 566.66 * 1 / 30}
CL = ("Inf", "Lan", "MM")


def sim(own, enemy, own_mod=None, en_mod=None, scope="stack", ambush="extra", dt=0.25, record=False):
    """own/enemy: dict class -> count. mods: {'dd': {cls: x}, 'dt': {cls: x}} (dt = cut, divisor 1+x).
    Returns (winner, own_left, enemy_left, turns, own MM lost when own Inf wall fell)."""
    own_mod = own_mod or {}
    en_mod = en_mod or {}
    A = dict(own)
    B = dict(enemy)
    m = min(sum(own.values()), sum(enemy.values()))
    t = 0.0
    mm_at_wall = None
    mm0 = A["MM"]

    def front(S):
        for c in CL:
            if S[c] > 1e-12:
                return c
        return None

    def pool(S, c):
        n = S[c]
        if n <= 0:
            return 0.0
        if scope == "stack":
            return math.sqrt(n * m)
        tot = sum(S.values())
        return math.sqrt(tot * m) * n / tot

    def damage(S, mods, T, tmods):
        """kills (units) on T's classes this step from side S."""
        out = {c: 0.0 for c in CL}
        f = front(T)
        if f is None:
            return out
        for c in CL:
            p = pool(S, c)
            if p <= 0:
                continue
            dd = 1 + mods.get("dd", {}).get(c, 0.0)
            # normal attack on the front
            share_front = 1.0
            if c == "Lan" and ambush == "redirect" and T["MM"] > 1e-12 and f != "MM":
                share_front = 0.8
            k = K[(c, f)]
            out[f] += share_front * p * dd / k / (1 + tmods.get("dt", {}).get(f, 0.0)) * dt
            if c == "Lan" and T["MM"] > 1e-12 and f != "MM":
                frac = 0.2
                out["MM"] += frac * p * dd / K[("Lan", "MM")] / (1 + tmods.get("dt", {}).get("MM", 0.0)) * dt
        return out

    while t < 100000:
        dA = damage(B, en_mod, A, own_mod)
        dB = damage(A, own_mod, B, en_mod)
        for c in CL:
            A[c] = max(0.0, A[c] - dA[c])
            B[c] = max(0.0, B[c] - dB[c])
        t += dt
        if mm_at_wall is None and A["Inf"] <= 1e-12:
            mm_at_wall = 1 - A["MM"] / mm0 if mm0 > 0 else None
        a, b = sum(A.values()), sum(B.values())
        if a <= 1e-9 or b <= 1e-9:
            break
    a, b = sum(A.values()), sum(B.values())
    w = "own" if a > b else "enemy"
    return w, a / sum(own.values()), b / sum(enemy.values()), t, mm_at_wall


def breakeven(own, enemy, own_mod=None, en_mod=None, **kw):
    lo, hi = 0.3, 3.0
    for _ in range(40):
        mid = math.sqrt(lo * hi)
        e = {c: v * mid for c, v in enemy.items()}
        w = sim(own, e, own_mod, en_mod, **kw)[0]
        if w == "own":
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def shape(s):
    i, l, mm = (int(x) for x in s.split("-"))
    tot = i + l + mm
    return {"Inf": i / tot, "Lan": l / tot, "MM": mm / tot}


if __name__ == "__main__":
    print("== P4: own Marksmen lost by the time own Infantry wall falls (equal sizes, enemy sized at B) ==")
    for own_s in ("5-1-4", "5-2-3", "4-3-3"):
        for en_s in ("4-3-3", "3-5-2", "5-1-4", "6-4-0"):
            own, en = shape(own_s), shape(en_s)
            for amb in ("extra", "redirect"):
                b = breakeven(own, en, ambush=amb)
                w, a_left, e_left, T, mmw = sim(own, {c: v * b * 0.999 for c, v in en.items()}, ambush=amb)
                print(f"  own {own_s} vs enemy {en_s} [{amb:8}]: B={b:.3f}  own MM lost at wall fall = "
                      f"{(mmw if mmw is not None else float('nan')):.0%}")
    print()
    print("== P4/P3: value (ln B) of a 20% damage-taken cut (divisor 1.2) or +20% damage dealt, per class ==")
    for own_s, en_s in (("5-1-4", "4-3-3"), ("5-1-4", "3-5-2"), ("4-3-3", "4-3-3"), ("6-4-0", "4-3-3"),
                        ("5-0-5", "3-5-2")):
        own, en = shape(own_s), shape(en_s)
        b0 = breakeven(own, en)
        row = []
        for kind in ("dt", "dd"):
            for c in CL:
                b = breakeven(own, en, own_mod={kind: {c: 0.2}})
                row.append(f"{kind}-{c} {math.log(b / b0):+.3f}")
            b = breakeven(own, en, own_mod={kind: {c: 0.2 for c in CL}})
            row.append(f"{kind}-ALL {math.log(b / b0):+.3f}")
        print(f"  own {own_s} vs {en_s}: B0={b0:.3f} | " + " | ".join(row))
    print()
    print("== P9: break-even B by own shape vs a fixed enemy, stack vs side pooling scope ==")
    for en_s in ("4-3-3", "3-5-2"):
        en = shape(en_s)
        for scope in ("stack", "side"):
            res = []
            for own_s in ("6-4-0", "5-0-5", "5-1-4", "5-2-3", "4-3-3", "4-4-2", "4-6-0", "3-5-2", "3-7-0", "2-8-0", "6-2-2", "7-2-1"):
                res.append((breakeven(shape(own_s), en, scope=scope), own_s))
            res.sort(reverse=True)
            print(f"  enemy {en_s} [{scope}]: " + ", ".join(f"{s} {b:.3f}" for b, s in res))
