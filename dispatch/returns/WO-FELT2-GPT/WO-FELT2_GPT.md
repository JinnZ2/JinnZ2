# WO-FELT2 — GPT return

```
Agent: GPT
Operator: ChatGPT app — one downloadable Markdown file
Model: GPT-6.2 (self-reported; exact snapshot not exposed)
Session: none (fresh chat)
Addressee: GPT
Runner: GPT-6.2 (self-reported)
Relay: owner
Authenticated: UNKNOWN
Based-on: JinnZ2/ai-human-audit-protocol @ e2c59274fa9345fb6608036b19aca1eca57c1383
          merge PR #59, claude/felt-void-bridge
Read: JinnZ2/JinnZ2 @ 42e4a9ce9c7a36ff7bddb7bca96efb21d1751acd
      dispatch/returns/WO-FELT-INDUS/WO-FELT_Indus.md (complete)
      dispatch/returns/WO-FELT-INDUS/CLAUDE_NOTE.md (complete)
      AGENT_ROUTINE.md (including provenance and handoff)
      ai-human-audit-protocol: consortium/embodied_sensor.py,
      consortium/kfc_runtime.py (felt_sensor and query),
      tests/test_kfc_runtime.py, conftest.py, pyproject.toml, AGENT_RULES.md,
      CONTRIBUTING.md, CLAUDE.md (opening project and structure sections),
      consortium/CLAUDE_REQUIREMENTS.md (opening requirements)
Scope: new consortium/felt_reading.py and tests/test_felt_reading.py,
       local branch gpt/consortium/felt-reading only; no commit, push, post or merge
Not-checked: organisms, biological reference intervals, source literature,
             E2, independent review, external CI, open PR overlap.
Relayed-from: owner (WO-FELT2)
License for new work: CC0-1.0
Status: BUILT / E1 PASS (conditional on constructed stage evidence) /
        full local suite PASS / biological validation OPEN
```

## Reading block

- **OBSERVED:** both requested shallow clones succeeded. Source head is exactly the PR #59 merge. The drift-only sensor reproduces the four Appendix A coherence values on the reconstructed fixture series (raw output below). It still collapses B and D and ranks C lowest. No edit to that sensor, its 0.35 cut, or the bridge was made.
- **DERIVED:** signed displacement from a separately declared reference, and a terminal motion direction, distinguish recovery from a stationary off-reference reading. Excursion bounds preserve signed path information even after return. A flat output is not sufficient evidence that an internal operating target moved.
- **PROPOSED / EXECUTED ON CONSTRUCTED FIXTURES:** the separate dataclass reader, six-row assembly, explicit partial VOID reasons, and compatibility projection. The range-state ordering and mixed-VOID policy below are implementation choices, not physiological calibrations.
- **OPEN:** all numerical decisions in WO-FELT §6 rows 14–17, the choice of cortisol peak window, genuine stage evidence, any tolerance for measurement noise, and biological applicability. No operational cut installed for any of them; no claim of physiological validity.
- **FALSIFIER:** B and D collapse or C is not MANAGED under the stated constructed inputs; a resampling of the same piecewise-linear path changes the triple; missing calibration manufactures a known slot; or an absent row becomes coherent. A stronger, unrun test would require independently measured biological stages and calibrated reference windows.

## E1 result — conducted

Input reconstruction: Appendix A gives drift summaries rather than complete arrays for A and C. The endpoints and descriptions are preserved; A and C interior values are explicitly constructed, not recovered from Indus's raw script. B is given in §5; D is flat at 1.6. Equal 0–4 s windows, step 1 s; reference setpoint 0, actual operating setpoint 0 (held fixed by the fixture); reference interval [-0.05, 0.05] constructed solely to keep C's 0.1 outside; tau = 3 s, k = 2, hence k·tau = 6 s; onset at 0 s, synthetic balance = False (no imbalance), overload duration = None. These are supplied fixture inputs, not estimates or selections of biological cuts.

| Series | Samples | Stage | Direction | Range state | Signed terminal amplitude |
|---|---|---:|---|---|---:|
| A | 0, 0.8, 1.6, 1.6, 1.6 | 1 | VOID (flat off setpoint) | ALLOSTATIC_STATE | 1.6 |
| B | 0, 1.6, -1.6, 1.6, 0 | 0 | AT_SETPOINT | IN_RANGE | 0 |
| C | 2, 1.5, 1, 0.5, 0.1 | 2 | TOWARD_SETPOINT | MANAGED | 0.1 |
| D | 1.6, 1.6, 1.6, 1.6, 1.6 | 4 | VOID (flat off setpoint) | ALLOSTATIC_STATE | 1.6 |

