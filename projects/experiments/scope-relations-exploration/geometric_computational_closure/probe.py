#!/usr/bin/env python3
"""Finite graph/operation-closure mismatch probe. CC0.
Stdlib only, no network. Graph edges have a reversible XOR bit operation.
"""
from itertools import combinations, product
from collections import deque
import json

def adjacency(n, edges):
    adj=[[] for _ in range(n)]
    for (a,b),label in edges.items():
        adj[a].append((b,label)); adj[b].append((a,label))
    return adj

def reachable(adj,start):
    seen={start}; queue=deque([start])
    while queue:
        u=queue.popleft()
        for v,_ in adj[u]:
            if v not in seen:
                seen.add(v);queue.append(v)
    return seen

def potentials(n, edges):
    # Independent exhaustive test; fix p[0]=0 because a common XOR is a gauge.
    return [(0,)+tail for tail in product((0,1),repeat=n-1)
            if all(((0,)+tail)[a]^((0,)+tail)[b]==w
                   for (a,b),w in edges.items())]

def lifted_adjacency(n, edges):
    adj=[[] for _ in range(2*n)]
    for (a,b),w in edges.items():
        for h in (0,1):
            u=2*a+h;v=2*b+(h^w)
            adj[u].append((v,w));adj[v].append((u,w))
    return adj

def shortest_path(adj,start,goal):
    seen={start}; queue=deque([(start,[start])])
    while queue:
        u,path=queue.popleft()
        if u==goal: return path
        for v,_ in adj[u]:
            if v not in seen:
                seen.add(v); queue.append((v,path+[v]))
    return None

def classify(n, edges):
    # Two independent checks: endpoint potential vs lifted reachability.
    ps=potentials(n,edges)
    lift=lifted_adjacency(n,edges)
    size=len(reachable(lift,0))
    endpoint_only=bool(ps)
    lift_crosses=(1 in reachable(lift,0))
    assert endpoint_only != lift_crosses
    assert size==(n if endpoint_only else 2*n)
    witness=shortest_path(lift,0,1)
    return {"endpoint_only":endpoint_only, "lift_crosses":lift_crosses,
            "reachable_lift_states":size,
            "potential":list(ps[0]) if ps else None,
            "nonclosing_computational_walk":[[s//2,s%2] for s in witness] if witness else None}

def sweep(n):
    pairs=list(combinations(range(n),2))
    counts={"configurations":0,"connected":0,"endpoint_only":0,
            "path_dependent":0,"criterion_failures":0}
    per_edges={}
    for mask in product((-1,0,1),repeat=len(pairs)):
        counts["configurations"]+=1
        e={p:w for p,w in zip(pairs,mask) if w>=0}
        if len(reachable(adjacency(n,e),0))!=n:continue
        counts["connected"]+=1
        k=len(e)
        rec=per_edges.setdefault(k,{"endpoint_only":0,"path_dependent":0})
        r=classify(n,e)
        name="endpoint_only" if r["endpoint_only"] else "path_dependent"
        counts[name]+=1;rec[name]+=1
    for m, rec in per_edges.items():
        assert rec["path_dependent"] == (2**(m-n+1)-1)*rec["endpoint_only"]
    return {"n":n,"counts":counts,"by_edge_count":per_edges,
            "edge_strata_checked":len(per_edges)}

def examples():
    triangle=[(0,1),(1,2),(0,2)]
    square=[(0,1),(1,2),(2,3),(0,3)]
    tree=[(0,1),(1,2)]
    specs=[("triangle_all_toggles",3,triangle,[1,1,1]),
           ("triangle_two_toggles",3,triangle,[1,1,0]),
           ("square_all_toggles",4,square,[1,1,1,1]),
           ("square_one_toggle",4,square,[0,0,0,1]),
           ("tree_all_toggles",3,tree,[1,1])]
    result={}
    for name,n,pairs,labels in specs:
        e=dict(zip(pairs,labels))
        result[name]={"n":n,"edges":[[a,b,w] for (a,b),w in e.items()],
                      **classify(n,e)}
    assert result["triangle_all_toggles"]["lift_crosses"]
    assert result["triangle_two_toggles"]["endpoint_only"]
    assert result["square_all_toggles"]["endpoint_only"]
    assert result["square_one_toggle"]["lift_crosses"]
    return result

def main():
    print(json.dumps({"scope":{"graph":"connected simple undirected labeled-vertex graphs; every possible edge absent, XOR0 or XOR1",
                              "state":"(v,h), h in {0,1}; project to v",
                              "operator":"each traversal applies h <- h XOR w(edge); reverse uses same involution",
                              "cost":"UNKNOWN; no physical or energy implication",
                              "finite_bounds":[3,4,5]},
                       "sweeps":[sweep(n) for n in (3,4,5)],
                       "examples":examples(),
                       "frontier":["noncommuting reversible operators","projection plus measurement uncertainty","test actual physical implementation separately"]},
                      sort_keys=True,indent=2))
if __name__=="__main__": main()
