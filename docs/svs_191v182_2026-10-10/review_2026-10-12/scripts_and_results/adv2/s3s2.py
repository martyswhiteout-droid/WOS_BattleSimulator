from load import *
import math
T = {'B00002':14,'B00003':16.5,'B00004':10.5,'B00005':16.5,'B00006':21,'B00007':15,'B00008':16.5,'B00009':68,'B00010':9,
     'B00011':22.5,'B00012':19,'B00014':46,'B00015':12.5,'B00016':40.5,'B00018':10,'B00019':15,'B00020':10.5,'B00021':22,
     'B00022':43,'B00023':61,'B00024':49,'B00025':61,'B00026':70}
win_s=[]; lose_s=[]
for bid in BIDS:
    if bid in DUP: continue
    w = winner(bid)
    for side in ('attacker','defender'):
        s = SK[(bid,side)]
        if ('Aisling',2) in s:
            s2 = s[('Aisling',2)][0]; s3 = s[('Aisling',3)][0]
            (win_s if side==w else lose_s).append((bid, side[:3], s2, s3))
print('winning Aisling sides', len(win_s), 'all S3==S2:', all(a[2]==a[3] for a in win_s))
print('losing Aisling sides', len(lose_s), lose_s)
# Gunpowder on dated losing sides
def gp(bid, side): return TC[(bid,side)].get('Crystal Gunpowder', (None,))[0]
def vol(bid, side): return TC[(bid,side)].get('Volley', (None,))[0]
tot_obs=0; tot_dated=0; tot_whole=0
for bid, sd, s2, s3 in lose_s:
    side = 'attacker' if sd=='att' else 'defender'
    dated = 3*s3+1   # mid of 3k..3k+2
    g = gp(bid, side)
    tot_obs += g; tot_dated += dated; tot_whole += T[bid]
    print(bid, sd, 'S3', s3, 'MM last', 3*s3, '-', 3*s3+2, 'of', T[bid], 'gunpowder', g, 'volley', vol(bid, side), 'frac', round(dated/T[bid],2))
p=0.30
print('gunpowder obs', tot_obs, 'dated E', round(tot_dated*p,1), 'whole E', round(tot_whole*p,1))
# empirical per-turn gunpowder rate on Marksmen-alive-to-end sides (Aisling S3==S2 winners + others)
num=0; den=0
for bid, sd, s2, s3 in win_s:
    side = 'attacker' if sd=='att' else 'defender'
    num += gp(bid, side); den += T[bid]
print('gunpowder rate on winning Aisling sides (MM alive to end):', num, den, round(num/den,3))
rate = num/den
print('with empirical rate: dated E', round(tot_dated*rate,1), 'whole E', round(tot_whole*rate,1))
for E in (tot_dated*rate, tot_whole*rate):
    print('  z', round((tot_obs-E)/math.sqrt(E*(1-rate)),2))