**PASS, conditional on caller-supplied constructed path-stage evidence:** four distinct triples; C, D and B satisfy the specified range-state criteria. B's excursion flag is True and signed min/max relative to 0 = (-1.6, 1.6). D's amplitude is 1.6, not zero. Stage numbering in this test is assigned by the transparent fixture-only path function in the test file (baseline returned/onset observed/return underway/persistent flat). It is not a physiological stage classifier. A and D both end flat; without the supplied stage labels their triples coincide. The added test demonstrates that limitation explicitly; the observed min/max still differ. Thus E1 establishes representational separation with the stated stage inputs, **not autonomous biological stage inference**. No fabricated stage is assigned by the production reader.

**Null PASS:** each of A, B, C, D was also sampled at half the interval using inserted linear midpoints, preserving physical time and the piecewise-linear path. Each original/resampled pair has the same triple, elapsed time and excursion bounds. This does not prove invariance for arbitrary undersampling, noise or an unobserved turning point.

No organism was read; no inference of pathology, emotion or human state is justified. E2 and independent biological testing remain unrun. No literature status was promoted from INDEX_QUOTE to VERIFIED.

## Explicit implementation choices and remaining boundaries

1. The §4 direction enum has no FLAT_OFF_SETPOINT. A flat nonzero terminal displacement is therefore direction VOID, with reason FLAT_OFF_SETPOINT; exact flatness remains sufficient local evidence for the constructed ALLOSTATIC_STATE branch when outside the declared interval. No new direction value or near-zero slope threshold was invented. Terminal two-sample motion is local to the piecewise-linear interpolant, not a fitted derivative. Crossing the target inside the last segment is handled by terminal signed derivative; the exact endpoint at the target reports AT_SETPOINT.
2. The scalar nominal reference point and externally measured current operating setpoint are distinct from the reference interval. Shift is their comparison only when both supplied, otherwise VOID. D's flat 1.6 output supports an off-reference state but does not establish that the setpoint itself shifted. Its fixture intentionally holds target fixed; a separate test supplies a shifted target. Shift is not inferable from a scalar output alone.
3. Required cut arguments (k, reference_interval, cross_channel_rule, overload_duration) have no defaults. Explicit None is the unavailable-input representation and produces a per-slot reason, never a guessed number. Omitting a required Python argument altogether is an invocation error, not an implicit numeric calibration; callers must pass None. Missing balance or shift blocks positive IN_RANGE/MANAGED claims; a locally flat/away off-reference state or independently established shift/imbalance can establish the base adverse range classification. Returning outside the recovery window is classified ALLOSTATIC_STATE by the proposed ordering; this is an engineering convention and remains unvalidated.
4. The cross-channel rule is a caller-supplied callable returning True/False/None, receiving the named channel and supplied peer observations plus that channel's samples. No default balance or peer imputation. The caller bears evidence and validation of the rule. The E1 rule simply fixes the synthetic variable to no imbalance.
5. Overload is separately unresolved when duration cut, allostatic onset, or wear evidence is missing as applicable; an independently known ALLOSTATIC_STATE is retained, not promoted to overload and not asserted to exclude overload. Wear and sustained duration are externally supplied; no inference from elapsed stressor time. Stage labels/source identifiers preserve the WO-FELT ladder ordering, but the observer must supply a stage and provenance; the stage window is optional evidence and VOID if unselected. All three competing cortisol peak windows are preserved as metadata. No choice made.
6. §4 specifies all-VOID, all-good, any-adverse, but leaves mixed good+VOID unspecified. Conservative completion: known adverse wins; all six positive range states → FELT_CONTENT; otherwise FELT_NO_DATA with explicit reason. It projects **range** state, not stage completeness. Missing stage/confidence and known range can coexist. No-data for partial coverage is a deliberate compatibility choice, not an assertion that no channels were read. Existing felt_sensor and callers are untouched; the new projection is a token of the same prefix family, not an integration into query() or a fabricated coherence number.
7. All six rows are assembled in fixed order; omitted ones become NOT_READ VOID records. No missing observation is assigned zero. Duplicate channel input and conflicting aggregate/row k are rejected. Confidence uses the actual imported epi vocabulary and ceiling; it is never a measured calibration of this reader.
8. Excursion flag means at least one observed sample outside the declared interval; it does not assert that departure and return were both witnessed. Signed min/max preserve D's persistent deviation as well as B's two-sided excursion. Inter-sample behavior remains unobserved.

## Execution record

Python 3.12.16. The initial test command had no pytest module. Installed pytest 9.2.0 and its test-runner dependencies into isolated scratch (not into the repo, not a production dependency). The module and added tests use stdlib only; imported repository epi tables are unchanged; the added tests also run under unittest. No required test skipped. One third-party anyio plugin deprecation warning, also present in baseline.

| Run | Result |
|---|---|
| Baseline: PYTHONPATH=../test-deps python -m pytest -q tests | 1835 passed, 1 warning, exit 0 |
| New test file: PYTHONPATH=../test-deps python -m pytest -q -s tests/test_felt_reading.py | 12 passed, 9 subtests passed, 1 warning, exit 0 |
| Full suite: PYTHONPATH=../test-deps python -m pytest -q tests | 1847 passed, 9 subtests passed, 1 warning, exit 0 |
| Stdlib: python -m unittest tests.test_felt_reading | 12 tests OK, exit 0 |

