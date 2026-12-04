import os
f,*_=os.listdir(i:=os.getenv('MAKEFUN_INPUT_DIR','/input'))
t,v=eval(next(open(i+'/'+f))).values()
t,y=zip(*[p for p in zip(t,v)if p[1]>sorted(v)[len(v)//2]/2])
k=len(y)//4
b,c,d=[sum(y[p*k:][:k])for p in(1,2,3)]
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%('insufficient_data no_change spike_recovery sustained_rise step_stable'.split()[i:=(1+3*(d>1.2*b)-(d>1.3*c)+(c>1.4*d))*(k>7)],(t[sum(p*k<1.2*b for p in y)-1],'null')[i<2]))