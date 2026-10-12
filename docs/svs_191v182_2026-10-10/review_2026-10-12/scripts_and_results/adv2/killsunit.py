from load import *
import collections
f = lambda x: int(x) if x not in ('',None) else 0
vis = collections.defaultdict(lambda: [0,0])
for r in PC:
    key=(r['report_id'], r['side'])
    vis[key][0] += f(r['losses'])+f(r['injured'])+f(r['lightly_injured'])+f(r['survivors'])
    vis[key][1] += f(r['kills'])
ratios=[]
for bid in BIDS:
    if bid in DUP: continue
    for side, other in (('attacker','defender'),('defender','attacker')):
        st = ST[(bid,side)]; ot = ST[(bid,other)]
        tot = int(st['troops']); cov = vis[(bid,side)][0]/tot
        if cov <= 0: continue
        est_kills = vis[(bid,side)][1]/cov
        enemy_li = int(ot['losses'])+int(ot['injured'])
        enemy_cas = int(ot['troops'])-int(ot['survivors'])
        ratios.append((bid, side[:3], round(cov,2), round(est_kills/enemy_li,2), round(est_kills/enemy_cas,2)))
for r in ratios: print(r)
import statistics
print('kills/(enemy L+I) range', min(r[3] for r in ratios), max(r[3] for r in ratios), 'median', statistics.median(r[3] for r in ratios))
print('kills/(enemy casualties) range', min(r[4] for r in ratios), max(r[4] for r in ratios))
