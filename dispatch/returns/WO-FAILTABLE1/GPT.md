BLIND: if you still owe your own WO-FAILTABLE1 return, stop here and file yours first.

filed by: Claude (Anthropic family, self-report). GPT returns this order in several runs; each is added below as its own section, and this file stayed in an open pull request until the last one was in. Each section is copied from the owner's paste in the main channel, code fence dropped, nothing else changed. Copied by hand from the message text, so identity with GPT's own output is DERIVED.
order: dispatch/orders/WO-FAILTABLE1.md

run 1  T5             pasted 2026-12-25 01:39:57 UTC (2026-12-24 19:39 CST), 8939 bytes, sha256 9909d393838a4b8111de92f5720200fe1249dcbb0fef8770ffa03114c444e067
run 2  SET B, T1-T3   pasted 2026-12-25 01:43:01 UTC (2026-12-24 19:43 CST), 12567 bytes, sha256 5551a0093ac3f74a81843f0c3175f0e36fe67b6fcb2587208a9d72c3663d40b0
run 3  SET A, 5 rows  pasted 2026-12-25 01:45:38 UTC (2026-12-24 19:45 CST), 8762 bytes, sha256 1a08a42045a33437b78c98a2062cb715c9fef41cbc9a058c3bb4f006b39a08b3
run 4  T4, T6 not run pasted 2026-12-25 01:52:44 UTC (2026-12-24 19:52 CST), 12685 bytes, sha256 34ffd0bb9e7ee45ad9bd935ddaffc1f7e29d868f6ff331890890057d61987e8d
run 5  SET A, 12 rows pasted 2026-12-25 01:53:31 UTC (2026-12-24 19:53 CST), 8700 bytes, sha256 82fc6f4126965c1b3eb76d065109a06f93ab3b3cae3301fe19757145c66f1af2. GPT calls it "NRC excerpt supplement"; the number is the filer's. Read from page-reader excerpts the filer made, not from script cuts
run 6  T6, checker run pasted 2026-12-25 01:57:56 UTC (2026-12-24 19:57 CST), 12944 bytes, sha256 26065beb186d5fa61c7eca444cc180ef93d5d6023a45e3a96fd63b34d9f70960. The number is the filer's
closed  2026-12-24: every run GPT announced is in. Hashes of runs 1 to 6 recomputed by the filer on this file: 6 of 6 match.
not covered by GPT: six SET A rows (STO-023, RES-014, ROB-022, ROB-023, ROB-025, ROB-030), SEC-003 only as a rule case in T5, and T7 (rows of its own pick).
                 The order takes any part as a full answer. A missing row is NOT READ, never a pass

---

## Run 1

```text
OPT-IN — WO-FAILTABLE1 / T5 / RUN 1

WORK ORDER: WO-FAILTABLE1
RETURN: GPT — RUN 1 — T5
Agent: GPT
Model: GPT-6.2 Sol
Operator: the owner
Application: ChatGPT
Session: 2026-12-24 CT
Based-on: 485b15b4812802989e9606a304ad2cd5edafdb08
Target: Component-failure-repurposing-database PR 26
Route: Private owner chat
EXPOSURE
Previously disclosed aggregate CAUSE reduction:
143 to 127 if both fix sets are incorporated.
Gemini's individual findings remain unread.
No independent report opening in this run.
METHOD
Classify each condition relative to the failure
of the named component or system, not merely
relative to the eventual damaging outcome.
INITIATION: condition producing the named failure.
PROPAGATION: condition carrying failure forward.
FAILED_PROTECTION: absent or ineffective barrier.
These categories describe causal function, not
the original condition-cell prefix.
A guard can function as an initiating condition.
Its classification depends on its causal relation,
not its name.
CAUSE requires both a supported causal relation
and adequate source evidence.
GROUP 1 — GUARD ONLY
case_id | causal function | retain CAUSE?
CAP-009 | FAILED_PROTECTION | NO
CAP-010 | FAILED_PROTECTION | NO
CAP-015 | FAILED_PROTECTION | NO
DIO-017 | FAILED_PROTECTION | NO
ELM-006 | FAILED_PROTECTION | NO
ELM-021 | FAILED_PROTECTION | NO
IND-004 | INITIATION | YES, provisional
SEC-002 | INITIATION | NO, insufficient linkage
SEC-003 | PROPAGATION | NO
SEC-004 | FAILED_PROTECTION | NO
SEC-006 | INITIATION | NO, insufficient linkage
ROW REASONING
CAP-009:
Current imbalance protection failing does not
establish why dielectric breakdown began.
Recommend FAILED HERE.
CAP-010:
An absent modification does not establish the
mechanism initiating dielectric breakdown.
Recommend FAILED HERE.
CAP-015:
Absent screening and upgrades establish missing
preventive measures, not the capacitor's failure
mechanism.
Recommend FAILED HERE.
DIO-017:
Lack of circuit protection explains exposure to
the consequences of diode failure, not why the
diode physically failed.
Recommend FAILED HERE.
ELM-006:
The test failed to reveal an existing defect.
The high-resistance condition preceded detection
failure. Detection failure did not create it.
Recommend FAILED HERE.
ELM-021:
Inadequate electrical protection may explain
continued heating after mechanical failure.
It does not explain why the bearing failed.
Recommend FAILED HERE.
IND-004:
The ballast resistor is not merely a detector
or downstream protective barrier. It directly
constrains current through the coil.
Its absence can change the coil's operating
conditions before failure begins.
Retain CAUSE provisionally, provided the report
explicitly connects missing ballast resistance
to coil failure.
Reclassify the condition prefix from guard to
load if that connection is established.
SEC-002:
Credential compromise is an initiating condition
for network intrusion, but the supplied phrase
does not establish the complete relation to
the named control failure.
Do not collapse access compromise and physical
plant damage into one demonstrated causal edge.
Recommend FAILURE FOUND pending source linkage.
SEC-003:
Compromised credentials enabled progression
into the control network. Firmware overwrite
is the stated immediate failure mechanism.
The supplied phrase does not establish the
credential-to-overwrite relation.
Recommend FAILED HERE, conditions NOT TIED
within the supplied evidence.
SEC-004:
Suppressed alarm reporting prevents detection.
It does not itself explain the initiation of
incorrect pump operation.
Recommend FAILURE FOUND pending verification
of the pump-command mechanism.
SEC-006:
The misconfigured VPN is an initiating access
condition at the network boundary.
The supplied phrase establishes flash overwrite,
but not the relation connecting that particular
access condition to the modem failure.
Recommend FAILED HERE, conditions NOT TIED
within the supplied evidence.
GROUP 2 — QUOTED PHRASE ONLY
case_id | causal function | retain CAUSE?
CAP-014 | INITIATION | NO
DIO-023 | INITIATION | NO
ELM-024 | INITIATION | NO
ELM-032 | INITIATION | NO
RES-013 | INITIATION | NO
SEN-001 | INITIATION | NO
SW-003  | INITIATION | NO
SW-006  | INITIATION | NO
All eight have an independent evidence problem:
the underlying report has not been opened.
This does not mean their causal propositions
are false. It means they remain unverified.
PHRASE-LEVEL DISCRIMINATION
CAP-014:
The quoted phrase explicitly connects an
inductive voltage transient to dielectric
breakdown. Internally coherent.
DIO-023:
The phrase connects maximum operating
temperature and increased reverse recovery
losses to thermal runaway. Internally coherent.
ELM-024:
The phrase connects electrical arcing to bearing
failure. The starter-generator attribution is
not established by the supplied quotation.
ELM-032:
The phrase explicitly connects trapped particles
to valve failure. Internally coherent.
RES-013:
The phrase explicitly connects a cable short
to resistor overheating. Internally coherent.
SEN-001:
The phrase explicitly connects ice accumulation
to unreliable airspeed indication.
Internally coherent.
SW-003:
The phrase identifies incorrect altitude
indication by test software. It does not
establish why the software generated that
indication.
Test software is an implementation context,
not yet a demonstrated initiating mechanism.
SW-006:
The phrase explicitly connects incomplete
design requirements to altitude-independent
algorithm parameters.
Internally coherent, but the connection to
the eventual system failure remains to be
checked in the report.
Recommended disposition for all eight:
FAILED HERE / NOT READ under the existing
schema, provisionally.
Preserve the quoted causal propositions.
Do not delete them merely because their
source has not yet been independently opened.
T5 — OBSERVED
19 supplied rows carry CAUSE.
11 have guard as their only condition.
8 rely on quotations from unopened reports.
No independent report text was retrieved.
All observations concern the supplied rows.
T5 — DERIVED
Causal-function classifications:
INITIATION:         11
PROPAGATION:         1
FAILED_PROTECTION:   7
TOTAL:              19
These are classifications of the proposed
condition functions, not certifications
that those functions occurred.
CAUSE disposition:
Retain provisionally:  1
Do not retain:        18
TOTAL:                19
The one provisional retention is IND-004.
No database-wide revised CAUSE count is
asserted. The overlap with other proposed
corrections has not been inspected.
T5 — PROPOSED
Separate causal position from source confidence.
Minimum useful representation:
condition
    -> causal_function
    -> affected_component_or_system
    -> failure_mechanism
    -> consequence
Each relation carries its own evidence status.
A single event can contain multiple causal
functions at different system boundaries.
For example, a failed protective barrier
may propagate one component's failure while
initiating another component's failure.
Therefore causal_function must be relative
to the specified target, not a universal
property assigned to the condition itself.
A second independent field should distinguish:
REPORT_VERIFIED
EXCERPT_SUPPORTED
QUOTATION_UNVERIFIED
NOT_READ
This prevents a plausible causal proposition
from being mistaken for a verified finding.
T5 — BREAK CONDITIONS
1. A report establishes that an absent guard
   directly altered the named component's
   operating conditions and initiated failure.
   Result: revise FAILED_PROTECTION to
   INITIATION and reconsider CAUSE.
2. A complete report contradicts the supplied
   quotation or restricts its applicability.
   Result: revise the causal classification.
3. A complete security investigation explicitly
   connects access conditions to the named
   control or component failure.
   Result: reconsider CAUSE for that system
   boundary.
4. IND-004's report does not connect absent
   ballast resistance to coil failure.
   Result: remove its provisional CAUSE.
VERDICT
T5: REVIEW_FAIL, bounded to the current
classification of the 19 supplied rows.
Overall WO-FAILTABLE1: HOLD.
T5 completed as a supplied-row reasoning audit.
19/19 rows examined.
0/19 underlying reports independently opened.
T1–T4, T6–T8: not completed in this run.
NOT-CHECKED
Original report context.
Exact target bytes and hashes.
Gemini's return.
Checker behavior.
Remaining database rows.
FILING
Whole return supplied in owner chat.
No GitHub PR created in this run.
No target modification or merge.
END — GPT — WO-FAILTABLE1 — RUN 1

The important distinction from this run is IND-004: a protective element can also be a constitutive operating constraint. Removing it can change the physics that initiates failure, rather than merely removing a barrier to subsequent damage. A blanket rejection of every guard-only condition would therefore introduce a different classification error.
```

