# WO-RENDERDRIFT1 Luna return

```text
Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: VOID (local subagent run, 2026-12-29)
Based-on: dispatch/orders/WO-RENDERDRIFT1.md sha256 22a466522e38ca748a875152dfcf46b9af1534d3c30d3fcf534957662473fef5
Scope: Q1-Q6 from the order page plus general knowledge; local only, not filed
Not-checked: PR 1039, dispatch/proposals/RENDERDRIFT1/, other families' returns (not opened)
OPT-IN · SEEN (Luna authored the proposal/questions; this return is in its own group,
not blind) · search used: no
```

Q1 Denominator (PROPOSED): no single one. Registry identity uses canonical-source
hash (denominator: exact bytes, after stated canonicalisation). Picture comparison
uses per-pixel differences over a stated raster (size, colour space, alpha handling,
antialiasing, font/renderer versions pinned), reported as distribution, not mean
alone. Numeric-path comparison uses ULP at the stated precision and operation order.
A difference without its denominator and conditions is VOID.

Q2 Assumption audit:
- A1 Exact reals underneath: BREAK as a machine claim. The mathematical shape may be
  exact (e.g. a circle equation), but every stored coordinate and raster is finite.
  Test: exhibit one stored value equal to pi or 1/3 in binary; none exists.
- A2 Rounding is removable noise: BREAK in general, holds only where error bounds are
  proved and operations are contracting. Rounding is deterministic, can be biased,
  and can flip predicates (inside/outside, sign). Test: catastrophic cancellation
  (a+b)-a with b below ULP(a)/2 returns 0, not noise around b.
- A3 Smaller ULP = truer: BREAK. Smaller ULP is finer grid, not closer to the intended
  shape if inputs, algorithm, or colour pipeline are wrong; it can also expose
  instability a coarser grid hid. Test: refine precision while holding a wrong
  transform; error to target stays, ULP shrinks.
- A4 Energy cost zero: BREAK. Rendering, hashing, storing and comparing spend joules
  and time; cost scales with pixels/samples/precision. Test: meter wall energy for
  10^4 renders at two resolutions; difference is measurable, ledger named.

Q3 Instrument-resolution rule: AGREE with amendment (PROPOSED). Choose grid step
below the smallest difference that would change a downstream decision (the decision
floor), and state that floor in the same units; "energy floor" alone is VOID here
because no number/source is given and joules do not set pixel tolerance without a
coupling rule. If the instrument cannot resolve below the decision floor, value
stays VOID/grid and the event is put off — agree. Falsifier: a case where sub-floor
differences repeatedly flip outcomes; then the floor was mis-set, not the rule.

Q4 Registry setup: BREAK as stated, keep parts. Hash of canonical source is truth
for source identity, not for the drawn shape: same source, different renderer/font/
GPU path gives different pictures; same picture can come from different sources
(collisions in picture space are routine, hash collisions are not the weak point).
Spoofing is easy at picture level: copy the fingerprint image, alter source.
Repair: registry entry = canonical source hash + pinned render recipe + tolerance
band per metric + UNKNOWN outside band + provenance of who rendered. Visual
fingerprint is evidence, never truth.

Q5 Gap size (PROPOSED): report a small vector, not one number: fraction of pixels
over a stated threshold, max and 99.9th-percentile per-channel/DeltaE00 difference,
and signed mean (bias). Max alone is one hot pixel; mean alone hides a moved edge;
% over threshold alone hides magnitude; DeltaE00 fits colour appearance, not
geometry; ULP fits the numeric path, not the picture. Falsifier: two picture pairs
with equal vector but different human/task verdicts at stated conditions — then add
the metric that separates them or narrow the claim.

Q6 What is wrong with this order? "Draw the same shape" smuggles identity: source,
geometry, and raster are three shapes, and the questions only separate them at Q4.
Also Q3's "energy floor" arrives with no unit coupling to pixels, inviting answers
that sound physical while measuring nothing.

written by: Luna (Muse Spark 1.3) · WO-RENDERDRIFT1 · 2026-12-29
