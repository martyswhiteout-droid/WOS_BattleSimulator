import csv, collections, json
D = r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/"
def rd(n):
    with open(D+n, encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
tc = rd('TROOP_SKILL_COUNTERS.csv')
for r in tc:
    if r['report_id'] in ('B00008','B00014','B00020','B00023','B00016','B00011'):
        print({k:v for k,v in r.items() if v and k not in ('source','icon_reference')})
