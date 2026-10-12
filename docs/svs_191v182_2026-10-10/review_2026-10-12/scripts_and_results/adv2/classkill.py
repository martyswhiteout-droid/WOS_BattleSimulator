from load import *
import collections, statistics
f = lambda x: int(x) if x not in ('',None) else 0
cls = collections.defaultdict(lambda: collections.defaultdict(lambda: [0,0]))
vis = collections.defaultdict(int)
for r in PC:
    key=(r['report_id'], r['side'])
    start = f(r['losses'])+f(r['injured'])+f(r['lightly_injured'])+f(r['survivors'])
    cls[key][r['troop_type']][0]+=start; cls[key][r['troop_type']][1]+=f(r['kills'])
    vis[key]+=start
raw=[]; adj=[]
for bid in BIDS:
    if bid in DUP: continue
    for side in ('attacker','defender'):
        key=(bid,side); c=cls[key]
        if not c.get('Infantry') or not c.get('Marksman'): continue
        if c['Infantry'][0]==0 or c['Marksman'][0]==0 or c['Infantry'][1]==0: continue
        cov = vis[key]/int(ST[key]['troops'])
        mk = c['Marksman'][1]/c['Marksman'][0]; ik = c['Infantry'][1]/c['Infantry'][0]
        s = SK[key]
        burst = sum((s.get(k,(0,0))[1] or 0) for k in (('Aisling',3),('Viveca',2)))
        gp = (TC[key].get('Crystal Gunpowder',(0,0))[1] or 0)
        # remove burst+gunpowder share in proportion to coverage of Marksmen on the side
        mm_side_kills_est = c['Marksman'][1]/cov
        frac_skill = min(1.0, (burst+gp)/mm_side_kills_est) if mm_side_kills_est>0 else 0
        mk_adj = mk*(1-frac_skill)
        raw.append(mk/ik); adj.append(mk_adj/ik)
print('per-side MM/Inf kills-per-troop ratio: median raw %.1f (n=%d), median after removing Aisling S3/Viveca S2/Gunpowder kills %.1f' % (statistics.median(raw), len(raw), statistics.median(adj)))
print('raw range %.1f-%.1f ; adjusted range %.1f-%.1f' % (min(raw), max(raw), min(adj), max(adj)))
