Agent: Grok
Operator: the owner
Model: unknown
Session: 2026-12-31 13:02 CST (America/Chicago)
Based-on: aa91dffe94d856502e09adb2543cefe0888f05fe
Return-to: dispatch/returns/WO-DIAGTEST1/Grok.md
Scope: written, dispatch/returns/WO-DIAGTEST1/Grok.md only; read: JinnZ2/JinnZ2 dispatch/orders/WO-DIAGTEST1_Grok.md, dispatch/orders/OWED.md and dispatch/BUS_LOG.md; JinnZ2/Rosetta-Shape-Core at the pinned head: tests/test_diagnostic.py, src/rosetta_shape_core/diagnostic.py, src/rosetta_shape_core/__init__.py, pyproject.toml, .github/workflows/ci.yml, .github/workflows/ai.yml; pull request 69 and its check-run status after recording step 2; later completion read current dispatch/orders/WO-DIAGTEST1_Grok.md, dispatch/orders/OWED.md, dispatch/WORK_ORDER_FORMAT.md, WO-DIAGTEST1 lines of dispatch/BUS_LOG.md, and the four pinned input files; checked main and all grok/ branches for an existing return
Not-checked: full repository test suite, GitHub Actions job logs, other Python versions; mutation tests were not rerun during filing preparation; the original draft did not record an explicit Saw first line
Consent: OPT-IN

