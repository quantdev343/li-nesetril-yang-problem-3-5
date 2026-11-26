import sys
from fractions import Fraction
# usage: python analyze_strong.py ../data/struct_out_strong.txt ../data/struct_names.txt
names=[l.strip() for l in open(sys.argv[2] if len(sys.argv)>2 else 'struct_names.txt')]
best={}; f36=[]; N=0
for line in open(sys.argv[1]):
    p=line.split()
    if len(p)<4: continue
    gid,k=int(p[0]),int(p[1]); r=dict(kv.split('=') for kv in p[2:]); N+=1
    a,b=int(r['col']),int(r['colp']); q=Fraction(a,b)
    assert a<=int(r['ucol'])
    if q>best.get(k,(0,))[0]: best[k]=(q,[names[gid]],a,b)
    elif q==best[k][0]: best[k][1].append(names[gid])
    if (a+1)//2 not in set(map(int,r['colpset'].split(','))): f36.append((names[gid],k,a,r['colpset']))
print('lines',N)
for k in sorted(best): q,l,a,b=best[k]; print(k,q,a,b,len(l),l[:8])
print('3.6 col failures',f36)