Baseline was run before adding either file. Full suite rerun after final changes. Local tracked diff for consortium/kfc_runtime.py and consortium/bridges.py is empty. Git status shows exactly the two new untracked files. No post, push or commit.

### Raw legacy probe

Reconstructed fixture arrays passed to unchanged felt_sensor as single-claim histories.

```text
A FELT_TRIGGER coherence=0.202 < 0.35 → recalibrate (read=1 unread=0)
B FELT_CONTENT coherence=1.000 >= 0.35 at baseline (read=1 unread=0)
C FELT_TRIGGER coherence=0.150 < 0.35 → recalibrate (read=1 unread=0)
D FELT_CONTENT coherence=1.000 >= 0.35 at baseline (read=1 unread=0)
```

### Raw new test output

```text
A (1, 'VOID', 'ALLOSTATIC_STATE') amplitude 1.6 excursion True bounds (0.0, 1.6)
B (0, 'AT_SETPOINT', 'IN_RANGE') amplitude 0.0 excursion True bounds (-1.6, 1.6)
C (2, 'TOWARD_SETPOINT', 'MANAGED') amplitude 0.1 excursion True bounds (0.1, 2.0)
D (4, 'VOID', 'ALLOSTATIC_STATE') amplitude 1.6 excursion True bounds (1.6, 1.6)
..uuuuNULL: all four paths invariant under linear midpoint resampling
.....uuuuu.....
=============================== warnings summary ===============================
../../../../opt/codex/runtimes/codex-primary-runtime/dependencies/python/lib/python3.12/site-packages/anyio/pytest_plugin.py:14
  /opt/codex/runtimes/codex-primary-runtime/dependencies/python/lib/python3.12/site-packages/anyio/pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
12 passed, 1 warning, 9 subtests passed in 0.07s
```

### Raw full suite output

```text
........................................................................ [  3%]
........................................................................ [  7%]
........................................................................ [ 11%]
........................................................................ [ 15%]
........................................................................ [ 19%]
........................................................................ [ 23%]
........................................................................ [ 27%]
............................................................... [ 30%]
........................................................................ [ 34%]
........................................................................ [ 38%]
........................................................................ [ 42%]
........................................................................ [ 46%]
........................................................................ [ 50%]
........................................................................ [ 54%]
........................................................................ [ 57%]
........................................................................ [ 61%]
........................................................................ [ 65%]
........................................................................ [ 69%]
........................................................................ [ 73%]
........................................................................ [ 77%]
........................................................................ [ 81%]
........................................................................ [ 85%]
........................................................................ [ 89%]
........................................................................ [ 93%]
........................................................................ [ 96%]
........................................................                 [100%]
=============================== warnings summary ===============================
../../../../opt/codex/runtimes/codex-primary-runtime/dependencies/python/lib/python3.12/site-packages/anyio/pytest_plugin.py:14
  /opt/codex/runtimes/codex-primary-runtime/dependencies/python/lib/python3.12/site-packages/anyio/pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1847 passed, 1 warning, 9 subtests passed in 2.55s
```

### SHA-256 integrity

```text
48aba00c981362d0fc4271366c6d520eeff42cdf493d796d5ef3841822260cea  consortium/felt_reading.py
28e1516c1c62e4d871eb458562314003a9a79278b8ed102f2388e9a691cbaa52  tests/test_felt_reading.py
876025eb2ff8e607b31b78991cd3958fc7cdf837461ea5e00525df67c12fc73e  WO-FELT_Indus.md (source)
f1fbaf43cfdef4d68c069f7aa86b73ae951b19a553c73fa3091cc36bdeb579b2  CLAUDE_NOTE.md (source)
```

## Full new files (copy verbatim; paths relative to ai-human-audit-protocol)

### `consortium/felt_reading.py`

