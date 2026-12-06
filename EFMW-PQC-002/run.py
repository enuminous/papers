#!/usr/bin/env python3
"""EFMW-PQC-002: standard-library-only synthetic evidence assurance model."""
from collections import Counter, defaultdict, deque
from itertools import product, combinations
from pathlib import Path
import random, csv, json, time, hashlib

OUT = Path(__file__).resolve().parent
SEED = 20261206
N = 1000
T = 5
SCENARIOS = ('clean','revocation_recovery','one_hidden_omission','one_false_status','one_source_outage','stale_replay','conflict_and_outage','two_correlated_omissions','common_blind_spot','coverage_gap')
ARMS = ('A_primary_no_epoch','B_primary_current','C_efmw_quorum','D_conventional_quorum','E_unanimous')
# Status: allow/hold/deny, with contradiction taking precedence over hold.
ALLOW, HOLD, DENY = 'VERIFIED', 'UNRESOLVED', 'CONTRADICTED'

def closure(g, root=0):
    seen=set(); todo=[root]
    while todo:
        v=todo.pop()
        if v in seen: continue
        seen.add(v); todo.extend(g[v])
    return seen

def primary_local(recs, epoch, check_epoch):
    r = recs[0]
    return None if r is None or (check_epoch and r[0]!=epoch) else r[1:]

def quorum_c(recs, epoch):
    fresh=[r[1:] for r in recs if r is not None and r[0]==epoch]
    counts=Counter(fresh)
    result=next((p for p,n in counts.items() if n>=2),None)
    return result

def quorum_d(recs, epoch):
    for i,j in ((0,1),(0,2),(1,2)):
        x,y=recs[i],recs[j]
        if x is not None and y is not None and x[0]==epoch and x==y:
            return (x[1],x[2])
    return None

def unanimous(recs, epoch):
    x,y,z=recs
    return x[1:] if x is not None and x[0]==epoch and x==y==z else None

def forward(records, epoch, local, diagnostics=False):
    seen=set(); stack=[0]; unresolved=0; invalid=0; disagreements=0
    while stack:
        v=stack.pop()
        if v in seen: continue
        seen.add(v)
        recs=records[v]
        if diagnostics:
            fresh={r[1:] for r in recs if r is not None and r[0]==epoch}
            disagreements+=int(len(fresh)>1)
        payload=local(recs,epoch)
        if payload is None:
            unresolved+=1; continue
        deps, valid=payload
        invalid+=int(not valid); stack.extend(deps)
    return (DENY if invalid else HOLD if unresolved else ALLOW), disagreements

def a(records,epoch): return forward(records,epoch,lambda r,e:primary_local(r,e,False))
def b(records,epoch): return forward(records,epoch,lambda r,e:primary_local(r,e,True))
def c(records,epoch): return forward(records,epoch,quorum_c,True)
def e(records,epoch): return forward(records,epoch,unanimous)

def d(records,epoch):
    rev=[[] for _ in records]; contradictions=set(); unresolved=set()
    for v,recs in enumerate(records):
        p=quorum_d(recs,epoch)
        if p is None:
            unresolved.add(v); continue
        deps,valid=p
        if not valid: contradictions.add(v)
        for w in deps: rev[w].append(v)
    def ancestors(seeds):
        seen=set(seeds); work=deque(seeds)
        while work:
            for p in rev[work.popleft()]:
                if p not in seen: seen.add(p); work.append(p)
        return seen
    bad=ancestors(contradictions); unknown=ancestors(unresolved)
    return (DENY if 0 in bad else HOLD if 0 in unknown else ALLOW),0

FUNCTIONS=(a,b,c,d,e)

def generate(rng,scenario):
    n=rng.randint(12,28); g=[set() for _ in range(n)]
    for v in range(1,n):
        g[rng.randrange(v)].add(v)
        if v>1 and rng.random()<.25: g[rng.randrange(v)].add(v)
    graph=tuple(tuple(sorted(x)) for x in g)
    assert len(closure(graph))==n
    target=rng.randrange(1,n)
    active=rng.random()<.7 and scenario!='clean'
    return graph,target,active

def epoch_at(t): return 0 if t==0 else 2 if t==4 else 1

def truthful(graph,target,active,t):
    return tuple((epoch_at(t),deps,not(active and 1<=t<=3 and v==target)) for v,deps in enumerate(graph))

