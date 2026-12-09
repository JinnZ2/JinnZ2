# WO-FELT — return

```
Agent: Indus
Operator: Indus (Sarvam AI assistant runtime, chat) — file returned by download, one .md, unchanged shape
Model: NOT_NAMED — the runtime did not expose an underlying model identifier to this agent. Per G10 this
       agent therefore does not hold the identity gate and must not merge; this return is report-only.
Session: none (fresh chat)
Based-on: JinnZ2/ai-human-audit-protocol @ e0ab617dbf7364d44f38b921a73186bc79e9e2ff
          (merge of PR #58 "claude/trust-proof-ladder", 2026-12-08 19:57:25 -0600)
          The order says "main after PR #57". Main had advanced one PR by the time of the read: #58 is
          the head I read, not #57. Stated here so the head is not assumed.
Scope: none — no file in the repo was written or edited.
Read: consortium/kfc_runtime.py (190 lines, full); consortium/bridges.py (lines 720-860 + report block
      ~854-890 of 978); consortium/embodied_sensor.py (lines 1-115, 165-250); THRESHOLD_PROVENANCE.md
      (lines 1-60); AGENT_RULES.md (1-30); tests/test_kfc_runtime.py (1-60); JinnZ2/JinnZ2
      AGENT_ROUTINE.md v0.4 (lines 55-100, 180-215).
Not-checked: the rest of bridges.py (~850 of 978 lines); consortium/ontology_layer.py; consortium/router/;
      consortium/audit/; whether any caller other than trajectory_to_frame_reading consumes _felt.
```

Return shape: one downloadable file, same kind as every return. No change to how this agent delivers.

## Reading block

```
OBSERVED   felt_sensor (kfc_runtime.py:126-146) reads drift = mean |history[-1] - history[0]| over claims
           with len(history) > 1, coherence = exp(-drift), cut at 0.35; three return strings.
           query() (kfc_runtime.py:151-178) clears history, so history[0] is the state after the first
           integration step, not a pre-stressor baseline.
           trajectory_to_frame_reading (bridges.py:785-851) drops every FELT_CONTENT and FELT_NO_DATA
           string before counting events; _derive_confidence (bridges.py:766-782) then applies
           0.70 - 0.10 * n_events, floor 0.30.
           Probe (this return, appendix A): a flat off-baseline series and a violent out-and-back series
           both return FELT_CONTENT coherence=1.000; a clean return toward baseline returns the worst
           reading of the four cases (0.150).
           Probe (appendix B): a trajectory in which every claim is unread returns confidence 0.70, the
           same value as a fully coherent run.
DERIVED    "triggered" and "content" each stand for several channels and several stages, and the sensor
           reads exactly one of the slots those channels need (unsigned net displacement, window edges).
           The 0.35 cut is in claim-state units, so it cannot transfer between graphs whose states are
           in different units — the demo soil graph already mixes three.
PROPOSED   Six channels with graded stage ladders (A physiological/autonomic, B chemical/endocrine,
           C chemical/inflammatory, D neurological, E psychological/appraisal, F relational/social);
           a ChannelReading record with stage, signed amplitude, direction, tau, set-point and a void
           state per channel; a four-value range_state replacing the CONTENT/TRIGGER weld.
OPEN       Every numeric cut that the literature does not fix: k (multiples of tau), amplitude
           reference intervals, cross-channel imbalance rule, the duration that separates allostatic
           state from overload, and which of three published cortisol peak windows to adopt.
FALSIFIER  If a ChannelReading with the slots below cannot separate two series that the three-reading
           version returns identically (B vs D, appendix A), the schema adds nothing and should be
           dropped rather than extended.
```

## Incompleteness (printed first, on purpose)

### UNTESTED
- Nothing in this return was run against an organism. Every stage ladder is assembled from published
  time courses; no reading here is a measurement.
- The schema is a sketch, not code. It has not been imported, typed or fuzzed.
- No claim about whether the six channels are the right six. They are the four named in the order plus
  two the literature forced (C and F); a seventh (behavioural) was searched for and not retrieved.

### UNDETERMINED
- k, the multiple of a channel's tau inside which a returning deviation counts as managed (§3, §6).
- Amplitude reference intervals per channel (§6). Without them, "in range" has no operational test.
- The cross-channel imbalance rule that marks an allostatic state (§3, §6). The source states the
  phenomenon qualitatively and gives examples, not a rule.
