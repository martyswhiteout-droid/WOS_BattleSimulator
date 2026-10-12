import json, glob, io, statistics
main, diag, wid = {}, {}, {}
for f in glob.glob('lab_lancer_swap_results_30_*.json'): main.update(json.load(io.open(f, encoding='utf-8')))
for f in glob.glob('lab_lancer_swap_diag_30_*.json'): diag.update(json.load(io.open(f, encoding='utf-8')))
for f in glob.glob('lab_lancer_swap_widget_30_*.json'): wid.update(json.load(io.open(f, encoding='utf-8')))
G = 'B00002 B00003 B00005 B00006 B00007 B00008 B00009 B00010 B00018 B00019 B00020 B00021'.split()
R = 'B00014 B00022 B00023 B00024 B00025 B00026'.split()
H = ['Dominic', 'Ursar', 'Estrella', 'Flora']
def pct(x): return f"{(x - 1) * 100:+.0f}"
print("TABLE A win share percent (KRS side), median turns")
print("| Battle | KRS | real winner | KRS Lancer % | Karol win | Dominic | Ursar | Estrella | Flora | Karol turns | Dominic | Ursar | Estrella | Flora |")
for b in G + R:
    r = main[b]; v = r['variants']; k = v['Karol']
    row = [b, 'garrison' if r['krs_role'] == 'def' else 'rally', r['winner'], f"{r['krs_formation']['Lancer']*100:.1f}",
           f"{k['win_share']*100:.0f}"] + [f"{v[h]['win_share']*100:.0f}" for h in H] + [str(k['median_turns'])] + [f"{v[h]['median_turns']-k['median_turns']:+d}" for h in H]
    print("| " + " | ".join(row) + " |")
print()
print("TABLE B enemy killed (mean) and KRS own losses (mean): Karol absolute, others percent change vs Karol")
print("| Battle | Karol killed | Dominic | Ursar | Estrella | Flora | Karol lost | Dominic | Ursar | Estrella | Flora |")
for b in G + R:
    v = main[b]['variants']; k = v['Karol']
    row = [b, f"{k['enemy_killed_mean']:,.0f}"] + [pct(v[h]['enemy_killed_mean'] / k['enemy_killed_mean']) for h in H] + \
          [f"{k['krs_lost_mean']:,.0f}"] + [pct(v[h]['krs_lost_mean'] / k['krs_lost_mean']) for h in H]
    print("| " + " | ".join(row) + " |")
print()
print("TABLE C diagnostics: percent change vs Karol (plain lab reading) ; win share percent")
print("| Battle | NONE win | NONE killed | NONE lost | S2cat win | S2cat killed | S2cat lost | Estrella_W win | Estrella_W killed | Estrella_W lost | Flora_W win | Flora_W killed | Flora_W lost |")
for b in G + R:
    k = main[b]['variants']['Karol']; d = diag[b]; w = wid[b]
    row = [b]
    for x in (d['NONE'], d['KAROL_S2CAT'], w['Estrella_W'], w['Flora_W']):
        row += [f"{x['win_share']*100:.0f}", pct(x['enemy_killed_mean'] / k['enemy_killed_mean']), pct(x['krs_lost_mean'] / k['krs_lost_mean'])]
    print("| " + " | ".join(row) + " |")
print()
print("SUMMARY (medians over battles of the per-battle ratio; mean win share)")
for name, ids in (("garrison all 12", G), ("garrison no Lancers (B00002 B00008 B00010 B00018 B00019 B00021)", ['B00002','B00008','B00010','B00018','B00019','B00021']),
                  ("garrison with Lancers (B00003 B00005 B00006 B00007 B00009 B00020)", ['B00003','B00005','B00006','B00007','B00009','B00020']), ("rally all 6", R)):
    print(name)
    kw = statistics.mean(main[b]['variants']['Karol']['win_share'] for b in ids)
    print(f"   Karol mean win {kw*100:.0f}")
    def line(label, get):
        xs = [get(b) for b in ids]
        print(f"   {label:12s} mean win {statistics.mean(x['win_share'] for x in xs)*100:.0f}  median killed {pct(statistics.median(x['enemy_killed_mean']/main[b]['variants']['Karol']['enemy_killed_mean'] for x, b in zip(xs, ids)))}  median lost {pct(statistics.median(x['krs_lost_mean']/main[b]['variants']['Karol']['krs_lost_mean'] for x, b in zip(xs, ids)))}  median dturns {statistics.median(x['median_turns']-main[b]['variants']['Karol']['median_turns'] for x, b in zip(xs, ids)):+.1f}  lost lower in {sum(x['krs_lost_mean'] < main[b]['variants']['Karol']['krs_lost_mean'] for x, b in zip(xs, ids))}/{len(ids)}  killed higher in {sum(x['enemy_killed_mean'] > main[b]['variants']['Karol']['enemy_killed_mean'] + 1 for x, b in zip(xs, ids))}/{len(ids)}")
    for h in H:
        line(h, lambda b, h=h: main[b]['variants'][h])
    line('NONE', lambda b: diag[b]['NONE'])
    line('Karol_S2cat', lambda b: diag[b]['KAROL_S2CAT'])
    line('Estrella_W', lambda b: wid[b]['Estrella_W'])
    line('Flora_W', lambda b: wid[b]['Flora_W'])
    if ids == R:
        line('Dominic_W', lambda b: wid[b]['Dominic_W'])