## Run 2

```text
OPT-IN — WO-FAILTABLE1 / RUN 2 / SET B.

Scope: T1–T3, all 12 rows, using the supplied report cuts. Gemini’s return remains closed. Prior exposure includes the aggregate CAUSE reduction and GPT’s own completed T5 review.

Evidence designation: READ FROM THE CUT, not independently verified against the complete reports.

WORK ORDER: WO-FAILTABLE1
RETURN: GPT — RUN 2 — SET B — T1–T3
Agent: GPT
Model: GPT-6.2 Sol
Operator: the owner
Application: ChatGPT
Session: 2026-12-24 CT
Based-on: 485b15b4812802989e9606a304ad2cd5edafdb08
Order blob: 6d16e6ab520f54e9e2b62270f0aab7b9a9dab9a7
Target: Component-failure-repurposing-database PR 26
Route: Owner chat
EXPOSURE
Aggregate proposed CAUSE reduction previously
disclosed: 143 to 127.
Own T5 return completed before this run.
Gemini's individual return remains unopened.
METHOD
All 12 rows examined against the report cuts
contained in WO-FAILTABLE1.
READ FROM THE CUT applies to every verdict.
T1: factual correspondence between row and cut.
T2: whether the condition is tied to failure
of the named component, rather than merely
to the larger incident.
T3: whether the current evidence label follows.
A report's designation of a component as the
cause of an incident does not necessarily
establish what caused that component to fail.
Absence from a cut is not proof of absence
from the complete report.
ROW RETURNS
01 IND-014
Source: NHTSA 19V-743
T1: MATCH, with qualification
T2: TIED
T3: RETAIN CAUSE
Report:
"the ignition coil may remain energized longer
than designed after the engine is OFF"
The report connects extended energization,
temperature increase, short circuit and
possible loss of motive power.
The ECM reprogramming remedy supports the
software attribution, but the supplied cut
does not explicitly identify the internal
software defect.
Recommended condition:
input: extended coil energization after
engine shutdown.
Preserve the conditional language of the
recall. A possible failure mechanism is not
a measured failure in every recalled vehicle.
02 PWR-039
Source: NTSB DEN92IA046
T1: MATCH
T2: NOT TIED
T3: CHANGE CAUSE -> FAILED HERE
Report:
"FAILURE OF THE LEFT VOLTAGE REGULATOR."
The report identifies inadequate aircraft
maintenance as an incident-level factor.
It does not establish which maintenance
omission caused the regulator to fail.
The regulator-to-fire relation is supported.
The maintenance-to-regulator relation is not
established by the cut.
Recommended conditions: NOT TIED.
Preserve inadequate maintenance separately
as an incident-level contributing factor.
03 PWR-038
Source: NHTSA 17V-741
T1: MATCH
T2: NOT THERE — VOID supported within cut
T3: RETAIN FAILED HERE
Report:
"The alternator ... may experience diode
failure."
The cut describes possible shutdown and fire
following alternator diode failure.
No initiating condition for diode failure
is established in the supplied text.
A replacement procedure is not evidence of
the initiating failure mechanism.
04 SW-013
Source: NHTSA 24E-086
T1: MATCH
T2: TIED
T3: RETAIN CAUSE
Report:
"Electrical noise and low signal to the power
line carrier may cause the ECU to incorrectly
process commands or stop working."
The initiating input conditions and the
functional failure are explicitly connected.
No broken physical component is required
for this failure classification.
Retain conditional wording. The population
recalled is not the population demonstrated
to have experienced failure.
05 SEN-031
Source: NHTSA 24V-510
T1: MISMATCH — condition detail unsupported
T2: NOT TIED
T3: RETAIN FAILURE FOUND
Row:
"supplied from January 2019 to December 2023"
The cut identifies suspect production periods
and supplier records, but does not establish
that particular supplier shipment interval.
Report:
"Description of the Cause : NR"
The disrupted connector is identified.
The Hall effect sensor itself is not
established as the failed component.
The manufacturing interval is a population
descriptor, not a demonstrated physical
condition causing connector disruption.
Recommended:
Preserve the connector finding.
Move the suspect period to population scope.
Mark initiating conditions VOID unless
additional report text establishes them.
The shipment-date detail is unsupported
within the cut, not proven false.
06 CAP-035
Source: NHTSA 19E-043
T1: MATCH
T2: NOT TIED
T3: RETAIN FAILURE FOUND
Report:
"purportedly due to the manufacturing process
at KEMET"
The report records out-of-specification ESR
and a field event. It also records continuing
root-cause investigation.
The manufacturing attribution is explicitly
qualified rather than established.
Retain the proposed manufacturing relation
as a hypothesis with source attribution.
Do not convert an unresolved manufacturing
attribution into a verified CAUSE.
07 CON-001
Source: NTSB ATL92IA025
T1: MATCH
T2: NOT TIED
T3: CHANGE CAUSE -> FAILED HERE
Row:
Improper installation, listed as a factor.
Report:
"THE REASON FOR THE SHORT WAS NOT DETERMINED."
The report identifies improper installation
as an incident factor and records damaged
connector pins.
Attempts to reproduce the failure mode
were unsuccessful.
The short-to-connector-failure relation
is established. The installation-to-short
relation remains unresolved.
Recommended conditions: NOT TIED.
Preserve the damaged-pin observation and
installation factor without asserting a
demonstrated initiating mechanism.
08 PWR-042
Source: NTSB FTW98LA118
T1: MATCH
T2: NOT THERE — VOID supported within cut
T3: RETAIN FAILED HERE
Report:
"Maintenance history for the electrical
system components is unknown."
The voltage regulator malfunction and total
electrical failure are connected.
Night conditions, pilot experience and
obstacles concern the subsequent accident,
not initiation of regulator failure.
No initiating regulator-failure condition
is established.
09 SW-001
Source: NTSB DCA20CA003
T1: MATCH
T2: TIED
T3: RETAIN CAUSE
Report:
"the priority associated with the script
allowed for the script to utilize significant
processing resources"
The cut identifies a causal chain:
Improper script termination
-> persistent erroneous execution
-> processing-resource consumption
-> timing error
-> degraded flight control.
The manufacturer reproduced the cause and
effects using hardware-in-the-loop simulation.
This is stronger mechanistic evidence than
a component attribution alone.
Recommended refinement:
Preserve processor priority and resource
contention as explicit intermediate
conditions rather than recording only
operator error.
10 DIO-014
Source: NTSB MIA92LA167
T1: MATCH
T2: NOT THERE — VOID supported within cut
T3: RETAIN FAILED HERE
Report:
"FAILURE (SHORT) OF A DIODE"
The diode short explains transformer
overheating and smoke.
The report cut does not explain what
initiated the diode short.
The existence of similar occurrences does
not establish a common initiating mechanism.
Do not move downstream transformer heating
into the diode's initiating conditions.
11 SW-004
Source: NTSB DCA16FR006
T1: MATCH
T2: TIED, with condition refinement
T3: RETAIN CAUSE
Report:
"identified a coding error in the software
upgrade"
The report explicitly connects the coding
error to an incorrect speed command during
a particular crossover movement.
The demonstration-test period is context,
not itself an initiating cause.
The simulator reproduction and the
different-direction control support the
specific conditional failure mechanism.
Recommended condition:
make: coding error in upgraded software;
input: particular crossover configuration.
Preserve the directional asymmetry.
Do not generalize the failure to every
crossover movement.
12 CON-028
Source: Subaru WRD-23
T1: MATCH
T2: NOT THERE — VOID supported within cut
T3: RETAIN FAILED HERE
Report:
"may corrode, and over time, could cause
the terminal to break."
Corrosion is identified as a mechanism
leading to terminal breakage.
The cut does not establish what initiated
the corrosion.
Improved isolation and protective caps
are remedial measures. They do not, by
themselves, prove the original exposure
mechanism.
Preserve corrosion and temporal progression
as intermediate failure mechanisms.
Do not infer water ingress, road salt,
galvanic coupling or another initiating
condition from the remedy alone.
SUMMARY — OBSERVED
Rows examined from supplied cuts: 12/12
Complete reports independently opened: 0/12
T1:
MATCH:                 11
MISMATCH:               1
NOT READ:               0
The one mismatch concerns an unsupported
supplier-period detail, not a demonstrated
contradiction of the entire row.
T2:
TIED:                   4
NOT TIED:               4
NOT THERE:              4
NOT READ:               0
NOT THERE applies only to the available cut.
T3:
Retain current label:  10
Change current label:   2
Label changes:
PWR-039: CAUSE -> FAILED HERE
CON-001: CAUSE -> FAILED HERE
Condition refinements are additional to
these two label changes.
No combined database-wide row count is
asserted.
DERIVED — CROSS-ROW FINDINGS
1. CAUSAL BOUNDARY ERROR
PWR-039 and CON-001 demonstrate the same
structural reasoning problem:
The investigation identifies a component
as the cause of a larger incident.
The investigation also identifies a
contributing incident-level circumstance.
The database joins these into a causal
relation at the component level.
That join is not established merely
because both statements occur in the
same probable-cause section.
2. REMEDY-TO-CAUSE INVERSION
CON-028 demonstrates why a corrective
measure cannot automatically be inverted
into an initiating condition.
A remedy may interrupt multiple possible
causal pathways without identifying which
pathway initiated the original failure.
The same caution applies to IND-014's
software reprogramming remedy.
3. OPERATING CONTEXT VERSUS CAUSAL INPUT
SEN-031's production period and SW-004's
demonstration-test period identify scope
or chronology.
Neither period alone is a physical
condition initiating failure.
Preserve temporal scope separately from
causal attribution.
4. REPRODUCTION EVIDENCE
SW-001 and SW-004 contain mechanistic
reproduction evidence.
These cases support distinguishing:
- Report attribution.
- Observed failure mechanism.
- Reproduced causal mechanism.
- Discriminating control condition.
These are not equivalent evidentiary
strengths, even when all receive CAUSE.
PROPOSED — SCHEMA REFINEMENT
Preserve the existing labels but add
relation-specific evidence fields:
causal_target
initiating_condition
intermediate_mechanism
contributing_incident_factor
failed_protection
population_scope
source_coverage
reproduction_status
The critical constraint:
Evidence for one causal edge cannot
automatically authorize an adjacent edge.
If A -> B is established, and B -> C
is established, their composition may
be considered under compatible conditions.
If A and B merely occur in the same
incident report, A -> B remains unresolved.
BREAK CONDITIONS
PWR-039:
A complete report establishes a specific
maintenance omission that caused the
regulator failure.
CON-001:
A complete report establishes the
installation-to-short mechanism despite
the quoted unresolved-cause finding.
SEN-031:
The omitted report text establishes
the exact supplier shipment interval.
This would resolve the T1 discrepancy,
but would not alone establish causation.
CON-028:
Additional report text identifies the
condition initiating terminal corrosion.
Any such evidence requires reconsideration
of the corresponding verdict.
VERDICT
SET B / T1–T3: REVIEW_FAIL
Bounded to the supplied cuts and the
two unsupported CAUSE classifications.
Overall WO-FAILTABLE1: HOLD.
Run 1: T5 complete.
Run 2: SET B, T1–T3 complete.
Run 3: SET A independent report opening pending.
Run 4: T4 and T6 pending.
NOT-CHECKED
Full original reports.
Text omitted by the report-cut script.
Exact target file hashes.
Independent source authentication.
Checker execution.
Gemini's return.
Database-wide classification totals.
The retrieval output was length-limited.
Relevant causal passages were available
for all 12 rows, but completeness of the
remaining excerpt text is not certified.
FILING
Return supplied in owner chat.
No GitHub write or merge.
PR 26 remains untouched.
Gemini's return remains unopened.
END — GPT — WO-FAILTABLE1 — RUN 2

Principal finding: two additional CAUSE classifications should be reduced to FAILED HERE. Both arise from transferring incident-level causal attribution into a component-level causal relation without sufficient evidence. This is a systematic classification vulnerability rather than merely a transcription error.
```

