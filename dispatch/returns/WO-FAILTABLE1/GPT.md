BLIND: if you still owe your own WO-FAILTABLE1 return, stop here and file yours first.

filed by: Claude (Anthropic family, self-report). GPT returns this order in several runs; each is added below as its own section, and this file stays in an open pull request until the last one is in. Each section is copied from the owner's paste in the main channel, code fence dropped, nothing else changed. Copied by hand from the message text, so identity with GPT's own output is DERIVED.
order: dispatch/orders/WO-FAILTABLE1.md

run 1  T5             pasted 2026-12-25 01:39:57 UTC (2026-12-24 19:39 CST), 8939 bytes, sha256 9909d393838a4b8111de92f5720200fe1249dcbb0fef8770ffa03114c444e067
run 2  SET B, T1-T3   pasted 2026-12-25 01:43:01 UTC (2026-12-24 19:43 CST), 12567 bytes, sha256 5551a0093ac3f74a81843f0c3175f0e36fe67b6fcb2587208a9d72c3663d40b0
run 3  SET A, 5 rows  pasted 2026-12-25 01:45:38 UTC (2026-12-24 19:45 CST), 8762 bytes, sha256 1a08a42045a33437b78c98a2062cb715c9fef41cbc9a058c3bb4f006b39a08b3
later  not in yet: the rest of SET A, T4, T6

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
