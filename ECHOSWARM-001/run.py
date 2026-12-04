#!/usr/bin/env python3
"""ECHOSWARM-001, synthetic development pilot. Standard library only."""
import csv, random, time, itertools, statistics, collections, pathlib
from dataclasses import dataclass, asdict
OUT=pathlib.Path(__file__).resolve().parent
SEED=20261203; BEES=4; SIZES=(10,14,18,22); REPS=6; NODE_CAP=20000
@dataclass
class Cost:
    scans:int=0; nodes:int=0; prep:int=0; row_xors:int=0; row_checks:int=0; messages:int=0; payload:int=0; rounds:int=0
    def work(self,n): return self.scans+self.nodes+self.prep+(n+1)*(self.row_xors+self.row_checks)+self.payload

def parity_clauses(s,rhs):
    return [tuple(-v if (mask>>j)&1 else v for j,v in enumerate(s)) for mask in range(8) if mask.bit_count()%2 != rhs]
def gen_instance(family,n,seed):
    rng=random.Random(seed); witness=rng.getrandbits(n)
    triples=list(itertools.combinations(range(1,n+1),3)); rng.shuffle(triples)
    if family in ('xor_sat','xor_unsat'):
        supports=triples[:n+5]; rows=[sum(1<<(v-1) for v in s) for s in supports]; rhs=[(r&witness).bit_count()%2 for r in rows]
        if family=='xor_unsat':
            basis={}; dep=[]
            for i,r in enumerate(rows):
                while r and r.bit_length() in basis: r ^= basis[r.bit_length()]
                if r: basis[r.bit_length()]=r
                else: dep.append(i)
            rhs[rng.choice(dep)]^=1
        clauses=[c for s,b in zip(supports,rhs) for c in parity_clauses(s,b)]
    elif family=='mixed':
        supports=triples[:n//2]
        clauses=[c for s in supports for c in parity_clauses(s,(sum(1<<(v-1) for v in s)&witness).bit_count()%2)]
        for _ in range(3*n):
            s=rng.sample(range(1,n+1),3); clauses.append(tuple(v if rng.getrandbits(1) else -v for v in s))
    else:
        clauses=[tuple(v if rng.getrandbits(1) else -v for v in rng.sample(range(1,n+1),3)) for _ in range(round(4.25*n))]
    rng.shuffle(clauses); return tuple(tuple(sorted(c,key=abs)) for c in clauses)

# Independent exhaustive assignment evaluator: bit i corresponds to assignment i.
REF_MASKS={}
def truth_masks(n):
    if n not in REF_MASKS:
        N=1<<n; B=N//8; allmask=(1<<N)-1; masks=[]
        for j in range(n):
            if j<3: raw=bytes([0xaa,0xcc,0xf0][j:j+1])*B
            else:
                k=1<<(j-3); raw=(b'\x00'*k+b'\xff'*k)*(B//(2*k))
            masks.append(int.from_bytes(raw,'little'))
        REF_MASKS[n]=(allmask,masks)
    return REF_MASKS[n]
def reference(n,cnf):
    allmask,masks=truth_masks(n); result=allmask
    for c in cnf:
        m=0
        for l in c: m |= masks[l-1] if l>0 else allmask^masks[-l-1]
        result &= m
        if not result: return False
    return bool(result)
def valid(cnf,a,cost):
    for c in cnf:
        ok=False
        for l in c:
            cost.scans+=1
            if a[abs(l)]==(1 if l>0 else -1): ok=True; break
        if not ok: return False
    return True

class Nogoods:
    def __init__(self,shared,cost): self.clauses=[]; self.seen=set(); self.shared=shared; self.cost=cost
    def add(self,decisions):
        c=tuple(sorted((-l for l in decisions),key=abs))
        if not c or len(c)>5 or c in self.seen or len(self.clauses)>=256: return
        self.seen.add(c); self.clauses.append(c)
        if self.shared: self.cost.messages+=BEES-1; self.cost.payload+=(BEES-1)*len(c)
def search(n,cnf,seed,cost,store):
    rng=random.Random(seed); order=list(range(1,n+1)); rng.shuffle(order); counts=collections.Counter()
    for c in cnf:
        for l in c: counts[abs(l)]+=1; cost.scans+=1
    order.sort(key=lambda v:-counts[v]); phases={v:rng.choice((-1,1)) for v in order}; stack=[([0]*(n+1),())]
    while stack:
        a,decisions=stack.pop(); cost.nodes+=1; conflict=False
        while True:
            change=False
            for c in itertools.chain(cnf,store.clauses):
                unit=0; k=0; sat=False
                for l in c:
                    cost.scans+=1; av=a[abs(l)]
                    if av==(1 if l>0 else -1): sat=True; break
                    if av==0: unit=l; k+=1
                if sat: continue
                if not k: conflict=True; break
                if k==1: a[abs(unit)]=1 if unit>0 else -1; change=True
            if conflict or not change: break
        if conflict: store.add(decisions)
        else:
            v=next((v for v in order if not a[v]),None)
            if v is None: return ('SAT',a)
            for sign in (-phases[v],phases[v]):
                b=a.copy(); b[v]=sign; stack.append((b,decisions+(sign*v,)))
        yield None
    return ('UNSAT',None)
def portfolio(n,cnf,seed,cost,workers,shared):
    common=Nogoods(shared,cost) if shared else None
    gs=[search(n,cnf,seed+104729*i,cost,common if shared else Nogoods(False,cost)) for i in range(workers)]
    while cost.nodes<NODE_CAP:
        cost.rounds+=1
        for g in gs:
            try: next(g)
            except StopIteration as e: return e.value
            if cost.nodes>=NODE_CAP: break
    return ('CAP',None)

def reconstruct(n,cnf,cost,distributed):
    # Four disjoint views of the CNF; send forbidden-pattern summaries, then merge.
    grouped={}; shards=BEES if distributed else 1
    for i in range(shards):
        local={}
        for c in cnf[i::shards]:
            cost.prep+=1
            if len(c)!=3 or len(set(map(abs,c)))!=3: continue
            s=tuple(map(abs,c)); mask=sum((l<0)<<j for j,l in enumerate(c)); cost.prep+=3
            local[s]=local.get(s,0)|(1<<mask)
        for s,mask in local.items():
            cost.prep+=1
            if distributed: cost.messages+=1; cost.payload+=4
            grouped[s]=grouped.get(s,0)|mask
    even=sum(1<<m for m in range(8) if m.bit_count()%2==0); odd=255^even; rows=[]
    for s,mask in sorted(grouped.items()):
        cost.prep+=1
        if mask&even==even: rows.append((sum(1<<(v-1) for v in s),1))
        if mask&odd==odd: rows.append((sum(1<<(v-1) for v in s),0))
    # Incremental GF(2) row basis, then reduced echelon form and implied units.
    basis={}
    for r,b in rows:
        while r:
            p=r.bit_length()-1
            if p not in basis: basis[p]=(r,b); break
            q,d=basis[p]; r^=q; b^=d; cost.row_xors+=1
        if not r and b: return ('UNSAT',None,len(rows),len(basis),0)
    for p in sorted(basis):
        r,b=basis[p]
        for q in sorted(basis):
            if q>p:
                cost.row_checks+=1
                if basis[q][0]&(1<<p):
                    u,d=basis[q]; basis[q]=(u^r,d^b); cost.row_xors+=1
    x=0; units=[]
    for p,(r,b) in sorted(basis.items()):
        cost.row_checks+=1
        if b^((r&x).bit_count()%2): x|=1<<p
        if r.bit_count()==1: units.append((p+1 if b else -p-1,))
    candidate=[0]+[1 if x&(1<<j) else -1 for j in range(n)]
    if rows and valid(cnf,candidate,cost): return ('SAT',candidate,len(rows),len(basis),len(units))
    if distributed and units: cost.messages+=BEES*len(units); cost.payload+=BEES*len(units)
    return ('FALLBACK',units,len(rows),len(basis),len(units))

def run_arm(arm,n,cnf,seed,baseline):
    start=time.perf_counter_ns(); cost=Cost(); rows=rank=units=0; acquisition_ms=0.0
    if arm=='A': result,a=portfolio(n,cnf,seed,cost,1,False)
    elif arm=='B': result,a=portfolio(n,cnf,seed,cost,BEES,False)
    elif arm=='C': result,a=portfolio(n,cnf,seed,cost,BEES,True)
    elif arm in ('D','F'):
        result,a,rows,rank,units=reconstruct(n,cnf,cost,arm=='D')
        if result=='FALLBACK': result,a=portfolio(n,cnf+tuple(a),seed,cost,BEES,True)
    elif arm=='E':
        # Full witness acquired by A, then supplied to verifier. Account A's cost in full.
        # For UNSAT there is no witness, so acquisition search supplies the answer.
        result,a,basecost,acquisition_ms=baseline; cost=Cost(**asdict(basecost))
        if result=='SAT': cost.messages+=1; cost.payload+=n
    if result=='SAT': assert valid(cnf,a,cost)
    elapsed=(time.perf_counter_ns()-start)/1e6+acquisition_ms
    return result,a,cost,elapsed,rows,rank,units

def main():
    results=[]; start=time.perf_counter(); families=('xor_sat','xor_unsat','mixed','random3sat')
    for fi,family in enumerate(families):
        for n in SIZES:
            for rep in range(REPS):
                seed=SEED+fi*100000+n*100+rep; cnf=gen_instance(family,n,seed); expected=reference(n,cnf); base=None
                for arm in 'ABCDFE':
                    r,a,c,t,rows,rank,units=run_arm(arm,n,cnf,seed,base)
                    if arm=='A': base=(r,a,c,t)
                    if r!='CAP': assert (r=='SAT')==expected,(family,n,rep,arm,r,expected)
                    results.append(dict(family=family,n=n,rep=rep,seed=seed,clauses=len(cnf),expected='SAT' if expected else 'UNSAT',arm=arm,result=r,elapsed_ms=round(t,6),rows=rows,rank=rank,units=units,**asdict(c),work_proxy=c.work(n)))
            print(f'{family} n={n} complete',flush=True)
    with open(OUT/'results.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
    summary=[]
    for family in families:
        for arm in 'ABCDFE':
            rs=[r for r in results if r['family']==family and r['arm']==arm]
            summary.append(dict(family=family,arm=arm,solved=sum(r['result']!='CAP' for r in rs),total=len(rs),median_scans=statistics.median(r['scans'] for r in rs),median_nodes=statistics.median(r['nodes'] for r in rs),median_proxy=statistics.median(r['work_proxy'] for r in rs),total_proxy=sum(r['work_proxy'] for r in rs),median_ms=round(statistics.median(r['elapsed_ms'] for r in rs),3),sum_messages=sum(r['messages'] for r in rs),sum_payload=sum(r['payload'] for r in rs)))
    with open(OUT/'summary.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0])); w.writeheader(); w.writerows(summary)
    print('Completed',len(results),'arm evaluations in',round(time.perf_counter()-start,3),'seconds')
if __name__=='__main__': main()