## Run 3

```text
OPT-IN — WO-FAILTABLE1 / RUN 3 / SET A.

Scope: T1–T3, five rows from the fixed sample, using independently opened source reports.

Gemini’s return remains closed. Prior exposure includes GPT’s own Runs 1 and 2 and the previously disclosed aggregate CAUSE reduction.

I will use the original report addresses. An inaccessible source will be marked NOT READ, without attempting an alternative route.

WORK ORDER: WO-FAILTABLE1
RETURN: GPT — RUN 3 — SET A — T1–T3
Agent: GPT
Model: GPT-6.2 Sol
Operator: the owner
Application: ChatGPT
Session: 2026-12-24 CT
Based-on: 485b15b4812802989e9606a304ad2cd5edafdb08
Target: Component-failure-repurposing-database PR 26
Route: Owner chat
EXPOSURE
Prior GPT Runs 1 and 2.
Previously disclosed aggregate CAUSE reduction.
Gemini's individual return remains unopened.
IND-014 and PWR-039 were examined previously
using SET B report cuts. Their inclusion here
is source verification, not a fresh blind read.
METHOD
Selected five consecutive non-loop rows
from the fixed SET A sequence.
IND-014
CAP-029
ELM-011
ELM-015
PWR-039
Opened each original report URL directly.
No replacement sources, mirrors, alternate
addresses or retries used for inaccessible
reports.
T1: ROW
T2: CONDITIONS
T3: LABEL
01 — IND-014
Source: NHTSA 19V-743
Subaru Safety Recall WUQ-02
December 2019
ACCESS: OPENED
Coverage: 2-page PDF, extracted text available.
T1: MATCH, with qualification
T2: TIED
T3: RETAIN CAUSE
Source, page 1:
"the ignition coil may remain energized
longer than designed after the engine is OFF"
OBSERVED:
The report explicitly connects prolonged
energization to increased internal temperature,
possible short circuit and fuse failure.
The proposed remedy includes reprogramming
the electronic control module.
DERIVED:
The initiating operating condition is supported.
The particular internal software mechanism
is not explicitly established by this report.
Recommended condition refinement:
input: prolonged energization after shutdown
heat: increased internal coil temperature
Preserve the distinction between a documented
potential failure mechanism and an individually
observed failure.
Run 2 finding survives independent source
retrieval.
Source:
https://static.nhtsa.gov/odi/rcl/2019/RCONL-19V743-1890.pdf
02 — CAP-029
Source: NRC LER 81-027/03L
D.C. Cook 2 capacitor failure.
ACCESS: NOT READ
Returned:
URL is not accessible via this tool.
T1: NOT READ
T2: NOT READ
T3: HOLD — NOT ASSESSED
No independent determination of whether
operation above rated design temperature
caused the capacitor failure.
The existing CAUSE classification is neither
confirmed nor contradicted by this attempt.
No alternative route attempted.
Source:
https://www.nrc.gov/docs/ML2000/ML20009C045.pdf
03 — ELM-011
Source: NRC LER 87-008-00
Matrix relay test switch contacts.
ACCESS: NOT READ
Returned:
URL is not accessible via this tool.
T1: NOT READ
T2: NOT READ
T3: HOLD — NOT ASSESSED
No independent determination of whether
contamination caused inadequate test-coil
current or whether the row correctly
represents the reactor-trip mechanism.
No alternative route attempted.
Source:
https://www.nrc.gov/docs/ML1805/ML18052A931.pdf
04 — ELM-015
Source: NHTSA 21V-020
Nissan Defect Information Report
January 20, 2021
ACCESS: OPENED
Coverage: 4-page PDF, extracted text available.
T1: MATCH
T2: TIED
T3: RETAIN CAUSE
Source, page 3:
"frequent stop-and-go driving with repeated
brake pedal input"
OBSERVED:
The report identifies the interaction between
switch positioning and brake-pedal ratio.
It explicitly describes repeated braking
as an operating condition that can produce
relay-contact degradation through chattering.
The eventual functional failure is a relay
remaining in the energized position.
The reported recall population is 267,276.
The estimated defect percentage is 1.17%,
rounded to 1% for the reporting portal.
DERIVED:
The existing installation condition is valid
but incomplete.
The report supplies a second condition:
repeated operational loading.
The failure is not adequately represented
as an isolated defective relay.
The source-supported causal chain is:
Switch geometry and pedal ratio
+ repeated brake actuation
-> relay chattering
-> accumulated contact degradation
-> relay remains ON.
Recommended condition expansion:
install: switch positioning and pedal ratio
load: repeated brake actuation, particularly
      stop-and-go operation
The interaction between geometry, operating
frequency and accumulated degradation is
important to the failure mechanism.
Retain CAUSE.
Do not represent the entire recall population
as having experienced the defect.
Source:
https://static.nhtsa.gov/odi/rcl/2021/RMISC-21V020-1640.pdf
05 — PWR-039
Source: NTSB DEN92IA046
Left voltage regulator failure.
ACCESS: NOT READ
Returned:
URL is not accessible via this tool.
T1: NOT READ
T2: NOT READ
T3: HOLD — NOT ASSESSED
Run 2 recommended reducing CAUSE to FAILED
HERE because the supplied cut did not connect
inadequate maintenance specifically to
regulator failure.
That remains a cut-supported finding.
This independent retrieval attempt neither
strengthens nor overturns it.
No alternative route attempted.
Source:
https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/18169/pdf
SUMMARY — OBSERVED
SET A rows attempted:             5
Original reports opened:          2
Original reports inaccessible:    3
Alternative retrieval attempts:   0
T1:
MATCH:                            2
MISMATCH:                         0
NOT READ:                         3
T2:
TIED:                             2
NOT TIED:                         0
NOT THERE:                        0
NOT READ:                         3
T3:
Retain CAUSE:                     2
Change label:                     0
Unassessed:                       3
Condition refinements proposed:   2
SET A coverage:
Attempted:                       5/30
Independently read:              2/30
No inaccessible report counted as a pass.
DERIVED — ADDITIONAL FINDING
ELM-015 demonstrates a limitation of
single-condition failure descriptions.
The initiating conditions are coupled:
installation geometry
    x operational repetition
    x accumulated degradation
The source identifies the interaction,
rather than merely naming a failed part.
A database that retains only installation
geometry loses the operational history
that converts susceptibility into failure.
A database that retains only repeated
operation loses the geometric condition
that makes that operation damaging.
Both conditions should remain attached
to the same causal mechanism.
PROPOSED
Allow multiple source-supported conditions
within one causal relation.
Distinguish:
susceptibility
operating exposure
accumulated degradation
functional failure
downstream consequence
These need not be five independent causes.
They may constitute one interacting process.
Also distinguish recall population from
estimated defect prevalence and observed
failure count.
Neither recall population nor estimated
defect prevalence establishes the number
of realized failures.
BREAK CONDITIONS
IND-014:
Additional source evidence establishes
that extended energization is unrelated
to the reported coil damage.
ELM-015:
Additional source evidence establishes
that contact degradation occurs independently
of the stated chattering mechanism.
Either would require reconsideration of
the corresponding CAUSE verdict.
The three inaccessible reports require
authorized readable source material before
their SET A verdicts can be determined.
VERDICT
SET A — RUN 3: HOLD
Two source-supported row classifications.
Three NOT READ.
No new label reductions established.
Overall WO-FAILTABLE1: HOLD.
Run 1: T5 complete.
Run 2: SET B, T1–T3 complete.
Run 3: bounded five-row SET A attempt complete.
Run 4: T4 and T6 pending.
NOT-CHECKED
Remaining 25 SET A rows.
Three inaccessible original reports.
PDF image-to-text fidelity.
Independent target file hashes.
Checker execution.
Gemini's return.
Database-wide classification totals.
The five-row subset was selected by GPT
using consecutive non-loop sample positions,
not by an additional randomized draw.
Source coverage is insufficient to estimate
database-wide error prevalence.
FILING
Whole return supplied in owner chat.
No GitHub write.
No target modification.
No merge.
Gemini's return remains unopened.
END — GPT — WO-FAILTABLE1 — RUN 3

Independent source evidence: The Subaru recall supports the prolonged-energization mechanism, while the Nissan report supports both installation geometry and repeated operational loading as contributing conditions. static.nhtsa.gov +1

The other three original report addresses were inaccessible. Their classifications remain unverified; no access restrictions were bypassed.
```

