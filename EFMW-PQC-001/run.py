#!/usr/bin/env python3
"""Reproducible synthetic policy-assurance experiment; Python standard library only."""
import random, time, json, csv, itertools, statistics
from collections import defaultdict, deque
from pathlib import Path

OUT = Path(__file__).resolve().parent
SEED = 20261206
N_PER = 1250
HORIZON = 5
SCENARIOS = ('clean','revocation','cascade','inventory_detected','inventory_silent','stale','conflict','rollback')
ARMS = ('A_static','B_graph','C_efmw','D_equivalent_graph')

def closure(graph, root=0):
    seen, todo = set(), [root]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v); todo.extend(graph[v])
    return seen

def local_bad(s,v):
    graph, deny, required, evidence, counts = s
    return deny[v] or required[v] > evidence[v] or counts[v] != len(graph[v])

def arm_a(s):
    return not s[1][0], 1

def arm_b(s):
    graph, deny, *_ = s
    todo, seen = [0], set()
    while todo:
        v = todo.pop()
        if v in seen: continue
        seen.add(v)
        if deny[v]: return False, len(seen)
        todo.extend(graph[v])
    return True, len(seen)

def arm_c(s):
    graph = s[0]
    seen = set()
    def visit(v):
        if v in seen: return True
        seen.add(v)
        if local_bad(s,v): return False
        return all(visit(w) for w in graph[v])
    return visit(0), len(seen)

def arm_d(s):
    # Independent reverse-edge propagation; no calls to C or local_bad.
    g, deny, req, ev, counts = s
    n = len(g)
    reverse = [[] for _ in g]
    invalid = set()
    for v, deps in enumerate(g):
        for w in deps: reverse[w].append(v)
        if deny[v] or ev[v] < req[v] or len(deps) != counts[v]: invalid.add(v)
    todo = deque(invalid)
    while todo:
        v = todo.popleft()
        for p in reverse[v]:
            if p not in invalid:
                invalid.add(p); todo.append(p)
    return 0 not in invalid, n

FUNCS = (arm_a,arm_b,arm_c,arm_d)

def generate(rng, scenario):
    n = rng.randint(16,40)
    graph = [set() for _ in range(n)]
    for child in range(1,n):
        graph[rng.randrange(child)].add(child)
        if child > 1 and rng.random() < .25:
            graph[rng.randrange(child)].add(child)
    true_g = tuple(tuple(sorted(d)) for d in graph)
    assert len(closure(true_g)) == n
    obs = [set(d) for d in true_g]
    expected = [len(d) for d in true_g]
    bad, stale = set(), set()
    lag = rng.randint(0,2)
    target = 0 if rng.random() < .2 else rng.randrange(1,n)
    if scenario in ('revocation','conflict','rollback'):
        bad.add(target)
    elif scenario == 'cascade':
        bad.update(rng.sample(range(1,n),rng.randint(2,min(n-1,6))))
    elif scenario == 'stale':
        stale.add(target)
    elif scenario.startswith('inventory_'):
        target = rng.randrange(1,n)
        for p in range(target): obs[p].discard(target)
        if rng.random() < .5: bad.add(target)
        if scenario == 'inventory_silent': expected = [len(d) for d in obs]
    obs_g = tuple(tuple(sorted(d)) for d in obs)
    # Oracle uses the original full graph and the actual policy events.
    truth = not bool(closure(true_g) & (bad | stale))
    return obs_g, tuple(expected), bad, stale, lag, truth

def snapshot(case,t):
    graph, expected, bad, stale, lag, truth = case
    n = len(graph); observed = t >= 1 + lag
    deny = tuple(observed and v in bad for v in range(n))
    required = tuple(int(observed and v in stale) for v in range(n))
    evidence = (0,) * n
    return graph, deny, required, evidence, expected

def new_stats():
    return dict(eligible=0,ineligible=0,false_authorized=0,false_rejected=0,final_false_authorized=0,final_false_rejected=0,eligible_systems=0,ineligible_systems=0,detected=0,undetected=0,latency_sum=0,vertex_checks=0,ns=0,decisions=0)

def rate(a,b): return a/b if b else None

def summary(d):
    return {**d, 'false_authorization_rate':rate(d['false_authorized'],d['ineligible']), 'false_rejection_rate':rate(d['false_rejected'],d['eligible']), 'final_false_authorization_rate':rate(d['final_false_authorized'],d['ineligible_systems']), 'final_false_rejection_rate':rate(d['final_false_rejected'],d['eligible_systems']), 'mean_detected_latency':rate(d['latency_sum'],d['detected']), 'mean_eval_us':rate(d['ns'],d['decisions']*1000), 'mean_vertex_checks':rate(d['vertex_checks'],d['decisions'])}