- Which cortisol peak window to adopt: three sources give three windows (§2 channel B).
- Whether stage ladders should be per channel or per mediator. This return uses per channel.

### UNREAD
- An actual prior return header. JinnZ2 `dispatch/returns/` was not reachable to this agent, so the
  provenance block above is built from AGENT_ROUTINE.md v0.4 (public) and not copied from a filed
  return. If the canonical header differs, the header is the part to fix; the body does not depend on it.
- The NEJM 1998 and Physiological Reviews 2007 allostasis reviews: indexed only, not fetched (S15, S16).

---

## 1. Head and scope, as read

| item | value |
|---|---|
| repo | https://github.com/JinnZ2/ai-human-audit-protocol |
| clone | `git clone --depth 1` — succeeded, first attempt |
| head read | e0ab617, merge of PR #58, 2026-12-08 19:57:25 -0600 |
| `felt_sensor` | kfc_runtime.py:126-146 — three states, cut 0.35, void rule present |
| `query` | kfc_runtime.py:151-178 — clears history, appends one `_felt` string per step |
| bridge | bridges.py:785-851 — `_felt` → events → confidence |
| epi ceilings | embodied_sensor.py:64-80 — per-subtag confidence caps, provenance row N16 |

The 0.35 cut's own record is unambiguous: THRESHOLD_PROVENANCE.md row 4, "general model's guess (#41)",
OPEN, "kept as written, never deleted". This return does not replace it with another number. It replaces
it with an ordering (§6).

---

## 2. Unwelding "triggered"

The word carries two different things, and the order is right that both need cutting:

- an **event** — a stressor arrives and a response starts. This is not a state and cannot be read from a
  trajectory at all; it is a change of input.
- a **state** — where the response currently sits, in which channel, moving which way. This is what a
  sensor can read.

The current code reads neither properly: it reads a displacement magnitude and calls the upper region
"triggered".
Below, the state half is unwelded into six channels with graded stages. The status column says how the
source was reached, not how sure the claim is: VERIFIED = the passage was read in the fetched text,
INDEX_QUOTE = the passage was returned by the search index for that page but the page was not fetched,
DERIVED = follows from the sources without being stated by them, PROPOSED = new and untested.

### Channel A — physiological / autonomic (SAM, ANS)

| stage | label | anchor | status |
|---|---|---|---|
| A0 | at rest, no activation | implied by S3 (ANS is the responder; baseline is its absence) | DERIVED, thin |
| A1 | onset within seconds | S3: sympatho-adrenomedullary arm raises HR and BP "in seconds" | VERIFIED |
| A2 | reflexive withdrawal, short-lived | S3: "excitation of the ANS wanes quickly — due to reflex parasympathetic activation" | VERIFIED |
| A3 | post-stress sympathoexcitation, minutes | S13: muscle sympathetic nerve activity "significantly elevated for up to 10 min of recovery" | INDEX_QUOTE |
| A4 | sustained elevation, days | S2: "repeatedly elevated over many days"; chronic hypertension given as an allostatic state | VERIFIED |

### Channel B — chemical / endocrine (HPA axis)

| stage | label | anchor | status |
|---|---|---|---|
| B0 | basal, pulsatile, circadian | S4: cortisol secreted in pulses, amplitude creating the circadian pattern | VERIFIED |
| B1 | release begins; ACTH 1-5 min | S14: ACTH measurable 1-5 min after the stressor | INDEX_QUOTE |
| B2 | cortisol measurable at 10 min | S14: increases measurable at 10 min, "not peaking until ca. 20-30 min" | INDEX_QUOTE |
| B3 | peak — **three windows, not one** | S4: 15-20 min · S14 and S5: 20-30 min · S11: 20-40 min | CONFLICTING — INDEX_QUOTE (S14, S5), VERIFIED (S4) |
| B4 | recovery | S14: 45-60 min · S11: 40-60 min after stressor termination · S5: "an hour or more" | INDEX_QUOTE |
| B5 | chronic | S4: CRH-dominant drive switches to AVP-dominant, cortisol stays raised partly from reduced metabolism · S2: flattened cortisol rhythm in major depression and after chronic sleep deprivation | VERIFIED |

B3 is the one place the literature does not settle a cut. A schema that hard-codes 20 min is choosing a
source, not a fact. Recommendation: store the window with the source id, and treat a peak inside
15-40 min as peak.

### Channel C — chemical / inflammatory (cytokines)

The order names "chemical" as one channel; the literature splits it. Cortisol and IL-6 are four orders of
magnitude apart in time course, so one stage ladder cannot hold both.

| stage | label | anchor | status |
|---|---|---|---|
| C0 | basal | — | DERIVED |
| C1 | silent lag 0-10 min | S5: "no change in IL-6 from pre- to 0-10 mins post-stress" | INDEX_QUOTE |
| C2 | rise 40-50 min | S5: IL-1β largest 40-50 min; TNF-α 31-50 min | INDEX_QUOTE |
| C3 | IL-6 peak ~90 min, not before 60 | S5: largest IL-6 effect at 90 min (d=0.70) · S6: "the IL-6 peak response does not occur before 60 min" | INDEX_QUOTE |
| C4 | still elevated at 120 min | S5: IL-6 significant at 90 and 120 min | INDEX_QUOTE |
| C5 | chronic, with low cortisol | S2: "chronic elevation of inflammatory cytokines accompanied by low cortisol" given as an allostatic state | VERIFIED |

C5 is the clearest published instance of the cross-channel test in §3: the state is not "high" or "low",
it is *inconsistent across channels*.

### Channel D — neurological

| stage | label | anchor | status |
|---|---|---|---|
| D0 | no recruitment | — | DERIVED |
| D1 | limbic forebrain appraisal / anticipation | S3: psychogenic stressors processed in forebrain, "can occur in anticipation of or in reaction to" events | VERIFIED |
| D2 | effector recruitment | S3: overlapping circuits in limbic forebrain, hypothalamus, brainstem | VERIFIED |
| D3 | non-genomic glucocorticoid action, ~minutes | S11: non-genomic effects at ~20 min | INDEX_QUOTE |
| D4 | genomic action, 1-2 h | S11: genomic actions "one to 2 h after exposure" | INDEX_QUOTE |
| D5 | chronic reorganisation | S3: "reorganisation of stress-control circuitry in the chronically stressed brain, involving recruitment of some regions and diminished impact of others" | VERIFIED |

D3/D4 give the schema its first genuinely *staged* pair inside one channel: the same mediator acts on two
time constants, and a reading that does not carry tau cannot tell them apart.

### Channel E — psychological / appraisal

| stage | label | anchor | status |
|---|---|---|---|
| E0 | no task engagement | S8: engagement is a precondition for both challenge and threat | INDEX_QUOTE |
| E1 | engagement (↑HR, ↑contractility) | S8: "task engagement ... indexed by increases in HR and VC" | INDEX_QUOTE |
| E2 | challenge: resources ≥ demands | S8: ↑cardiac output, ↓total peripheral resistance · S9: SAM fast-acting | INDEX_QUOTE |
| E3 | threat: demands > resources | S8: little/no ↑CO, ↑ or no change TPR · S9: slow-acting PAC with cortisol · S7: threat appraisal tracks vascular reactivity, challenge tracks cardiac | INDEX_QUOTE |
| E4 | sustained threat, no reappraisal | no source retrieved | NOT_FOUND |

E2 vs E3 is the strongest single result for this work order: **two psychological states with opposite
physiological signatures**, both at the same demand. A schema that has only "triggered / content" must
put challenge and threat in the same bin, and they are not in the same bin in the body.

### Channel F — relational / social

The order asks for channels "the literature adds". This one is added because the object being sensed in
this repo is a partnership, not a lone organism, and because the source is explicit that social
availability changes the baseline rather than adding a term to it.

| stage | label | anchor | status |
|---|---|---|---|
| F0 | social resources available = neural baseline | S10: the brain "expects access to social relationships"; it looks more at rest with resources present than alone | INDEX_QUOTE |
| F1 | load sharing; attenuated threat response | S10: handholding attenuates threat-related neural response; prefrontal regulatory circuits are *less* active, not more | INDEX_QUOTE |
| F2 | resources uncertain or absent | S10: "decreased access to relational partners increases cognitive and physiological effort" | INDEX_QUOTE |
| F3 | isolation / rejection | S12: rich social network ↔ attenuated autonomic and HPA activity; subordination, rejection and isolation are "powerful sources of stress" | INDEX_QUOTE |
| F4 | chronic isolation → allostatic load | S2 applied to S12 | PROPOSED, thin |

### Channels searched and not retrieved

| channel | status |
|---|---|
| behavioural (action/non-action staging) | NOT_FOUND — no source retrieved; not exhaustively searched |
| interoceptive accuracy | NOT_FOUND — not searched |
| Selye 1936 original (Nature) | NOT_FOUND — referenced inside S1 and S2; the paper itself was not retrieved, so no anchor rests on it |
| Lazarus & Folkman 1984 primary text | NOT_FOUND — appraisal is anchored only through secondary description in S7 and S9 |

No anchor in this return was refused by the network: every URL fetched returned. There is nothing marked
UNREACHABLE, and that is a statement about the fetch attempts made, not about the literature.

---

## 3. Unwelding "content"

"Content" in the code means `coherence >= 0.35`. That single string covers four different states:

1. **in range** — variable inside its reference interval, no deviation;
2. **out of range, managed** — deviation present, signed slope back toward the set-point, elapsed time
   inside the channel's own recovery window;
3. **out of range, flat** — deviation present, no slope, set-point itself moved (the stuck state);
4. **excursion returned** — left the range and came back inside the observation window.

The literature separates these cleanly, and the separation is not amplitude:

- **homeostasis** applies to a limited set of variables — pH, body temperature, glucose, oxygen tension —
  held within a narrow range of their set-points (S2).
- **allostasis** is "stability achieved through change": mediators (HPA hormones, catecholamines,
  cytokines, parasympathetic activity) move the operating point to meet demand, predictable or not
  (S2, S16).
- an **allostatic state** is when set-points or boundaries of control move beyond homeostatic limits, and
  the primary mediators go out of balance — "excessive production of some and inadequate production of
  others" (S2). Examples given: chronic hypertension; a flattened cortisol rhythm in major depression or
  after chronic sleep deprivation; chronically elevated cytokines with low cortisol (S2).
- **allostatic load** is the cumulative cost; **overload** is where pathology risk sits (S2, S16).

So the reading that distinguishes "in range" from "out of range but managed with a trajectory" is a
conjunction of four tests, not a magnitude:

| test | in range | out of range, managed | out of range, flat (allostatic state) |
|---|---|---|---|
| amplitude vs reference interval | inside | outside | outside |
| signed slope | ~0 | toward set-point | ~0 or away |
| elapsed time since onset vs k·tau | irrelevant | inside k·tau | outside k·tau |
| set-point shift | no | no | yes |
| cross-channel balance | consistent | consistent | imbalanced (e.g. C5) |

Amplitude alone is not merely insufficient; it is anti-correlated with the answer in the one case that
matters most. In appendix A, case C is a clean recovery from 2.0 to 0.1 — the healthiest series of the
four — and it produces the strongest trigger (coherence 0.150), because it moves the most.

Two slots follow from the owner's wording that the biology supports and the code lacks:

- **demand_source**: PREDICTED | UNPREDICTED | VOID. Allostasis is defined against both predictable and
  unpredictable events (S16), and "managed ... there's a plan for" is exactly the predicted case. A
  deviation explained by an anticipated demand is a different reading from the same deviation arriving
  unannounced, at equal amplitude.
- **setpoint**: the current code has none, so it cannot represent a state that is flat and wrong. See D in
  appendix A: drift 0.000, FELT_CONTENT "at baseline", while sitting 1.6 units off the set-point.

---

## 4. Proposed reading schema

Per channel, graded stage, signed direction, own time constant, explicit void. Unfilled slots are VOID,
never zero — the same rule the sensor already applies at the top level, pushed down to the channel.

```python
# PROPOSED — sketch only, not code in the repo.

CHANNELS = ("phys_autonomic", "chem_endocrine", "chem_inflammatory",
            "neuro", "psych_appraisal", "relational")

DIRECTION = ("TOWARD_SETPOINT", "AWAY_FROM_SETPOINT", "AT_SETPOINT", "VOID")
DEMAND    = ("PREDICTED", "UNPREDICTED", "VOID")
VOID_WHY  = ("NO_INSTRUMENT", "WINDOW_MISSED", "BELOW_DETECTION",
             "BUDGET_EXHAUSTED", "NOT_READ")

RANGE_STATE = ("IN_RANGE",              # test 1 pass
               "MANAGED",               # outside, returning, inside k*tau, set-point intact
               "ALLOSTATIC_STATE",      # outside, flat or moving away, or set-point shifted,
                                        #   or cross-channel imbalance
               "ALLOSTATIC_OVERLOAD",   # allostatic state sustained past a duration cut, with a wear marker
               "VOID")

@dataclass
class StageLadder:
    channel: str
    stages: list[tuple[int, str]]      # graded, ordered; index is the stage, not a threshold
    cut_sources: dict[int, str]        # stage boundary -> source id, or "UNDETERMINED"

@dataclass
class ChannelReading:
    channel: str
    stage: int | None                  # None == VOID; graded, never binary
    stage_window: tuple[float, float] | None   # seconds the stage implies, from the ladder
    amplitude: float | None            # SIGNED deviation from set-point, channel units
    units: str | None                  # required whenever amplitude is not None
    direction: str                     # DIRECTION, or VOID
    tau: float | None                  # channel time constant, seconds
    tau_source: str | None             # source id, or "UNDETERMINED"
    t_since_onset: float | None
    setpoint: tuple[float, float] | None   # reference interval, or VOID
    setpoint_shift: bool | None        # has the set-point itself moved
    demand_source: str                 # DEMAND
    epi: str                           # embodied_sensor.EPI_SUBTAGS value
    confidence: float | None           # <= EPI_CONFIDENCE_CEILING[epi]; None when VOID
    void_reason: str | None            # VOID_WHY when stage is None
    range_state: str                   # RANGE_STATE

@dataclass
class FeltReading:
    channels: list[ChannelReading]     # always all six; absent channels are VOID records, not missing rows
    k: float | None                    # multiples of tau; UNDETERMINED today
    projection: str                    # FELT_NO_DATA | FELT_CONTENT | FELT_TRIGGER
```

Design notes, each tied to a source:

- **Six channels, always six records.** A channel with no instrument is a VOID record with a reason, not a
  missing row. Otherwise the average silently reweights itself when a channel drops out — the same failure
  the 2026-12-08 repair fixed at the top level (no-data returning None, the same value as coherent).
- **epi per channel, not per sensor.** A self-report of appraisal is `asserted` (ceiling 0.50); a
  salivary assay is `instrumental` (0.97); an appraisal inferred from cardiovascular pattern is
  `inferred` (0.85). Reusing embodied_sensor's vocabulary means a graded reading cannot claim more
  confidence than its measurement kind allows, and the ceilings keep their own provenance row (N16,
  themselves not derived — stated, not hidden).
- **Stage is an index into a ladder, not a threshold.** The ladder's boundaries are time windows taken
  from sources; the index is what gets compared and counted.
- **tau is a slot, not a constant.** Channels A, B, C differ by three orders of magnitude (seconds,
  tens of minutes, ~90 min). One `CYC_DT` per claim cannot carry that.
- **The three strings survive as a projection.** FELT_NO_DATA when all six are VOID; FELT_CONTENT when
  every channel is IN_RANGE or MANAGED; FELT_TRIGGER when any channel is ALLOSTATIC_STATE or
  ALLOSTATIC_OVERLOAD. Every existing caller keeps working, and the new detail sits underneath. The
  projection loses information by construction, and says so in one place instead of six.

---

## 5. What the current computation actually measures

It fills **one** slot, and it fills it partially.

```
drift      = mean over read claims of |history[-1] - history[0]|
coherence  = exp(-drift)
cut        = coherence < 0.35   <=>   drift > 1.0498   (claim-state units)
```

In the schema's terms that is `amplitude`, **unsigned**, sampled at the two edges of the observation
window, averaged across claims that may be in different units, with no channel, no set-point, no tau and
no direction. It is 1 of the 16 fields in ChannelReading, and 0 of 6 channels.

Seven consequences, each observed in the code or the probe rather than argued:

1. **Sign is lost.** A return toward baseline is scored as motion. Case C (2.0 → 0.1) reads 0.150, the
   worst of the four; it is the only case that is recovering.
2. **Path is lost.** Case B (0 → 1.6 → −1.6 → 1.6 → 0) reads 1.000, "at baseline", after a full
   excursion in both directions.
3. **Set-point is lost.** Case D (flat at 1.6) reads 1.000 and prints the words "at baseline".
   B and D return *identical* strings from opposite situations — the exact pair the schema must separate.
4. **Window edges only.** Everything between `history[0]` and `history[-1]` is discarded, so a state that
   is entered and left inside the window is invisible, and the same physiology read over a longer window
   yields a larger drift.
5. **`history[0]` is not a baseline.** `query()` clears history before stepping, so index 0 is the state
   after the first integration step. The sensor measures displacement from its own second sample.
6. **Units do not survive the mean.** The demo soil graph already averages mulch water, hyphal density and
   albedo. Whatever 0.35 means, it means something different for each, and `exp(-drift)` does not normalise
   it. This is a second, independent reason the cut is OPEN — not just "a model's guess", but a quantity
   that cannot be transferable as written.
7. **Void stops at the sensor.** `trajectory_to_frame_reading` filters out FELT_NO_DATA before counting
   events, so a run in which nothing was read reaches `_derive_confidence` with zero events and returns
   0.70 — the same confidence as a fully coherent run (appendix B, measured). The 2026-12-08 repair fixed
   "unread is not zero" inside `felt_sensor`; the bridge converts VOID back to full confidence one layer up.
   Related: the penalty is `0.70 - 0.10 * n_events` where each *step* contributes a string, so the same
   sustained episode costs 0.10 over 10 steps and 0.40 over 40 steps, to the floor of 0.30. The penalty
   scales with sampling rate, not with the state.

---

## 6. Cut-point provenance

Every cut this return proposes, and where it comes from. No cut is set by judgement.

| # | cut | value | provenance |
|---|---|---|---|
| 1 | autonomic onset | seconds | S3 (VERIFIED) |
| 2 | autonomic reflexive withdrawal | "quickly", short-lived | S3 (VERIFIED, no number given) |
| 3 | post-stress sympathoexcitation | ≤ 10 min of recovery | S13 (VERIFIED) |
| 4 | ACTH rise | 1-5 min | S14 (VERIFIED) |
| 5 | cortisol first measurable | 10 min | S14 (VERIFIED) |
| 6 | cortisol peak | 15-20 / 20-30 / 20-40 min | S4 / S14,S5 / S11 — CONFLICTING; adopt one, record which |
| 7 | cortisol recovery | 40-60 min after termination; 45-60 min; "an hour or more" | S11 / S14 / S5 |
| 8 | cytokine silent lag | 0-10 min | S5 (VERIFIED) |
| 9 | cytokine rise | 40-50 min | S5 (VERIFIED) |
| 10 | IL-6 peak | ~90 min, not before 60 | S5, S6 (VERIFIED) |
| 11 | IL-6 still elevated | 120 min | S5 (VERIFIED) |
| 12 | non-genomic vs genomic glucocorticoid | ~20 min vs 1-2 h | S11 (VERIFIED) |
| 13 | allostatic state, "many days" | repeated elevation over many days | S2 (VERIFIED as wording, not as measurement) |
| 14 | k (multiples of tau inside which a return counts as managed) | — | UNDETERMINED |
| 15 | amplitude reference interval per channel | — | UNDETERMINED (instrument-specific; not searched) |
| 16 | cross-channel imbalance rule | — | UNDETERMINED (S2 states the phenomenon; no rule, no number) |
| 17 | allostatic state → overload duration | — | UNDETERMINED |
| 18 | epi confidence ceilings | 0.50-0.97 | embodied_sensor.py:64-80, provenance row N16 — repo's own, not derived |
| 19 | replacement for the 0.35 drift cut | none proposed | this return proposes an ordering (tests in §3), not a number |

On 19: the honest replacement is not a better constant. It is that a cut is only meaningful once
amplitude is expressed against a reference interval in that channel's own units, at which point the
question "is 0.35 right?" no longer has a single answer. Until intervals exist, the sensor should report
stages and directions and decline to grade — VOID over guess.

---

## 7. Cheapest experiment that would test the schema

### E1 — four-case discrimination test (cheapest; already piloted)

**Cost:** one script, no instruments, no participants, no new data. The pilot ran in this session
(appendix A).

**Construction:** four claim histories with the same units and the same window:
A monotone ramp to a plateau; B out and back to start; C high and returning toward the set-point;
D flat, off the set-point.

**Current result (measured):** B and D both `FELT_CONTENT coherence=1.000`; C reads 0.150, worse than A's
0.202, though C is the only recovering case.

**Pass criterion for the schema:** all four receive distinct `(stage, direction, range_state)` triples, and
specifically C → MANAGED and D → ALLOSTATIC_STATE, while B → IN_RANGE with a recorded excursion.
**Fail criterion:** B and D still collapse to one reading, or C is ranked as worse than D.

**What it does and does not prove:** it proves the separation property — that the added slots carry
information the three-reading version discards. It says nothing about whether the stages exist in an
organism, because the series are constructed. That is E2's job.

### E2 — one session, four time points (cheapest that also tests the anchors)

**Cost:** one operator, one sitting, no lab: four samples at 0, +2, +30, +90 min against a single
standardised stressor (a 5-minute public-speaking task is the usual one).
Channels A and E from instruments and self-report; B from salivary cortisol if available; C only if the
session can wait 90 min, otherwise VOID.

**Why those times:** they are the anchors, not a convenience. +2 min lands in A1/A2 and before any cortisol
rise (B1-B2); +30 min lands inside all three published cortisol peak windows (B3) and inside the IL-6 rise
(C2); +90 min lands on the IL-6 peak (C3) with cortisol recovered (B4).

**Pass criterion:** at +30 min the schema separates two operators who return the same three-reading string,
in the direction the anchors predict (one recovering, one still engaged or shifted).
**Falsifier:** the four readings are explained by elapsed time alone, i.e. the schema reproduces the clock.

---

## Appendix A — drift probe output (this session, head e0ab617)

```
A monotone ramp to plateau       drift=1.60 amp_max=1.60 -> FELT_TRIGGER coherence=0.202
B swing out and back to start    drift=0.00 amp_max=1.60 -> FELT_CONTENT coherence=1.000
C high, recovering toward base   drift=1.90 amp_max=1.90 -> FELT_TRIGGER coherence=0.150
D high, flat (stuck off-baseline) drift=0.00 amp_max=0.00 -> FELT_CONTENT coherence=1.000

threshold 0.35 in drift units: drift = -ln(0.35) = 1.0498
  drift=1.00 coherence=0.368 -> CONTENT
  drift=1.05 coherence=0.350 -> TRIGGER
```

Note on D's `amp_max=0.00`: amplitude is computed against `history[0]`, which for D is already 1.6. That
zero is the defect, not a measurement — D is 1.6 units off a set-point of 0 for its whole window.

## Appendix B — bridge probe output (this session, head e0ab617)

```
all-unread  confidence= 0.7  | assumptions: ['felt_events_count=0']
one-trigger confidence= 0.50 | assumptions: ['felt_events_count=2']
```

Two identical trigger strings (one per step, same episode) count as two events. A trajectory with no
readable claim is indistinguishable, in confidence, from a coherent one.

## Sources

Status vocabulary: VERIFIED = the passage was read and supports the claim. INDEX_QUOTE = the passage was
returned by the search index for that page, but the page itself was not fetched. NOT_FOUND = searched, not
retrieved. No anchor here was written from memory.

| id | source | status |
|---|---|---|
| S1 | Selye H. Stress and the General Adaptation Syndrome. BMJ, 1950-06-17. PMC2038162. Three stages: alarm reaction, resistance, exhaustion; A.R. manifestations disappear or reverse in resistance and reappear in exhaustion; "adaptation energy" finite. | VERIFIED (full text fetched) |
| S2 | McEwen BS. Stressed or stressed out: What is the difference? J Psychiatry Neurosci 2005;30(5):315-318. PMC1197275. Homeostasis as a limited set of essential variables; allostasis as stability through change; allostatic state as mediator imbalance with set-points beyond homeostatic limits; allostatic load/overload; examples incl. flattened cortisol rhythm, high cytokines with low cortisol. | VERIFIED (full text fetched) |
| S3 | Ulrich-Lai YM, Herman JP. Neural Regulation of Endocrine and Autonomic Stress Responses. Nat Rev Neurosci 2009;10(6):397-409. PMC4240627. ANS onset in seconds and rapid reflex withdrawal; HPA peak "tens of minutes"; limbic forebrain/hypothalamus/brainstem circuits; chronic reorganisation of stress circuitry. | VERIFIED (full text fetched) |
| S4 | Russell GM, Lightman SL. The human stress response. Nat Rev Endocrinol 2019. doi:10.1038/s41574-019-0228-0. Pulsatile circadian cortisol; SAM within seconds then HPA with peak 15-20 min; CRH- to AVP-dominant switch and reduced metabolism in chronic stress. | VERIFIED (page fetched; abstract + intro read). The 15-20 min figure sits in §Acute stress, reached through the index quote for the same page, not the fetched excerpt. |
| S5 | The effects of acute psychological stress on circulating and stimulated inflammatory markers: a systematic review and meta-analysis. Brain Behav Immun 2017;64:208-219. PMC5553449. IL-6 no change 0-10 min, rise 11-120, largest at 90 min; IL-1β largest 40-50 min; TNF-α 31-50 min; cortisol peak 20-30 min and return in an hour or more. | INDEX_QUOTE |
| S6 | The impact of acute stress on hormones and cytokines and how their recovery is affected by music-evoked positive mood. Sci Rep 2016;6:23008. IL-6 peak not before 60 min; cortisol maximal more than 15 min after the stress test. | INDEX_QUOTE |
| S7 | Subjective, physiological, and behavioral effects of threat and challenge appraisal. J Pers Soc Psychol 1993;65(2):248. doi:10.1037//0022-3514.65.2.248. Threat appraisals track vascular reactivity; challenge appraisals track cardiac reactivity. | INDEX_QUOTE (abstract) |
| S8 | Biopsychosocial model of challenge and threat (2004 PDF, liberalarts.du.edu). Task engagement indexed by ↑HR and ↑contractility; challenge by ↑cardiac output and ↓total peripheral resistance; threat by little/no ↑CO and ↑ or unchanged TPR. | INDEX_QUOTE |
| S9 | A Theory of Challenge and Threat States in Athletes: A Revised Conceptualization. Front Psychol 2020;11:126. Challenge = fast SAM; threat = slow PAC with cortisol. | INDEX_QUOTE |
| S10 | Social Baseline Theory: The Social Regulation of Risk and Effort. PMC4375548. The brain expects access to relational partners; isolation raises cognitive and physiological effort; handholding attenuates threat-related neural response; prefrontal regulatory circuits less active under support. | INDEX_QUOTE |
| S11 | Acute stress and episodic memory retrieval (Stanford PDF, 2016). Non-genomic glucocorticoid effects at ~20 min; genomic effects 1-2 h; cortisol peak 20-40 min and return 40-60 min after stressor termination. | INDEX_QUOTE |
| S12 | Beckes & Coan. Social Baseline Theory: The Role of Social Proximity in Emotion and Economy of Action. Soc Personal Psychol Compass 2011. doi:10.1111/j.1751-9004.2011.00400.x. Social proximity attenuates cardiovascular arousal and inhibits stress hormone release; rejection and isolation are sources of stress. | INDEX_QUOTE |
| S13 | Sympathoneural and Adrenomedullary Responses to Mental Stress. PMC5280073. Muscle sympathetic nerve activity significantly elevated for up to 10 min of recovery. | INDEX_QUOTE |
| S14 | Assessing the Neuroendocrine Stress Response in the Functional Neuroimaging Context. PMC2729803. ACTH measurable 1-5 min; cortisol measurable at 10 min, peaking 20-30 min, recovery 45-60 min. | INDEX_QUOTE |
| S15 | Protective and Damaging Effects of Stress Mediators. N Engl J Med, 1998-01-15, doi:10.1056/NEJM199801153380307. | INDEX_QUOTE only; page not fetched (paywall expected, not attempted) |
| S16 | The concept of allostasis in biology and biomedicine. PubMed 12614627 (2003). Allostasis as active adjustment to predictable and unpredictable events; two types of allostatic overload. | INDEX_QUOTE |
