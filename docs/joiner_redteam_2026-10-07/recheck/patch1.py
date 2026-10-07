import re
s = open("rt06_model.py", encoding="utf-8").read()

# 1. env switch
s = s.replace('''AMBUSH = _os.environ.get("AMBUSH", "extra")      # "redirect" = reading R-g second
''', '''AMBUSH = _os.environ.get("AMBUSH", "extra")      # "redirect" = reading R-g second
# RECHECK PATCH: ambush target rule when the struck side has NO Marksmen standing
#   none     = original (ambush only ever lands on Marksmen, only if the side still has Marksmen and they are not the front)
#   rearmost = ambush lands on the rearmost standing class in order I -> L -> M (extra packet, that class's cell)
#   front    = if the struck side has no Marksmen standing, the ambush lands on the FRONT class (that class's cell);
#              if Marksmen stand: as original
AMBUSH_NO_MM = _os.environ.get("AMBUSH_NO_MM", "none")
''')

# 2. coefficient precompute
s = s.replace('''    cE = {(c, t): offE[c] * ampE / (K[(c, t)] * touA[t]) for c in CL for t in CL}
    aE = ambE["L"] * ampE / (K[("L", "M")] * touA["M"])
''', '''    cE = {(c, t): offE[c] * ampE / (K[(c, t)] * touA[t]) for c in CL for t in CL}
    aE = ambE["L"] * ampE / (K[("L", "M")] * touA["M"])
    # RECHECK PATCH: ambush cell per target class t (t = "M" is exactly aA / aE above)
    aAt = {t: ambA["L"] * ampA / (K[("L", t)] * touE[t]) for t in CL}
    aEt = {t: ambE["L"] * ampE / (K[("L", t)] * touA[t]) for t in CL}
''')

# 3. ambush packets
old = '''        if pA["L"] > 0 and E["M"] > eps and fE != "M":
            dE["M"] += 0.2 * pA["L"] * aA * dt
        if pE["L"] > 0 and A["M"] > eps and fA != "M":
            dA["M"] += 0.2 * pE["L"] * aE * dt
'''
new = '''        if AMBUSH_NO_MM == "none":
            if pA["L"] > 0 and E["M"] > eps and fE != "M":
                dE["M"] += 0.2 * pA["L"] * aA * dt
            if pE["L"] > 0 and A["M"] > eps and fA != "M":
                dA["M"] += 0.2 * pE["L"] * aE * dt
        else:
            # RECHECK PATCH
            if pA["L"] > 0:
                tE = _amb_target(E, fE, eps)
                if tE is not None:
                    dE[tE] += 0.2 * pA["L"] * aAt[tE] * dt
            if pE["L"] > 0:
                tA = _amb_target(A, fA, eps)
                if tA is not None:
                    dA[tA] += 0.2 * pE["L"] * aEt[tA] * dt
'''
assert old in s
s = s.replace(old, new)

# 4. helper before race
helper = '''def _amb_target(S, front, eps):
    """RECHECK PATCH: class struck by the Lancer ambush on side S (front = its front class), or None.
    Only called when AMBUSH_NO_MM != 'none'."""
    if AMBUSH_NO_MM == "rearmost":
        for c in reversed(CL):
            if S[c] > eps:
                return c
        return None
    if AMBUSH_NO_MM == "front":
        if S["M"] > eps:
            return "M" if front != "M" else None       # original behaviour
        return front
    raise ValueError(AMBUSH_NO_MM)


# --------------------------------------------------------------------------------------------- race
def race('''
s = s.replace('''# --------------------------------------------------------------------------------------------- race
def race(''', helper, 1)
open("rt06_model.py", "w", encoding="utf-8").write(s)