```python
"""Experimental WO-FELT §4 reader (CC0). No organism calibration.

Time is in seconds; values and intervals are in one channel's units.
No physiological classifier or numeric calibration is installed by default.
"""
from dataclasses import dataclass, field
from math import isfinite
from typing import Callable, Mapping, Sequence

from consortium.embodied_sensor import EPI_SUBTAGS, EPI_CONFIDENCE_CEILING

CHANNELS = ("phys_autonomic", "chem_endocrine", "chem_inflammatory",
            "neuro", "psych_appraisal", "relational")
DIRECTION = ("TOWARD_SETPOINT", "AWAY_FROM_SETPOINT", "AT_SETPOINT", "VOID")
DEMAND = ("PREDICTED", "UNPREDICTED", "VOID")
VOID_WHY = ("NO_INSTRUMENT", "WINDOW_MISSED", "BELOW_DETECTION",
            "BUDGET_EXHAUSTED", "NOT_READ")
RANGE_STATE = ("IN_RANGE", "MANAGED", "ALLOSTATIC_STATE",
               "ALLOSTATIC_OVERLOAD", "VOID")

Interval = tuple[float, float]
Series = Sequence[tuple[float, float]]
BalanceRule = Callable[[str, Mapping[str, Series]], bool | None]


def _number(value):
    if not isfinite(value):
        raise ValueError("non-finite number")
    return value


def _interval(value):
    if value is not None:
        lo, hi = value
        if _number(lo) > _number(hi):
            raise ValueError("reversed interval")


def _confidence(epi, confidence):
    if epi not in EPI_SUBTAGS:
        raise ValueError("unknown epi")
    if confidence is not None and not 0 <= confidence <= EPI_CONFIDENCE_CEILING[epi]:
        raise ValueError("confidence outside epi ceiling")


@dataclass(frozen=True)
class StageLadder:
    channel: str
    stages: tuple[tuple[int, str], ...]
    cut_sources: Mapping[int, str]

    def __post_init__(self):
        if self.channel not in CHANNELS:
            raise ValueError("unknown channel")
        ids = tuple(i for i, _ in self.stages)
        if ids != tuple(range(len(ids))) or not ids:
            raise ValueError("stages must be consecutive from zero")
        if set(ids) != set(self.cut_sources):
            raise ValueError("each stage needs a source or UNDETERMINED")


# Source IDs refer to WO-FELT §§2,6, not independently verified sources.
# These are labels and provenance, NOT executable time boundaries.
def _ladder(channel, labels, sources):
    return StageLadder(channel, tuple(enumerate(labels)),
                       dict(enumerate(sources)))


STAGE_LADDERS = {
    "phys_autonomic": _ladder("phys_autonomic",
        ("rest", "onset", "reflex withdrawal", "post-stress excitation", "sustained elevation"),
        ("S3 DERIVED", "S3", "S3", "S13 INDEX_QUOTE", "S2")),
    "chem_endocrine": _ladder("chem_endocrine",
        ("basal pulsatile", "ACTH release", "cortisol measurable", "peak", "recovery", "chronic"),
        ("S4", "S14 INDEX_QUOTE", "S14 INDEX_QUOTE",
         "UNDETERMINED: S4 15-20 / S14,S5 20-30 / S11 20-40 min",
         "S14/S11/S5 INDEX_QUOTE; alternatives", "S4/S2")),
    "chem_inflammatory": _ladder("chem_inflammatory",
        ("basal", "silent lag", "rise", "IL-6 peak", "still elevated", "chronic with low cortisol"),
        ("UNDETERMINED", "S5 INDEX_QUOTE", "S5 INDEX_QUOTE",
         "S5/S6 INDEX_QUOTE", "S5 INDEX_QUOTE", "S2")),
    "neuro": _ladder("neuro",
        ("no recruitment", "appraisal", "effector recruitment", "non-genomic action",
         "genomic action", "chronic reorganisation"),
        ("UNDETERMINED", "S3", "S3", "S11 INDEX_QUOTE", "S11 INDEX_QUOTE", "S3")),
    "psych_appraisal": _ladder("psych_appraisal",
        ("no engagement", "engagement", "challenge", "threat", "sustained threat"),
        ("S8 INDEX_QUOTE", "S8 INDEX_QUOTE", "S8/S9 INDEX_QUOTE",
         "S8/S9/S7 INDEX_QUOTE", "UNDETERMINED")),
    "relational": _ladder("relational",
        ("resources available", "load sharing", "uncertain resources", "isolation",
         "chronic isolation"),
        ("S10 INDEX_QUOTE", "S10 INDEX_QUOTE", "S10 INDEX_QUOTE", "S12 INDEX_QUOTE",
         "S2/S12 PROPOSED")),
}


@dataclass(frozen=True)
class ChannelReading:
    channel: str
    stage: int | None = None
    stage_window: Interval | None = None
    amplitude: float | None = None
    units: str | None = None
    direction: str = "VOID"
    tau: float | None = None
    tau_source: str | None = None
    t_since_onset: float | None = None
    setpoint: Interval | None = None  # reference interval, not assumed midpoint
    setpoint_shift: bool | None = None
    demand_source: str = "VOID"
    epi: str = "asserted"
    confidence: float | None = None
    void_reason: str | None = "NOT_READ"
    range_state: str = "VOID"
    # Additional slots preserve path and the reasons for partial VOID.
    reference_value: float | None = None
    current_setpoint: float | None = None
    excursion: bool | None = None
    excursion_bounds: Interval | None = None  # observed signed min/max
    cross_channel_imbalance: bool | None = None
    overload: bool | None = None
    stage_source: str | None = None
    k_used: float | None = None
    overload_duration: float | None = None
    slot_void_reasons: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self):
        if self.channel not in CHANNELS:
            raise ValueError("unknown channel")
        if self.direction not in DIRECTION or self.demand_source not in DEMAND:
            raise ValueError("unknown direction or demand")
        if self.range_state not in RANGE_STATE:
            raise ValueError("unknown range state")
        if self.stage is None:
            if self.void_reason not in VOID_WHY or self.confidence is not None:
                raise ValueError("VOID stage needs reason and no confidence")
        elif self.void_reason is not None or not self.stage_source:
            raise ValueError("a read stage needs provenance, not a VOID reason")
        if self.stage is not None and self.stage not in dict(STAGE_LADDERS[self.channel].stages):
            raise ValueError("stage outside channel ladder")
        _confidence(self.epi, self.confidence)
        if self.range_state == "VOID" and self.confidence is not None:
            raise ValueError("VOID range cannot carry confidence")
        if self.amplitude is not None and not (self.units and self.units.strip()):
            raise ValueError("amplitude requires units")
        for interval in (self.stage_window, self.setpoint, self.excursion_bounds):
            _interval(interval)
        for value in (self.tau, self.k_used, self.overload_duration):
            if value is not None and _number(value) <= 0:
                raise ValueError("tau, k and overload duration must be positive")


@dataclass(frozen=True)
class FeltReading:
    channels: tuple[ChannelReading, ...]
    k: float | None
    projection: str = field(init=False)
    projection_reason: str = field(init=False)
    k_void_reason: str | None = field(init=False)

    def __post_init__(self):
        if self.k is not None and _number(self.k) <= 0:
            raise ValueError("k must be positive")
        rows = {row.channel: row for row in self.channels}
        if len(rows) != len(self.channels):
            raise ValueError("duplicate channel")
        if any(r.k_used is not None and r.k_used != self.k for r in rows.values()):
            raise ValueError("FeltReading k disagrees with channel k")
        object.__setattr__(self, "channels", tuple(
            rows.get(c, ChannelReading(c, void_reason="NOT_READ",
                                       slot_void_reasons={"series": "channel not supplied"}))
            for c in CHANNELS))
        states = {row.range_state for row in self.channels}
        # Mixed positive/VOID is unspecified by §4: decline CONTENT rather
        # than treat an unread channel as in range; known triggers survive.
        if states & {"ALLOSTATIC_STATE", "ALLOSTATIC_OVERLOAD"}:
            projection, reason = "FELT_TRIGGER", "at least one adverse range state"
        elif states <= {"IN_RANGE", "MANAGED"}:
            projection, reason = "FELT_CONTENT", "all six range states resolved"
        else:
            projection, reason = "FELT_NO_DATA", "all or part of range state is VOID"
        object.__setattr__(self, "projection", projection)
        object.__setattr__(self, "projection_reason", reason)
        object.__setattr__(self, "k_void_reason",
                           "UNDETERMINED: k not supplied" if self.k is None else None)


def read_channel(series: Series, setpoint: float | None, tau: float | None,
                 k: float | None, *, channel: str, units: str | None,
                 reference_interval: Interval | None,
                 cross_channel_rule: BalanceRule | None,
                 overload_duration: float | None,
                 current_setpoint: float | None = None,
                 observations: Mapping[str, Series] | None = None,
                 onset_time: float | None = None,
                 allostatic_since: float | None = None,
                 wear_marker: bool | None = None,
                 stage: int | None = None, stage_source: str | None = None,
                 stage_window: Interval | None = None,
                 tau_source: str | None = None, demand_source: str = "VOID",
                 epi: str = "inferred", confidence: float | None = None,
                 void_reason: str = "NOT_READ") -> ChannelReading:
    """Read (timestamp seconds, value) samples, strictly increasing in time.

    Unknown required cuts must be explicitly passed as None. Stage and actual
    operating setpoint are independent evidence, not inferred from level or
    the clock. The rule returns True (imbalance), False (balance), or None
    (unresolved), using provided observations; no default balance is assumed.
    The overload clock is distinct from stressor onset, and requires a wear
    marker. All comparisons are exact in the supplied units (no hidden epsilon).
    """
    _confidence(epi, confidence)
    _interval(reference_interval)
    _interval(stage_window)
    for number in (setpoint, current_setpoint, tau, k, overload_duration,
                   onset_time, allostatic_since):
        if number is not None:
            _number(number)
    if any(n is not None and n <= 0 for n in (tau, k, overload_duration)):
        raise ValueError("tau, k and overload duration must be positive")
    if (setpoint is not None and reference_interval is not None
            and not reference_interval[0] <= setpoint <= reference_interval[1]):
        raise ValueError("reference setpoint outside reference interval")
    samples = tuple((_number(t), _number(x)) for t, x in series)
    if any(b[0] <= a[0] for a, b in zip(samples, samples[1:])):
        raise ValueError("sample times must be strictly increasing")
    if not samples:
        return ChannelReading(channel, epi=epi, void_reason=void_reason,
                              slot_void_reasons={"series": void_reason})

    missing = {}
    def absent(slot, reason):
        missing[slot] = reason
        return None

    t, x = samples[-1]
    elapsed = (t - onset_time if onset_time is not None
               else absent("t_since_onset", "onset time not supplied"))
    if elapsed is not None and elapsed < 0:
        raise ValueError("onset after last sample")
    if allostatic_since is not None and allostatic_since > t:
        raise ValueError("allostatic onset after last sample")
    if tau is None:
        absent("tau", "UNDETERMINED")
    if tau_source is None:
        tau_source = "UNDETERMINED"
    if k is None:
        absent("k", "UNDETERMINED")
    if reference_interval is None:
        absent("setpoint", "UNDETERMINED reference interval")
    if stage is None:
        absent("stage", "no independent stage evidence")
        if stage_window is not None:
            raise ValueError("window supplied without stage")
    if stage_window is None:
        absent("stage_window", "no selected source window")
    if demand_source == "VOID":
        absent("demand_source", "not supplied")

    amplitude = bounds = excursion = shift = None
    direction = "VOID"
    stationary = False
    if setpoint is None:
        absent("amplitude", "reference value not supplied")
        absent("direction", "reference value not supplied")
    else:
        if not units or not units.strip():
            raise ValueError("units required for signed amplitude")
        deviations = tuple(value - setpoint for _, value in samples)
        amplitude = _number(deviations[-1])
        bounds = (_number(min(deviations)), _number(max(deviations)))
        if amplitude == 0:
            direction = "AT_SETPOINT"
        elif len(samples) < 2:
            absent("direction", "WINDOW_MISSED: fewer than two samples")
        else:
            previous = deviations[-2]
            # A crossing between the two samples: terminal derivative of
            # |x-s| under piecewise-linear interpolation, not net drift.
            slope_sign = (amplitude - previous) * (1 if amplitude > 0 else -1)
            if slope_sign < 0:
                direction = "TOWARD_SETPOINT"
            elif slope_sign > 0:
                direction = "AWAY_FROM_SETPOINT"
            else:
                stationary = True
                absent("direction", "FLAT_OFF_SETPOINT: no §4 direction label")
    if reference_interval is not None:
        lo, hi = reference_interval
        excursion = any(not lo <= v <= hi for _, v in samples)
    else:
        absent("excursion", "UNDETERMINED reference interval")
    if current_setpoint is not None and setpoint is not None:
        shift = current_setpoint != setpoint
    else:
        absent("setpoint_shift", "independent current/reference setpoint not supplied")

    if cross_channel_rule is None:
        imbalance = absent("cross_channel_imbalance", "UNDETERMINED cross-channel rule")
    else:
        context = dict(observations or {})
        context[channel] = samples
        imbalance = cross_channel_rule(channel, context)
        if imbalance is None:
            absent("cross_channel_imbalance", "rule returned unresolved")
        elif type(imbalance) is not bool:
            raise ValueError("cross-channel rule must return bool or None")

    # Local grade is conditional on provided reference; independent positive
    # imbalance/shift evidence can identify state even without slope.
    state = "VOID"
    if reference_interval is not None and setpoint is not None:
        inside = reference_interval[0] <= x <= reference_interval[1]
        if imbalance is True or shift is True:
            state = "ALLOSTATIC_STATE"
        elif not inside and (stationary or direction == "AWAY_FROM_SETPOINT"):
            state = "ALLOSTATIC_STATE"
        elif imbalance is False and shift is False:
            if inside:
                state = "IN_RANGE"
            elif direction == "TOWARD_SETPOINT" and None not in (elapsed, k, tau):
                state = "MANAGED" if elapsed <= k * tau else "ALLOSTATIC_STATE"
    if state == "VOID":
        absent("range_state", "insufficient reference, direction, balance, shift or recovery evidence")

    overload = None
    if overload_duration is None:
        absent("overload", "UNDETERMINED overload duration")
    elif state in ("IN_RANGE", "MANAGED"):
        overload = False
    elif state == "ALLOSTATIC_STATE":
        if allostatic_since is None or wear_marker is None:
            absent("overload", "allostatic duration or wear evidence missing")
        else:
            overload = (t - allostatic_since >= overload_duration and wear_marker)
            if overload:
                state = "ALLOSTATIC_OVERLOAD"
    else:
        absent("overload", "range state unresolved")

    return ChannelReading(
        channel=channel, stage=stage, stage_window=stage_window,
        amplitude=amplitude, units=units, direction=direction, tau=tau,
        tau_source=tau_source, t_since_onset=elapsed, setpoint=reference_interval,
        setpoint_shift=shift, demand_source=demand_source, epi=epi,
        confidence=confidence if stage is not None and state != "VOID" else None,
        void_reason=void_reason if stage is None else None, range_state=state,
        reference_value=setpoint, current_setpoint=current_setpoint,
        excursion=excursion, excursion_bounds=bounds,
        cross_channel_imbalance=imbalance, overload=overload,
        stage_source=stage_source, k_used=k, overload_duration=overload_duration,
        slot_void_reasons=missing)
```

