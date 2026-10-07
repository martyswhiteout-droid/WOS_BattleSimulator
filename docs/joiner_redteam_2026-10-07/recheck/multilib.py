"""recheck: race_state (a copy of rt06_model.race returning the final troop dicts) and multi_rally."""
import math
import rt06_model as M

CL = M.CL
K = M.K


def race_state(own_shape, E_abs, Mo, Me, scope="stack", dt=None, max_t=1e9):
    """Exact copy of rt06_model.race, but (i) the enemy is given as ABSOLUTE troop numbers E_abs (own army total is
    sum(own_shape), normally 1) and (ii) it returns (A, E, a0, e0): the final troop dicts and the starting totals.
    The ambush rule is read from M.AMBUSH_NO_MM / M.AMBUSH at call time."""
    A = dict(own_shape)
    E = dict(E_abs)
    m = min(sum(A.values()), sum(E.values()))
    offA, ambA, touA, ampA = Mo
    offE, ambE, touE, ampE = Me
    cA = {(c, t): offA[c] * ampA / (K[(c, t)] * touE[t]) for c in CL for t in CL}
    aA = ambA["L"] * ampA / (K[("L", "M")] * touE["M"])
    cE = {(c, t): offE[c] * ampE / (K[(c, t)] * touA[t]) for c in CL for t in CL}
    aE = ambE["L"] * ampE / (K[("L", "M")] * touA["M"])
    aAt = {t: ambA["L"] * ampA / (K[("L", t)] * touE[t]) for t in CL}
    aEt = {t: ambE["L"] * ampE / (K[("L", t)] * touA[t]) for t in CL}
    a0, e0 = sum(A.values()), sum(E.values())
    t = 0.0
    eps = 1e-12
    if e0 <= 1e-9 or a0 <= 1e-9:
        return A, E, a0, e0
    if dt is None:
        pA0 = sum(math.sqrt(A[c] * m) for c in CL if A[c] > eps)
        pE0 = sum(math.sqrt(E[c] * m) for c in CL if E[c] > eps)
        rE = pA0 * max(cA.values()) * (1.2)
        rA = pE0 * max(cE.values()) * (1.2)
        dt = 0.0025 / max(rE / e0, rA / a0)
    AMB = M.AMBUSH_NO_MM
    while t < max_t:
        totA = A["I"] + A["L"] + A["M"]
        totE = E["I"] + E["L"] + E["M"]
        if totA <= 1e-9 or totE <= 1e-9:
            break
        if scope == "stack":
            pA = {c: math.sqrt(A[c] * m) if A[c] > eps else 0.0 for c in CL}
            pE = {c: math.sqrt(E[c] * m) if E[c] > eps else 0.0 for c in CL}
        else:
            sa, se = math.sqrt(totA * m), math.sqrt(totE * m)
            pA = {c: sa * A[c] / totA for c in CL}
            pE = {c: se * E[c] / totE for c in CL}
        fE = next(c for c in CL if E[c] > eps)
        fA = next(c for c in CL if A[c] > eps)
        dE = {c: 0.0 for c in CL}
        dA = {c: 0.0 for c in CL}
        redirE = M.AMBUSH == "redirect" and E["M"] > eps and fE != "M"
        redirA = M.AMBUSH == "redirect" and A["M"] > eps and fA != "M"
        for c in CL:
            dE[fE] += pA[c] * cA[(c, fE)] * dt * (0.8 if (c == "L" and redirE) else 1.0)
            dA[fA] += pE[c] * cE[(c, fA)] * dt * (0.8 if (c == "L" and redirA) else 1.0)
        if AMB == "none":
            if pA["L"] > 0 and E["M"] > eps and fE != "M":
                dE["M"] += 0.2 * pA["L"] * aA * dt
            if pE["L"] > 0 and A["M"] > eps and fA != "M":
                dA["M"] += 0.2 * pE["L"] * aE * dt
        else:
            if pA["L"] > 0:
                tE = M._amb_target(E, fE, eps)
                if tE is not None:
                    dE[tE] += 0.2 * pA["L"] * aAt[tE] * dt
            if pE["L"] > 0:
                tA = M._amb_target(A, fA, eps)
                if tA is not None:
                    dA[tA] += 0.2 * pE["L"] * aEt[tA] * dt
        for c in CL:
            A[c] = max(0.0, A[c] - dA[c])
            E[c] = max(0.0, E[c] - dE[c])
        t += dt
    return A, E, a0, e0


def margin_via_state(own_shape, en_shape, Mo, Me, scope, B):
    A, E, a0, e0 = race_state(own_shape, {c: v * B for c, v in en_shape.items()}, Mo, Me, scope)
    return sum(A.values()) / a0 - sum(E.values()) / e0


def multi_rally(own_shape, en_shape, Mo, Me, scope, B, k, rebuild=None):
    """k identical rallies in sequence against the same garrison (absolute numbers, no renormalisation).
    rebuild: optional callable E_dict -> (Mo, Me) recomputing the multiplier tuples for the garrison that is left
    (only 'needs' rows can change).  Returns a list of per-rally dicts."""
    E = {c: v * B for c, v in en_shape.items()}
    orig = sum(E.values())
    out = []
    for i in range(k):
        if rebuild is not None:
            Mo_i, Me_i = rebuild(E)
        else:
            Mo_i, Me_i = Mo, Me
        A, E, a0, e0 = race_state(own_shape, E, Mo_i, Me_i, scope)
        totA, totE = sum(A.values()), sum(E.values())
        out.append(dict(rally=i + 1, garr_rem=totE / orig, own_surv=totA / a0,
                        own_alive=totA > 1e-9, garr_wiped=totE <= 1e-9,
                        win=(totE <= 1e-9 and totA > 1e-9),
                        garr_classes={c: E[c] / orig for c in CL}))
    return out