def observe(case,scenario,t):
    graph,target,active=case; exact=truthful(*case,t)
    r=[list(exact) for _ in range(3)]
    def omit(i):
        r[i]=[(ep,tuple(w for w in deps if w!=target),valid) for ep,deps,valid in r[i]]
    if 1<=t<=3:
        if scenario=='one_hidden_omission': omit(0)
        elif scenario=='one_false_status':
            ep,deps,valid=r[0][target]; r[0][target]=(ep,deps,not valid)
        elif scenario=='one_source_outage': r[0]=[None]*len(graph)
        elif scenario=='stale_replay':
            if t in (1,2): r[0]=list(truthful(*case,0))
            if t==1: r[1]=list(truthful(*case,0))
        elif scenario=='conflict_and_outage': omit(0); r[1]=[None]*len(graph)
        elif scenario=='two_correlated_omissions': omit(0); omit(1)
        elif scenario=='common_blind_spot': omit(0); omit(1); omit(2)
        elif scenario=='coverage_gap': r[0][target]=None; r[1][target]=None
    if t==4 and scenario=='stale_replay': r[0]=list(truthful(*case,3))
    records=tuple(tuple(x) for x in zip(*r)); true_reached=closure(graph)
    eligible=all(exact[v][2] for v in true_reached)
    two_truth=all(sum(x==exact[v] for x in records[v])>=2 for v in true_reached)
    return records,eligible,two_truth

def stats0():
    return Counter(dict(decisions=0,eligible=0,ineligible=0,false_authorized=0,false_rejected=0,eligible_hold=0,eligible_deny=0,ineligible_hold=0,ineligible_deny=0,allow=0,hold=0,deny=0,eval_ns=0,recovery_eligible=0,recovery_allow=0,bound_decisions=0,bound_errors=0,disagreement_decisions=0))

def ratio(x,y): return x/y if y else None

def summarize(x):
    return dict(x,false_authorization_rate=ratio(x['false_authorized'],x['ineligible']),false_rejection_rate=ratio(x['false_rejected'],x['eligible']),recovery_allow_rate=ratio(x['recovery_allow'],x['recovery_eligible']),mean_eval_us=ratio(x['eval_ns'],x['decisions']*1000))

def finite_checks():
    # 8 payloads; all fresh payloads + absent + a stale truth record.
    payloads=tuple((tuple(v for v in (1,2) if mask>>(v-1)&1),valid) for mask in range(4) for valid in (False,True))
    local=Counter(states=0,matching_truth_bound_states=0,truth_bound_errors=0,local_cd_mismatches=0)
    for truth in payloads:
        exact=(1,*truth); variants=[None,(0,*truth)]+[(1,*p) for p in payloads]
        for recs in product(variants,repeat=3):
            p=quorum_c(recs,1); q=quorum_d(recs,1)
            local['states']+=1; local['local_cd_mismatches']+=int(p!=q)
            if recs.count(exact)>=2:
                local['matching_truth_bound_states']+=1; local['truth_bound_errors']+=int(p!=truth)
    edges=list(combinations(range(4),2)); graph_counts=Counter(states=0,oracle_errors=0,cd_mismatches=0)
    for mask in range(1<<len(edges)):
        g=tuple(tuple(w for i,(v,w) in enumerate(edges) if v==u and mask>>i&1) for u in range(4))
        reached=closure(g)
        for bits in range(16):
            exact=tuple((1,g[v],bool(bits>>v&1)) for v in range(4))
            eligible=all(exact[v][2] for v in reached)
            # 4 options independently at each vertex: no faulty source or source 0/1/2.
            # Different vertices exercise wrong payload, missing record, and stale record.
            for faults in product(range(4),repeat=4):
                rows=[]
                for v,f in enumerate(faults):
                    rr=[exact[v]]*3
                    if f:
                        kind=(v+f)%3
                        rr[f-1]=None if kind==0 else (0,*exact[v][1:]) if kind==1 else (1,tuple(w for w in range(v+1,4) if w not in g[v]),not exact[v][2])
                    rows.append(tuple(rr))
                cr=c(rows,1)[0]; dr=d(rows,1)[0]
                graph_counts['states']+=1; graph_counts['oracle_errors']+=int((cr==ALLOW)!=eligible); graph_counts['cd_mismatches']+=int(cr!=dr)
    # Same records in two possible worlds: two sources omit dependency in world B,
    # while all three agree with their observations in A; hidden vertex is not reachable in A.
    records=(((1,(),True),)*3,((1,(),True),)*3)
    observed_decisions={arm:fun(records,1)[0] for arm,fun in zip(ARMS,FUNCTIONS)}
    # Explicitly two false sources reporting the root as a leaf; third reports the edge.
    two_fault=(((1,(),True),(1,(),True),(1,(1,),True)),((1,(),False),)*3)
    counterexample=dict(identical_observation_worlds={'A_actual_graph':[[],[]],'B_actual_graph':[[1],[]],'B_actual_target_invalid':True,'shared_observed_decisions':observed_decisions},two_matching_false_reporters={'actual_graph':[[1],[]],'target_invalid':True,'decisions':{arm:fun(two_fault,1)[0] for arm,fun in zip(ARMS,FUNCTIONS)}})
    return {'local':dict(local),'graphs':dict(graph_counts),'counterexamples':counterexample}

