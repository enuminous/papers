from pathlib import Path
from itertools import product
from math import gcd,isqrt,ceil,log2
from collections import Counter,deque
import csv,json,numpy as np
P=Path(__file__).resolve().parent;S={}
def write(name,rows):
 with (P/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def order(a,m):
 if gcd(a,m)!=1:return None
 x=a%m;k=1
 while x!=1:x=x*a%m;k+=1
 return k
# A: exhaustive products of all nonzero nonunits in each tested prime-square ring
rows=[]
for p in (2,3,5,7,11,13,17,19):
 m=p*p; N=[a for a in range(1,m) if gcd(a,m)!=1]
 assert N==list(range(p,m,p))
 assert all(a*b%m==0 for a,b in product(N,repeat=2))
 assert all(len({a*x%m for x in range(m)})==p for a in N)
 rows.append(dict(base=m+1,modulus=m,prime=p,nonzero_nonunits=len(N),pairs_checked=len(N)**2,first_image=p,second_image=1))
write('A_nilpotence.csv',rows);S['A']=dict(primes=len(rows),products=sum(r['pairs_checked'] for r in rows))
# B: all nonzero field multipliers; BFS reachability
p=887;assert prime(p) and prime(443)
orders=[dict(multiplier=a,order=order(a,p),quadratic_residue=int(pow(a,443,p)==1)) for a in range(1,p)]
write('B_orders.csv',orders);counts=dict(sorted(Counter(r['order'] for r in orders).items()))
Q={x*x%p for x in range(1,p)};N=set(range(1,p))-Q
assert len(Q)==len(N)==443 and all(order(a,p)==443 for a in (3,6,9)) and order(5,p)==886
def orbit(start,ops):
 seen={start};q=deque([start])
 while q:
  x=q.popleft()
  for op in ops:
   y=op(x)
   if y not in seen:seen.add(y);q.append(y)
 return seen
M=[lambda x,a=a:a*x%p for a in (3,6,9)]
rows=[]
for name,ops in [('3,6,9',M),('3,6,9,5',M+[lambda x:5*x%p]),('3,6,9,+1',M+[lambda x:(x+1)%p])]:
 for start in (0,1,5):rows.append(dict(operations=name,start=start,reachable=len(orbit(start,ops))))
write('B_reachability.csv',rows);S['B']=dict(orders=counts,translation_Q_to_N=sum((x+1)%p in N for x in Q),reachability=rows)
# C: retain fiber index, minimum cardinality equals largest fiber
rows=[]
for m,a in [(4,2),(9,3),(9,6),(9,0),(25,5),(49,7),(64,4),(887,3),(887,0)]:
 fibers={}
 for x in range(m):fibers.setdefault(a*x%m,[]).append(x)
 k=max(map(len,fibers.values()));assert k==gcd(a,m)
 enc={(y,i):x for y,ls in fibers.items() for i,x in enumerate(ls)}
 assert len(enc)==m and set(enc.values())==set(range(m))
 rows.append(dict(modulus=m,multiplier=a,image=len(fibers),minimum_memory_labels=k,fixed_binary_bits=ceil(log2(k)),recovered=len(enc)))
write('C_memory.csv',rows);S['C']=rows
# D: 64 states; digital roots on positive codes x+1 (never zero)
xs=np.arange(64,dtype=int)
obs={'binary_root':lambda x:np.zeros_like(x)+1,'decimal_root':lambda x:1+x%9,'base888_root':lambda x:x+1,'one_bit':lambda x:x%2,'balanced_9_bins':lambda x:9*x//64,'full_6_bit':lambda x:x}
flows={'identity':lambda x:x,'rotate_6':lambda x:((x<<1)&63)|(x>>5),'affine_perm':lambda x:(5*x+1)%64,'right_shift':lambda x:x>>1,'reset':lambda x:np.zeros_like(x)}
rows=[];traces={}
for fn,F in flows.items():
 for hn,H in obs.items():
  x=xs.copy();hist=[]
  for L in range(1,19):
   hist.append(H(x));x=F(x);h=np.stack(hist,axis=1);_,sizes=np.unique(h,axis=0,return_counts=True)
   rows.append(dict(flow=fn,observer=hn,history=L,classes=len(sizes),max_fiber=int(sizes.max()),unique_states=int(np.sum(sizes==1))))
   traces[fn,hn,L]=h
write('D_observability.csv',rows)
S['D']={fn:{hn:dict(snapshot=next(r['classes'] for r in rows if r['flow']==fn and r['observer']==hn and r['history']==1),history18=next(r['classes'] for r in rows if r['flow']==fn and r['observer']==hn and r['history']==18),first_complete=next((r['history'] for r in rows if r['flow']==fn and r['observer']==hn and r['classes']==64),None)) for hn in obs} for fn in flows}
# E: congruence-compatible transitions. Moduli divide common state space 9*887
N0=9*887;states=np.arange(N0,dtype=np.int64);rows=[]
for m in (1,9,887,N0):
 for a,c in ((1,1),(3,1),(5,7)):
  x=states.copy();hist=[]
  for L in range(1,9):
   hist.append(x%m);x=(a*x+c)%N0;_,size=np.unique(np.stack(hist,1),axis=0,return_counts=True)
   assert len(size)==m and size.max()==N0//m
   rows.append(dict(modulus=m,a=a,c=c,history=L,classes=len(size),max_fiber=int(size.max())))
write('E_compatible.csv',rows);assert len({(int(x%9),int(x%887)) for x in states})==N0
S['E']=dict(states=N0,checks=len(rows),single_mod_9=9,single_mod_887=887,joint_classes=N0)
# F: exact minimum Hamming distances over all distinct state-pair histories
rows=[]
for fn,hn in [('rotate_6','one_bit'),('rotate_6','decimal_root'),('rotate_6','balanced_9_bins'),('rotate_6','base888_root'),('affine_perm','decimal_root'),('identity','decimal_root'),('right_shift','one_bit')]:
 for L in range(1,19):
  h=traces[fn,hn,L];d=np.count_nonzero(h[:,None,:]!=h[None,:,:],axis=2);np.fill_diagonal(d,L+1);dm=int(d.min())
  rows.append(dict(flow=fn,observer=hn,history=L,min_distance=dm,correctable_adversarial_symbol_errors=(dm-1)//2 if dm else -1,nominal_bits=L*log2({'one_bit':2,'decimal_root':9,'balanced_9_bins':9,'base888_root':888}[hn])))
write('F_distance.csv',rows);S['F']={f'{r["flow"]}/{r["observer"]}/{r["history"]}':r['min_distance'] for r in rows if r['history'] in (1,3,6,12,18)}
(P/'discrete_summary.json').write_text(json.dumps(S,indent=2)+'\n');print(json.dumps(S,indent=2))
