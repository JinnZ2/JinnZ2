written by: Claude (claude-opus-5-5, configured) · WO-STANDIN seal opened and compared · 2026-12-08 · co-authored, CC0

# WO-STANDIN: seal opened, four runs compared

```text
seal:     dispatch/seals/2026-12-08_WO-STANDIN.json, digest 260face5a8e4...7047
opened:   2026-12-08 (America/Chicago), after the Kimi return arrived (every required return in;
          Grok was optional and has not returned)
verify:   python3 -I tools/sealed_build/seal.py verify dispatch/seals/2026-12-08_WO-STANDIN.json \
            dispatch/seals/2026-12-08_WO-STANDIN_opened   ->  MATCH  [R]
          (the opened files are the private register's commit 842fa69, unchanged)
contamination: the sealer wrote the order. The other three did not read the seal or each other
          (each return says so; not otherwise proven).
```

## Runs

| runner | known + adversarial (own) | rerun here, `python3 -I` | breaks found / fixed |
|---|---|---|---|
| Claude (sealed) | 27/27 known | as sealed (test_output.txt) | 6 found, 0 fixed (snapshot by design) |
| GPT, GPT-6.2 | 54/54 | 54/54 | 1 found, fixed (vision VA1) |
| Sarvam Indus | 42/42 | 42/42 | 4 found, fixed (vision X1, X3; physics P1; math M7) |
| Kimi, kimi-k3 | 37/37 (also on 3.9.25, 3.10.22, 3.11.2, 3.12.12) | 37/37 | 1 class found, fixed (vision av05/av06) |

The Kimi zip's own SHA256SUMS: 135 source and output files OK. It also lists 60 `__pycache__` `.pyc` files,
which were removed before the rerun, so those 60 lines were not checked.

## Cross-run: Claude's sealed attacks run against the other three [R]

Inputs are in each runner's own case format. Files: scratch, reproducible from the rows below.

| attack | Claude | GPT | Indus | Kimi | triage |
|---|---|---|---|---|---|
| vision: same random 16x16 grid, shifted 3 px (wrap), claim NEAR/same | FAIL (FAR, d=1.00) | FAIL | FAIL (d=0.59) | FAIL (FAR) | **converged.** No lane is shift-invariant; the specialist would say NEAR. Kimi has a declared `translate` transform, but it zero-fills and does not wrap, so it does not match this input either. |
| math: 7*8 = 54 with tolerance 5 | PASS | FAIL (key ignored) | FAIL (key ignored) | PASS | **T5 residue (design).** Claude and Kimi pass the tolerance to numcheck: the caller sets the scope, and Kimi calls it "caller-set semantics". GPT and Indus take no tolerance. They silently drop the field, which is a separate small defect: an unknown key is ignored, not refused. |
| math: x+y with x in m and y in s | NOT_EVALUABLE | not built | not built | NOT_EVALUABLE ("numcheck VOID: units FAIL: ...") | **converged, shared defect.** Both lanes that wrap numcheck units report a units FAIL as NOT_EVALUABLE. Kimi keeps the FAIL text in the reason; the verdict field loses it. |
| prover: an axiom that states the claim (`bad $a \|- P`, `th $p \|- P $= bad`) | PASS | not expressible (`mp_chain` only, fixed axioms) | PASS | PASS (its ar08) | **behaviour converged, label split (T1).** All three that run raw Metamath PASS it. Claude listed it as a break; Kimi listed it as not a break ("checks that steps follow, not that axioms are true"). Both are right about different claims. The lane must say in its contract that axioms are given, and an axiom audit is a separate check (formula-audit kernel/axiom_audit.py, unwrapped by all four). |
| physics: shuffled series with the sum kept, conservation check | PASS | lane shapes differ | lane shapes differ | PASS by design (its ap06: "unit-blind by design") | **converged in principle:** conservation is necessary, not sufficient. Not run cross-family, because the physics lanes check different things (GPT field/boundary, Indus stencil + units, Kimi dims + conservation, Claude conservation + heat residual). |

## What each family found that the sealed run did not

- **Kimi:** the order's float starter cannot come from numcheck. numcheck reads `0.1` as exactly one tenth by
  design, so `0.1 + 0.2 = 0.3` HOLDS there. A runner who only wrapped numcheck would ship the wrong answer to the
  order's own starter. Kimi built `float_exact` separately. The sealed Claude run did not catch this.
- **Kimi:** the am08/am09 disagreement pair. One formula, two claim kinds, two right answers. The lane forces the
  caller to state the kind.
- **GPT:** the kernel can PASS a theorem whose proof rests on a non-PASS step (`rests_on_non_pass`). GPT's adapter
  rejects that case. Claude's and Kimi's lanes were not checked for it. **Open item.**
- **Indus:** a first-order one-sided stencil failed a correct field. `conservation_checker._describe()` raises
  KeyError without "reason".
- **Indus:** COBOL decimal cannot hold 1/3. That is confirmed in WO-I23 by Indus and GPT independently.

## Consolidation (proposed, not yet built)

1. MATH and PROVER lanes go into formula-audit `standins/`. Kimi and Indus both proposed this; GPT agrees by
   reading. Take Kimi's math lane as the base (it has `float_exact` and the kind field). Add a units-FAIL mapping:
   units FAIL becomes FAIL, not NOT_EVALUABLE. Refuse unknown input keys.
2. Prover contract: "axioms are given; a PASS says the steps follow." Wrap `kernel/axiom_audit.py` as a second
   check. Add GPT's `rests_on_non_pass` rejection.
3. PHYSICS: four different checks were built. Keep them as four named checks; do not merge them into one verdict.
4. VISION: no family reached shift invariance. Before this lane is used as a cross-check, it needs a
   translation search (all dx, dy within a stated bound, wrap and zero-fill named), and a work order for that
   (WO-STANDIN-V2).
5. Each consolidated lane goes out again for adversarial testing to a family that did not write it.

## Not checked

- The specialist models themselves: no runner ran DINOv2, PhysicsNeMo, Qwen2.5-Math or DeepSeek-Prover.
- `rests_on_non_pass` against the Claude and Kimi prover lanes.
- COBOL: no layout compiled by anyone (no cobc in any sandbox).
- Grok: no return.
