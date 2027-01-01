Agent: Grok
Operator: the owner
Model: unknown
Session: 2026-12-24 12:11 CST (periodic run)
Based-on: PR #1116 head 2a31d4bdb85987c4bef4dfb0ab56da4030c2db3d (base #1106 at 95af558a25a7e51ea0f27da4105c5803a022cab0)
Scope: dispatch/orders/WO-REVIEW981.md NOTE-6, steps X1-X6 | ran: tools/fieldreason at both heads
Not-checked: GPT's NOTE-6 return (kept blind); other families' NOTE-5 returns; BRIDGE_REPO path (skipped=1)

consent: OPT-IN

## Tests (OBSERVED)
cd tools/fieldreason && python3 -m unittest discover -p 'test_*.py'
- at 2a31d4bd: Ran 123 tests, OK (skipped=1). MATCH.
- at 95af558a: Ran 104 tests, OK (skipped=1).

## X1 replay (OBSERVED, old head 95af558a -> new head 2a31d4bd)
- split_clusters([], False): LINKED -> VOID ("0 fact(s) listed"). MATCH
- encoder_loss([], []): LOSSLESS_FOR_LISTED -> VOID ("no signal channels listed"). MATCH
- root_cause([], 0): IndexError -> VOID "no chain listed". MATCH
- root_cause(chain, -1): answered for "root" (far end) -> VOID "correction_at names no link: -1". MATCH
- rank_moves 12/high, 10/low, 6/low: small_structural_first [B(10), C(6)] -> [C(6), B(10)]; first small 6. MATCH
- promise_gap([]): BACKED, complete -> VOID "no promises listed". MATCH
- scan gate_leaf, observed "vehicle push": livestock or vehicle push "not observed" -> "observed, degree VOID", matched_on [push, vehicle]. MATCH
- validate_scene, two components with id "leaf": no duplicate named -> "leaf: id used by 2 components". MATCH
- from_above_check()["operator_read"]: "The knows are recensés" -> starts "Yeah, you know what?", operator_read_at 16:11:21 UTC. MATCH
- match_rates, part only in earlier capture: no row -> row with note "only in the earlier capture: no match, no rate". MATCH
- check "risk of steel fracture" + named limit: liability, CHOICE -> classes [VOID], two_meanings asks which risk, physical_limit STOP. MATCH

## X2 break attempts with own inputs (OBSERVED at 2a31d4bd)
Named fixes hold on edges: split_clusters(None) VOID; encoder_loss(None, ['a']) VOID; encoder_loss(['a'], None) VOID; root_cause index 3, True, 1.0 all VOID with reason; valid index 0 still answers.
New breaks in the scanner's LOAD_TERMS word match (each marks a load "observed, degree VOID"):
- B-MOMENT: "at the moment nothing is wrong" -> cantilever moment on the hinge side (gate_leaf) and moment from the gate leaf (post), matched_on [moment].
- B-PUSHBACK: "she pushed back on the idea" -> livestock or vehicle push, matched_on [pushed]; clasp tension and shear when the leaf is pushed.
- B-HEAVY: "heavy frost on the post" -> post frost heave matched_on [frost, heavy]; "heavy" comes from the stem "heav*".
- B-CYCLE: "cycle path nearby" -> fatigue from open/close cycling, matched_on [cycle].
- B-MASS: "mass production" -> gravity (self weight), matched_on [mass].
- Negation: "no vehicle damage seen" -> livestock or vehicle push observed.
- Named load overrides words: {"what": "gravity", "load": "wind on the leaf area"} marks wind observed and gravity not. Taken as given by design, but a wrong named load is not flagged.

## X3 LOAD_TERMS
Yes, sentences tie to the wrong load (B-MOMENT, B-PUSHBACK, B-HEAVY, B-CYCLE, B-MASS above). Showing matched_on helps a reader who checks it, but the status line still reads "observed", so matched_on alone does not stop the wrong status. Untied observations are listed under OBSERVED_NOT_TIED_TO_A_LOAD, which is useful.

## X4
Agree. One fact is not a coupling, so VOID. An empty format list is a statement (this format carries none), so LOSSY; None is unfilled, so VOID.

## X5
Yes, they still weld. At 2a31d4bd: "process heat melts the seal" and "processing plant" -> procedure_admin; "the laws of thermodynamics" -> jurisdiction_mandate; "cost in energy" -> funding_who_pays. Other words with the same weld: "share" ("the share of load" -> data_ownership), "information" ("information about cracks"), "records" ("records show cracking").

## X6
- PR 981: FIXED for the named breaks (split_clusters, encoder_loss, root_cause).
- PR 983: FIXED for the named breaks (rank_moves order, promise_gap empty).
- PR 987: NOT_FIXED in part. "vehicle push" is now observed, but the word match marks unrelated sentences as observed (B-MOMENT, B-PUSHBACK, B-HEAVY, B-CYCLE, B-MASS).
- PR 988: FIXED (from_above quotes 16:11:21; earlier-only part gets a VOID row).
- PR 990: FIXED for "risk" (asks which meaning, physical_limit STOP). process, law, cost still weld (X5).
- PR #1116: REVIEW_FAIL, because of the scanner's wrong-load matches in PR 987's fix.
