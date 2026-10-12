from load import *
import collections
agg = collections.defaultdict(lambda: collections.defaultdict(lambda: [0,0,0]))  # (bid,side)->cls->[start, surv, kills]
odd = []
for r in PC:
    key=(r['report_id'], r['side'])
    f = lambda x: int(x) if x not in ('',None) else 0
    start = f(r['losses'])+f(r['injured'])+f(r['lightly_injured'])+f(r['survivors'])
    a = agg[key][r['troop_type']]
    a[0]+=start; a[1]+=f(r['survivors']); a[2]+=f(r['kills'])
    if r['report_id']=='B00016' and r['side']=='defender':
        odd.append(r)
for bid in BIDS:
    if bid in DUP: continue
    w = winner(bid)
    for side in ('attacker','defender'):
        a = agg[(bid,side)]
        s = ' '.join(f"{c[:3]} {v[1]}/{v[0]} ({(100*v[1]/v[0]) if v[0] else float('nan'):.0f}%) k{v[2]}" for c,v in a.items())
        print(bid, side[:3], 'WIN' if side==w else 'los', s)
print('B00016 defender participant rows:')
for r in odd: print({k:v for k,v in r.items() if v})
