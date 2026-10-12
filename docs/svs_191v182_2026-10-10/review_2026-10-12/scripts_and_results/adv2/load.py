import csv, collections
D = r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/"
def rd(n):
    with open(D+n, encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
SK = collections.defaultdict(dict)   # (bid, side) -> {(hero,slot): (t,k)}
for r in rd('SKILLS.csv'):
    t = int(r['triggers']) if r['triggers'] not in ('', None) else None
    k = int(r['kills']) if r['kills'] not in ('', None) else None
    SK[(r['report_id'], r['side'])][(r['hero'], int(r['slot'][-1]))] = (t, k)
TC = collections.defaultdict(dict)   # (bid, side) -> {name: (t,k,level,status)}
for r in rd('TROOP_SKILL_COUNTERS.csv'):
    name = r['name'] or r['skill']
    t = int(r['triggers']) if r['triggers'] not in ('', None) else None
    k = int(r['kills']) if r['kills'] not in ('', None) else None
    lv = int(r['level']) if r['level'] not in ('', None) else None
    key = (r['report_id'], r['side'])
    if name in TC[key]:
        # duplicate row (extra troop rows); keep both
        TC[key][name + '#2'] = (t, k, lv, r['status'])
    else:
        TC[key][name] = (t, k, lv, r['status'])
ST = {(r['report_id'], r['side']): r for r in rd('SIDE_TOTALS.csv')}
PC = rd('PARTICIPANT_CLASS_ROWS.csv')
COMP = rd('COMPOSITION.csv')
IDX = rd('REPORT_INDEX.csv')
BIDS = sorted({k[0] for k in SK})
DUP = {'B00013': 'B00009', 'B00017': 'B00011'}
def winner(bid):
    a = ST[(bid,'attacker')]; d = ST[(bid,'defender')]
    return 'attacker' if int(d['survivors']) == 0 else 'defender'