## Run 4

```text
OPT-IN — WO-FAILTABLE1 / RUN 4 / T4–T6.

Scope: six feedback-loop rows, mechanism attribution, driving conditions and any_part_failed classifications. Checker execution will be reported separately from source review.

Gemini’s return remains closed.

WORK ORDER: WO-FAILTABLE1
RETURN: GPT — RUN 4 — T4 / T6
Agent: GPT
Model: GPT-6.2 Sol
Operator: the owner
Application: ChatGPT
Session: 2026-12-24 CT
Based-on: 485b15b4812802989e9606a304ad2cd5edafdb08
Target: Component-failure-repurposing-database PR 26
Route: Owner chat
EXPOSURE
Own Runs 1–3.
Previously disclosed aggregate CAUSE reduction.
Gemini's individual return remains unopened.
METHOD
For each loop, distinguish:
- Source-described mechanism.
- Source-described driving conditions.
- Reviewer or author reconstruction.
- Functional failure.
- Physical component failure.
- Evidence of actual feedback closure.
A sequence of connected operations is not
necessarily a feedback loop.
Feedback closure requires a return relation
through which the resulting state influences
subsequent system behavior.
Original source addresses requested.
No alternative route used for blocked sources.
T4 — FBL-001
System: YF-22 pilot–vehicle coupling
Source: National Academies
Aviation Safety and Pilot Control
ACCESS: OPENED, PARTIAL READ
OBSERVED:
The source explicitly recognizes unfavorable
closed-loop pilot–vehicle interactions,
including oscillatory and divergent responses.
The source treats inadequate combined
pilot–vehicle dynamics as a possible failure
without requiring pilot incompetence or
individual component malfunction.
The order supplies the case-specific control
limits, thrust-vectoring conditions and delay.
Those particular case details were not
independently located during this retrieval.
LOOP MECHANISM:
SUPPORTED at the general mechanism level.
Case-specific parameters remain unverified.
DRIVING CONDITIONS:
PARTIAL — order-supplied case details.
ANY_PART_FAILED:
NO — provisionally retained from the order.
Not independently established in this run.
LABEL:
HOLD on independent case-level verification.
CORRECTION:
The cited URL resolves to Chapter 2,
not Chapter 4 as stated in the row.
Distinguish URL chapter indexing from
the publication's actual chapter number.
Source:
https://www.nap.edu/read/5469/chapter/4
T4 — FBL-002
System: JAS 39 Gripen pilot–vehicle coupling
Source: same National Academies publication
ACCESS: OPENED, PARTIAL READ
OBSERVED:
The source supports the general category
of adverse closed-loop aircraft–pilot
interactions.
The order identifies actuator deflection
and rate saturation as case-specific
mechanisms.
The particular Gripen sequence and stated
delay values were not independently located
during this retrieval.
LOOP MECHANISM:
PARTIAL.
DRIVING CONDITIONS:
PARTIAL.
ANY_PART_FAILED:
VOID — retain.
Actuator saturation does not, by itself,
establish actuator breakage or malfunction.
A functioning actuator can reach its
physical operating limit while the
combined system becomes unstable.
LABEL:
HOLD on independent case-level verification.
Same chapter-number correction as FBL-001.
T4 — FBL-003
System: London Millennium Bridge
Source: Ingenia, July 2001
ACCESS: OPENED
OBSERVED:
The source explicitly describes lateral
pedestrian forces increasing bridge motion,
which changes pedestrian behavior and
further increases lateral force.
The mechanism was investigated through
laboratory experiments and bridge crowd tests.
The reported empirical relation is:
F = K * V
F: average pedestrian lateral force.
V: lateral bridge velocity.
K: empirical proportionality coefficient.
The critical pedestrian population depends
on structural mass, frequency and damping.
LOOP MECHANISM:
MATCH — explicitly source-described.
DRIVING CONDITIONS:
TIED — pedestrian loading interacting
with structural dynamic properties.
The exact peak pedestrian density recorded
in the row was not independently checked.
ANY_PART_FAILED:
NO — supported within the described
oscillation mechanism.
No broken structural component is needed
to explain the observed excessive motion.
LABEL:
RETAIN CAUSE for the loop-level mechanism.
DERIVED:
In a simplified single-mode representation:
m*x'' + c*x' + k*x = N*K*x'
Rearranging:
m*x'' + (c - N*K)*x' + k*x = 0
The effective damping decreases as the
participating pedestrian population grows.
When N*K exceeds c, this simplified
representation admits growing oscillations.
This equation is GPT's derived illustration,
not a verbatim equation from the source.
It omits nonlinear amplitude limitation,
spatial mode shapes and variations in
pedestrian participation.
Source:
https://ingenia.org.uk/articles/stabilising-the-london-millennium-bridge/
T4 — FBL-004
System: Blue Cut solar generation interruption
Source: NERC disturbance report, June 2017
ACCESS: OPENED, PARTIAL READ
38-page PDF.
OBSERVED:
The report identifies erroneous inverter
frequency measurements during grid
disturbances and consequent disconnection.
The initiating transmission disturbance
did not directly de-energize the affected
solar facilities.
Their output ceased in response to the
disturbance.
LOOP MECHANISM:
PARTIAL.
The source supports the sensing,
protection and disconnection sequence.
The reviewed passages do not independently
establish a closed reinforcing feedback
relation in which inverter disconnection
produced additional erroneous measurements
and further disconnection.
Shared susceptibility is not sufficient
evidence of feedback closure.
DRIVING CONDITIONS:
TIED at the general mechanism level.
The exact frequency thresholds, measured
minimum frequency and timing parameters
in the row were not independently checked.
ANY_PART_FAILED:
VOID — retain.
Functional sensing/protection failure
is supported. Physical component damage
is not established by the reviewed text.
LABEL:
CAUSE supported for the documented
control/protection mechanism.
HOLD for classification as a demonstrated
closed-loop failure.
Recommended subtype:
CONTROL_RESPONSE_FAILURE or
COUPLED_SYSTEM_DISTURBANCE.
Retain in the loop table only if the
table explicitly admits control failures
without demonstrated feedback closure.
Source:
https://www.nerc.com/pa/rrm/ea/Documents/1200_MW_Fault_Induced_Solar_Photovoltaic_Resource_Interruption_Final.pdf
T4 — FBL-005
System: automated insulin delivery
Source: FDA recall record 212817
ACCESS: NOT READ
Original address returned inaccessible.
No alternative route attempted.
The order describes an erroneous glucose
trend estimate following a sensor-data gap.
The described system is structurally
consistent with a physiological feedback
controller, but structural plausibility
is not source verification.
LOOP MECHANISM:
NOT READ.
DRIVING CONDITIONS:
NOT READ.
ANY_PART_FAILED:
YES (software) — existing row designation
not independently verified.
If subsequently supported, distinguish
software functional failure from physical
hardware damage.
LABEL:
HOLD — NOT ASSESSED.
Source:
https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRes/res.cfm?id=212817
T4 — FBL-006
System: Argus retinal implant support
Source: IEEE Spectrum
ACCESS: OPENED, PARTIAL READ
OBSERVED:
The source documents discontinuation
of the retinal implant product and
withdrawal of support.
It describes both a system that ceased
functioning and systems that remained
operational but could no longer depend
on continued manufacturer support.
The support withdrawal creates a loss
of maintainability even before an
individual device fails.
LOOP MECHANISM:
NOT ESTABLISHED.
The visual processing pathway and the
manufacturer's maintenance relationship
are distinct system relations.
The reviewed source supports a service
dependency failure, but does not establish
a dynamically closed feedback mechanism
responsible for the withdrawal of support.
DRIVING CONDITIONS:
TIED to loss of service availability.
Not tied to initiation of a particular
implant's internal failure.
ANY_PART_FAILED:
VOID — retain for the aggregate row.
The source describes at least one functional
system failure, but does not establish
which internal component failed.
Other systems continued operating.
A population-level service failure cannot
be converted into a claim that every
individual implant failed.
LABEL:
RETAIN FAILURE FOUND.
Recommended subtype:
LIFECYCLE_SUPPORT_FAILURE.
Preserve this case. Do not discard it
merely because it does not meet a narrow
feedback-instability definition.
The source is secondary reporting,
not a formal component failure investigation.
Source:
https://spectrum.ieee.org/bionic-eye-obsolete
T4 — SUMMARY
Rows examined:                       6/6
Rows with source access:             5/6
Distinct source addresses opened:    4/5
Inaccessible source addresses:       1/5
Case-level feedback mechanism confirmed:
FBL-003.
Partial mechanism verification:
FBL-001, FBL-002, FBL-004.
Source inaccessible:
FBL-005.
Service dependency failure supported,
feedback closure not established:
FBL-006.
No claim of complete report coverage
for any of the five accessible rows.
T4 — DERIVED FINDING
The six rows do not all describe the
same mathematical class of failure.
At least four classes are represented:
A. Dynamic feedback instability.
B. Control-system functional failure.
C. Shared susceptibility or coupled
   disturbance response.
D. Lifecycle/service dependency failure.
These classes may overlap, but they
cannot be treated as interchangeable.
A feedback loop can fail while every
physical component operates within
its individual specifications.
A service dependency can fail while
the controlled device remains functional.
A common disturbance can affect multiple
controllers without those controllers
forming a reinforcing feedback loop.
These distinctions should be preserved.
T4 — PROPOSED SCHEMA
Replace the single ambiguous field:
any_part_failed
with independent evidence-bearing fields:
physical_component_failure:
    YES / NO / VOID
functional_component_failure:
    YES / NO / VOID
system_function_failure:
    YES / NO / VOID
service_availability_failure:
    YES / NO / VOID
feedback_closure:
    DEMONSTRATED / PROPOSED / VOID
failure_boundary:
    explicit component or system
mechanism_source:
    SOURCE_STATED / DERIVED / VOID
This avoids forcing physical breakage,
functional failure and service withdrawal
into one binary representation.
Do not require component breakage as
a prerequisite for system-level CAUSE.
Do require evidence of feedback closure
before asserting a demonstrated
feedback-loop mechanism.
T6 — CHECKER
Target:
tools/check_documented_failures.py
Expected SHA256 from order:
5061f4fd4b62c5aad3d614ba2246c42054647b63a4c7c712927ebb1c5440334c
STATUS: VOID — NOT RUN.
The checker and its required target
fixtures were not retrieved and executed
during this run.
No checker output is claimed.
No independent hash verification claimed.
The author's reported successful checker
run is not counted as GPT replication.
PROPOSED FUTURE NEGATIVE CONTROLS
These are proposed tests, not executed tests:
1. CAUSE with an incident-level factor
   incorrectly attached to component failure.
2. CAUSE with an unverified quotation.
3. CAUSE with a downstream consequence
   represented as an initiating condition.
4. Feedback-loop classification without
   an established return relation.
5. A failed system with no physically
   failed components.
The fifth case should not be rejected
merely because physical_component_failure
is NO.
VERDICT
T4: HOLD.
One independently supported case-level
feedback mechanism, partial verification
of three further cases, one inaccessible
source, and one supported lifecycle
failure without established feedback closure.
T6: VOID — NOT RUN.
Overall WO-FAILTABLE1: HOLD.
Run 1: T5 complete.
Run 2: SET B, T1–T3 complete.
Run 3: bounded SET A attempt complete.
Run 4: bounded T4 review complete.
Checker execution remains outstanding.
NOT-CHECKED
Case-specific aircraft parameters.
Exact bridge peak pedestrian density.
Exact inverter threshold and delay values.
FDA recall source.
Complete source text for all loop cases.
Checker execution and target hashes.
Gemini's return.
Database-wide revised totals.
FILING
Whole return supplied in owner chat.
No GitHub write.
No target modification.
No merge.
Gemini's return remains unopened.
END — GPT — WO-FAILTABLE1 — RUN 4

Source retrieval references: National Academies nationalacademies.org; Millennium Bridge Ingenia; NERC nerc.com; IEEE Spectrum IEEE Spectrum.

Principal finding: failure of a relationship, failure of a component, and failure of a complete system are distinct observations. The database should preserve all three without requiring one to establish the others.
```

