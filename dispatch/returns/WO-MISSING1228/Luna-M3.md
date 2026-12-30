# WO-MISSING1228 M3 — Luna

Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: local return, 2026-12-29; no filing/push/PR
Based-on: WO-MISSING1228 M3; method-layer PR 50 head 27ec2fe576cd2f5c9726149ef6b68e53ac8d8ae4, experimental/instrument-dispatch/ only (review/ returns of other families not opened)
Scope: rec_cases.py, contracts/register.json, dispatcher.py, registry.py, samples/rec_cases.before.txt + rec_cases.sample.txt; rec_cases run locally on head modules extracted via GitHub read
Not-checked: anchor-provenance/, contracts beyond register entries C-11/C-13, correspondence matrix behaviour, PR 60, red check from old merge commits (known, not a finding per order)

OPT-IN
HOLD — deciding line: repairs hold on the cases run, but routing refusal is implicit (unknown/malformed events return clean-empty, see Q3) and C-11/C-13 remain BRANCHED with code running the less safe reading on C-13.

## Q1 Five stored cases, repair undone
OBSERVED, before side (samples/rec_cases.before.txt, commit d3f3d9a) vs now side (samples/rec_cases.sample.txt and my local run of rec_cases.py --root on head modules, 42 RAN expected-established, 4 ERROR from missing sibling modules in my extracted layout — REC-08, C-04, C-09 envelopes empty because premise-traceability/Simulators not present — 1 SKIPPED Simulators not reachable; those four read CORRECTED in the committed sample, so layout, not code, is the established cause):
- REC-03 shared_nodes null: before EXCLUDED (null treated as declaration of no sharing), now UNKNOWN. Fails undone. ✔
- REC-04 duplicate source id: before EXECUTED PRESENT, now EXECUTION_FAILED (refused). Fails undone. ✔
- C-06 collapse hidden by third undeclared source: before UNKNOWN n_eff=2/3, now PRESENT n_eff<=2/3. Fails undone. ✔
- REC-10 evidence older than last verification: before APPLICABLE (stale evidence counted fresh), now REQUIRES_REVALIDATION. Fails undone. ✔
- REC-12 NaN observation: before APPLICABLE (NaN comparison silently false → condition held), now UNRESOLVED. Fails undone. ✔
DERIVED: each case's expected output is stated in the case and judged apart from defect-seen; controls hold both sides. The harness discriminates; it is not a rubber stamp. Caveat: before/now in committed samples is the author's run; my independent run covers the now side only (before commit not reachable from extracted files), 42/47.

## Q2 BRANCHED C-11 and C-13
C-11 (RI-02 activation: label vs evidence shape, unknown cardinality): split. Cardinality — whether one stale operand is RI-02's business — is a definition for the owner; "Temporal integrity" does not settle it, BRANCHED is honest. But the missing-list half has one right fix: a VALUE_COMBINATION event with no operands list is malformed input, and reading it NOT_APPLICABLE (current clause behaviour, payload.operands len>=2) makes malformed indistinguishable from genuinely-not-this-instrument. INSUFFICIENT_INPUT is the correct state regardless of the cardinality choice. OBSERVED in my Q3 run: one-operand and missing-operands events both return no applicable instrument, no failure, no applicable_unexecuted entry.
C-13 (MEASURED_DISCARDED invalidating): not a free owner choice; one direction is right. A discarded measurement is handling with undeclared selection — register_map's own text ranks it worse than UNMEASURED. Letting it INVALIDATE (reading A, current code) gives the least-trusted evidence the strongest effect. Reading B (invalidate only with named discard rule) is the right fix; since observations have no discard-rule field yet, B collapses to C (REQUIRES_REVALIDATION) until the field exists. Keeping A meanwhile should be recorded as a known-unsafe interim, not a neutral branch.

## Q3 Invented event it should refuse
Event: {"type": "TOTALLY_UNKNOWN_TYPE", "payload": {}} — and its siblings CLAIM_SUPPORT with one source, CLAIM_SUPPORT with no sources, VALUE_COMBINATION with one operand. OBSERVED (local dispatch on head code): all return zero envelopes, zero routing_failures, zero applicable_unexecuted; every instrument NOT_APPLICABLE; only routing_completeness {state: NOT_ASSESSED, event_type_in_registry: false} marks the unknown type. DERIVED: refusal is implicit. A caller checking failures/envelopes sees a clean empty result — indistinguishable from "routed, nothing applied, all well." Contrast BOUNDARY_TRANSFER with empty payload, which correctly yields NOT_EXECUTED:INSUFFICIENT_INPUT + applicable_unexecuted entry. Fix shape: unknown type and known-type-with-missing-required-field should produce an explicit refused/insufficient record at dispatch level, not silence. This is the same hole as C-11's missing-list half, generalised.
