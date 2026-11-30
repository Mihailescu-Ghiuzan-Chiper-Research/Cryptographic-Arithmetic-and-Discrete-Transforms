from collections import defaultdict
from math import ceil
N=256; q=3329
bank=lambda i:(i&15)^(i>>4)
addr=lambda i:i>>4
assert len({(bank(i),addr(i)) for i in range(N)})==N
S=[1,2,4,8,16,32,64,128]
schedules={}
for s in S:
    groups=defaultdict(list)
    for i in range(N):
        if not i&s:
            j=i^s
            groups[tuple(sorted((bank(i),bank(j))))].append((i,j))
    assert len(groups)==8 and all(len(g)==16 for g in groups.values())
    sched=[tuple(g[t] for _,g in sorted(groups.items())) for t in range(16)]
    assert all(len({bank(x) for p in pairs for x in p})==16 for pairs in sched)
    assert len({x for pairs in sched for p in pairs for x in p})==256
    schedules[s]=sched
    print('stride',s,'batches',len(sched),'mod16 conflicts',sum(i%16==j%16 for b in sched for i,j in b),'xor conflicts',sum(bank(i)==bank(j) for b in sched for i,j in b))
 
def br7(k): return int(f'{k:07b}'[::-1],2)
def butterfly(x,y,s,i,ntt):
    if ntt:
        z=pow(17,br7(128//s+i//(2*s)),q)
        return (x+z*y)%q,(x-z*y)%q
    return x+y,x-y
 
def run(x,ntt,scheduled):
    a=x.copy()
    for s in (S[:0:-1] if ntt else S):
        pairs=[p for b in schedules[s] for p in b] if scheduled else [(i,i+s) for k in range(0,N,2*s) for i in range(k,k+s)]
        for i,j in pairs:
            a[i],a[j]=butterfly(a[i],a[j],s,i,ntt)
    return a
for ntt in [False,True]:
    for i in range(N):
        x=[int(j==i) for j in range(N)]
        assert run(x,ntt,True)==run(x,ntt,False)
    print('NTT' if ntt else 'WHT','256 basis vectors match exactly')
print('WHT and NTT issue cycles, lanes 4,7,8,16 with 8-bank-pair cap:')
for l in [4,7,8,16]: print(l,8*ceil(128/min(l,8)),7*ceil(128/min(l,8)))
print('C: f8',1702/8,'f6',1702/6,'Tprot',1702/236,'Told',1702/342,'slack',8-1702/236)