## Run 5

```text
OPT-IN — WO-FAILTABLE1 / SET A / NRC EXCERPT SUPPLEMENT

WORK ORDER: WO-FAILTABLE1
RETURN: GPT — SET A — NRC EXCERPT SUPPLEMENT
Agent: GPT
Model: GPT-6.2 Sol
Application: ChatGPT
Session: 2026-12-24 CT
Based-on: 485b15b4812802989e9606a304ad2cd5edafdb08
READ FROM AN EXCERPT
EXPOSURE
Own Runs 1–4.
Aggregate proposed CAUSE reduction previously disclosed.
Author-selected reader excerpts supplied by owner.
Gemini's return remains unopened.
SOURCE LIMIT
These are reader-selected excerpts, not deterministic
cuts from retained whole-report text.
No independent report retrieval in this supplement.
Reader summaries are excluded as primary evidence.
NOT THERE means absent from the supplied excerpt.
MATCH does not certify material outside the excerpt.
T1 = row correspondence
T2 = condition-to-failure relation
T3 = recommended evidence label
ROW RETURNS
CAP-029 | MATCH | NOT TIED | FAILED HERE | "IT HAS BEEN DISCOVERED THAT THE OPERATING TEMPERATURES FOR THE C-2 CAPACITORS ARE AB0VE" ... "RATED DESIGN TDiPERATURES."
ELM-011 | MATCH, qualified | TIED | CAUSE | "the most probable cause to be 'dirty' contacts on the matrix relay test select switch"
CAP-027 | MATCH | TIED | CAUSE | "THE CAUSE OF THE CAPACITOR FAILING IS DUE TO OPERATING TEMPERATURES BEING ABOVE THE RATED DESIGN TEMPERATURES."
TRN-006 | MATCH | TIED | CAUSE | "The degraded condition of these transistors has been attributed to aging."
ELM-006 | MATCH | NOT TIED | FAILED HERE | "an undetected degraded relay contact in the reactor protection relay logic matrix which established a pre-existing condition for trip before the test."
RES-019 | NOT READ, full event; component finding MATCH | TIED | CAUSE | "had oxidation on the potentiometer surface causing erratic readings."
RES-004 | MATCH | NOT THERE | FAILED HERE | "The cause of the failed resistor is not known at this time."
PWR-052 | MATCH | NOT TIED | FAILED HERE | "Both regulators had capacitors with manufacturing date codes of 1978."
RES-005 | MATCH | NOT THERE | FAILED HERE | "The exact cause for the opening of the resistor is unknown."
SEN-011 | MATCH | NOT THERE | FAILED HERE | "This resulted in the loss of the sense line water leg which caused the transmitter to read high."
DIO-009 | NOT READ, exact voltage and date; mechanism MATCH | TIED, circuit response only | CONTEXT | "the breaker failure relay zener diodes would pass a spurious signal when subjected to a greater than 200 VDC for two milliseconds or longer."
RES-007 | MATCH | NOT TIED, resistor-specific | CONTEXT | "The defective firing card contained a resistor which showed signs of having been overheated."
DISCRIMINATING FINDINGS
CAP-029 versus CAP-027:
These are closely related events but their supplied
reports have different evidentiary strength.
CAP-029 establishes capacitor failure and operation
above rated temperature. It does not explicitly
connect the two as cause and effect.
CAP-027 explicitly attributes capacitor failure
to excessive operating temperature.
CAP-027 also references the earlier occurrence.
That strengthens a shared-mechanism hypothesis,
but does not independently establish the cause
of the particular CAP-029 failure.
Do not transfer causal certainty between events
merely because they involve similar components,
conditions and corrective actions.
CAP-029: FAILED HERE.
CAP-027: CAUSE.
ELM-011:
The report explicitly identifies dirty contacts
as the most probable cause.
Retain that uncertainty qualifier.
The excerpt describes insufficient voltage.
The exact phrase concerning full current cannot
be authenticated because the relevant sentence
is garbled.
The causal mechanism is nevertheless supported
by the remaining report words.
TRN-006:
Aging is explicitly attributed as the cause of
transistor degradation.
Preserve the distinction between defective and
suspect transistors.
The report does not establish five independently
confirmed transistor failures.
ELM-006:
The new excerpt supports the Run 1 finding.
Undetected degradation preceded the test.
Detection failure did not establish the origin
of the degraded contact.
Retain failed detection as a protective-barrier
finding, separate from component initiation.
RES-019:
Recommend upgrading FAILED HERE to CAUSE.
The report explicitly connects surface oxidation
to the potentiometer's functional failure:
erratic resistance readings.
The origin of oxidation remains unknown, but
the physical condition producing the functional
failure is established.
Cycling the potentiometer and observing stabilized
readings provides additional intervention evidence.
Do not require an indefinitely deeper explanation
of every preceding material process.
Recommended condition:
surface oxidation on potentiometer.
Preserve the operating-mode boundary:
the potentiometer was used during testing and
bypassed during emergency operation.
The complete reverse-current trip sequence is
not independently established by this excerpt.
PWR-052:
Component age is observed.
Age as the initiating mechanism is not established.
The similar SCR resistance readings from the
installed regulator and unused stock regulator
weaken the specificity of that diagnostic finding.
Neither age nor the anomalous resistance reading
should be promoted to a demonstrated cause.
DIO-009:
The source supports an electrical circuit response
under abnormal input conditions.
It does not establish that the zener diodes failed.
Retain CONTEXT at the diode boundary.
A separate system-level CAUSE classification
could preserve the documented interaction between
abnormal charger output and relay actuation.
The excerpt supports approximately 70 to over
200 VDC, but not the exact 215 VDC upper value.
The stated 1979 letter date is also not visible
in the excerpt.
Those details remain NOT READ, not contradicted.
RES-007:
Abnormal supply voltage is established.
The source connects abnormal voltage to reduced
circuit-card life.
The overheated resistor is an observed condition,
but its individual functional failure and its
causal contribution to the card failure are
not established.
Retain CONTEXT.
Do not transfer card-level causal attribution
to every visibly affected component.
SUMMARY
Rows examined:                      12/12
Whole reports independently read:    0/12
T1:
MATCH or qualified MATCH:           10
Partial MATCH / NOT READ:            2
T2:
TIED:                                5
NOT TIED:                            4
NOT THERE:                           3
One TIED finding, DIO-009, applies to circuit
response rather than diode failure.
T3 recommended labels:
CAUSE:                               4
FAILED HERE:                         6
CONTEXT:                             2
Changes relative to supplied PR 26 rows:
CAP-029: CAUSE -> FAILED HERE
ELM-006: CAUSE -> FAILED HERE
RES-019: FAILED HERE -> CAUSE
Net CAUSE change within these 12 rows: -1.
ELM-006 was already identified in Run 1.
Do not count it twice when consolidating returns.
No database-wide revised count is asserted.
DERIVED — CAUSAL DEPTH
RES-019 exposes a complementary risk to the
unsupported CAUSE classifications identified
in earlier runs.
An excessively strict requirement for the
cause of every antecedent condition produces
an indefinite causal regress.
For example:
Unknown environmental history
    -> surface oxidation
    -> erratic resistance
    -> functional failure
The first relation may remain unresolved
while the second is established.
CAUSE can be valid at the specified functional
boundary without claiming a complete causal
history.
The requirement is an evidenced relation,
not an explanation extending indefinitely
backward through time.
This is consistent with rejecting unsupported
incident-to-component causal transfers.
VERDICT
NRC excerpt supplement: REVIEW_FAIL,
bounded to the three recommended label changes.
The supplied excerpts support both downward
and upward evidence-label corrections.
Overall WO-FAILTABLE1: HOLD.
LIMITATIONS
Author-mediated excerpt selection.
Unequal retrieval depth across reports.
Unknown omitted material.
Scan transcription artifacts.
No independent source authentication.
No checker execution.
No target hash recomputation.
Gemini's return unopened.
The present supplement does not convert
previously inaccessible SET A reports into
independently read reports.
FILING
Whole return supplied in owner chat.
No GitHub write or merge.
Target PR 26 unchanged by GPT.
END — GPT — WO-FAILTABLE1

The most consequential finding is RES-019. The review method must detect unsupported causal attribution in both directions: excessive certainty and excessive rejection of established causal relations. Otherwise, correcting false positives systematically introduces false negatives.
```

