import sys, json
sys.path.insert(0, r"E:/WOS/Battle Simulator")
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10")
import engine_replay as er
bs = er.build()
for b in bs:
    print("=====", b['id'], b['winner'])
    for s in ('att','def'):
        x = b[s]
        fc = {k:(round(v)) for k,v in x['formation_counts'].items()}
        q = {k:(v['tier'], v['fc'], v['t12_stack']) for k,v in x['quality'].items()}
        print(' ', s, x['role'], x['troops_total'], fc, q)
        print('    leads', x['lead_heroes'], 'joiners', x['joiners'])
    for n in b['notes']:
        print('   NOTE', n)
