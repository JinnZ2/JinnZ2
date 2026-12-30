Status: PROPOSED. Built and tested 2026-12-19 (37 tests for items 1-12; 43 for the decision tools; 17 for the scanner; 17 for the vision sequence; 7 for the bridge output; 14 for the cab case, hand checks, climate and operator read; 20 for the stop check; stdlib unittest). Read by Gemini (WO-REVIEW981, HOLD, five breaks, all
fixed 2026-12-19). Read by GPT (WO-REVIEW981, REVIEW_FAIL on all five PRs, eight breaks, all reproduced with GPT's inputs and fixed 2026-12-19, each with a regression test; GPT's remaining scope still open). Fix check by Grok (2026-12-19) and Gemini (2026-12-23): all eight FIXED; Gemini's two side findings, promise_gap range and stop_check physical limit, fixed 2026-12-23 with regression tests and not yet read by another family. Read by Vibe (WO-REVIEW-FR5, 2026-12-23, HOLD on all five PRs): every break reproduced and fixed 2026-12-23 with regression tests. Those fixes read by GPT (WO-REVIEW981 notes 5 and 6, 2026-12-23, REVIEW_FAIL: 981, 983 and 990 fixed; 987 and 988 not; new breaks in the arithmetic, the load words and the capture order): every break reproduced and fixed with regression tests. Same two notes read by Grok (2026-12-23 and 2026-12-26, REVIEW_PASS from reading the code, no tests run; it named process, law and cost as two-sense words still open, and overlapping load words as a possible mis-tie, both covered by these fixes). These fixes read by Vibe (WO-REVIEW981 note 7, 2026-12-27, REVIEW_FAIL: load words, two-sense words and the named limit fixed; numbers, kept values and the capture order not): every break it named reproduced and fixed with regression tests; its point that a word list alone cannot settle a word's meaning stays open. Same note read by Gemini (2026-12-28, REVIEW_PASS from reading the code, no tests run; it named a load that is not text, which raised in the scanner, and a probability of true): fixed with regression tests. Those fixes read by Kimi (WO-REVIEW981 note 8, 2026-12-28, HOLD, blind, all tests run: R1 to R6 fixed; records of the wrong shape raised, and a label dated in the future read CURRENT, which Gemini's base return had named first): every break reproduced and fixed in every tool with one shared reader (shapes.py) and a sweep test (test_shapes.py, 16 tests). **Read this part first:** the sweep then showed something worse than the crashes. A yes/no slot filled with the word "no" printed the clean answer (GOAL_HOLDS, CLOSED_LOOP, LINKED, EMERGENT_PATH, BLACK_SWAN_CANDIDATE, PRESENT) with nothing said. A crash stops the work; that one reads as sound. Now anything but true, false or null in such a slot counts as unknown and is named, and the test puts "no" in every yes/no slot of every record it holds. In the motivation trace, PRESENT now needs every node answered: an unknown N1 used to pass. Those fixes read by GPT (WO-REVIEW981 note 9, 2026-12-29, REVIEW_FAIL, tests run: the crashes, dates and reasons fixed in what it sampled; unknown slots not): an unknown main_line was read as the main line, an unknown segmented as not split, a step not known to be taken as not taken, and a side link to no step as seen. Reproduced and fixed with GPT's rule: an answer stands only when every way of filling the unknown slots gives it, else VOID. test_readings.py (9 tests) checks that against brute force for eleven tools; it also found root_cause saying OK beside a link whose fix level is unknown. The version before that also read by Grok (note 9, 2026-12-30, HOLD, tests run, marked not blind): motivation.trace called directly, not through combine, still read knows_process "no" as a yes. Reproduced, and the reading moved into motivation.py, so every route in reads the same; test_direct_calls.py (8 tests) finds every yes/no slot in the code and fails when one has no case. quiet_sensor no longer says NO_DROP while it is unknown whether the sensor is on; "protocol" asks which sense is meant (Grok). Open: other single words that carry two senses, and whether PRESENT should ask if the actor knew a step already taken. These last fixes are not yet read by another family; not field-used. Every item stays PROPOSED until a second family audits it and runs it on a case of its own.
written by: Claude (Anthropic family) · fieldreason · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 13:00-13:58 UTC (speech recognition; words as received). Owner request,
13:57 UTC: "if you look through this conversation and pull out the things that AIs should know, we could make
tools around those items."

# fieldreason

Python 3 stdlib only, no network, runs on a phone. Twelve readings an AI tends to miss, pulled from one talk about
dock work, idling, production control, hiring and certificates. One tool for the first (motivation), one shared
record with a small check each for the rest.

```text
FILES
  motivation.py           item 1: motivation as a verb (N1..N4 trace + reading audit)
  coupling_checks.py      items 2-12: shared record + one check function each
  test_fieldreason.py     37 tests
  cases/items_2026-12-19.json               shared record, exported (test keeps it current)
  cases/motivation_worked_2026-12-19.json   motivation worked cases W1-W5

RUN
  python3 motivation.py                     worked cases
  python3 motivation.py --audit "text"      flag social/judgment readings of "motivation"
  python3 coupling_checks.py                item map, one worked case each
  python3 -m unittest test_fieldreason.py
```

## Item 1: motivation (owner's definition, OBSERVED)

> "Motivation is knowing a step to take, taking that step. That action. ... Motivation is not projecting some kind
> of judgment on somebody. ... It is just knowing the next step and doing it."
> "We talk about trees being motivated. We talk about animals being motivated. If we talk about humans being
> motivated, same thing."

```text
process ──▶ next step ──▶ action                 N1 PROCESS_KNOWN
   N1          N2           N4                   N2 NEXT_STEP_KNOWN
                ╲                                N3 SIDE_LINK_SEEN (side step that looks unrelated feeds back)
                 ╲── side step ──▶ feeds back    N4 STEP_TAKEN; if known and not taken: WHAT CONDITION held it
                        N3
hold conditions (starter set): resource_missing · permission_withheld · outside_envelope · nobody_started ·
                               step_not_visible · signal_not_delivered
segmentation: an actor in a box sees only its box; a side link that crosses a box edge breaks N3

WORKED (inputs are Claude's reading of her account, DERIVED)
  W1 farm, iced tea, "take a sip, put it down, and go"     PRESENT
  W2 dock crew box, trailer sweep, top-stacked freight      BROKEN N1 (process past the box not held), N3 unseen
  W3 receiver at the leveler button, nobody started         BROKEN N4, held_by nobody_started
  W4 maple extending toward a canopy gap                    PRESENT (same structure, no human-only layer)
  W5 production control kept off the floor and QC           BROKEN N3 (QC side link sits in another box)
```

The reading audit flags terms the owner named as wrong for her word (laziness, pep speech, judging, talking about,
advertising, life coach) plus a short PROPOSED extension (mindset, willpower, work ethic ...). A term under negation
in its own sentence is reported, not flagged. A flag is a question for the reader, not a verdict.

## Items 2-12 (coupling_checks.py)

```text
id  item                                   check              case from the talk                  verdict
 2  goal coupled to operating envelope     goal_envelope      no-idling at -20 F: engine, cab     GOAL_BREAKS_COUPLED_ENTITY
 3  chain backward, not the last link      root_cause         dock plate / cluttered button       HIERARCHY_INVERTED
 4  prevention unrecorded; quiet sensor    prevention_ledger  sweep, top freight; reports stop    2 uncounted; SENSOR_OFFLINE
                                           + quiet_sensor
 5  desk decides on filtered data          decision_channel   production control, QC off-limits   FILTERED_ONLY
 6  redundancy at the wrong layer          redundancy_layer   tablet + app + buzzer -> 1 person   REDUNDANCY_AT_WRONG_LAYER
 7  activation: one start, others follow   activation         receiver moves once she walks up    ACTIVATION_THRESHOLD
 8  underloaded capacity                   capacity           800 hp engine run at 100            UNDERLOAD, BASELINE_LOCK_IN
 9  same label, changed contents           label_revision     old SDS on new powder; certificate  STALE; NO_REVISION_DATE
 10 procurement logic pointed at people    selection_basis    "box from China" hiring             PROCUREMENT_LOGIC
 11 tacit knowledge, encoder loss          encoder_loss       school as the format encoder        LOSSY
 12 coupled facts in split text clusters   split_clusters     idling policy vs warm-up manuals    SPLIT
```

Each entry in the shared record carries: her words (OBSERVED), the corpus pull (PROPOSED: her report, not
counted), the rule (DERIVED), the worked case, what already covers it in JinnZ2, and outside facts cited in the
talk with their check status. Unfilled inputs return VOID, and so does an empty list: no facts, no signal channels or
no chain is nothing checked, not LINKED, LOSSLESS or an error (Vibe WO-REVIEW-FR5). The underload threshold (0.40 of rated) is PROPOSED.
Item 9's dates are ILLUSTRATIVE; she gave none.

## What JinnZ2 already had (checked against main at d26d2176 and draft PR 979)

```text
item  coverage   where
 1    NEW        near: tools/fieldtools/precheck.py (TN24, general motive/moral layers; no motivation nodes)
 2    PARTLY     draft PR 979 tools/fixclaim/ (anti-idling, DPF/DEF claim audits); this is the general goal check
 3    PARTLY     dispatch/orders/WO-DECAUDIT1.md (order, not a tool); NOTICE_FOR_AI_ROLE_LIMIT.md (dock case)
 4    PARTLY     NOTICE_FOR_AI_ABSORBED_COST.md (notice, no ledger or sensor check)
 5    PARTLY     dispatch/orders/WO-BIOEXEMPT1_Q1-evidence-notes.md "OFFICE vs FLOOR" (notes)
 6    NEW
 7    NEW        feeds motivation.py hold condition nobody_started
 8    NEW        in this repo
 9    NEW        near: tools/tracetools/record_trace.py (field account vs record; different check)
 10   NEW        near: credential_primary.py (an operator frame, not a selection check)
 11   PARTLY     NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md
 12   PARTLY     draft PR 979 C11 AI_PULLS (pulls near one label; this checks cluster splits)
```

## Corrected from the talk

Apollo 1: a reply in the talk said the cabin "ran at low pressure on pure oxygen". In the pad test the cabin held pure
oxygen slightly above sea-level pressure; the pure-oxygen choice came from the low-pressure flight design. The
coupling point (a saving priced without what it was tied to) stands; the mechanism is fixed in item 2's record.

## Not established

- that the twelve are the full set from the talk; the 00:19-00:24 UTC idling/DPF talk is already in PR 979
- any cited outside fact (HazCom three-month SDS rule, Toyota genchi genbutsu, Ford 1913-14 turnover, Rivera 2012,
  Burning Glass, Polanyi 1966, wet-stacking load threshold): cited in the talk, not re-read at source here
- the worked-case inputs are Claude's reading of a voice account; the owner has not checked them
- the reading audit is a word-level screen: it misses readings made without its words

## Decision tools (added 2026-12-19, stacked on PR #981)

Owner request, voice 2026-12-19 15:00 UTC: "let's set those up as tools. That way they're offered. They can be
individual and they can be combined. But that way, whatever decision or thing that an AI wants to look at, they're
able to be picked up, utilized, looked at, assessed". Source talk 14:15-15:00 UTC.

```text
FILES
  trajectory.py        judge a goal by the trajectory it sets, not by hitting its number
                       assess() · seeable() gray rhino vs black swan · pf_interval() P-F curve
  structural_move.py   small structural move before the big fix: rank_moves() on Meadows' twelve places (small moves
                       listed highest leverage first, whatever order they were proposed in),
                       time_constant() for knowledge that leaves before it can move
  promise_load.py      promise_gap(): an unbacked promise widens a gap that is itself a load;
                       delivered_fraction must be a finite number in 0..1 and backing True/False, else VOID with
                       the reason (the value as given kept in "rejected") and the gap is a floor; the sum is exact and
                       not rounded, so it shows neither more than is known nor zero for a small gap: one bad number never cancels another promise's gap;
                       no promises listed is VOID, not BACKED;
                       gradient(): a flow runs down a difference, motive NOT_REQUIRED (her correction)
  combine.py           one decision record, any subset of tools (these + the item 1-12 set), cross-links
  numeric.py           what counts as a usable number, shared by every tool here (finite int or float, not true/false,
                       within 1e300); anything else is VOID with its reason and the value, whole;
                       a small result that is not zero never reads as zero
  shapes.py            how a record of any shape is read, shared by every tool here: an entry that is not a record keeps its
                       place as unknown, so it can hold an answer back and never help one through; a yes/no slot holding
                       anything else ("no", 1) is unknown; what could not be read is listed, with the value as given
  test_decision_tools.py   43 tests
  test_shapes.py       16 tests: every tool, every shape JSON can hold, in every field
  test_readings.py     9 tests: random records with slots blanked, against every way of filling them
  test_direct_calls.py 8 tests: every yes/no slot in the code, filled with something that is not true or false, called directly
  cases/decision_tools_2026-12-19.json   worked cases + the combined school demo

RUN
  python3 combine.py --list              every tool name
  python3 combine.py --demo              school test scores, five tools together
  python3 combine.py record.json [--only trajectory,rank_moves]

ANCHOR (owner agreed, voice 15:04 UTC: "that allows anchor points of viewing the different trajectories ... without
being completely reasoning unanchored")
  every trajectory and branch carries energy_base (what flow or load drives it) + precedent (where the same shape
  ran before) + probability (with whose estimate) + depends_on ("only if this and this and this")
  both -> ANCHORED · one -> PARTIAL (names the missing one) · neither -> UNANCHORED, kept apart, never dropped
  the anchor weights a trajectory; it does not gatekeep it, and it never changes the trajectory verdict

CROSS-LINKS (only when both tools ran)
  PATCH_ON_PATCH  trajectory at risk + first proposed move pushes on numbers
  GAP_WIDENING    unbacked promises + no low-cost structural move listed
  PULL_MISSING    gauge pushed as the goal + motivation broken
```

```text
WORKED (inputs are Claude's reading of her account, DERIVED; numbers marked ILLUSTRATIVE where she gave none)
  T1 anti-idling rule                  TRAJECTORY_RISK  engine + operator bend; engine harm delayed
  T2 school test scores                TRAJECTORY_RISK  GAUGE_AS_GOAL; desire is the condition (her core)
  T3 hospital discharge target         TRAJECTORY_RISK  readmission delayed; no emergence condition; UNANCHORED
  T4 onshoring, fissured contractors   TRAJECTORY_RISK  tacit knowledge leaks at each handoff
  T5 FAA ground stop 2026-11-13        GRAY_RHINO       a prior one-link outage was on record
  T6 daily hands-on vs quarterly check CATCHES_AT_P vs FINDS_OUT_AT_F
  S1 pallet on the walkway             PROGRAM_FIRST flagged; move the pallet ranks first, SOURCE_REMOVAL
  S2 rebuild the industrial base       PROGRAM_FIRST; old-timers as scouts; WINDOW_CLOSING
  P1 promised factory jobs             UNBACKED_LOAD, outlets VOID until named
  P2 capital leaving a worn base       gradient, motive NOT_REQUIRED
  COMBINED school demo                 PATCH_ON_PATCH + PULL_MISSING
```

Not established (decision tools): Meadows' level for each move is a judgment call; the half-P-F inspection rule,
Heinrich ratios, Schmidt and Hunter 1998, Weimar mechanism, BP Whiting lockout, CrowdStrike 2024, FAA Jan 2023 and
Nov 2026 outages, hospital readmission penalties: cited in the talk, not re-read at source here. No other model
family has read these tools.

## Scanner (added 2026-12-19, stacked on PR #983)

Owner, voice 2026-12-19 15:21-15:24 UTC: "any situation, any environment, can take a video, can scan it, and can break
it down to the physics, the trajectory ... It is not a judgment tool." "they're kind of like suggestions, but they're
not judgments ... we can give the measurements."

```text
FILES
  scene_scan.py        scan(scene, requirements=None) · validate_scene() · mandate_overlay() · SceneExtractor (interface)
  test_scene_scan.py   23 tests
  cases/gate_scan_2026-12-19.json   gate worked case

FLOW
  video/photo/field note/voice ──EXTRACTOR (vision model or person; NOT here, stdlib has no vision)──▶ scene record
  scene record ──validate_scene()──▶ problems listed, nothing filled
  per component: purpose ──▶ loads to consider ──▶ OBSERVED (value, unit, channel, source)
                                            ├──▶ COUPLED TO (load path)
                                            └──▶ TO BE ASSESSED (rate, degree VOID; where to measure)
  observation -> load: observed only when the observation names it ("load": "<load text>", or [] for none of them).
    Words in LOAD_TERMS (PROPOSED) make a candidate to confirm, with the observation and the words shown, so "vehicle
    paint temperature" is not read as a push and "vehicle push" is not lost;
    what ties to no load is listed in OBSERVED_NOT_TIED_TO_A_LOAD. Duplicate or missing component ids are problems.
    A load, loads, attached_to or what that is not text is a problem too, shown as given; it settles nothing
  trends ──▶ anchored trajectory (trajectory.branch)
  requirements (optional) ──▶ SUGGESTION "possible future conflict if trend holds"; never pass/fail

GATE WORKED CASE (her stated observations tagged voice; everything else illustrative)
  leaf (purpose: block entrance or exit) · hinge · clasp (weathering) · hinge post · latch post · soil
  observed: gravity, tensile strength of the metals, weathering at the clasps, soil differentiation along the posts
  trend: slope mismatch grows as the posts settle unevenly; anchor PARTIAL (energy base named, precedent VOID)
  overlay: REQ-ILLUSTRATIVE-1 (not a real mandate) -> "watch": rate and current value VOID, so no crossing time
```

Not established (scanner): the loads-to-consider list per component kind is Claude's starter set; no video has been
run through it; the gate's age ("let's say, 5 years") is her illustration; calibration against a real gate's
history is the open test. Run through combine.py as "scene_scan".

## Vision sequence (added 2026-12-19, stacked on PR #987)

Owner, voice 2026-12-19 15:44 UTC: "let's set up that sequence. So that ... whatever specialized models are able to
input the information in from any given scene, in the sequences needed that would have an output that would be
readable by you."

```text
FILES
  vision_sequence.py        stage contracts, adapters for each model kind's JSON, geometry, cross-capture rates,
                            to_scene() -> the scanner's scene record
  test_vision_sequence.py   17 tests
  cases/gate_vision_sequence_2026-12-19.json   gate example (model outputs HAND-MADE, ILLUSTRATIVE)

ORDER (model names are examples of a kind; no weights, no downloads, models run elsewhere)
  capture: image + camera roll (phone gravity sensor) + optional scale reference
  S1 detect    YOLO-type           labels, boxes             cannot: shape, depth, material
  S2 segment   SAM-type   needs S1 outline per part          cannot: names, depth
  S3 depth     Depth-Anything-type needs S2  relative depth  cannot: metres without a scale reference
  S4 features  DINOv2-type needs S2 embedding per part        used to match the same part across two captures
  S5 label     general VLM, optional, needs S1: kind/material WORDS only, low weight, never a measurement
  missing stage -> VOID; stage run without its input -> DEPENDENCY_BROKEN, ignored

DERIVED
  outline axis from image vertical (principal axis of the polygon)
  lean = axis - camera roll, upright parts only; no roll -> lean VOID
  rate = lean change per year for a part matched across two dated captures (similarity >= 0.80, PROPOSED floor),
         from the earlier date to the later one, whichever capture was given first; a camera roll that is no usable
         number is listed in "rejected" and gives no lean
  every part of either capture gets a row; a part seen in only one, or any other missing rate, is VOID with its reason; earlier and later are said only when both dates show it, never from the order of the call

GATE EXAMPLE (all model outputs ILLUSTRATIVE)
  hinge post lean 1.38 -> 2.08 deg over six months -> 1.38 deg/yr; leaf lean VOID (not an upright part)
  scanner overlay with an illustrative 5 deg limit: "possible future conflict ... in about 2.12 years" (SUGGESTION)
```

Not established (vision sequence): no model has been run; the match floor is uncalibrated; image-axis lean assumes
the camera looks square-on (perspective not corrected); depth is relative without a scale reference. Also changes
scene_scan.mandate_overlay so a zero or receding trend says so instead of "watch".

### Optional output: Geometric-to-Binary bridge (added 2026-12-19)

Owner, voice 2026-12-19 15:46 UTC: "Let's set that up as an option on there."

```text
FILES   bridge_out.py, test_bridge_out.py (7 tests), cases/gate_bridge_out_2026-12-19.json
USE     vision_sequence.gate_example(bridge=True)   or   python3 vision_sequence.py --bridge
        bridge_out.encode_scene(scene_record) -> bits, decode, round-trip check, layout, report

FROM THE BRIDGE REPO (Geometric-to-Binary-Computational-Bridge @ d77b73e)
  BinaryBridgeEncoder shape (from_geometry / to_binary / sha256 checksum / report)
  bridges/common.py gray_code, bits_from_int, band_index, gray_bits (copied; checked against the repo when
    BRIDGE_REPO is set)
  field pattern [flag 1b][magnitude 3b Gray over 8 bands]; fixed-width records (GIES-8)

LAYOUT  [n_parts 4b][n_links 4b]
        per part [kind 3b] + lean, lean_rate (signed) + rel_depth, hinge_offset, sag_ratio
          each [present 1b][sign 1b if signed][magnitude 3b Gray]   = 25 bits per part
        per link [part 4b][attached to 4b]
GATE    66 bits; post lean band 2-3 deg, rate band 1-2 deg/yr; offset and sag VOID (not measured);
        leaf -> post link; decode re-encodes to the same bits; every value inside its band
```

Banded by design: a value comes back as its band, not the number; the plain scene record stays beside it. Band
edges PROPOSED, uncalibrated. GIES octahedral tokens (O/I/X/D) not used: no reading of scene parts onto those
states exists, so not encodable atm. Hinge offset and panel sag have slots but no stage measures them yet.

### First real-picture case: truck cab cup holders (added 2026-12-19)

```text
FILES   cab_case.py, test_cab_case.py (14 tests), cases/cab_cupholder_2026-12-19.json
INPUT   four phone photos from the owner; S1-S4 not run (VOID); S5 = general VLM read by Claude, every field tagged
        with source and confidence; scale = 250 ml slim can, 133 mm x 53 mm (Crown Holdings product page)
REF     the owner's by-eye read, six voice parts, raw, OBSERVED; drink positions = the two cans (her placement)
RESULT  curvature of the slanted slot under the parking brake knob: MATCH
        can rim against the parking brake knob: MATCH in the image plane; contact in depth VOID
        hand path between the round cup and the parking brake knob: MISSED by S5, added from her read
          (image-plane gap about 53-55 mm; operator hand width VOID)
        spill on every brake engage or release: not in a still photo; recorded from her as the failure signature
BRANCH  bigger than the small can: A hand around to the left, repeated strain; B hand pushes the container and the
        knob springs back into it, spill (her words; cycle count VOID)
OUTCOME clearance -> container size -> diet: "So that is my diet." (her words)
EFFECT  her words: container size (8-ounce mug or can) set by the clearance; OBSERVED
BRIDGE  290 bits, round trip same bits; most fields VOID; no clearance field in the layout (not encodable atm)
```

### Operator read: standing field on every scene record (added 2026-12-19)

Owner, voice 2026-12-19 16:03 UTC: "let's do that for right now, because once the video is able to capture moving
aspects, then these things can be captured in real life. But at least it's a starting point and more than we had
yesterday."

```text
WHY      cab case: the stills caught what sits still (slot curve, can rim at the knob) and missed everything that
         exists only in use (hand path, knob spring-back, number of pulls). The operator is the only sensor for those.
FIELD    scene["operator_read"] = {source, words (raw, OBSERVED), motion_paths, duty_cycle {what, count, per},
                                   failure_signatures, consequences}
SCAN     scan() returns OPERATOR_READ and incomplete_axes; an empty slot is VOID and listed as
         "<slot>: motion/use unobserved"; a duty cycle without a count adds "duty_cycle: count VOID".
         Not a validation problem: the record is well formed, only unobserved on those axes.
LATER    a video stage that captures motion can fill motion_paths and duty_cycle; until then they come from the operator.
```

### Hand clearance for the parking brake pull (added 2026-12-19)

```text
ASK      owner, voice 16:04 UTC: average hand and finger size for pulling the parking brake, and where the hand has to be
SOURCES  hand breadth: ANSUR II (U.S. Army 2012; Gordon et al. 2014) via NC State Ergonomics Center summary tables
         hand/palm/finger lengths, finger width: FAA Technical Operations survey (2006-2008; Bradtmiller et al. 2008)
         hand thickness: VOID (not in either source read); her own hand: VOID (not measured)
MODEL    hook grip on the yellow knob, pull toward the driver; knuckle breadth overhangs the knob toward the can by
         (breadth - knob width)/2; knob 40-45 mm and gap 53-55 mm are S5 photo estimates, image plane only
RESULT   5th women 71.9 mm ... 95th men 96.0 mm breadth: all clear with the 8.4 oz can (least margin ~25 mm, 95th men)
GAP      the model does not reproduce why a bigger container fails; the limit is likely height into the hand's sweep
         or depth past the knuckles: measure knob height above the can top, knob-to-can distance, her hand
```

### Hand as a 3D envelope (added 2026-12-19, owner correction 16:06 UTC)

Owner: "Those fingers come attached to a hand ... That hand is in a ball shape, when it has to go into that
three-dimensional space above that liquid in order to be in the position to pull that knob in the first place."

```text
MODEL    ball = curled hand, diameter = knuckle breadth (ANSUR II, sourced; ball size DERIVED), centred on the knob head
         positions from the photos (S5, can-scaled, low): round-can rim 75 mm to the side, round-can top 20-40 mm below,
         left-can top ~20 mm below and in front of the knob
RESULT   grip beside the round cup: all percentiles clear (27-39 mm to spare) IF the hand comes down from above
         sideways pass at knob height: ball's lower half meets the round-can top for all percentiles (spill branch)
         left-slot can: inside the ball's reach below the knob for all percentiles; hook from above or the right,
           a hand forced low or in from the left is the strain branch
VOID     hand thickness, her hand, knob height above each can top, front-to-back distances, pull stroke
         the earlier lateral finger-gap check is kept, marked superseded as the main test
```

### From above: contradicted by the operator (added 2026-12-19, 16:11 UTC)

```text
OPERATOR "you cannot go directly straight down to engage. And that is not something that a wrist can do um, in any
         kind of safe way in this environment either."  (OBSERVED; top-view photo with her hand in position to come)
MODEL    the ball model's "clears coming down from above" is UNCONFIRMED, contradicted by the operator; not resolved
         in the model's favour
LIKELY   dash and switch row above the knobs (S5 ~80 mm, low) block a vertical forearm; hooking from above needs the
MISSING  wrist past 15 deg and off the midline: RULA wrist 3 + 1 deviation (+1-2 twist) per brake cycle (DERIVED;
         RULA, McAtamney & Corlett 1993)
ARM      elbow-wrist length and wrist-to-grip (ANSUR 1988); wrist breadth and circumference VOID (not in sources
         read); sleeve or cuff allowance VOID, season-dependent
```

### Operator body and stand-in (added 2026-12-19, 16:12 UTC)

```text
OPERATOR female, about 100 lb (45 kg) (her words, OBSERVED); her hand not measured (VOID); body mass does not set
         hand size; no hand-to-body correlation checked
STAND-IN 5th percentile women: knuckle breadth 71.9 mm (ANSUR II), hand length 163 mm (FAA), elbow-wrist 238 mm
         (ANSUR 1988). Ball model: clears the round cup at the grip by 39 mm; sideways pass still meets the can top
         (spill); from above still needs the bent wrist (UNCONFIRMED, operator says not safe)
```

### Her test photos: from above refuted, the real path (added 2026-12-19, 16:13 UTC)

```text
OPERATOR "The knows are recensés" (raw; reading beside it, not hers: "the knobs are recessed"); photos IMG_4431, IMG_4432
FROM     REFUTED: from directly above, the dash ledge and switch row cover the recessed knobs (IMG_4432)
ABOVE
PATH     IMG_4431: right hand palm down on a diagonal, fingers hooked over the yellow knob from above-right, palm and
         thumb over the left slot's can, heel of the hand and wrist beside and partly over the round cup's can
RESULT   every hand size (72-96 mm knuckles) is wider than a 53 mm can top: in plan view the palm covers the left can's
         opening and the wrist runs beside the round can. Only height above the can tops keeps the hand clear: VOID,
         needs a tape. A taller container closes that height: her strain and spill branches.
NOTE     her hand is nearer the camera than the cans, so the can cannot scale her hand; her hand stays VOID
```

### Climate as its own field (added 2026-12-19, owner's yes 16:22 UTC)

```text
WHY      one cab spec ships to every region; her words: "another thing that hasn't been calculated in. For regional
         differences."
COLD     her observation: -10 F, 3 hours at a receiver, everything in the truck freezes. Duluth record -41 F (NWS);
         1991-2020 annual avg low 31.3 F (GLISA). January normals VOID (not read yet)
FREEZE   ice about 9% less dense than water (USGS): sealed rigid containers fail; glass fractures (her rule: no glass)
HEAT     parked passenger cars: about +40 F within an hour on 72-96 F days (McLaren, Null, Quinn 2005); truck cab VOID;
         hot-region station VOID
LOOSE    bottles and cans do not stay put on bumps and frost heaves: projectiles (her words only)
LEFT OUT the call's gulping-vs-sipping claim: not checked
```

## Stop-check (added 2026-12-19, owner's yes 17:28 UTC)

Owner: "Have a tool that looks back and says, is it? Is it actually that? ... What has solved for that before? What
has proven to be successful? What parts of that were not very successful? And so, are we actually looking at a
stop, or is somebody telling me to stop when there's no reason for the stop?"

```text
FILES    stop_check.py, test_stop_check.py (20 tests), cases/stop_check_2026-12-19.json
INPUT    a barrier claim ("it's turf", "who pays", "liability", "procedure", "jurisdiction", "whose data") + domain
OUTPUT   per barrier class: precedents that beat it, mechanism, what failed or decayed, sources
         CHOICE (precedent exists) | STOP (named physical constraint with its physics, no precedent) | VOID
         physical_limit, its own axis beside the classes: STOP (limit named with its physics) | VOID (incomplete) |
         NOT_STATED. Precedents beat barriers, not physics, so both show: CHOICE on who pays AND STOP on the named
         physics. The tool does not check the physics; the STOP holds for the route and condition it is named on
WELD     words with a physical sense name no class on their own: risk, responsible, cost, budget, law, process, data,
         information, records, share, classified. two_meanings asks which sense is meant and names the class it would be
         if a barrier is meant. A phrase that settles it still picks the class ("state law", "the budget", "approval
         process", "data sharing", "who's responsible")
LIMIT    optional "route" and "applies_to" on a physical limit: a barrier class with no precedent takes its STOP only when
         the limit is tied to that class; physics_checked is always NOT_CHECKED
OPEN     the phrases are a starter list: a barrier claim worded another way gets a question, not a class
         the command line takes the claim only; a physical limit goes in through check(..., physical_constraint=...)
LIBRARY  ICS/FIRESCOPE (1970 fires), EMAC (1996, P.L. 104-321), MABAS (WI 1987, SB642 2006), fusion centers
         (GAO 2007, 2010), FirstNet (P.L. 112-96, 2012), WisDOT county contracts (72 counties), I-35W 2021 failure
         (NTSB: 130 vehicles, 6 killed; contracted monitoring deficient)
CASES    her road-treatment case (county first, then state; 9 rigs, a floor; tow books as the gauge)
         self-test: the call's own "who pays and who's liable" -> CHOICE on both (EMAC, MABAS, WisDOT)
NOT      a judgment of whoever raised the barrier; CHOICE says a way exists, not that this case goes the same way
```
