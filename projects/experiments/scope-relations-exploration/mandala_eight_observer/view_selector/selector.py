#!/usr/bin/env python3
"""Exact finite view/operation selector for the eight-state exploration (CC0).
Stdlib only; no runtime network or hardware. No production imports.
Do not mistake minimal view counts for energy/time costs. Scope: S=Z/8Z.
"""
from collections import defaultdict, deque
from itertools import combinations, product
import json

S = tuple(range(8))
def phase(s): return s % 4
def bit(s): return s // 4
def relative(s,p): return (s-p)%8
def coupling(s,p): return (0,1,2,1)[relative(s,p)%4]

# Keep each concrete instrument's anchor and response, even when its partition
# is equivalent to that of another instrument. Equivalence here means only
# task-independent discriminatory power on the declared state domain.
def make_views():
    out={}
    for kind,fn in (("C",coupling),
                    ("R",lambda s,p:phase(relative(s,p))),
                    ("H",lambda s,p:bit(relative(s,p)))):
        for p in S:
            name=f"{kind}{p}"
            out[name]={"kind":kind,"observer":p,
                       "formula":{"C":"[0,1,2,1][(s-p)%4] (2E/J)",
                                  "R":"((s-p)%8)%4",
                                  "H":"((s-p)%8)//4"}[kind],
                       "values":[fn(s,p) for s in S]}
    return out

V=make_views()
def partition(view_ids):
    groups=defaultdict(list)
    for s in S: groups[tuple(V[v]["values"][s] for v in view_ids)].append(s)
    return tuple(sorted(tuple(g) for g in groups.values()))

def sufficient(view_ids,target):
    return all(len({target[s] for s in g})==1 for g in partition(view_ids))

def first_counterexample(view_ids,target):
    for g in partition(view_ids):
        for a,b in combinations(g,2):
            if target[a]!=target[b]: return [a,b]
    return None

def candidates(observations):
    # Unknown observations not supplied are not filled or defaulted.
    # Contradiction is EMPTY, not a default state.
    if any(v not in V for v in observations): raise ValueError("unregistered view")
    return [s for s in S if all(V[v]["values"][s]==value
                               for v,value in observations.items())]

def view_sweep():
    equivalent=defaultdict(list)
    for v in V: equivalent[partition([v])].append(v)
    classes=list(equivalent.values())
    reps=[c[0] for c in classes]
    targets={"coupling_at_0":[coupling(s,0) for s in S],
             "phase":[phase(s) for s in S],
             "binary":[bit(s) for s in S],
             "whole_state":list(S)}
    summaries={}
    for name,target in targets.items():
        minimal=[]; good=0
        for k in range(len(reps)+1):
            for subset in combinations(reps,k):
                if sufficient(subset,target):
                    good+=1
                    if not any(set(prev).issubset(subset) for prev in minimal):
                        minimal.append(list(subset))
        summaries[name]={"target":target,"sets_examined":2**len(reps),
                         "sufficient_count":good,
                         "inclusion_minimal_sets":minimal,
                         "minimum_cardinality":min(map(len,minimal))}
    return {"classes":classes,"representatives":reps,
            "task_fits":summaries,
            "coupling_only_counterexample":first_counterexample(
                [f"C{p}" for p in S],targets["whole_state"])}

def reconstruct_sweep():
    counts={"anchored_phase_bit_cases":0,"anchored_phase_bit_failures":0,
            "unanchored_naive_errors":0,
            "two_scalar_plus_bit_odd_cases":0,"two_scalar_plus_bit_odd_failures":0,
            "two_scalar_plus_bit_even_cases":0,"two_scalar_plus_bit_even_ambiguous":0}
    for p,q,s in product(S,repeat=3):
        obs={f"R{p}":V[f"R{p}"]["values"][s],
             f"H{q}":V[f"H{q}"]["values"][s]}
        counts["anchored_phase_bit_cases"]+=1
        counts["anchored_phase_bit_failures"]+=candidates(obs)!=[s]
        naive=V[f"R{p}"]["values"][s]+4*V[f"H{q}"]["values"][s]
        counts["unanchored_naive_errors"]+=naive!=s
    for p,q,t,s in product(S,repeat=4):
        obs={f"C{p}":V[f"C{p}"]["values"][s],
             f"C{q}":V[f"C{q}"]["values"][s],
             f"H{t}":V[f"H{t}"]["values"][s]}
        if (p-q)%2:
            counts["two_scalar_plus_bit_odd_cases"]+=1
            counts["two_scalar_plus_bit_odd_failures"]+=candidates(obs)!=[s]
        else:
            counts["two_scalar_plus_bit_even_cases"]+=1
            counts["two_scalar_plus_bit_even_ambiguous"]+=len(candidates(obs))>1
    assert counts["anchored_phase_bit_failures"]==0
    assert counts["two_scalar_plus_bit_odd_failures"]==0
    steps=[]
    obs={}
    for v,val in (("C0",1),("H0",1),("C1",0)):
        obs[v]=val
        steps.append({"readings":dict(obs),"candidates":candidates(obs)})
    assert [step["candidates"] for step in steps]==[[1,3,5,7],[5,7],[5]]
    return {"counts":counts,"frontier_example":steps}

