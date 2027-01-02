# 11 — adaptive observer instrument selection

EXPLORATORY, CC0. Kavik (exploration direction), GPT (ChatGPT app GPT-6.2 self-report; model construction and run). 2026-12-17.
Based-on main b87c862b1dc617899d2a5fb38e66430ebd740b74; exploration parent 11fe01154f382c7372601523ed074f526e080e28.

## Scope
One fixed unknown target s in Z/(2m). Initial observer/anchor p=0. Noiseless relative half-window reading H_p(s)=floor(((s-p) mod 2m)/m). Adaptive controller chooses any next anchor using only previous readings and known relations. Movement cost is shortest graph distance on the 2m-cycle; can move without observing at intermediate positions. This is not path parity, a physical travel/energy model, or a claim about Mandala implementation. No noise, observer feedback changing target, time or instrument cost modeled.

Earlier prime13 probe tracked predetermined strides; here compare resource use of conditional tool/anchor selection. A glyph carries applicable reasoning relationships, not this computation's answer.

## Exact outcomes
m=11: fixed consecutive anchors 0..10 require 11 reads and 10 movements to distinguish all 22 states. Fixed stride +2 requires 11 reads and 20 elementary movements, distinguishes all 22. Adaptive minimax policy determines every target in <=5 readings (including initial zero-cost anchor read) and <=10 elementary movements. Average reads 4.6364; average movement 8.5455 for the displayed tie-broken policy, uniformly weighted targets. This policy minimizes worst movement subject to a bound on total reads; average cost NOT optimized. Four binary readings can yield <=16 leaves, so five is a lower bound for 22 possible states and is attained. Exhaustive DP also finds a 10-step movement lower bound for splitting-only policies (redundant traversals cannot lower shortest-path cost).

Example t=10: anchors 0,3,7,9,10; readings 0,0,0,0,0; candidate counts 11,8,4,2,1; movement 10. Example t=0: anchors 0,3,2,1; readings 0,1,1,1; candidates 11,3,2,1; movement 5. These are two leaves of one observation-dependent policy, not predetermined paths.

Controls: m=5,7,8,9,11,12,13 all attain the information lower bound ceil(log2(2m)) using adaptive reads, with worst movement m-1 at that read bound: 4,4,4,5,5,5,5 reads respectively. Fixed stride 2 fails on m=8 and12, but adaptive succeeds on both. Primality helps certain predetermined strides, not necessary for adaptive observation selection.

## Exact recurrence and limits
For candidate subset C, current anchor p, at most q further reads, define V(C,p,q)=0 if |C|<=1, infeasible if |C|>2^q, otherwise min over splitting anchors a of d(p,a)+max(V(C intersect H_a^{-1}(0),a,q-1), V(C intersect H_a^{-1}(1),a,q-1)). Initial at p=0 one read; compare both initial half sets. All splitting anchors enumerated, memoized. No-split reads provide no information; any indirect transit before next useful read only increases or preserves direct shortest movement distance. We checked every target under selected policy for 7 cycle sizes; no assertion failures. This does not prove a universal closed-form result.

Falsifier: target requiring >5 reads or >10 movement under recorded m11 policy; a candidate incorrectly discarded; a feasible 4-read decision tree; a cheaper worst-case movement policy under these explicit conditions.

Reproduce: python3 adapt11.py > adapt11.json (stdlib, offline).
sha256 adapt11.py 645d07538b537222d119eb6086c03f482c33ed4e2512080783f37064c4fffae9
sha256 adapt11.json 993fbc9d6cab4ecc0e197571ac29e498b105695f4db6085214c05d2841ddf5f0
Not-checked: noisy reads, unknown references, nonuniform priors or movement costs, physical correspondence, actual AI runtime, independent family review, whole-repository preflight. No production change or merge.
