from load import *
def rng_end(k, n):   # fires at end of each n-turn cycle: turns n*k .. n*k+n-1
    return (n*k, n*k+n-1)
def rng_start(k, n): # fires at turn 1, 1+n, ...: k firings -> turns 1+n*(k-1) .. n*k
    return (1+n*(k-1), n*k) if k>0 else (0, 0)
def inter(rs):
    lo = max(r[0] for r in rs); hi = min(r[1] for r in rs)
    return (lo, hi)
for bid in BIDS:
    if bid in DUP: continue
    rs = {}; rs2 = {}
    for side in ('attacker','defender'):
        s = SK[(bid, side)]
        if ('Aisling',2) in s: rs[f'Ais2.{side[:3]}'] = rng_end(s[('Aisling',2)][0], 3)
        if ('Ursar',2) in s:
            rs[f'Urs2.{side[:3]}'] = rng_end(s[('Ursar',2)][0], 2); rs2[f'Urs2.{side[:3]}'] = rng_start(s[('Ursar',2)][0], 2)
        if ('Hank',3) in s:
            rs[f'Hank3.{side[:3]}'] = rng_end(s[('Hank',3)][0], 4); rs2[f'Hank3.{side[:3]}'] = rng_start(s[('Hank',3)][0], 4)
    hank2 = None
    for side in ('attacker','defender'):
        if ('Hank',2) in SK[(bid,side)]:
            k = SK[(bid,side)][('Hank',2)][0]; hank2 = (5*k, 5*k+4)
    I = inter(rs.values()) if rs else None
    alt = {}
    for key, r in rs2.items():
        others = [v for kk, v in rs.items() if kk != key]
        if others:
            alt[key] = (r, inter(others + [r]))
    print(bid, winner(bid)[:3], rs, '->', I, '| hank2 inf attacks', hank2, '| turn1-alt', alt)
