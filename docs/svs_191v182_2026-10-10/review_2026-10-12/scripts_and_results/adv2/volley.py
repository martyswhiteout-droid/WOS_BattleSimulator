from load import *
from math import comb
def tail_ge(n, p, k): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k, n+1))
def tail_le(n, p, k): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(0, k+1))
T = {'B00009':68,'B00012':19,'B00014':46,'B00022':43,'B00023':61,'B00024':49,'B00025':61,'B00026':70,'B00016':40}
dated = {('B00009','defender'):31,('B00012','attacker'):13,('B00014','defender'):40,('B00022','defender'):19,('B00023','defender'):22,('B00024','defender'):28,('B00025','defender'):19,('B00026','defender'):28}
# empirical Volley rate on sides whose Marksmen lived to the end (winning Aisling sides)
T2 = {'B00002':14,'B00003':16,'B00004':10,'B00005':16,'B00006':21,'B00007':15,'B00008':16,'B00010':9,'B00011':22,'B00012':19,'B00014':46,'B00018':9,'B00019':15,'B00020':10,'B00021':22,'B00022':43,'B00023':61,'B00024':49,'B00025':61,'B00026':70}
num=den=0
for bid,tt in T2.items():
    w = winner(bid)
    v = TC[(bid,w)].get('Volley',(None,))[0]
    if v is None: v = 0
    num += v; den += tt
print('Volley rate on winning Aisling sides', num, den, round(num/den,3))
for p in (0.10, num/den):
    print('--- p', round(p,3))
    for (bid, side), d in dated.items():
        v = TC[(bid,side)]['Volley'][0]
        n_whole = T[bid]
        print(bid, side[:3], 'volley', v, 'MM life', d, 'whole', n_whole,
              'P(>=v|stops)=%.2g' % tail_ge(d, p, v), 'P(<=v|whole)=%.2g' % tail_le(n_whole, p, v), 'P(>=v|whole)=%.2g' % tail_ge(n_whole,p,v))
# B00016 defender
for p in (0.10, num/den):
    print('B00016 def volley 8 in 40: P(>=8|whole) p=%.3f: %.3g' % (p, tail_ge(40, p, 8)))
# Ambusher on B00009 attacker: Lancers life 12-13
for p in (0.2,):
    print('B00009 att Ambusher 13: P(>=13 | n=13) = %.2g ; P(<=13|n=68) = %.2g; P(>=13|n=68)=%.2g' % (tail_ge(13,p,13), tail_le(68,p,13), tail_ge(68,p,13)))
