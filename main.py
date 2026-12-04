import os
i,o=[os.getenv(f'MAKEFUN_{s}_DIR','/'+s.lower())+'/'for s in('INPUT','OUTPUT')];f=os.listdir(i)[0]
t,v=eval(open(i+f).read()).values()
m=sorted(v)[len(v)//2]/2;t,v=zip(*[q for q in zip(t,v)if q[1]>m])
k=len(v)//4;b,c,d=[sum(v[j:k+j])for j in(k,2*k,3*k)]
x=(1+3*(d>1.2*b)-(d>1.3*c)+(c>1.4*d))*(k>7)
a=t[sum(y<1.2*b/k for y in v)]if x>1 else'null'
open(o+f[:-3]+'.out','w').write(f'{{"label":"{"insufficient_data no_change spike_recovery sustained_rise step_stable".split()[x]}","onset_time":{a}}}')