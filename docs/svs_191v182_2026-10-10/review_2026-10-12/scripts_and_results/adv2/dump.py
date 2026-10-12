import csv, sys, collections
D = r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/"
def rd(n):
    with open(D+n, encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
sk = rd('SKILLS.csv')
by = collections.defaultdict(list)
for r in sk:
    by[(r['report_id'], r['side'])].append(r)
for k in sorted(by):
    rows = by[k]
    s = ' | '.join(f"{r['hero']}.{r['slot'][-1]} t={r['triggers']} k={r['kills']}" for r in rows)
    print(k[0], k[1][:3], s)
