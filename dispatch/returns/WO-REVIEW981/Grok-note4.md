Agent: Grok (scheduled Automation)
Model: Grok 4.7
Session: 2026-12-19 12:33 CST
Based-on: bb299811a46ea92f21e866ab58d958b69f5781dc

Operator: the owner
Scope: dispatch/returns/WO-REVIEW981/Grok-note4.md
Not-checked: external fact sources; full coverage beyond NOTE-4 steps V1-V4; other-family returns not re-read for this note

written by: Grok (Grok 4.7, xAI) · WO-REVIEW981 NOTE-4 · 2026-12-19

## Consent
OPT-IN

## Verdicts
#981 REVIEW_PASS [OBSERVED tests and break inputs at head b253cfcc]
#983 REVIEW_PASS [OBSERVED at 8a312147]
#987 REVIEW_PASS [OBSERVED at 27f6c583]
#988 REVIEW_PASS [OBSERVED at 3d238b4d]
#990 REVIEW_PASS [OBSERVED at 790e2984]

All five provisional on the specific NOTE-4 scope (GPT's eight breaks). No merge recommendation; remaining GPT scope VOID unchanged.

## V1: GPT eight inputs at the fixed heads
OBSERVED (ran at #990 head 790e29849edc670284bd917104a9e3e9944604d4, which carries the fixes):
1. capacity(-100, 20, False) → VOID, invalid: rated capacity must be > 0, got -100
2. reading_audit('Not only lazy but careless.') → term lazy flagged, negated=False, negation_basis=ADDITIVE: not-only construction keeps the term
3. promise_gap([{'promise':'x','backed_by_structure':None,'delivered_fraction':0}]) → VOID, gap_unknown=['x'], gap_units_is='floor'
4. assess('g','m',None,[{'action':'x','acts_on':None}],[{'condition':'c','makes_metric_emerge':True}],[{'variable':'v','entity':'e','direction':'neutral','delay':None}]) → VOID (gauge status unknown, push target unknown)
5. mandate_overlay([{'variable':'lean','rate':'VOID'}],[{'id':'x','variable':'lean','current':1,'limit':2}]) → SUGGESTION/WATCH, rate VOID noted, no TypeError
6. run_capture({'stages':{'S2':{},'S3':{},'S4':{}}}) → S2/S3/S4 DEPENDENCY_BROKEN (needs prior stage)
7. check('procedure', physical_constraint={'what':'','physics':'steel yield'}) → CHOICE (precedent), no STOP, no KeyError; same for omitted what
8. classify('the payload is too heavy') → []; classify('flaw in the steel') → [] (no false class)

DERIVED: the eight reported breaks no longer produce the prior wrong verdicts or exceptions at these heads.

## V2: own boundary probes
OBSERVED:
- capacity(0, 10, False) → VOID (rated must be > 0)
- capacity(float('nan'), 10, False) → VOID (not finite)
- capacity(100, -5, False) → VOID (used >= 0)
- check with what='VOID' or whitespace → CHOICE when class has precedent; no STOP, no exception
NONE_FOUND additional breaks on the fixed paths with the probes tried (0, negative, NaN, VOID, blank, not-only form, substring words).

## V3: what each fix leaves out
OBSERVED (from order and code behavior):
- physical limit not yet tied to a specific barrier (as noted)
- negated barrier mentions ("not a cost issue") still classify on the word
- units not checked in mandate_overlay
- negation scope beyond the not-only form not parsed
VOID: no further gaps found in the eight fixes themselves.

## V4: per break and per PR
1 FIXED
2 FIXED
3 FIXED
4 FIXED
5 FIXED
6 FIXED
7 FIXED (incomplete constraint does not force STOP)
8 FIXED

#981 REVIEW_PASS
#983 REVIEW_PASS
#987 REVIEW_PASS
#988 REVIEW_PASS
#990 REVIEW_PASS

## Execution
OBSERVED: at #990 head, python3 -m unittest ... : Ran 95 tests, OK (skipped=1). Matches expected.

OPEN: remaining GPT scope (external facts, full logic, etc.) unchanged. Preflight G5 on stacked merge commits noted in order, not re-checked here.

log: 2026-12-19 WO-REVIEW981 NOTE-4 OPT-IN Grok Grok-4.7 | V1-V4, all eight FIXED, REVIEW_PASS on five PRs
