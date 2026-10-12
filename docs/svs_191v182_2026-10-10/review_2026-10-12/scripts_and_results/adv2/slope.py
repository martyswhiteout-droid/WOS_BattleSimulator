import math
# Table 4 of the prod report (real margin, engine as is, engine def_k 1.0), distinct battles (B00013, B00017 dropped)
T = {
'B00002':(2.30,0.54,1.24),'B00003':(4.41,1.35,3.00),'B00004':(2.80,0.38,0.84),'B00005':(4.43,1.31,2.90),'B00006':(1.91,0.60,1.26),
'B00007':(3.48,1.33,2.84),'B00008':(1.18,0.40,0.84),'B00009':(0.91,0.67,1.34),'B00010':(6.78,2.58,5.33),'B00011':(2.04,0.56,1.23),
'B00012':(3.88,1.86,4.07),'B00014':(0.73,0.74,1.51),'B00015':(6.84,0.95,1.93),'B00016':(0.29,0.68,1.47),'B00018':(6.98,2.00,4.17),
'B00019':(5.16,1.03,2.19),'B00020':(2.57,0.44,0.97),'B00021':(2.53,0.66,1.47),'B00022':(0.43,0.69,1.39),'B00023':(0.42,0.98,1.95),
'B00024':(0.49,0.56,1.12),'B00025':(0.42,0.59,1.30),'B00026':(0.45,0.50,1.07)}
def ols(x,y):
    n=len(x); mx=sum(x)/n; my=sum(y)/n
    sxx=sum((a-mx)**2 for a in x); sxy=sum((a-mx)*(b-my) for a,b in zip(x,y)); syy=sum((b-my)**2 for b in y)
    return sxy/sxx, sxy/math.sqrt(sxx*syy)
x=[math.log(v[0]) for v in T.values()]; y=[math.log(v[1]) for v in T.values()]
b,r = ols(x,y); print('slope as is %.3f r=%.2f n=%d' % (b,r,len(x)))
# within-group slopes
g=[k for k,v in T.items() if v[0]>1]; rw=[k for k,v in T.items() if v[0]<1]
for name,grp in (('garrison wins',g),('rally wins',rw)):
    xx=[math.log(T[k][0]) for k in grp]; yy=[math.log(T[k][1]) for k in grp]
    b,r=ols(xx,yy); print(name, 'n',len(grp),'slope %.3f r=%.2f' % (b,r))
# reverse regression (real on engine) to show attenuation sensitivity
b2, r2 = ols(y, x); print('reverse slope (real on engine) %.3f -> implied engine-on-real if noise in real: 1/rev = %.3f' % (b2, 1/b2))
