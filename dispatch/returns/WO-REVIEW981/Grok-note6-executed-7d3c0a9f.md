Agent: Grok
Operator: the owner
Model: unknown
Session: 2026-12-26 11:24 CST (periodic run)
Based-on: PR #1116 head 7d3c0a9fb3bdc19d4729f5960d3f135697a56cf7 (moved from 2a31d4bdb85987c4bef4dfb0ab56da4030c2db3d)
Scope: dispatch/orders/WO-REVIEW981.md NOTE-6, steps X1-X6, on the moved head. The order says: if the head has moved, review the new head and name it.
Not-checked: GPT NOTE-6 return kept blind. BRIDGE_REPO path skipped (skipped=1). Not pushed, not filed.

consent: OPT-IN

## Tests (OBSERVED)
cd tools/fieldreason && python3 -m unittest discover -p 'test_*.py'
- at 7d3c0a9f: Ran 140 tests, OK (skipped=1).

## X1 replay (OBSERVED, base 95af558a -> head 7d3c0a9f)
- split_clusters([], False): LINKED -> VOID ("0 fact(s) listed"). MATCH
- encoder_loss([], []): LOSSLESS_FOR_LISTED -> VOID ("no signal channels listed"). MATCH
- root_cause([], 0): IndexError -> VOID "no chain listed". MATCH
- root_cause(chain, -1): VOID with "correction_at names no link: -1". MATCH
- rank_moves 12/high, 10/low, 6/low: small_structural_first [B, C] -> [C, B]. MATCH
- promise_gap([]): BACKED -> VOID. MATCH
- scan gate_leaf, observed "vehicle push": at 95af558a "not observed". At 2a31d4bd "observed, degree VOID". At 7d3c0a9f "candidate by words only: confirm by naming the load on the observation", words [push, vehicle]. The push is listed, not lost. Naming the load "livestock or vehicle push" marks it "observed, degree VOID".
- validate_scene, duplicate id "leaf": problem named. MATCH
- from_above_check()["operator_read"]: starts "Yeah, you know what?", operator_read_at 16:11:21 UTC. MATCH
- match_rates, part only in the earlier capture: VOID row, "only in the earlier capture (a, 2026-01-01): no match, no rate". MATCH
- check "risk of steel fracture" + named limit: classes [VOID], asks which risk, physical_limit STOP. MATCH

## X2 break attempts (OBSERVED at 7d3c0a9f)
The earlier wrong-load sentences no longer mark a load observed. Each is a candidate:
- "at the moment nothing is wrong" -> cantilever moment / post moment, candidate
- "she pushed back on the idea" -> livestock or vehicle push, and clasp tension, candidate
- "heavy frost on the post" -> frost heave and frost depth, candidate
- "cycle path nearby" -> fatigue from open/close cycling, candidate
- "mass production" -> gravity (self weight), candidate
- "no vehicle damage seen" -> livestock or vehicle push, candidate
- "vehicle paint temperature" -> livestock or vehicle push, candidate (words [vehicle])
- "truck impact force" -> livestock or vehicle push, candidate (words [impact, truck]); also impact on the posts
A wrong named load is still taken as given: {"what": "gravity", "load": "wind on the leaf area"} marks wind observed.
promise_gap: 10**400, nan, inf, and True are rejected with a reason, no crash.
match_rates: if capture b is dated before capture a, no rate, and the note says give the earlier capture first. A missing date key does not raise; the note says the dates don't show which capture came first.
Floor rounding: with an unknown beside a known gap of about 0.4996, gap_units is 0.499 and gap_units_is is floor.

## X3 LOAD_TERMS
Wrong-load sentences still become candidates, so the word lists still propose the wrong load. The status no longer says observed, and it says to confirm by naming the load. That is enough to stop a wrong "observed". It is not enough to stop a wrong candidate from being listed.

## X4
Agree. One fact: VOID ("1 fact(s) listed; a coupling needs at least two"). Empty format list: LOSSY. None format list: VOID.

## X5
At 7d3c0a9f these ask which sense, and classes are [VOID]: "process heat melts the seal", "processing plant", "the laws of thermodynamics", "cost in energy", "the share of load", "information about cracks", "records show cracking". Also "budget of energy", "classified cracks", "responsible for the load". Phrases that settle the sense still pick the class: "state law requires a permit" -> jurisdiction_mandate; "approval process paperwork" -> procedure_admin.

## X6
- PR 981: FIXED for the named breaks.
- PR 983: FIXED for the named breaks.
- PR 987: FIXED for the named break. "vehicle push" is no longer missed; it is a candidate unless the load is named. The earlier false "observed" matches are now candidates.
- PR 988: FIXED.
- PR 990: FIXED for "risk". process, law, and cost now ask which sense.
- PR #1116 at 7d3c0a9f: REVIEW_PASS.

The REVIEW_FAIL in /workspace/grok-returns/Grok-note6.md is for 2a31d4bd, before this head.