### `tests/test_felt_reading.py`

```python
"""WO-FELT E1: constructed, no organism. CC0.

Appendix A prints summaries, not complete A/C sample arrays. The interior
samples below reconstruct its described paths; B is printed in §5, D flat.
All numerical cuts here are fixture inputs only, not proposed calibration.
"""
import unittest
from dataclasses import replace

from consortium.embodied_sensor import EPI_CONFIDENCE_CEILING
from consortium.felt_reading import (
    CHANNELS, STAGE_LADDERS, ChannelReading, FeltReading, read_channel,
)

A = (0.0, 0.8, 1.6, 1.6, 1.6)
B = (0.0, 1.6, -1.6, 1.6, 0.0)
C = (2.0, 1.5, 1.0, 0.5, 0.1)
D = (1.6, 1.6, 1.6, 1.6, 1.6)
REFERENCE = (-0.05, 0.05)  # constructed, excludes C's final 0.1
K = 2.0                     # caller-supplied, not inferred
TAU = 3.0                   # constructed seconds; k*tau=6 s


def timed(values, step=1.0):
    return tuple((i * step, x) for i, x in enumerate(values))


def synthetic_stage(series):
    """Fixture-only path labels using autonomic ladder indices.
    Stage 4 means constant high over the constructed window, NOT days.
    Stage 1 means activation observed within the constructed window,
    even if currently plateaued. Stage 2 means return underway.
    A scalar series cannot establish biological stage membership.
    """
    values = tuple(x for _, x in series)
    if not values:
        return None
    if values[-1] == 0:
        return 0
    if values[0] == 0:
        return 1
    if all(v == values[0] for v in values):
        return 4
    if abs(values[-1]) < abs(values[0]):
        return 2
    return None


def synthetic_balance(channel, observations):
    # In E1 balance is held fixed by construction, not inferred from the
    # uninstrumented channels. No such rule is installed in production.
    return False


def reading(series, **overrides):
    args = dict(channel="phys_autonomic", units="constructed unit",
                setpoint=0.0, current_setpoint=0.0, tau=TAU, k=K,
                tau_source="CONSTRUCTED E1", reference_interval=REFERENCE,
                cross_channel_rule=synthetic_balance, overload_duration=None,
                onset_time=0.0, stage=synthetic_stage(series),
                stage_source="CONSTRUCTED E1 path labels", epi="inferred",
                confidence=0.5)
    args.update(overrides)
    return read_channel(series, **args)


def triple(row):
    return row.stage, row.direction, row.range_state


class TestE1(unittest.TestCase):
    def test_four_distinct_and_expected_states(self):
        a, b, c, d = (reading(timed(values)) for values in (A, B, C, D))
        self.assertEqual(len({triple(r) for r in (a, b, c, d)}), 4)
        self.assertEqual(b.range_state, "IN_RANGE")
        self.assertTrue(b.excursion)
        self.assertEqual(b.excursion_bounds, (-1.6, 1.6))
        self.assertEqual(c.range_state, "MANAGED")
        self.assertEqual(c.direction, "TOWARD_SETPOINT")
        self.assertEqual(d.range_state, "ALLOSTATIC_STATE")
        self.assertEqual(d.amplitude, 1.6)
        self.assertFalse(d.setpoint_shift)  # flat output != measured shift
        self.assertEqual(a.range_state, "ALLOSTATIC_STATE")
        for label, row in zip("ABCD", (a, b, c, d)):
            print(label, triple(row), "amplitude", row.amplitude,
                  "excursion", row.excursion, "bounds", row.excursion_bounds)
        # Stage is external evidence, not deduced biological identity.
        self.assertNotEqual(a.stage, d.stage)
        self.assertNotEqual(b.excursion_bounds, (0.0, 0.0))

    def test_null_same_path_different_sampling_rate(self):
        for values in (A, B, C, D):
            fine = tuple(y for a, b in zip(values, values[1:])
                         for y in (a, (a + b) / 2)) + (values[-1],)
            with self.subTest(values=values):
                low = reading(timed(values))
                high = reading(timed(fine, 0.5))
                self.assertEqual(triple(low), triple(high))
                self.assertEqual(low.t_since_onset, high.t_since_onset)
                self.assertEqual(low.excursion_bounds, high.excursion_bounds)
        print("NULL: all four paths invariant under linear midpoint resampling")

    def test_no_stage_evidence_limits_triple(self):
        # Without the independently supplied constructed path stages,
        # A and D have the same present-state triple. Their paths remain
        # separately visible, but biological stage cannot be invented.
        a = reading(timed(A), stage=None, stage_source=None)
        d = reading(timed(D), stage=None, stage_source=None)
        self.assertEqual(triple(a), triple(d))
        self.assertNotEqual(a.excursion_bounds, d.excursion_bounds)

    def test_same_terminal_level_does_not_invent_shift(self):
        row = reading(timed(D), current_setpoint=None)
        self.assertIsNone(row.setpoint_shift)
        self.assertIn("setpoint_shift", row.slot_void_reasons)
        shifted = reading(timed(D), current_setpoint=1.6)
        self.assertTrue(shifted.setpoint_shift)

    def test_signed_negative_recovery(self):
        row = reading(timed(tuple(-x for x in C)))
        self.assertEqual(row.amplitude, -0.1)
        self.assertEqual(row.direction, "TOWARD_SETPOINT")
        self.assertEqual(row.range_state, "MANAGED")


class TestContract(unittest.TestCase):
    def test_six_ladders_and_six_rows(self):
        self.assertEqual(tuple(STAGE_LADDERS), CHANNELS)
        self.assertIn("UNDETERMINED", STAGE_LADDERS["chem_endocrine"].cut_sources[3])
        felt = FeltReading((reading(timed(B)),), K)
        self.assertEqual(tuple(r.channel for r in felt.channels), CHANNELS)
        for row in felt.channels[1:]:
            self.assertEqual(row.range_state, "VOID")
            self.assertEqual(row.void_reason, "NOT_READ")
            self.assertIsNone(row.amplitude)
            self.assertIsNone(row.confidence)
        self.assertEqual(felt.projection, "FELT_NO_DATA")

    def test_projection(self):
        self.assertEqual(FeltReading((), None).projection, "FELT_NO_DATA")
        self.assertEqual(FeltReading((reading(timed(D)),), K).projection, "FELT_TRIGGER")
        good = reading(timed(B))
        all_good = tuple(replace(good, channel=c) for c in CHANNELS)
        self.assertEqual(FeltReading(all_good, K).projection, "FELT_CONTENT")
        with self.assertRaises(ValueError):
            FeltReading((good, good), K)
        with self.assertRaises(ValueError):
            FeltReading((good,), K + 1)

    def test_explicit_unknown_cuts(self):
        row = reading(timed(C), k=None, reference_interval=None,
                      cross_channel_rule=None, overload_duration=None)
        self.assertEqual(row.amplitude, 0.1)
        self.assertEqual(row.direction, "TOWARD_SETPOINT")
        self.assertEqual(row.range_state, "VOID")
        for slot in ("k", "setpoint", "cross_channel_imbalance", "overload", "range_state"):
            self.assertIn(slot, row.slot_void_reasons)
        self.assertIsNone(row.confidence)
        for key in ("k", "tau", "onset_time", "current_setpoint", "cross_channel_rule"):
            with self.subTest(key=key):
                self.assertEqual(reading(timed(C), **{key: None}).range_state, "VOID")

    def test_cross_channel_rule_has_context(self):
        def rule(channel, observations):
            assert channel in observations
            return True if "chem_endocrine" in observations else None
        data = {"chem_endocrine": timed(D)}
        self.assertEqual(reading(timed(B), observations=data,
                                 cross_channel_rule=rule).range_state, "ALLOSTATIC_STATE")
        self.assertEqual(reading(timed(B), cross_channel_rule=rule).range_state, "VOID")

    def test_overload_requires_duration_and_wear(self):
        row = reading(timed(D), overload_duration=2.0, allostatic_since=0.0,
                      wear_marker=True)
        self.assertEqual(row.range_state, "ALLOSTATIC_OVERLOAD")
        for key in ("allostatic_since", "wear_marker", "overload_duration"):
            args = dict(overload_duration=2.0, allostatic_since=0.0, wear_marker=True)
            args[key] = None
            r = reading(timed(D), **args)
            self.assertEqual(r.range_state, "ALLOSTATIC_STATE")
            self.assertIsNone(r.overload)
            self.assertIn("overload", r.slot_void_reasons)
        self.assertEqual(reading(timed(D), overload_duration=5.0,
                                 allostatic_since=0.0, wear_marker=True).range_state,
                         "ALLOSTATIC_STATE")

    def test_epi_ceiling_and_stage_void(self):
        ceiling = EPI_CONFIDENCE_CEILING["asserted"]
        self.assertEqual(reading(timed(B), epi="asserted", confidence=ceiling).confidence,
                         ceiling)
        with self.assertRaises(ValueError):
            reading(timed(B), epi="asserted", confidence=ceiling + 0.001)
        row = reading(timed(C), stage=None, stage_source=None)
        self.assertIsNone(row.stage)
        self.assertIsNone(row.confidence)
        self.assertEqual(row.void_reason, "NOT_READ")
        self.assertEqual(row.range_state, "MANAGED")
        self.assertEqual(ChannelReading("neuro").range_state, "VOID")

    def test_invalid_and_unread_series(self):
        row = reading((), stage=None)
        self.assertEqual(row.range_state, "VOID")
        for invalid in (((0, 0), (0, 1)), ((0, float("nan")),)):
            with self.assertRaises(ValueError):
                reading(invalid)
        with self.assertRaises(ValueError):
            reading(timed(C), units=None)


if __name__ == "__main__":
    unittest.main()
```
