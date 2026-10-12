"""OBSERVED arithmetic only (critic): the NSR rally (same panel) against Karol garrisons (B00002, B00008) and the
Estrella garrison (B00004).  Turn windows from the turn clocks (Aisling S2 / Ursar S2 / Hank S3 intersection)."""
import csv, io
D = r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/"
st = {(r['report_id'], r['side']): r for r in csv.DictReader(io.open(D + 'SIDE_TOTALS.csv', encoding='utf-8-sig'))}
stats = {}
for r in csv.DictReader(io.open(D + 'STATS.csv', encoding='utf-8-sig')):
    stats[(r['report_id'], r['side'], r['class'])] = {k: float(r[k]) for k in ('Attack', 'Defense', 'Lethality', 'Health')}
turns = {'B00002': (14, 14), 'B00004': (10, 11), 'B00008': (16, 17)}
mm = {'B00002': 524991, 'B00004': 671857, 'B00008': 507266}
mm_build = {'B00008': 0.36 * 939170}
f = lambda x: 1 + x / 100.0
for b in ('B00002', 'B00004', 'B00008'):
    a, d = st[(b, 'attacker')], st[(b, 'defender')]
    g_cas = int(d['troops']) - int(d['survivors']); r_cas = int(a['troops']) - int(a['survivors'])
    lo, hi = turns[b]; t = (lo + hi) / 2
    gm = stats[(b, 'defender', 'Marksman')]; ri = stats[(b, 'attacker', 'Infantry')]
    AL = f(gm['Attack']) * f(gm['Lethality']); DH_r = f(ri['Defense']) * f(ri['Health'])
    print(b, 'turns', lo, hi, '| garrison kills/turn %.0f' % (r_cas / t), 'per garrison MM per turn %.3f' % (r_cas / t / mm[b]),
          ('(build counts %.3f)' % (r_cas / t / mm_build[b]) if b in mm_build else ''),
          '| garrison MM AxL %.0f' % AL, '| rally Inf DxH %.0f' % DH_r, '| rally kills/turn %.0f' % (g_cas / t),
          '| garrison lost %.1f%%' % (100 * g_cas / int(d['troops'])))