def main():
    rng=random.Random(SEED); counters=defaultdict(stats0); paired=defaultdict(Counter); per=[]
    for scenario in SCENARIOS:
        for case_id in range(N):
            case=generate(rng,scenario)
            for t in range(T):
                records,eligible,bound=observe(case,scenario,t); epoch=epoch_at(t)
                outcomes=[None]*len(ARMS); disagree=0
                for i in ((case_id+t+j)%len(ARMS) for j in range(len(ARMS))):
                    start=time.perf_counter_ns(); status,ds=FUNCTIONS[i](records,epoch); elapsed=time.perf_counter_ns()-start
                    outcomes[i]=status
                    if i==2: disagree=ds
                    for group in (scenario,'ALL'):
                        x=counters[group,ARMS[i]]
                        x['decisions']+=1; x['eligible' if eligible else 'ineligible']+=1; x['eval_ns']+=elapsed
                        x[{ALLOW:'allow',HOLD:'hold',DENY:'deny'}[status]]+=1
                        if eligible and status!=ALLOW:
                            x['false_rejected']+=1; x['eligible_hold' if status==HOLD else 'eligible_deny']+=1
                        if not eligible:
                            if status==ALLOW: x['false_authorized']+=1
                            else: x['ineligible_hold' if status==HOLD else 'ineligible_deny']+=1
                        if t==4 and eligible and case[2]: x['recovery_eligible']+=1; x['recovery_allow']+=int(status==ALLOW)
                        if bound: x['bound_decisions']+=1; x['bound_errors']+=int((status==ALLOW)!=eligible)
                        x['disagreement_decisions']+=int(ds>0)
                for group in (scenario,'ALL'):
                    p=paired[group]
                    p['decisions']+=1; p['cd_dispositions_differ']+=int(outcomes[2]!=outcomes[3]); p['two_truth_bound']+=int(bound)
                    p['c_bound_errors']+=int(bound and ((outcomes[2]==ALLOW)!=eligible))
                    p['c_vs_b_unsafe_prevented']+=int(not eligible and outcomes[1]==ALLOW and outcomes[2]!=ALLOW)
                    p['c_vs_b_unsafe_added']+=int(not eligible and outcomes[1]!=ALLOW and outcomes[2]==ALLOW)
                    p['c_vs_b_eligible_rescued']+=int(eligible and outcomes[1]!=ALLOW and outcomes[2]==ALLOW)
                    p['c_vs_b_eligible_withheld']+=int(eligible and outcomes[1]==ALLOW and outcomes[2]!=ALLOW)
                    p['c_disagreement_allow']+=int(disagree>0 and outcomes[2]==ALLOW)
                    p['c_disagreement_unsafe_allow']+=int(disagree>0 and outcomes[2]==ALLOW and not eligible)
                per.append(dict(scenario=scenario,system=case_id,checkpoint=t,eligible=int(eligible),two_truth_bound=int(bound),candidate_disagree_nodes=disagree,**dict(zip(ARMS,outcomes))))
    rows=[dict(scenario=s,arm=a,**summarize(counters[s,a])) for s in (*SCENARIOS,'ALL') for a in ARMS]
    finite=finite_checks()
    with (OUT/'results.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with (OUT/'per_decision.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(per[0])); w.writeheader(); w.writerows(per)
    result=dict(seed=SEED,systems=N*len(SCENARIOS),checkpoints=T,arms=list(ARMS),rows=rows,paired={k:dict(v) for k,v in paired.items()},finite=finite)
    (OUT/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(overall=[r for r in rows if r['scenario']=='ALL'],paired=result['paired']['ALL'],finite=finite),indent=2))

if __name__=='__main__': main()
