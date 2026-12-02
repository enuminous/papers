#!/usr/bin/env python3
"""ORION-SD-002: exact finite surrogate tests, not a physical simulation.
Python 3 + networkx. No random inputs. No external data fetched by this script.
Architecture: A. Beth Jones / TGS:ATE. Experiment: Monolithic / EFMW.
"""
from itertools import product, combinations
from collections import Counter
import json
import networkx as nx

B=list(product(range(2),repeat=6)); Q=list(product(range(4),repeat=3))
# Consecutive labels 0,1,2,3 map around a square in Gray order.
gray=((0,0),(0,1),(1,1),(1,0)); binary=((0,0),(0,1),(1,0),(1,1))
def encode(q,code): return tuple(b for x in q for b in code[x])
def decode(b,code): return tuple(code.index(b[i:i+2]) for i in range(0,6,2))
def hamming(a,b): return sum(x!=y for x,y in zip(a,b))
def graph(states,pred):
    g=nx.Graph();g.add_nodes_from(states);g.add_edges_from((a,b) for a,b in combinations(states,2) if pred(a,b));return g

def metrics(g):
    return dict(vertices=len(g),edges=g.number_of_edges(),degree_histogram=dict(sorted(Counter(dict(g.degree()).values()).items())),components=nx.number_connected_components(g),diameter=nx.diameter(g) if nx.is_connected(g) else None,triangles=sum(nx.triangles(g).values())//3,has_K4=any(len(c)>=4 for c in nx.find_cliques(g)))

cube=graph(B,lambda a,b:hamming(a,b)==1)
cyclic=graph(Q,lambda a,b:hamming(a,b)==1 and sum((x-y)%4 in (1,3) for x,y in zip(a,b))==1)
complete=graph(Q,lambda a,b:hamming(a,b)==1)
path=graph(Q,lambda a,b:sum(abs(x-y) for x,y in zip(a,b))==1)
# Inhale/exhale modeled as modular +/-1 and hold as 0. Assumptions, not blueprint rules.
local=graph(Q,lambda a,b:all((x-y)%4 in (0,1,3) for x,y in zip(a,b)))
global_sync=graph(Q,lambda a,b:len(set((x-y)%4 for x,y in zip(a,b)))==1 and (a[0]-b[0])%4 in (1,3))
G={'binary_Q6':cube,'cyclic_C4_product':cyclic,'arbitrary_change_K4_product':complete,'linear_P4_product':path,'independent_simultaneous_breath':local,'synchronized_breath':global_sync}
results={'experiment':'ORION-SD-002','date':'2026-12-02','graph_metrics':{k:metrics(g) for k,g in G.items()}}
for label,code in [('gray',gray),('binary',binary)]:
    assert len({encode(q,code) for q in Q})==64
    assert all(decode(encode(q,code),code)==q for q in Q)
    assert all(encode(decode(b,code),code)==b for b in B)
    preserving=sum(cube.has_edge(encode(a,code),encode(b,code)) for a,b in cyclic.edges)
    all_pairs=sum(cube.has_edge(encode(a,code),encode(b,code))==cyclic.has_edge(a,b) for a,b in combinations(Q,2))
    results[label]={'roundtrips_each_direction':64,'preserved_cyclic_edges':preserving,'cyclic_edges':cyclic.number_of_edges(),'adjacency_agreement_pairs':all_pairs,'all_unordered_pairs':2016,'graph_isomorphism_via_encoding':all_pairs==2016}
assert results['gray']['graph_isomorphism_via_encoding']
assert results['binary']['preserved_cyclic_edges']==96
# Each coordinate's +/-1 moves are inverse and hold is identity, across all states.
def breath(q,i,delta):
    return tuple((x+delta)%4 if j==i else x for j,x in enumerate(q))
for q in Q:
    for i in range(3):
        inc=breath(q,i,1);dec=breath(inc,i,-1)
        assert dec==q and cyclic.has_edge(q,inc)
        assert breath(q,i,0)==q
results['breath_operations']={'inverse_checks':192,'identity_checks':192,'if_independent_phase_is_an_extra_coordinate':64*3,'if_each_valve_has_independent_phase':64*3**3}
# Icosahedron symmetry on the 6 antipodal axes: graph distance 3 identifies antipodes.
I=nx.icosahedral_graph();d=dict(nx.all_pairs_shortest_path_length(I));axes=sorted(tuple(sorted((v,w))) for v in I for w in I if v<w and d[v][w]==3);assert len(axes)==6 and len(set(sum((list(a) for a in axes),[])))==12
axis_of={v:i for i,p in enumerate(axes) for v in p}
def matchings(xs):
    if not xs: yield ();return
    a=xs[0]
    for b in xs[1:]:
        for m in matchings([x for x in xs[1:] if x!=b]):yield tuple(sorted(((a,b),)+m))
M=set(matchings(list(range(6))));assert len(M)==15
P=set(); automorphisms=0
for f in nx.algorithms.isomorphism.GraphMatcher(I,I).isomorphisms_iter():
    automorphisms+=1
    p=tuple(axis_of[f[a]] for a,b in axes); assert all(axis_of[f[b]]==p[i] for i,(a,b) in enumerate(axes));P.add(p)
def transform(m,p):return tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in m))
orbits=[];remaining=set(M)
while remaining:
    m=min(remaining);o={transform(m,p) for p in P};assert o<=M;orbits.append(sorted(o));remaining-=o
fixed=[m for m in M if all(transform(m,p)==m for p in P)]
# A fivefold rotation induces a permutation with one fixed axis and a 5-cycle.
def order(p):
    t=tuple(range(len(p)))
    for n in range(1,121):
        t=tuple(p[i] for i in t)
        if t==tuple(range(len(p))):return n
p5=next(p for p in sorted(P) if order(p)==5)
results['icosahedron_symmetry']={'vertices':len(I),'edges':I.number_of_edges(),'antipodal_axes':[list(x) for x in axes],'graph_automorphisms':automorphisms,'distinct_axis_actions':len(P),'pairings':len(M),'pairing_orbit_sizes':sorted(map(len,orbits)),'globally_invariant_pairings':len(fixed),'order_5_axis_permutation':p5,'pairings_fixed_by_order_5':sum(transform(m,p5)==m for m in M)}
assert automorphisms==120 and len(P)==60 and not fixed and results['icosahedron_symmetry']['pairings_fixed_by_order_5']==0
# Spatial test: affine barycenter of three chosen tetrahedron vertices with equal weights.
counts=Counter(tuple(q.count(i) for i in range(4)) for q in Q)
results['tetrahedral_geometry_surrogate']={'ordered_triples':len(Q),'distinct_equal_weight_barycentres':len(counts),'multiplicity_histogram':dict(sorted(Counter(counts.values()).items())),'colliding_unordered_pairs':sum(n*(n-1)//2 for n in counts.values()),'uniform_tetrahedral_grid_points_n5':56,'uniform_tetrahedral_grid_points_n6':84}
assert len(counts)==20 and sum(counts.values())==64 and not nx.is_isomorphic(cyclic,complete)
results['status']={'count_and_gray_bijection':'PASS','graph_equivalence_for_gray_cyclic_surrogate':'PASS','ordinary_binary_preserves_cyclic_adjacency':'FAIL','unique_axis_pairing_from_icosahedral_symmetry':'FAIL','unique_transition_graph_from_count':'FAIL','equal_weight_tetrahedral_embedding_injective':'FAIL','actual_blueprint_filter_geometry':'UNRESOLVED','physical_validation':'NOT TESTED','lean_kernel_check':'NOT RUN'}
print(json.dumps(results,indent=2,sort_keys=True))
