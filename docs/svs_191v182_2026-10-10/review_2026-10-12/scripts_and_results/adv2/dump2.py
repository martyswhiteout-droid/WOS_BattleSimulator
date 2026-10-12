import csv, collections
D = r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/"
def rd(n):
    with open(D+n, encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
tc = rd('TROOP_SKILL_COUNTERS.csv')
print(tc[0].keys())
by = collections.defaultdict(list)
for r in tc:
    by[(r['report_id'], r['side'])].append(r)
for k in sorted(by):
    rows = by[k]
    s = ' | '.join(f"{r['name']}[{r['class'][:3]}]{('L'+r['level']) if r['level'] else ''} t={r['triggers']} k={r['kills']}" for r in rows)
    print(k[0], k[1][:3], s)
names = collections.Counter(r['name'] for r in tc)
print(names)
st = collections.Counter(r['status'] for r in tc)
print(st)