def edge(a,b): return tuple(sorted((a,b)))
def graphs():
    ring={edge(s,(s+1)%8) for s in S}
    flips={edge(s,s^4) for s in S}
    layers={edge(s,4*bit(s)+(phase(s)+1)%4) for s in S}
    return {"ring":ring,"ring_plus_flips":ring|flips,
            "square_x_bit":layers|flips,"all_proposals":set(combinations(S,2))}

# Graph fit is not inferred from vector/partition fit. Here every operation
# declares a witness path with an exact invariant or transition requirement.
def witnesses(s,edges):
    has=lambda a,b:edge(a,b) in edges
    # Pure bit flip must preserve phase throughout (only two states have it).
    pure_bit=[s,s^4]
    # Four +phase steps, each at fixed absolute bit.
    phase_loop=[4*bit(s)+(phase(s)+j)%4 for j in range(5)]
    # Four positive Z8 steps are the nontrivial lifted phase loop.
    lifted=[(s+j)%8 for j in range(5)]
    paths={"phase_preserving_binary_flip":pure_bit,
           "closed_phase_loop_preserve_binary":phase_loop,
           "lifted_phase_loop_toggle_binary":lifted}
    return {k:{"fits":all(has(a,b) for a,b in zip(path,path[1:])),
               "path":path,
               "missing_edges":[list(edge(a,b)) for a,b in zip(path,path[1:]) if not has(a,b)]}
            for k,path in paths.items()}

def geometry_sweep():
    result={}
    for name,edges in graphs().items():
        allw={str(s):witnesses(s,edges) for s in S}
        names=list(allw["0"])
        counts={task:sum(w[task]["fits"] for w in allw.values()) for task in names}
        exact_models={}
        for model,reference in (("exact_ring",graphs()["ring"]),("exact_square_x_bit",graphs()["square_x_bit"])):
            missing=sorted(reference-edges); extra=sorted(edges-reference)
            exact_models[model]={"fits":not missing and not extra,"missing_required_edges":missing,"present_forbidden_edges":extra}
        result[name]={"edges":[list(e) for e in sorted(edges)],"exact_relation_fit":exact_models,"fits_at_all_starts":
                      {task:n==len(S) for task,n in counts.items()},
                      "per_task_start_counts":counts,"witnesses":allw}
    assert result["ring"]["per_task_start_counts"]=={
        "phase_preserving_binary_flip":0,"closed_phase_loop_preserve_binary":0,
        "lifted_phase_loop_toggle_binary":8}
    assert result["square_x_bit"]["per_task_start_counts"]=={
        "phase_preserving_binary_flip":8,"closed_phase_loop_preserve_binary":8,
        "lifted_phase_loop_toggle_binary":0}
    assert [n for n,g in result.items() if g["exact_relation_fit"]["exact_ring"]["fits"]]==["ring"]
    assert [n for n,g in result.items() if g["exact_relation_fit"]["exact_square_x_bit"]["fits"]]==["square_x_bit"]
    return result

def binary_geometry():
    # Four relative threshold observers spaced one state apart. Their views
    # are NOT four independent bits or four copies of the fixed SAT bit.
    anchors=["H0","H1","H2","H3"]
    codes={s:tuple(V[v]["values"][s] for v in anchors) for s in S}
    assert len(set(codes.values()))==8
    hamming=lambda a,b:sum(x!=y for x,y in zip(a,b))
    errors=sum(hamming(codes[a],codes[b])!=min((a-b)%8,(b-a)%8)
               for a,b in product(S,repeat=2))
    assert errors==0
    missing=["".join(map(str,c)) for c in product((0,1),repeat=4)
             if c not in codes.values()]
    removals={}
    for v in anchors:
        kept=[w for w in anchors if w!=v]
        p=partition(kept)
        removals[v]=[list(g) for g in p if len(g)>1]
        assert len(p)==6
    return {"anchors":anchors,
            "codes":{str(s):"".join(map(str,codes[s])) for s in S},
            "pairwise_distance_checks":64,"distance_failures":errors,
            "invalid_words":missing,"removed_view_ambiguities":removals,
            "scope":"isometric embedding of undirected 8-cycle shortest-path distance in 4-bit Hamming metric; not full 4-cube, no physical dimension inferred"}

def main():
    data={"schema":"finite-observer-view-selector-v0.1",
          "scope":{"states":list(S),"exact":True,"physical_interaction":"not modeled",
                   "view_costs":"UNKNOWN; cardinality is not resource cost",
                   "unknown_policy":"retain candidate set; empty is contradictory; no unstated default",
                   "geometry_scope":"four explicitly defined undirected proposal graphs"},
          "views":V,"view_selection":view_sweep(),
          "reconstruction":reconstruct_sweep(),"geometry_selection":geometry_sweep(),
          "relative_binary_geometry":binary_geometry(),
          "frontier":["independent cold transfer","typed equation applicability outside toy domain",
                      "instrument cost, uncertainty and perturbation",
                      "map candidate geometry to actual objective with performance controls"]}
    print(json.dumps(data,indent=2,sort_keys=True))
if __name__=="__main__": main()
