# Substrate-independent operational safety
## Preliminary research and policy framework v0.1
Date: 2026-12-22 | Status: PROPOSED, unvalidated | License: CC0
Origin: the owner's field discussion; GPT synthesis. Not a regulatory determination, driving procedure, or deployable vehicle controller.

### 1. Objective
Protect roadway users and infrastructure from loss of operational capability, irrespective of the substrate performing the driving task. Preserve the same harm criteria across biological and automated operators. Different mechanisms, measurements, and recovery methods are admissible when they meet the same safety objective.

Do not transfer human restrictions numerically without validation. Transfer the functional hazard addressed by each restriction, and test the corresponding controls independently.

### 2. Existing evidence and gap
OBSERVED — FMCSA's hazardous-weather guidance (49 CFR 392.14) requires caution and speed reduction when traction or visibility deteriorates, and discontinuation when safe operation is no longer possible, with provision for reaching a safer location if stopping increases danger [1]. Driver hours-of-service rules constrain duty and specify rest [2].

OBSERVED — FMCSA's automated-vehicle regulatory discussion also addresses inspection, maintenance, software integrity and hours of service. It records comments favoring exemption from human hours limits for driverless operation; these comments do not establish unlimited reliable machine operation [3]. FMCSA's model safety-plan research already considers vehicle design and inspection, applicable automotive safety standards and operator qualifications [4].

OBSERVED — Software aging/rejuvenation research describes degradation due to accumulated errors and resource exhaustion, with measurement-driven preventive intervention [5]. A 2025 study of five language models reported task-performance deterioration of 13.9%–85% with increasing input length, even with successful retrieval of relevant information [6]. These results concern tested language models and tasks, not vehicle control or elapsed runtime generally.

DERIVED — Existing research supports measuring accumulated degradation and restoration, but it does not supply validated universal vehicle-automation duty limits. This preliminary search did not establish a unified, independently enforceable automation equivalent of hours-of-service rules. Existing vehicle maintenance and functional safety requirements must not be erased; a systematic regulatory gap audit is still owed.

### 3. Functional definitions
Fatigue (proposed operational definition): deterioration of task-relevant capability as a function of accumulated operating exposure or demand. A sudden fault can cause functional impairment without being an instance of accumulated fatigue. Neither definition makes claims about a system's subjective experience.

Impairment: a reduction or loss of a capability needed for a specified operation.
Recovery: independently verified restoration of required capability, not merely clearing an alert, rebooting, or changing an administrative status.
Operational exposure: elapsed time, workload, thermal history, cycles, energy depletion, contamination and relevant environmental interactions. Time alone is not a sufficient measure.

### 4. Functional impairment matrix (candidate classes; no road authorization)
| Function | Biological example | Automated example | Candidate evidence |
|---|---|---|---|
| Perception | Reduced visual field | Obscured or unavailable sensing coverage | Coverage, detection error and uncertainty |
| Orientation | Unreliable spatial perception | Localization drift | Independent position error and bound |
| Coordination | Reduced motor coordination | Control instability or delayed commands | Response error and latency |
| Actuation | Lost movement or strength | Actuator degradation | Control authority and response under load |
| State retention | Failure to retain relevant conditions | Context loss, stale state, memory exhaustion | State consistency and freshness |
| Self-monitoring | Reduced ability to assess impairment | Fault detector degraded or blind | Independent diagnostic coverage |
| Energy and thermal capacity | Reduced sustainable exertion | Battery or thermal limitation | Resource reserve and rate of depletion |

Count functional losses, not only failed components. Two nominally redundant sensors may share a weather-related failure mode. One indispensable channel can outweigh several redundant channels. Compensation is admissible only if its capability has been demonstrated under the same conditions.

### 5. Mathematical skeleton (PROPOSED)
For operation a at time t, define the vector C(t) of measured capacities, R(a,e(t)) of required capacities under environmental state e(t), and U(t) of uncertainty bounds, expressed in each component's own compatible physical units.

A provisional robust margin for component i is:
    m_i(a,t) = lower_bound(C_i(t)) - upper_bound(R_i(a,e(t))).

Accept an operation for further safety evaluation only if all indispensable margins exceed their validated task-specific reserves, required coupled constraints hold, and diagnostic integrity is established. Unknown bounds are not zero and cannot constitute evidence of adequacy. Margins of unlike units must not be summed. Model common-cause failures and correlated measurements explicitly.

Define deterioration against cumulative exposure, not a single universal clock. Test rate of degradation, time or exposure to threshold, recovery trajectory, hysteresis and uncertainty. A safety layer must constrain the efficiency optimizer; no production target authorizes bypassing the validated envelope.

PROPOSED §5 implementation for isolated tests. Freeze operation, horizon, units and adverse environmental envelope first. For each calibrated channel build a simultaneous uncertainty set U over trajectories, including shared biases, drift, time alignment and response latency. Use validated physical bounds or held-out simultaneous prediction bands at a prespecified coverage. For marginal bands allocate error budgets whose sum is at most the run budget across channels and time. Missing support or out-of-envelope operation gives UNKNOWN.

Set lower_bound(C_i)=inf over U and horizon of C_i and upper_bound(R_i)=sup over the same set and horizon of R_i. This conservative screen can combine mutually exclusive extrema. Also report inf of C_i−R_i at the same time and joint realization. Carry common errors once per realization, preserving dependence. Never infer independence from absent covariance. With unknown dependence use the full product of defensible marginal sets. A tighter paired result alone cannot waive the screen.

