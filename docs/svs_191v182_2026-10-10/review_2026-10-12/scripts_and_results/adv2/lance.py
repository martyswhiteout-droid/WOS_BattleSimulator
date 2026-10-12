from load import *
import math
T = {'B00002':14,'B00003':16.5,'B00004':10.5,'B00005':16.5,'B00006':21,'B00007':15,'B00008':16.5,'B00009':68,'B00010':9,
     'B00011':22.5,'B00012':19,'B00014':46,'B00015':12.5,'B00016':40.5,'B00018':10,'B00019':15,'B00020':10.5,'B00021':22,
     'B00022':43,'B00023':61,'B00024':49,'B00025':61,'B00026':70}
def g(bid, side, name):
    v = TC[(bid,side)].get(name)
    return None if v is None else v[0]
# sides with Lancers surviving to the end (visible participants kept >0) -- from procs Table 6: B00005 def 55, B00012 def 46, B00015 def 100, B00016 att 100, B00022 att 19
alive = [('B00005','defender'),('B00012','defender'),('B00015','defender'),('B00016','attacker'),('B00022','attacker')]
cl=amb=den=0
for bid, side in alive:
    c = g(bid, side, 'Crystal Lance'); a = g(bid, side, 'Ambusher')
    print(bid, side[:3], 'CL', c, 'Amb', a, 'turns', T[bid], 'Inc.Field', g(bid, side, 'Incandescent Field'))
    cl += c; amb += a; den += T[bid]
print('alive-to-end: CL rate %.3f (n=%d, turns %.1f), Ambusher rate %.3f' % (cl/den, cl, den, amb/den))
z = (cl - 0.15*den)/math.sqrt(den*0.15*0.85); print('CL vs 0.15 z=%.2f' % z)
# Ursar-dated sides
dated = {('B00002','attacker'):3,('B00003','attacker'):4,('B00004','attacker'):3,('B00005','attacker'):3,('B00006','attacker'):4,('B00007','attacker'):3,('B00008','attacker'):3,('B00011','attacker'):9,('B00015','attacker'):3,('B00016','defender'):9,('B00020','attacker'):4}
obs=0; life=0; whole=0
for (bid, side), s3 in dated.items():
    c = g(bid, side, 'Crystal Lance')
    if c is None: c = 0   # B00004, B00007: no row -> 0 (procs convention)
    obs += c; life += 2*s3+0.5; whole += T[bid]
    st = TC[(bid,side)].get('Crystal Lance', (None,None,None,'NO ROW'))[3]
    print(bid, side[:3], 'UrsarS3', s3, 'CL', c, st)
for p in (0.15, cl/den):
    E1 = life*p; E2 = whole*p
    print('p=%.3f obs %d  stop E %.1f z %.2f | whole E %.1f z %.2f' % (p, obs, E1, (obs-E1)/math.sqrt(E1*(1-p)), E2, (obs-E2)/math.sqrt(E2*(1-p))))
