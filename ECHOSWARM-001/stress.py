#!/usr/bin/env python3
"""Adversarial representation control: equivalent clause splitting with one fresh variable."""
from run import *

def main():
    results=[]
    for fi,family in enumerate(('xor_sat','xor_unsat')):
        for n in SIZES:
            for rep in range(REPS):
                seed=SEED+fi*100000+n*100+rep
                original=gen_instance(family,n,seed)
                # (C OR y) AND (C OR NOT y) is equivalent to C for either y.
                masked=tuple(c+(sign*(n+1),) for c in original for sign in (-1,1))
                expected=reference(n,original)
                assert expected==reference(n+1,masked)
                for arm in ('A','C','D','F'):
                    r,a,c,t,rows,rank,units=run_arm(arm,n+1,masked,seed,None)
                    if r!='CAP': assert (r=='SAT')==expected
                    results.append(dict(family=family,original_n=n,n=n+1,rep=rep,seed=seed,arm=arm,expected='SAT' if expected else 'UNSAT',result=r,rows=rows,rank=rank,units=units,elapsed_ms=round(t,6),**asdict(c),work_proxy=c.work(n+1)))
    with open(OUT/'masked_results.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
    print('Evaluations',len(results),'caps',sum(r['result']=='CAP' for r in results))
    for fam in ('xor_sat','xor_unsat'):
        for arm in ('A','C','D','F'):
            rs=[r for r in results if r['family']==fam and r['arm']==arm]
            print(fam,arm,'solved',sum(r['result']!='CAP' for r in rs),'no search',sum(r['nodes']==0 for r in rs),'total_proxy',sum(r['work_proxy'] for r in rs),'median_nodes',statistics.median(r['nodes'] for r in rs),'rows',sum(r['rows'] for r in rs))
if __name__=='__main__': main()
