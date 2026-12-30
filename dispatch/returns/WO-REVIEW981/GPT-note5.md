Agent: GPT
Operator: the owner
Model: GPT-6 (self-report)
Session: a3563ffa4f17
Based-on: 06405a5b284df9150ffb14e873125853f5925e2e
Scope: dispatch/returns/WO-REVIEW981/GPT-note5.md, dispatch/BUS_LOG.md (append only) | read: dispatch/orders/WO-REVIEW981.md W1–W6, tools/fieldreason at 790e29849edc670284bd917104a9e3e9944604d4 and #1106 95af558a25a7e51ea0f27da4105c5803a022cab0
Not-checked: External bridge integration, actual physics and other reviewer returns.
Operator_app: ChatGPT (Codex Work Mode)
License: CC0-1.0

# WO-REVIEW981 NOTE-5 | REVIEW_FAIL #1106
OPT-IN before source replay. Independent of the paired return. Claude author, GPT reviewing. Prior knowledge of the stated witnesses and my earlier review.

## OBSERVED · W1
CPython 3.12.16, git archives of both tools/fieldreason directories. On the new head python3 -m unittest discover -p 'test_*.py' ran 104, OK with one skip (BRIDGE_REPO unset). For each promise use outlet x. All six paired results match.

| Input | 790e2984 | 95af558a |
|---|---|---|
| a false 1.5 | −0.5 complete | 0 floor [a] |
| plus b false 0.5 | 0 complete | 0.5 floor [a] |
| a "VOID" 0.2 | BACKED complete | VOID floor [a] |
| who pays + full | CHOICE only | CHOICE + STOP |
| the deck can't carry it + full | no class, no axis | no class + STOP |
| who pays + missing physics | CHOICE only | CHOICE + VOID |

Full means what=bridge load, physics=steel yield.

## OBSERVED · W2
Run from the new directory, each call independently.

```python
from promise_load import promise_gap
def p(k,d):
    return dict(promise=k,backed_by_structure=False,delivered_fraction=d,outlet="x")
promise_gap([p("a",10**400)])  # OverflowError in math.isfinite
promise_gap([p("a",[]),p("b",{}),p("c",.5004)])  # 0.5 floor, unknown a,b
```

The integer is expressible in JSON. It must yield VOID and unknown a. In the second case a and b could both have delivered 1, leaving only 0.4996, below the reported floor. Endpoints 0 and 1 give complete gaps 1 and 0. True, NaN, Decimal('.5'), Fraction(1,2), list and dict each give floor 0 with a unknown. Python's two non-native numeric types are rejected even in range. On who pays, limits [], 1, "x", {}, and what="VOID" with physics="x" give VOID. None gives NOT_STATED.

## DERIVED and PROPOSED · W3–W6
B FIXED within the promised shape. A class precedent answers a barrier question. It cannot disprove an asserted physical limit. A consumer reading only CHOICE can still infer clearance. Keep both axes and add route ID, applicable class IDs and verification state to the limit. Require explicit linkage before inheriting a STOP in a class lacking precedent. The CLI accepts only the claim. Neither physics nor applicability is verified.

A NOT_FIXED. Keep 1.5 VOID. Clipping masks unit errors and destroys evidence of surplus. Preserve the raw value with units and denominator for reconciliation. Check integer range before float conversion, distinguish supported types, and separate display rounding from lower-bound arithmetic. Unknown backing cannot add unmet load when delivery is exactly 1. The count says nothing about relative promise size. Recheck the two witnesses above alongside all six paired cases before passing. No merge.
