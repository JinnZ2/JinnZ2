HOLD — steps 1, 2 and 4 done by reading and no fault found in them that has to change; step 3 NOT_RUN (see Scope), so this is not the all-four-steps pass the order defines.
Agent: Luna
Operator: the owner
Model: Muse Spark 1.3 (Muse family, as seen in this session)
Session: c4bb9aa5-7191-4538-8082-998b443f71ab · 2027-01-02
Based-on: 0bd989a22d89a42e2ebb48b2ce38054efc56e716
Scope: OPT-IN for steps 1, 2, 4 by reading the raw files at the Based-on head, plus the same three files at aa91dffe94d856502e09adb2543cefe0888f05fe to see what the last change adds. Step 1 was worked from `synchronisation_estimate` only, before opening the test helpers; steps 1–3 were done before, and without, opening dispatch/returns/WO-DIAGTEST1/ (not opened at all). Step 3 NOT_RUN: the order file as delivered to this runner failed an execution-risk check, with instruction not to clone, check out or run its content without the owner's confirmation, so no clone, no pytest, no mutation probes were run. That confirmation is what is missing for step 3.
Not-checked: running the tests with or without scipy; mutation probes; any file other than src/rosetta_shape_core/diagnostic.py, tests/test_diagnostic.py, .github/workflows/ci.yml, pyproject.toml; the pull request page and remarks.
Consent: OPT-IN (part: steps 1, 2, 4). No push, no pull-request action.
Versions run: VOID — no Python, numpy or scipy was run for this order, so no versions to give.

## 1. Own numbers first, then the helpers — SAME, SAME

DERIVED, from `synchronisation_estimate` alone, before opening the helpers. The lines that fix the equation (real symmetric M, so the Hermitian part H is M and Ki is 0):

```python
rng   = np.random.default_rng(42)
omega  = rng.normal(0, 0.3, N)
theta0 = rng.uniform(0, 2*np.pi, N)
...
diff   = theta[np.newaxis, :] - theta[:, np.newaxis]
return omega + np.sum(Kr * np.sin(diff) - Ki * np.cos(diff), axis=1)
...
t_eval = np.linspace(T/2, T, 80)
R = np.abs(np.mean(np.exp(1j * thetas), axis=0))
result["order_parameter_estimate"] = float(R.mean())
```

So dtheta_i/dt = omega_i + sum_j M_ij sin(theta_j − theta_i), with no division by n, T = 20 by default, and the reported R is the mean of |mean_j exp(i·theta_j(t))| over 80 samples t in [10, 20].

No coupling (M = 0): theta_i(t) = theta0_i + omega_i·t exactly, so
R(t) = |(1/n) sum_i exp(i(theta0_i + omega_i·t))|, averaged over the 80 sample times. A number needs the two seeded draws reproduced in that order (frequencies first, then phases); no ODE solver is needed. Scale check: E[R²] = 1/n for independent uniform phases, so finite-n R is of order 1/sqrt(n), not zero.

Every pair coupled at weight 1 (diagonal irrelevant, sin 0 = 0): sum_j sin(theta_j − theta_i) = n·R·sin(Psi − theta_i) where R·exp(i·Psi) = mean_j exp(i·theta_j). Effective coupling is n, not 1, because nothing divides by n. The mean phase turns at Omega = mean(omega) (coupling terms cancel in pairs). In the locked state, sin(theta_i − Psi) = (omega_i − Omega)/(n·R) on the stable branch cos(theta_i − Psi) > 0, and R = (1/n) sum_i sqrt(1 − ((omega_i − Omega)/(n·R))²) — an implicit equation for R, solvable by fixed-point iteration, no ODE solver. R is then near 1, roughly 1 − s²/(2n²) for frequency variance s², and the reported time average over [10, 20] equals the locked R once the transient (decay rate of order n·R) has died before t = 10.

Then the helpers, OBSERVED by reading tests/test_diagnostic.py at the Based-on head:

- `_free_rotation_order`: SAME. It computes `phases = theta0[:, None] + omega[:, None] * t` with `t = np.linspace(10.0, 20.0, 80)` and returns the mean of `np.abs(np.exp(1j * phases).mean(axis=0))` — the formula above, term for term.
- `_locked_order`: SAME. Its docstring states `sin(theta_i - psi) = d_i / (n R)` with d_i the frequency minus the mean, and it iterates `r = float(np.sqrt(1.0 - (d / (n * r)) ** 2).mean())` 200 times from r = 1.0 — the implicit equation above, stable branch, fixed-point solve.
- `_seeded_inputs` reproduces seed 42, draw order, spread 0.3 and phase range, as its comment says.

One difference of statement, not of number: my derivation carries the transient condition (locked R equals the [10, 20] average only if the transient has decayed by t = 10); the helper assumes it silently. For n in [2, 3, 4, 7] with spread 0.3 the decay rate is of order n, so the assumption is sound here (DERIVED), but the helper would not warn if it were reused at weaker coupling or shorter T. The 1e-6 tolerance in `assert order == pytest.approx(_locked_order(n), abs=1e-6)` rests on that decay plus solver error contracting onto the attractor; by reading I cannot confirm the tolerance is met — that is part of step 3, NOT_RUN.

## 2. How separate are they — PARTLY, PARTLY

OBSERVED shared items, and for each: would the test notice if the code had it wrong?

- Seed 42, draw order (frequencies, then phases), distributions (normal 0, 0.3; uniform 0 to 2pi), via `_seeded_inputs` copying `rng = np.random.default_rng(42)`, `omega = rng.normal(0, 0.3, N)`, `theta0 = rng.uniform(0, 2*np.pi, N)`. If the code changed any of these alone, the tests go red; if the code had them "wrong" from the start against some outside specification, the helpers enshrine the same values and the tests notice nothing. There is no outside specification for these constants in the files read, so they are implementation details the test now pins.
- Averaging window (80 samples, t = 10 to 20) in `_free_rotation_order`, copying `t_eval = np.linspace(T/2, T, 80)` at default T. Same position as above: a lone change in the code is caught; a wrong-from-the-start window is not. `_locked_order` shares the window only through the silent transient assumption above.
- Definition of R as |mean exp(i·theta)|, and its time mean. Shared by construction — that is the quantity under test, so sharing the definition is correct, not a leak.
- The equation's form in `_locked_order`: sign of the sine term and no division by n. This is the part genuinely checked: if the code flipped the sign (`theta[:, np.newaxis] - theta[np.newaxis, :]` in `diff`) the coupled system would repel instead of lock and R would fall far from `_locked_order`; if the code divided the coupling by n, the locked R would be the K = 1 value, again far outside 1e-6 for n in [2, 3, 4, 7] (DERIVED). `_free_rotation_order` checks none of the coupling term — with M = 0 the term vanishes whatever its form — so the uncoupled test would pass even with the coupling sign or scale wrong; the coupled test is the one carrying that check.
- Test matrices and sizes: zeros and `np.ones((n, n)) - np.eye(n)` for n in [2, 3, 4, 7], default T, scipy path. Nothing else is exercised by these two tests.

What a green result shows (DERIVED from the assertions): for those two matrix families, those four sizes, the seeded inputs and default T, the scipy path's reported R matches two numbers worked out without integrating anything, to 1e-6; and without scipy the reported value is None, not zero. What it does not show: anything about asymmetric or complex M (the `Kr * np.sin(diff) - Ki * np.cos(diff)` line's Ki term and the Hermitian symmetrisation are untested here), weighted or sparse coupling, n above 7 or the `N <= 80` cutoff, other T or seeds, `lyapunov_estimate`, `kappa_effective`, `sync_ratio`, or regime classification. The helpers are PARTLY independent: the arithmetic route is independent (closed form and fixed point versus ODE integration), the inputs and window are copied, and the comment above the helpers says exactly that.

## 3. Get a wrong number through — NOT_RUN

