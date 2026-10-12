from load import *
rows=[]
for bid in BIDS:
    if bid in DUP: continue
    for side, other in (('attacker','defender'),('defender','attacker')):
        s = SK[(bid,side)]
        ot = ST[(bid,other)]
        eli = int(ot['losses'])+int(ot['injured'])
        for key in (('Aisling',3),('Viveca',2),('Ursar',3)):
            if key in s and s[key][0]:
                t,k = s[key]
                rows.append((bid, side[:3], key, t, k, round(100*k/eli,1), round(k/t)))
for r in rows: print(r)
for key in (('Aisling',3),('Viveca',2),('Ursar',3)):
    v=[r[5] for r in rows if r[2]==key]; pf=[r[6] for r in rows if r[2]==key]
    print(key, 'share range', min(v), max(v), 'n', len(v), 'per firing', min(pf), max(pf))
bs=[r[5] for r in rows if r[2] in (('Aisling',3),('Viveca',2))]
print('bursts n', len(bs), min(bs), max(bs))