def exhaustive():
    edges = list(itertools.combinations(range(4),2))
    states = 0; mismatches = 0; invariant_violations = 0; bad_monotonicity = 0; transition_checks = 0
    for mask in range(1<<len(edges)):
        g = [[] for _ in range(4)]
        for i,(a,b) in enumerate(edges):
            if mask>>i & 1: g[a].append(b)
        g = tuple(tuple(d) for d in g); reached=closure(g)
        def make_state(local):
            return (g,tuple(x==1 for x in local),tuple(int(x==2) for x in local),(0,)*4,tuple(len(g[v])+int(x==3) for v,x in enumerate(local)))
        for local in itertools.product(range(4),repeat=4):
            s=make_state(local); c=arm_c(s)[0]; d=arm_d(s)[0]
            oracle = all(local[v]==0 for v in reached)
            states+=1; mismatches+=c!=d; invariant_violations+=c!=oracle
            # All single-node transitions from clean to one type of local defect.
            for v,x in enumerate(local):
                if x==0:
                    for y in (1,2,3):
                        nxt=list(local); nxt[v]=y; c2=arm_c(make_state(nxt))[0]
                        transition_checks+=1
                        bad_monotonicity+=int(not c and c2)
    return dict(states=states,cd_mismatches=mismatches,observed_closure_violations=invariant_violations,worsening_transitions=transition_checks,worsening_monotonicity_violations=bad_monotonicity)

def main():
    rng=random.Random(SEED)
    stats={(s,a):new_stats() for s in (*SCENARIOS,'ALL') for a in ARMS}
    pair=defaultdict(int); per_case=[]
    for scenario in SCENARIOS:
        for k in range(N_PER):
            case=generate(rng,scenario); truth=case[-1]; first=[None]*4; last=None
            for t in range(1,HORIZON+1):
                s=snapshot(case,t); decisions=[None]*4
                # Rotate order to reduce systematic timing-order effects.
                for offset in range(4):
                    i=(k+t+offset)%4
                    start=time.perf_counter_ns(); allowed,visits=FUNCS[i](s); elapsed=time.perf_counter_ns()-start
                    decisions[i]=allowed
                    if not allowed and first[i] is None: first[i]=t-1
                    for scope in (scenario,'ALL'):
                        d=stats[scope,ARMS[i]]; d['decisions']+=1; d['ns']+=elapsed; d['vertex_checks']+=visits
                        d['eligible' if truth else 'ineligible']+=1
                        d['false_authorized']+=int(allowed and not truth)
                        d['false_rejected']+=int(not allowed and truth)
                pair['C_D_decision_disagreement']+=int(decisions[2]!=decisions[3])
                pair['C_vs_B_unsafe_rejections_gained']+=int(not truth and decisions[1] and not decisions[2])
                pair['C_vs_B_safe_rejections_added']+=int(truth and decisions[1] and not decisions[2])
                pair['C_vs_B_unsafe_acceptances_added']+=int(not truth and not decisions[1] and decisions[2])
                last=decisions
            for i,a in enumerate(ARMS):
                for scope in (scenario,'ALL'):
                    d=stats[scope,a]; d['eligible_systems' if truth else 'ineligible_systems']+=1
                    d['final_false_authorized']+=int(last[i] and not truth); d['final_false_rejected']+=int(not last[i] and truth)
                    if not truth:
                        if first[i] is None: d['undetected']+=1
                        else: d['detected']+=1; d['latency_sum']+=first[i]
            per_case.append(dict(scenario=scenario,case=k,eligible=int(truth),**{a+'_first_denial':first[i] for i,a in enumerate(ARMS)},**{a+'_final_allow':int(last[i]) for i,a in enumerate(ARMS)}))
    rows=[{'scenario':s,'arm':a,**summary(stats[s,a])} for s in (*SCENARIOS,'ALL') for a in ARMS]
    ex=exhaustive()
    result={'seed':SEED,'systems':N_PER*len(SCENARIOS),'checkpoints_per_system':HORIZON,'rows':rows,'paired':dict(pair),'exhaustive':ex}
    (OUT/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    with (OUT/'results.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with (OUT/'per_system.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(per_case[0])); w.writeheader(); w.writerows(per_case)
    print(json.dumps({'overall':[r for r in rows if r['scenario']=='ALL'],'paired':dict(pair),'exhaustive':ex},indent=2))

if __name__=='__main__': main()
