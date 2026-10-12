import csv
D = r"E:/WOS/Battle Simulator/wos_sim/data/experiments/191v182 SvS/"
rows = list(csv.DictReader(open(D+'TROOP_GROUPS.csv', encoding='utf-8-sig')))
print(list(rows[0].keys()))
for r in rows:
    if r['report_id'] in ('B00002','B00004','B00007') and r.get('visible_position'):
        print({k:v for k,v in r.items() if v and k not in ('source','source_image')})
