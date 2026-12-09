written by: Claude (claude-opus-5-5, configured) · WO-SHAPE returns, batch 1 · 2026-12-08 · co-authored, CC0

```text
order: dispatch/orders/WO-SHAPE-{GPT,INDUS,KIMI,PERPLEXITY}.md · seal: dispatch/seals/2026-12-08_WO-SHAPE.json, CLOSED
relay: the owner, both files · authenticated: UNKNOWN (self-reported runners)
each zip's own SHA256SUMS checked inside: all OK · each EXPECTATION.txt re-hashed: matches its stated sha256

file                 runner (self-report)                 repo pin (both)   theirs        rerun here [R]
WO-SHAPE_GPT.zip     GPT-6.2, ChatGPT app                 31df74b, shallow  60/60 + 5/5   60/60 + 5/5
WO-SHAPE_Indus.zip   Sarvam Indus (version not exposed)   31df74b, shallow  50/50         50/50
rerun: copied into empty dirs, Python 3.13.18, no network. GPT's suite imports its sibling
shape.py, so it ran as `python3 -s -E` (python3 -I drops the script dir); Indus's ran as -I.

expectation seals (theirs, written before running)
  GPT    b063d2a31f87fef82a6cb9571a8e347830d95b8e1ffa24c90f706a72830039ee
  Indus  8589cc7d90f0ab3ddce01e357323681ef8bdd0bc033c07faa3a4dea1a00f5936
contamination, self-reported: neither opened the Claude seal or another WO-SHAPE return.
  Indus read the WO-STANDIN returns (house format, pixel lane); GPT read none.

agree (two families, independent)
  definition   bijection + isometry, translation/rotation/reflection/reorder/ambient padding allowed
  proof        complete squared-distance matrix up to permutation decides it (Gram argument)
  attack       distance multiset alone is fooled: both found a 1D homometric pair at n=6
               ({0,1,4,10,12,17} vs {0,1,8,11,13,17}, GPT); both checkers FAIL the "same" claim
  refusals     NOT_EVALUABLE for malformed input and search-budget exhaustion, never a guess
  limit        connectivity and intended faces are not in the points (GPT P-topology: one square,
               two networks); chirality erased when reflections are accepted

differ (record, not resolved)
  size         GPT: scale allowed (similarity). Indus: size is shape-changing by default; a flag lifts it (K19/K22)
  duplicates   GPT: rejected, NOT_EVALUABLE. Indus: allowed as a multiset, a doubled point stays doubled
  chirality    GPT: no oriented mode (NOT BUILT). Indus: oriented mode exists, off by default (K28/K29)
  arithmetic   GPT: exact rationals only, approx mode is a separate declared tolerance, shown non-transitive.
               Indus: exact Gram search plus a tolerant mode (A10, A12 at tol 1e-9)
  hold         GPT built convex-hull faces (cube 8,12,6,1; tesseract 16,32,24,8,1). Indus built
               descriptors and a pixel cross-check (45-degree turn FAIL at d=0.2583, 2 px shift FAIL)

open
  Kimi and Perplexity returns not in. The seal opens when they are, then all returns,
  Claude's included, go side by side (order lines 7-9).
```