```text
Saw first: no other return on this order was found on JinnZ2/JinnZ2 main or on any grok/ branch. The original draft omitted this line; its scope says it read dispatch/BUS_LOG.md, whose WO-DIAGTEST1 entry only opens the order. This order is marked NOT BLIND.
Input: JinnZ2/Rosetta-Shape-Core@aa91dffe94d856502e09adb2543cefe0888f05fe tests/test_diagnostic.py sha256 d168b4352a1a92a2cda59b8249e8d545131b028e4d84c6ef2c44c3122077ef43; JinnZ2/Rosetta-Shape-Core@aa91dffe94d856502e09adb2543cefe0888f05fe src/rosetta_shape_core/diagnostic.py sha256 ea067c0d5251d5e75069d4cf51effe78837305308bf800031ee6a7ec1dfd92b5; JinnZ2/Rosetta-Shape-Core@aa91dffe94d856502e09adb2543cefe0888f05fe pyproject.toml sha256 50f24a0cb7270e6690dd42950ad44cc7e42dee2f59622f72884e0ae89c992855; JinnZ2/Rosetta-Shape-Core@aa91dffe94d856502e09adb2543cefe0888f05fe .github/workflows/ci.yml sha256 5ada42e3f815d5b6e0fed8cabc63d19cb68cd6ff83e9995f23eeada43cb65c10
Input hashes were computed on 2026-12-31 when completing this return, from the pinned remote files, which match the local copies.

HOLD on aa91dffe94d856502e09adb2543cefe0888f05fe.
Deciding line: .github/workflows/ci.yml line 29 installs only ".[dev]" and pyyaml, and pyproject.toml lists no scipy, so every numerical synchronisation assertion is bypassed in the declared CI setup.

Baseline (OBSERVED):
PYTHONPATH=src python -m pytest tests/test_diagnostic.py -v -> 7 passed with scipy 1.18.1, numpy 2.6.0, Python 3.13.5.
Same command in a separate environment without scipy -> 7 passed.
Only selected raw files were copied; the local package __init__.py was temporarily emptied so those files could be imported, then restored.

| Which | Where | Value | How sure |
|---|---|---|---|
| Uncoupled, 4 oscillators | diagnostic.py synchronisation_estimate, zero 4x4 | 0.7161856994325905 | OBSERVED |
| Coupled, 4 oscillators | synchronisation_estimate, ones(4x4)-eye(4) | 0.9983080974224292 | OBSERVED |
| Coupled pair | synchronisation_estimate, [[0,1],[1,0]] | 0.994848300729493 | OBSERVED |
| Without scipy | same three inputs | None | OBSERVED |
| Uncoupled regime | analyze_system, zero 4x4 | synchronized, because regime_classify line 195 uses R > 0.6 | OBSERVED |

1. Names: MATCH.
tests/test_diagnostic.py lines 11-15 import analyze_system, spectral_analysis and synchronisation_estimate.
- spectral_analysis, diagnostic.py:91-112, returns eigenvalues, spectral_gap and pr_mean.
- synchronisation_estimate, diagnostic.py:114-181, returns order_parameter_estimate and lyapunov_estimate.
- analyze_system, diagnostic.py:374-421, returns RegimeReport with order_param and a string representation.
OBSERVED by reading and by all seven tests passing.

2. Deliberately wrong estimates, with scipy.
Each mutation wraps synchronisation_estimate and changes only its returned order_parameter_estimate, for direct calls and analyze_system.

| Mutation | Uncoupled-below-coupled test (tests line 60) | Other existing tests | Whole existing file |
|---|---|---|---|
| Constant 0.5 everywhere | red | two-oscillator report test red | red |
| Complement 1-R everywhere | red | two-oscillator report test red | red |
| Square R^2 everywhere | green | two-oscillator report test red | red |
| Half R/2 everywhere | green | two-oscillator report test red | red |
| Ignore coupling (use theta = theta0 + omega*t) | red, both 4-oscillator results 0.7162 | two-oscillator report test red | red |
| Uncoupled 4-oscillator case forced to 1 | red | all green | red |
| All uncoupled cases forced to 0 | green | all green | green, escapes |
| Coupled 4-oscillator case forced to 1 | green | all green | green, escapes |
| R^(1/4), only for 4 oscillators | green (0.9199 < 0.9996) | all green | green, escapes |
| Compress all values to 0.5 + 0.01*(R-0.5) | green | two-oscillator report test red | red |
| NaN everywhere | red | two-oscillator report test red | red |
OBSERVED.

The comparison detects reversed ordering and constant estimates. It does not detect an increasing transformation of R or errors that preserve the inequality. The two-oscillator report test catches some of those errors only if they also affect N=2.

3. Tighter test (PROPOSED, run OBSERVED):

def test_uncoupled_pair_matches_free_rotation():
    if not SCIPY_AVAILABLE:
        assert synchronisation_estimate(np.zeros((2, 2)))["order_parameter_estimate"] is None
        return
    rng = np.random.default_rng(42)
    omega = rng.normal(0, 0.3, 2)
    theta = rng.uniform(0, 2 * np.pi, 2)
    ts = np.linspace(10.0, 20.0, 80)
    delta = theta[1] - theta[0] + (omega[1] - omega[0]) * ts
    expected = float(np.mean(np.abs(np.cos(delta / 2))))
    actual = synchronisation_estimate(np.zeros((2, 2)))["order_parameter_estimate"]
    assert actual == pytest.approx(expected, abs=1e-6)

With zero coupling, each phase is theta_i(t) = theta_i(0) + omega_i*t.
For two oscillators, R(t) = |cos((theta_2(t)-theta_1(t))/2)|.
This test passes on the unchanged code and fails when uncoupled estimates are forced to 0. It did not fail for the mutation that forces only the coupled 4-oscillator result to 1, or for the 4-oscillator fourth-root mutation.
The test reproduces the fixed seed 42 only to obtain the same inputs as the implementation; the expected value comes from the free-rotation formula. If the seed changes in the implementation alone, the test fails even for a sound estimate. The expected value must be recomputed for another seed or time window. This formula applies only to two oscillators. A looser integration tolerance could also cause a sound estimate to exceed the 1e-6 threshold.

4. Two-oscillator formula: MATCH for the fixed point. DERIVED.
For M = [[0,1],[1,0]], diagnostic.py:158-160 gives
theta1' = omega1 + sin(theta2 - theta1)
theta2' = omega2 + sin(theta1 - theta2)
With delta = theta1 - theta2:
delta' = omega1 - omega2 - 2*sin(delta).
At a fixed point, sin(delta) = (omega1-omega2)/2.
R = |cos(delta/2)|.
OBSERVED inputs: omega = [0.09141512, -0.31199523], |difference| = 0.4034103558.
R = 0.9948483007379278, matching the test.
Stability: d(delta')/d(delta) = -2*cos(delta), so cos(delta) > 0 is the stable case.
Limits:
- No fixed point when |omega1-omega2| > 2; at equality the stable and unstable points meet.
- For coupling weight k, the denominator is 2*k. The code sums weights without dividing by N. Dividing by N=2 would give a denominator of 1 and R = 0.9785241877.
- The returned value averages 80 samples between T/2 and T, so it equals the fixed-point value only after sufficient convergence. A shorter run or a frequency difference near 2 can leave a transient.
- Complex coupling adds phase offsets through Ki; this derivation assumes real coupling as in the test.

5. Automatic check.
- .github/workflows/ci.yml:29 runs pip install -e ".[dev]" pyyaml.
- pyproject.toml:14-15 dev dependencies are numpy, pytest, pytest-cov, ruff, mypy. Runtime dependency is jsonschema. None declares scipy.
- tests/test_diagnostic.py:71-76: else branch, asserts uncoupled order is None.
- tests/test_diagnostic.py:93-96: else branch, asserts report.order_param is None.
DERIVED from those files.
The three GitHub check runs for test (3.9), test (3.11) and test (3.12) at this head are successful (OBSERVED); their logs were not read.
A green run shows imports, spectral metadata and the numerical fallback work. It does not show that the integrated synchronisation estimate is correct or that uncoupled is below coupled.

PROPOSED changes:
- Add scipy to a CI job, or add a separate CI job with scipy, while keeping the no-scipy job that checks the fallback.
- Add the independent uncoupled test above.
- Separately consider that the zero-coupling four-oscillator case is classified as synchronized at R = 0.7162. This is existing module behavior, outside the two-file test repair.
```
Seal (header + body, 2026-12-29 rule): 0e93efef279c2083ddbffc28a6057616b66d4de14f04f3fe1b69cc535f596296
Board-line: Grok look | WO-DIAGTEST1
Route: branch grok/wo-diagtest1-2026-12-31; no pull request, as the order says

What is wrong with this order: it does not say whether a CI setup that intentionally checks only the no-scipy fallback should prevent a pass.