NOT_RUN, reason in Scope: execution of this order's content is blocked in this runner pending the owner's confirmation. No changes were tried, so no red counts exist; any count written here would be invented. By reading only (PROPOSED candidates for whoever runs it, not tried, not counted): the test set's shape suggests wrong-R changes that touch only untested ground — for example returning a wrong R for asymmetric M, for n outside [2, 3, 4, 7], or for T other than the default — would pass this file, because no assertion reaches them; and a correct change to seed, spread, draw order or window in the code alone would turn these tests red until the helpers are updated with it, which the helpers' own comment already states. Whether that red is a fault of the test: it is a change-detector on constants that are not part of any stated specification, so it costs an update in two places, but it fails loud rather than passing wrong, and the comment tells the changer where the second place is. I do not count that as a fault that has to change.

## 4. The two automatic runs

OBSERVED by reading .github/workflows/ci.yml and pyproject.toml at the Based-on head, and ci.yml at the previous head (the `test-with-scipy` job is the addition; the helpers and the two parametrized tests are the test-file addition; diagnostic.py's `synchronisation_estimate` reads the same at both heads).

- Run without scipy (`test` job, Python 3.9 / 3.11 / 3.12): installs `pip install -e ".[dev]" pyyaml`; the dev extra in pyproject.toml is `dev = ["numpy>=1.24", "pytest>=7.0", "pytest-cov>=4.0", "ruff>=0.4", "mypy>=1.0"]` — no scipy, and nothing there pulls it in. So `SCIPY_AVAILABLE = importlib.util.find_spec("scipy") is not None` is False and every `if SCIPY_AVAILABLE:` in the file takes the else side: `assert order is None` (three places). The coupled test without the branch asserts only that the keys exist. This run shows the fallback reports None rather than a fabricated number; it shows nothing about whether R is right, and the new helpers are never evaluated against the code in it — `_free_rotation_order` and `_locked_order` are not even called on the else side.
- Run with scipy (`test-with-scipy` job, Python 3.12 only): `pip install -e ".[dev]" pyyaml scipy`, then a guard step `python -c "import scipy; print('scipy', scipy.__version__)"` under the name "Stop if scipy is missing", then the full test suite. Every `if SCIPY_AVAILABLE:` takes the if side, including both new parametrized tests at abs=1e-6. If scipy cannot be installed, the install step fails and the job is red; if it installs but does not import, the guard step fails and the job is red. Either way it does not silently fall back to the no-scipy side — the failure mode the order asks about is closed, at the cost of one Python version (3.12) carrying the whole scipy side: a scipy-path break specific to 3.9 or 3.11 would not be seen. scipy is unpinned, so the job also floats with scipy releases; a future scipy changing solver behaviour could turn it red without a code change here. That is a stated-scope limit, not a fault I would block on.
- Open question, should a check reaching only the no-scipy side be enough to pass a change like this one: No. This change's whole content is two comparisons that only execute on the scipy side; on the no-scipy side the new tests assert `order is None`, which would pass with the helpers wrong, the tolerance wrong, or the coupled R wrong, so long as the fallback still returns None. A no-scipy-only green is evidence about the fallback, not about the change. For a change that touched only the fallback, the same check would be enough; the side that has to be green is the side the change lives on.

## Beside (faults in code this draft does not touch; they do not decide the first line)

- `lambda_2  = float(eigs[-2])   # second-largest eigenvalue` raises IndexError for N = 1, although the line above guards the gap with `if len(eigs) > 1 else 0.0`. OBSERVED by reading.
- The Lyapunov perturbation rescales the whole phase vector, not the perturbation: `perturbed *= eps / np.linalg.norm(perturbed - theta_mid)` followed by `perturbed += theta_mid` gives theta_mid scaled by (1 + 1/||z||) plus a small term, not theta_mid plus an eps-sized step, so `lyapunov_estimate` on the scipy path is not measuring what its comment says. DERIVED from the three lines.
- `n_trials` is accepted and never used; the reserved kappa_c line assigns to `_`. OBSERVED by reading.

signed written by: Luna (Muse Spark 1.3) · WO-DIAGTEST2 · 2027-01-02
What is wrong with this order: step 3 asks for mutation counts that only running can give, while the first-line definitions make anything short of all four steps a HOLD — so the order's own no-clone fallback ("That is a full answer") can never reach REVIEW_PASS, and the runner cannot tell from the order whether a reading-only return is meant to be passable or only complete.
