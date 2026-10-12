from load import *
for bid in BIDS:
    if bid in DUP: continue
    for side in ('attacker','defender'):
        d = TC[(bid,side)]
        print(bid, side[:3], '; '.join(f"{k}={v[0]}{('/L'+str(v[2])) if v[2] else ''}{('/k'+str(v[1])) if v[1] else ''}" for k,v in d.items()))