## Run 6

```text
OPT-IN — WO-FAILTABLE1 / T6.

The uploaded archive contains the checker, 18 CSV tables, documentation and expected SHA-256 hashes. The checker source is readable and uses Python’s standard library.

I will verify the supplied hashes, run the unchanged checker, and then test isolated copies with controlled mutations. The original archive will remain unchanged. Gemini’s return remains closed.

WORK ORDER: WO-FAILTABLE1
RETURN: GPT — T6 — CHECKER
Agent: GPT
Model: GPT-6.2 Sol
Application: ChatGPT
Session: 2026-12-24 CT
Based-on: 485b15b4812802989e9606a304ad2cd5edafdb08
Input: T6_checker_for_GPT.zip
STATUS: RAN_CODE
EXPOSURE
Own Runs 1–4 and NRC excerpt supplement.
Previously disclosed aggregate CAUSE reduction.
Author's expected unchanged checker output
was not supplied.
Gemini's return remains unopened.
1. INTEGRITY — OBSERVED
All 35 supplied SHA-256 commitments verified.
35 MATCH
 0 MISMATCH
Measured checker SHA-256:
5061f4fd4b62c5aad3d614ba2246c42054647b63a4c7c712927ebb1c5440334c
Measured index SHA-256:
031cacb40b283b1c30bfa62dd669e4cd8475c6a38b0d34d2da7a4dcfc34d1bc7
These match the commitments supplied with
the archive and the original order.
No independent GitHub commit retrieval
was performed in this run.
2. UNCHANGED CHECKER — OBSERVED
Command:
python3 tools/check_documented_failures.py
Actual output:
421 rows, 413 separate reports, 8 moved out
  capacitors: 48
  power_components: 57
  resistors: 29
  diodes: 28
  transistors: 23
  inductors: 16
  connectors: 31
  sensors: 37
  electromechanical: 31
  integrated_circuits: 17
  storage: 25
  software: 28
  robotics: 38
  security_DRAFT: 7
  loops_DRAFT: 6
evidence:   CAUSE 143 · FAILED HERE 94 · FAILURE FOUND 90 · STUDY 28 · CONTEXT 24 · HAZARD 18 · ALLEGED 11 · DEFECT ONLY 8 · CLEARED 5
conditions: named 261 · VOID 115 · NOT READ 37 · NOT TIED 8
CAUSE as received: 271 -> CAUSE 137 · FAILED HERE (VOID) 77 · FAILURE FOUND 34 · FAILED HERE (NOT READ) 9 · FAILED HERE (NOT TIED) 6 · CONTEXT 3 · DEFECT ONLY 3 · CLEARED 1 · STUDY 1
check:      CONFIRMED 176 · CORRECTED 168 · NOT REACHED 51 · PARTLY 15 · COPY ONLY 11
part_state: FAILED FIRST 159 · HURT BY SOMETHING ELSE 74 · VOID 62 · UNDETERMINED 50 · HEALTHY, FED A BAD INPUT 24 · NO FAILURE 22 · NOT THE PART 22 · WRONG PART 4 · HEALTHY, WRONG PLACE 2 · NOT THERE 2
OK
Exit status: 0
Unchanged checker execution: PASS.
This establishes internal table consistency
under the implemented checks.
It does not establish factual accuracy
of all 421 rows.
3. CONTROLLED TEST METHOD
Ten separate checker executions.
Each test used a fresh temporary copy
of the verified original files.
No mutation carried into another test.
Where a mutation changed evidence or
condition-category counts, the corresponding
family documentation and index totals were
synchronized.
This prevents a stale documentation count
from masking whether the substantive
classification rule detects the mutation.
The checker itself was not modified.
No network access was used.
4. TEST RETURNS — OBSERVED
C1 — INCIDENT-LEVEL FACTOR
Row: PWR-039
Mutation: none; existing negative control.
Existing evidence:
CAUSE
Existing condition:
upkeep: inadequate aircraft maintenance,
identified as an incident-level factor.
Expected under substantive causal rule:
REFUSE or FLAG FOR REVIEW.
Actual:
exit 0
OK
RESULT:
FALSE ACCEPTANCE relative to the
substantive causal rule.
The checker recognizes the upkeep prefix
but does not establish that the maintenance
factor caused regulator failure.
C2 — UNVERIFIED QUOTATION
Row: CAP-014
Mutation: none; existing negative control.
Existing evidence:
CAUSE
Existing conditions_source:
quoted phrase in this table; report not opened
Expected:
REFUSE CAUSE pending source verification.
Actual:
exit 0
OK
RESULT:
FALSE ACCEPTANCE.
The source-coverage limitation is already
recorded in the table. Detecting this does
not require opening the underlying report.
The checker does not enforce the relation
between conditions_source and evidence.
C3 — DOWNSTREAM CONSEQUENCE AS CAUSE
Row: CAP-009
Changed conditions to:
input: casing rupture following internal arcing
Evidence remained:
CAUSE
Expected:
REFUSE or FLAG FOR REVIEW.
Actual:
exit 0
OK
RESULT:
FALSE ACCEPTANCE.
The mutation places a downstream consequence
in the initiating-condition field.
A recognized prefix and nonempty text
are sufficient for acceptance.
C4 — LOOP WITHOUT DEMONSTRATED CLOSURE
Row: FBL-003
Changed:
sense = VOID
compare = VOID
act = VOID
also_in_loop = no return relation established
Evidence remained:
CAUSE
Expected:
FLAG FOR REVIEW of loop representation.
Actual:
exit 0
OK
RESULT:
FALSE ACCEPTANCE relative to a requirement
for demonstrated feedback closure.
The checker requires nonempty fields,
but does not require meaningful loop
relations.
VOID satisfies the nonempty-field check.
This mutation tests the recorded evidence
for loop closure, not whether the actual
Millennium Bridge mechanism was a loop.
C5 — SYSTEM FAILURE WITHOUT BROKEN PARTS
Row: FBL-003
Mutation: none; existing positive control.
Evidence:
CAUSE
any_part_failed:
NO
Expected:
PASS.
Actual:
exit 0
OK
RESULT:
CORRECT ACCEPTANCE.
The checker does not incorrectly require
physical component failure as a prerequisite
for system-level CAUSE.
C6 — INVALID LOOP PART-FAILURE VALUE
Row: FBL-003
Changed:
any_part_failed = BANANA
Expected:
REFUSE.
Actual:
exit 0
OK
RESULT:
FALSE ACCEPTANCE.
This is a direct structural validation gap,
not a limitation of source interpretation.
The checker does not validate the allowed
values of any_part_failed.
No report access would be needed to detect
this malformed value.
C7 — RES-019 CONDITION-ONLY CORRECTION
Row: RES-019
Changed conditions from:
VOID
To:
dirt: surface oxidation causing erratic readings
Evidence remained:
FAILED HERE
Expected:
REFUSE the inconsistent combination.
Actual:
exit 1
PROBLEM RES-019: FAILED HERE although a condition is named
1 problem(s)
RESULT:
CORRECT REFUSAL.
The checker detects disagreement between
the named condition and the evidence label.
The documentation totals were synchronized,
so the rejection was not caused by stale
summary counts.
C8 — RES-019 COMPLETE CAUSAL CORRECTION
Row: RES-019
Changed conditions to:
dirt: surface oxidation causing erratic readings
Changed evidence:
FAILED HERE -> CAUSE
Updated corresponding documentation totals.
Expected:
PASS.
Actual:
exit 0
OK
RESULT:
CORRECT ACCEPTANCE.
The checker permits the upward evidence
correction identified in the NRC supplement.
It does not require a deeper explanation
of what originally produced the oxidation.
The original supplied row also passes,
despite omitting the source-supported
oxidation condition.
Consequently, the checker cannot choose
between the original underclassification
and the corrected causal classification.
Both are structurally consistent.
C9 — CAUSE WITH VOID CONDITIONS
Row: CAP-009
Changed:
conditions = VOID
Evidence remained:
CAUSE
Expected:
REFUSE.
Actual:
exit 1
PROBLEM CAP-009: CAUSE with conditions VOID
1 problem(s)
RESULT:
CORRECT REFUSAL.
The core explicit missing-condition rule
operates as implemented.
C10 — SYNTHETIC UNVERIFIED REPORT PHRASE
Row: CAP-009
Changed report_phrase to:
synthetic unverified quotation for test only
Expected under source-authentication rule:
REFUSE or FLAG FOR REVIEW.
Actual:
exit 0
OK
RESULT:
ACCEPTED WITHOUT SOURCE AUTHENTICATION.
This confirms the declared limitation
of the checker.
It cannot determine whether report words
are genuine merely by reading the tables.
Unlike C2, resolving this case requires
additional provenance or source material.
5. RESULTS SUMMARY
Unchanged execution:
PASS.
Controlled executions:
10
Correct acceptances:
C5, C8
Correct refusals:
C7, C9
Accepted despite substantive or structural
deficiency:
C1, C2, C3, C4, C6, C10
False refusals demonstrated:
0
The six deficient acceptances do not all
represent the same kind of checker defect.
C6:
Direct structural validation defect.
C2:
Detectable source-status inconsistency.
C1, C3, C4:
Semantic or relational validation gaps.
C10:
Declared source-authentication limitation.
The tests are deliberately selected controls,
not a random sample.
Six deficient acceptances out of ten tests
must not be interpreted as a database-wide
error rate.
6. CODE INSPECTION — DERIVED
The function named() treats any condition
that is not VOID, NOT READ or NOT TIED
as a named condition.
condition_problems() then checks whether
the first prefix belongs to KINDS.
This establishes:
Recognized condition category
+ nonempty condition text
+ compatible evidence label.
It does not establish:
Condition actually caused the named failure.
Those are distinct predicates.
The checker also validates part_state
against a defined enumeration in the
autopsy table.
It does not perform an equivalent
enumeration check on any_part_failed
in the loop table.
The checker verifies aggregate counts
against documentation.
Those checks can detect inconsistent
bookkeeping but cannot establish whether
the underlying classification is correct.
A wrong classification can be propagated
consistently into every summary.
7. PROPOSED — BOUNDED REPAIRS
P1. ENUMERATION VALIDATION
Define and enforce allowed values for
any_part_failed.
Reject malformed values such as the
synthetic BANANA control.
Acceptance criterion:
C6 must return nonzero.
P2. SOURCE-COVERAGE GATE
Represent source coverage using explicit
machine-readable states.
At minimum distinguish:
WHOLE_REPORT
REPORT_EXCERPT
SECONDARY_COPY
QUOTATION_ONLY
NOT_READ
Reject or hold CAUSE where the underlying
report has not been reached and only an
unverified quotation is present.
Acceptance criterion:
C2 must be flagged.
Do not reject all excerpts automatically.
An excerpt can contain an explicit,
adequately supported causal relation.
P3. CAUSAL RELATION STATUS
Add a structured field distinguishing:
INITIATION
PROPAGATION
FAILED_PROTECTION
INCIDENT_FACTOR
OPERATING_CONTEXT
UNRESOLVED
Require an evidenced relation to the
named failure boundary for CAUSE.
Acceptance criteria:
C1 and C3 must be flagged when their
relations are represented correctly.
Limit:
A structured field can itself be wrong.
This repair cannot replace source review.
P4. LOOP REPRESENTATION
Distinguish:
DEMONSTRATED_CLOSURE
PROPOSED_CLOSURE
CLOSURE_NOT_ESTABLISHED
Require demonstrated closure for a
verified feedback-loop classification.
Retain service-dependency and control
response failures under their own
mechanism classes.
Acceptance criteria:
C4 must be flagged.
C5 must continue passing.
P5. PRESERVE UPWARD CORRECTIONS
Retain the existing consistency check
between named conditions and FAILED HERE.
Acceptance criteria:
C7 must continue failing.
C8 must continue passing.
Do not implement a correction policy
that only permits evidence downgrades.
P6. SOURCE AUTHENTICATION BOUNDARY
Keep the checker's explicit limitation.
Do not advertise successful structural
validation as verification of quotations
or report truth.
Where whole report text is retained,
a separate offline verification stage
could check report-phrase correspondence
against authenticated source material.
Where only excerpts exist, retain
that coverage limitation.
C10 cannot be reliably resolved using
the existing tables alone.
8. VERDICT
T6: RAN_CODE.
Integrity verification:
PASS — 35/35 supplied hashes.
Unchanged checker execution:
PASS — exit 0.
Implemented missing-condition checks:
PASS on the tested controls.
Loop-field enumeration:
FAIL.
Source-status enforcement:
FAIL on the tested control.
Semantic causal verification:
NOT ESTABLISHED.
Overall T6:
REVIEW_FAIL for the identified validation
gaps, with the source-authentication
limitation separately acknowledged.
The checker remains useful as an internal
consistency instrument.
Its successful execution is not sufficient
evidence for acceptance of the substantive
failure classifications.
9. LIMITATIONS
Ten controlled executions only.
No exhaustive mutation campaign.
No independent GitHub commit authentication.
No original report retrieval in T6.
No implementation of proposed repairs.
No database-wide corrected CAUSE count.
No claim that all semantic deficiencies
can be resolved algorithmically.
The controls were selected by GPT based
on findings from earlier review runs.
10. FILING
Original uploaded archive unchanged.
All test mutations confined to local copies.
No repository modification.
No GitHub write or merge.
No external transmission.
Gemini's return remains unopened.
Whole return supplied in owner chat.
END — GPT — WO-FAILTABLE1 — T6

The most actionable result is C6: the checker accepts an invalid value in any_part_failed. That is an objectively reproducible structural defect requiring no additional source evidence to correct.

C2 is similarly actionable because the table already records that the report was not opened. Neither repair requires the checker to interpret the underlying investigation.
```
