"""REVIEW DIAGNOSTIC (sensitivity scan, NOT a fit, NOT a measurement): how the Lancer-slot ranking of the joiner model
(lancer_slot_model setup, imported read-only) moves when a fraction PHI of every hit is SPREAD over the target side's
live classes instead of landing on the front class.  The reports show Marksmen losing heavily while the Infantry wall
still stands (e.g. B00002 defender Inf kept 62 %, Mar 47 %); all three analyses under review assume front-first.
PHI is scanned (0, 0.2, 0.4), never fitted.  Forms: 'equal' = the spread part is split equally per live class;
'prop' = split in proportion to live counts.  Both sides get the same rule (symmetric).  Output: percent vs Karol of the
robust (worst-case) break-even, the convention of lancer_slot_model."""
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ["FCACHE"] = os.path.join(HERE, "review_spread_cache_unused.pkl")
import lancer_slot_model as LSM  # noqa: E402

F, C = LSM.F, LSM.C
PHI = 0.0
FORM = "equal"


def race_state_spread(A_abs, E_abs, Mo, Me, scope="stack", dt=None, max_t=1e9):
    """fmodel.race_state (rt06) with ONE change: a fraction PHI of each class's hits goes to the live classes of the
    other side (FORM), the rest to the front class; the ambush packet is unchanged."""
    assert len(Mo) == 4 and len(Me) == 4
    CL, K, eps = F.CL, F.K, 1e-12
    A, E = dict(A_abs), dict(E_abs)
    m = min(sum(A.values()), sum(E.values()))
    offA, ambA, touA, ampA = Mo
    offE, ambE, touE, ampE = Me
    pair = F._pair
    cA = {(c, t): offA[c] * ampA[t] / (K[(c, t)] * touE[t] * pair(c, t)) for c in CL for t in CL}
    cE = {(c, t): offE[c] * ampE[t] / (K[(c, t)] * touA[t] * pair(c, t)) for c in CL for t in CL}
    aAt = {t: ambA["L"] * ampA[t] / (K[("L", t)] * touE[t] * pair("L", t)) for t in CL}
    aEt = {t: ambE["L"] * ampE[t] / (K[("L", t)] * touA[t] * pair("L", t)) for t in CL}
    a0, e0 = sum(A.values()), sum(E.values())
    t = 0.0
    if e0 <= 1e-9 or a0 <= 1e-9:
        return A, E, a0, e0, t
    if dt is None:
        pA0 = sum(math.sqrt(A[c] * m) for c in CL if A[c] > eps)
        pE0 = sum(math.sqrt(E[c] * m) for c in CL if E[c] > eps)
        rE = pA0 * max(cA.values()) * 1.2
        rA = pE0 * max(cE.values()) * 1.2
        dt = 0.0025 / max(rE / e0, rA / a0)

    def weights(S):
        live = [c for c in CL if S[c] > eps]
        if FORM == "equal":
            return {c: (1.0 / len(live) if c in live else 0.0) for c in CL}
        tot = sum(S[c] for c in live)
        return {c: (S[c] / tot if c in live else 0.0) for c in CL}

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
        fE = "I" if E["I"] > eps else ("L" if E["L"] > eps else "M")
        fA = "I" if A["I"] > eps else ("L" if A["L"] > eps else "M")
        wE, wA = weights(E), weights(A)
        dE = {"I": 0.0, "L": 0.0, "M": 0.0}
        dA = {"I": 0.0, "L": 0.0, "M": 0.0}
        for c in CL:
            dE[fE] += (1 - PHI) * pA[c] * cA[(c, fE)] * dt
            dA[fA] += (1 - PHI) * pE[c] * cE[(c, fA)] * dt
            for tt in CL:
                if wE[tt] > 0:
                    dE[tt] += PHI * wE[tt] * pA[c] * cA[(c, tt)] * dt
                if wA[tt] > 0:
                    dA[tt] += PHI * wA[tt] * pE[c] * cE[(c, tt)] * dt
        if pA["L"] > 0:
            tE = F._amb_target(E, fE, eps)
            if tE is not None:
                dE[tE] += 0.2 * pA["L"] * aAt[tE] * dt
        if pE["L"] > 0:
            tA = F._amb_target(A, fA, eps)
            if tA is not None:
                dA[tA] += 0.2 * pE["L"] * aEt[tA] * dt
        for c in CL:
            A[c] = max(0.0, A[c] - dA[c])
            E[c] = max(0.0, E[c] - dE[c])
        t += dt
    return A, E, a0, e0, t


F.race_state = race_state_spread
CANDS = ["Karol", "KarolTamp", "Dominic", "Ursar", "Estrella", "Flora"]
CASES = [("garrison", "64-0-36"), ("garrison", "55-6-39"), ("rally", "55-5-40")]


def robust(role, cap, own):
    k = LSM.setkey(role, cap)
    vals = []
    for v in LSM.vs_of(role, own):
        out = C.job((k, tuple(LSM.JOINERS["182 four"]), v, LSM.CFG))
        vals.append(out["divisor"])
    return min(vals)


if __name__ == "__main__":
    settings = [(0.0, "equal"), (0.2, "equal"), (0.4, "equal"), (0.4, "prop")]
    if len(sys.argv) > 1:
        settings = [(float(a.split(":")[0]), a.split(":")[1]) for a in sys.argv[1:]]
    for PHI_, FORM_ in settings:
        PHI, FORM = PHI_, FORM_
        globals()["PHI"], globals()["FORM"] = PHI_, FORM_
        for role, own in CASES:
            t0 = time.time()
            r = {cap: robust(role, cap, own) for cap in CANDS}
            row = "  ".join(f"{cap}:{(math.exp(r[cap] - r['Karol']) - 1) * 100:+6.1f}%" for cap in CANDS)
            print(f"PHI {PHI_:.1f} {FORM_:5s} {role:8s} {own:8s} {row}   (Karol B {math.exp(r['Karol']):.3f}; "
                  f"{time.time() - t0:.0f}s)", flush=True)
