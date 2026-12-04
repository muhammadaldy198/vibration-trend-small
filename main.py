import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(I)[0];t,v=eval(open(I+'/'+f).read()).values();p=[z for z in zip(t,v)if z[1]>sorted(v)[len(v)//2]/2];t,v=zip(*p);n=len(v);l,o,k='no_change','null',0
q=v[::n//8 or 1];a,b,c=sum(q[:3])/3,max(q),q[-1]
if n<15 or t[-1]-t[0]<14 or v[-2]>1.3*a and max(v[-6],q[-2])<1.16*a:l='insufficient_data'
elif b>1.35*a and c<min(1.7*a,.85*b):l,k='spike_recovery',b
elif c>1.16*a:l,k=('sustained_rise'if c>1.06*q[-2]else'step_stable'),c
if k:o=next(t[i]for i in range(n//8,n)if v[i]>a*(k/a)**(.15 if l[2]=='s'else .85))
open(O+'/'+f[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%(l,o))