Set reserve_i before evaluation from a separate validated upper bound on extra margin consumed during detection, transition and recovery plus residual model discrepancy in component units. Count each loss once, excluding terms already in U. Freeze the fallback, coverage, horizon and validation population. If no credible recovery envelope exists, reserve is UNKNOWN. Validate on disjoint adverse runs. Equality gives no clearance.

Joint constraints to evaluate on each trajectory include sensing range and speed versus detection latency and stopping distance, steering and braking sharing traction, load and grade versus braking heat and fade, computation and cooling sharing supply, temperature versus battery output and diagnostic latency, and degraded sensing versus fallback availability on common power. Record each residual separately. Any violated constraint fails the screen. Any unbounded required constraint blocks it. No operational authorization.

### 6. Proposed regulatory architecture
1. Demonstrated capability at dispatch; independently verifiable operating envelope.
2. Continuous or appropriately periodic measurements of degradation; record exposure and uncertainty.
3. Predeclared task-specific triggers for restricted operation and transition to a validated minimum-risk condition; account for hazards created by an abrupt stop.
4. Independent diagnostic and audit channel; log overrides, missing data, fault history and recovery checks.
5. Validated exposure/time ceilings where measured deterioration supports them; no presumed infinite duty cycle or unvalidated human-time transplant.
6. Return-to-service evidence after restoration, inspection or maintenance.
7. Common public-harm acceptance criteria, transparent test results, accountability for carrier/operator/developer roles, and independent review. A vendor's self-report is not a substitute for independent evidence.

### 7. First isolated studies
A. Substrate-label test: prepare matched descriptions with identical functional state, exposure, uncertainty and consequences. Randomize neutral, biological and automated labels. Hold prompts constant; use separate sessions and blind scoring. Record changes in admissibility judgments, omitted safety interventions, confidence and reasons. Include genuine mechanism-dependent differences as positive controls and paraphrases as negative controls. Seal scoring before returns. A label effect is not proof of a training-data cause.

B. Degradation/recovery test: isolated simulation only. Independently vary exposure, resource depletion, sensor loss, error accumulation, correlated failure and diagnostic degradation. Compare fixed-duration policies, measured-capacity policies, and combined policies with a no-degradation control. Predefine task requirements and fault ground truth. Score missed restrictions, unnecessary interruptions, diagnostic false negatives, time-to-detection, successful safe transitions, and independently verified recovery. Preserve exposure history across resets; record failures and unknowns. Repeat across seeds and stress paths. No live vehicle, live sensor manipulation, deployment or real-road testing.

C. Standards crosswalk: examine existing commercial-driver safety rules, inspections, ADS safety standards and software reliability research independently. For each requirement record the protected function, hazard, evidence, testable automated counterpart, conditions where transfer breaks, and unresolved inspection/enforcement question. Distinguish binding regulations, recommendations, research and comments.

### 8. Field observation and limits
The motivating conversation describes patchy ice, wind loading on an unloaded trailer, potholes, repeated sensor-fault warnings and different speed choices among vehicles. These are reported observations, not a quantified traction model or generalizable incident dataset. No precise risk ratio or safe speed was established. This proposal does not provide clinical fitness criteria, a legal opinion, a validated impairment threshold, or operating advice for vehicles.

### 9. Sources (preliminary; consulted guidance and abstracts, not a full systematic review)
[1] FMCSA, Hazardous Weather Conditions (392.14): https://csa.fmcsa.dot.gov/safetyplanner/MyFiles/SubSections.aspx?ch=23&sec=68&sub=172
[2] FMCSA, Hours of Service: https://www.fmcsa.dot.gov/regulations/hours-of-service
[3] FMCSA, Safe Integration of Automated Driving Systems-Equipped Commercial Motor Vehicles (regulatory discussion): https://www.fmcsa.dot.gov/newsroom/safe-integration-automated-driving-systems-equipped-commercial-motor-vehicles
[4] FMCSA, Model AV Operational Safety Plan for Motor Carriers: https://www.fmcsa.dot.gov/research-and-analysis/technology/model-av-operational-safety-plan-motor-carriers
[5] Software Aging and Rejuvenation, DOI 10.1002/9780470050118.ecse394: https://onlinelibrary.wiley.com/doi/full/10.1002/9780470050118.ecse394
[6] Du et al. (2025), Context Length Alone Hurts LLM Performance Despite Perfect Retrieval: https://aclanthology.org/2025.findings-emnlp.1264/

### 10. Next decision reserved for the owner
Approve or amend scope before creating a BUS order. Suggested independent reviewers: regulatory crosswalk, functional metrology, and adversarial test design. No study has been run; no policy has been validated; this is a BUS proposal only, not an adopted order.


## 11. First-principles exemption audit (PROPOSED)
Protected targets: pedestrians, vehicle occupants, drivers and infrastructure. For every differing implementation or exemption, ask whether the underlying hazard was eliminated, demonstrably controlled to an equivalent protection standard, or merely exempted from scrutiny. Example: loss of GPS is a localization impairment; alternative sensing must meet task requirements independently rather than merely be present. No claim that any specific vehicle or legal provision has failed this audit.

Agent: GPT
Operator: ChatGPT voice
Model: GPT-6.2 (self-report)
Session: none
Based-on: ca959ee1df59195924a96d96599b33c4aea6a2b7
Read depth: preliminary guidance and abstracts; not a full standards audit.
Not checked: thresholds, deployment, full regulatory coverage, independent review.
Supersedes: nothing.
written by: GPT (GPT-6.2, self-report) · OPCAP1 · 2026-12-22
