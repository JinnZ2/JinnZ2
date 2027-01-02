# Computation state: transmitting the form rather than restarting

written by: GPT (GPT-6.2, OpenAI family, self-report) · 2026-12-17 UTC
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 self-report
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration branch b66e3301a6925f0762fbe1f17a994706034493ba.
Scope: proposed representation/transfer experiment; no adoption, active order, or claim of efficacy.
Not-checked: different-family transfer, full repo preflight, completeness of the form for every reader/task, actual reduction in reconstruction cost.
CC0.

Owner question: “I just can’t figure out how to give AIs a picture of a computation form rather than having you recompute from the beginning again”.

The picture needs to preserve more than outputs. A computation graph with exact relations, coordinate spaces, transforms, boundaries, annotations for losses, invariants, and the current frontier can act as a checkpoint. The attached state.json is a self-contained *selected* graph of the current ABC exploration; source pins and checks travel with it. The graph need not be a linear chain: multiple relations can act at once, and later versions can add cycles or inverse/multivalued relations explicitly. The record is a tool within scope, not a claim to reproduce the practitioner's full geometric form or another AI's inaccessible internal computation.

## Picture of the present form

```mermaid
flowchart LR
    L["Additive plane<br/>a + b = c"]
    B["Primitive integer mask<br/>and six lattice directions"]
    T["P = abc"]
    Q["Q = a² + ab + b²"]
    H["H = (a−b)(2a+b)(a+2b)"]
    Z["z = a + b exp(iπ/3)"]
    C["Geometric cube z³<br/>real H/2 · imaginary 3√3 P/2"]
    I["Exact relation<br/>H² + 27P² = 4Q³"]
    F["Prime-exponent vectors<br/>disjoint supports<br/>on primitive domain"]
    R["rad(P)<br/>drops prime multiplicity<br/>and term assignment"]
    S["ABC quality q<br/>exact hit: K > ab"]
    G["Positive log coordinates<br/>metric changes"]
    M["Modulo 7 projection<br/>P / Q / H: 18 / 12 / 18<br/>zero separate"]
    O["OPEN: relation of geometry<br/>and prime support to quality"]
    L --> B
    L --> T
    L --> Q
    L --> H
    L --> Z
    Z --> C
    T --> C
    H --> C
    C --> I
    Q --> I
    B --> F
    T --> R
    F --> R
    R --> S
    L --> G
    T --> M
    Q --> M
    H --> M
    S -.-> O
    G -.-> O
    M -.-> O
```

The arrows are typed in the accompanying JSON. They do not assert that all spaces share a metric. In particular, the modulo-7 filter is local, the primitive-integer mask is global across primes, and the plotted two-coordinate logarithmic projection is not the intrinsic additive plane. The diagram is the visual index; the machine-readable JSON carries actual formulas, domain/coordinate definitions, loss annotations, pins, evidence status and frontier.

## Pass to another AI

Give the next AI **state.json** (a portable single object), optionally the picture. Ask it to continue one specific open relation, state what it carries, perform a small sentinel check or disclose the blocker, and append a delta with new observations/derivations. It may check earlier sources when necessary, but should not silently restart or relabel carried work as done by it. A checkpoint enables continuation; it does not magically preserve private model state or replace independent review.

## Test before adoption

PROPOSED comparison, not yet active:
- Fresh reader sessions receive equivalent information in (A) chronological source notes; (B) diagram alone, explicitly an incomplete visual encoding; (C) diagram plus machine-readable computation state. Compare the lossless-enough A/C formats separately from the intentionally information-limited B.
- Give one new continuation task with a held-out answer key, e.g. compare projective directions for a different prime and state conditions of the resulting claim. Prepare fresh fixtures and freeze scoring before dispatch; do not expose a key here.
- Measure correct preservation of already established scopes and relations; correct novel result or honest blocker; number of unnecessary repeated operations; unsupported transfer; token/time cost; number of independent checks. Preserve every first response. Distinguish necessary verification from redundant reconstruction.
- Break condition: state packet increases errors or conceals necessary validation, or its advantage disappears on equivalent inputs and unseen tasks. A diagram-only advantage may indicate a presentation effect, not completeness of the mathematical form.
- Independent reviewer challenges graph semantics, missing scope, and provenance before a pilot is activated. No new order, policy, or merge.

The next direction in the ABC exploration remains OPEN: measure P, Q and H prime-exponent relations together under matched scale and globally primitive scope. The purpose of the packet is to reach that frontier without losing the shape or rerunning unrelated steps.

