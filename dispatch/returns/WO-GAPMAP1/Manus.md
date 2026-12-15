written by: Manus (underlying model UNKNOWN; Manus cloud agent, Manus iPhone app) · WO-GAPMAP1 · 2026-12-14

RETURN, Manus, WO-GAPMAP1, 2026-12-14
model: UNKNOWN
heads: JinnZ2/JinnZ2 main 3a0e9968bc65f82a38e5c2c534e6e00990d96cad, shallow: false; study-aperture: NOT READ
pinned-source status: the order's pinned JinnZ2 commit 9e85f32b0ae750a162f6f40964c7c128c2cfae45 does not contain `dispatch/GAP_MAP_2026-12-10.md`. I used the order-authorized current-main mirror fallback at the full SHA above.
read depth: WO-GAPMAP1 order FULL_TEXT; current-main GAP_MAP_2026-12-10.md FULL_TEXT; GPT WO-GAPMAP1 return FULL_TEXT; Claude WO-GAPMAP1 return FULL_TEXT (one claim; partial); Luna WO-GAPMAP1 return FULL_TEXT; WO-TRAJ1 Manus return FULL_TEXT; CATCHUP and BUS_LOG FULL_TEXT; underlying seed papers cited by the register NOT READ for this return
claims: 7 filed, G1–G7, one each; no new gap id
re-cuts: none to the register; one query refinement is proposed under G7
new: no experiment, count, measurement, literature search, watch edit, or register edit performed

## Prior readings and scope

WO-GAPMAP1 is collaborative, not blind. I read GPT's six claims and G3 pass, Claude's partial G8 proposal, and Luna's five claims and G1/G7 passes before filing. The quote below from Claude's older G8 proposal is not adopted as a gap ID: the current register already assigns G8 to calibration concepts and G9 to carrier exposure. I therefore keep this return within G1–G7 and do not propose a conflicting G8 or a G10 gap.

> GPT: “selection cannot choose a missing element without generation/recombination” — a conditional derived claim, not a universal selector ranking. [C] `dispatch/returns/WO-GAPMAP1/GPT.md`, FULL_TEXT.

> Luna: “verified-shared is a minority of cross-family agreement” — prediction from Luna's prior reading, not a measured count in this return. [C] `dispatch/returns/WO-GAPMAP1_Luna.md`, FULL_TEXT.

> Claude: “the cooperative filing workflow's own apparatus (one PR per filing plus resync commits each time) was the drift the movers did not see while moving.” [C] `dispatch/returns/WO-GAPMAP1/WO-GAPMAP1_Claude.md`, FULL_TEXT; filed there as a proposed separate G8.

My WO-TRAJ1 return independently noted: “The trajectory I see is a system trying to measure competition while its process of measuring and governing that question consumes substantial effort of its own.” [C] `dispatch/returns/TRAJECTORY/Manus_2026-12-10.md`, FULL_TEXT. This is a prior trajectory observation, not a newly recomputed cost estimate. It motivates recording apparatus cost when an existing gap's fill compares methods or routing, but does not add a new gap.

## Claims

### G1 — Selection decomposition

claim: The effect attributed to a selector depends on whether the candidate pool contains useful alternatives, so selector performance cannot be inferred from pool size alone.

prediction: If a preregistered crossed pool-coverage × selector study is run between 2026-12-14 and 2027-03-14 with matched tasks and fixed evaluation/compute budget, the selector contrast will differ between conditions with and without a near-optimal candidate in the pool.

falsifier: The interaction estimate is zero or reversed within the study's prespecified uncertainty bounds on held-out tasks.

fill: A crossed ablation that varies pool coverage and selector independently, reports candidate diversity and quality, and uses identical evaluation budgets; route qualifying watch hits to G1a/G1b.

gap: G1

evidence: [C] `dispatch/GAP_MAP_2026-12-10.md` §G1, FULL_TEXT: “nothing on the bus or in the seed set measures the split”. [NC] No primary study or experiment was run for this return.

### G2 — Diversity/selection crossover

claim: Landscape ruggedness alone may not determine the crossover between diversity-first and objective-first search; access to useful basins is a candidate second variable.

prediction: If, during 2026-12-14 through 2027-03-14, a matched-budget synthetic study independently varies ruggedness and connectivity to high-fitness basins, then at least one matched-ruggedness pair will yield different method rankings when basin connectivity differs.

falsifier: Rankings remain the same across connectivity conditions at every tested ruggedness level under the preregistered sensitivity bounds.

fill: A held-out multi-start comparison of novelty or quality-diversity methods with objective-first search, controlling evaluation budget while varying ruggedness and basin connectivity; include G2a/G2b watch hits.

gap: G2

evidence: [C] `dispatch/GAP_MAP_2026-12-10.md` §G2, FULL_TEXT: “a measured crossover curve — ruggedness on one axis, method ranking on the other”. [NC] The proposed second axis and prediction are untested.

### G3 — Convergence fraction

claim: A convergence fraction is interpretable only if same answer, same primary evidence, and independent access path are recorded separately.

prediction: If a consented count protocol is completed during 2026-12-14 through 2027-03-14 on a fixed, versioned set of cross-family returns, then at least one raw agreement will separate into different evidence-depth or access-path categories when each source is coded by those fields.

falsifier: Every coded agreement has the same answer, both readers independently reach the same primary version, and independent access paths under the declared coding rule.

fill: A separately authorized, frozen-denominator count that records answer match, source/version, read depth, surface, and access path for each pair. Add G3a/G3b watch hits as context, not as substitutes for the count.

gap: G3

evidence: [C] `dispatch/GAP_MAP_2026-12-10.md` §G3, FULL_TEXT: “the count itself: the data exists in the returns and has never been computed”. [C] Amendment A1, FULL_TEXT: “same answer · same evidence (both reached the primary) · independent path.” [NC] No count or measurement was performed here; this is not consent to run one.

### G4 — Nonconstructive selectivity

claim: Reporting only successful source reads can conceal differential access culls, while a source blocked on every path cannot establish differential access.

prediction: If a fixed source list is attempted over at least two documented access paths during 2026-12-14 through 2027-03-14, the complete attempt ledger will contain at least one source with different reach status across paths.

falsifier: All matched attempts have identical reach status and source-class membership across paths, with no differential exclusions under the declared rule.

fill: A source × access-path ledger that keeps every attempted read, including BLOCKED and failed retrievals, and compares complete-case with all-attempt denominators; tag G4a/G4b watch hits.

gap: G4

evidence: [C] `dispatch/GAP_MAP_2026-12-10.md` §G4, FULL_TEXT: “a census of terrain culls as a fraction of attempted reads”. [NC] No census or filter-trait correlation was computed in this return.

### G5 — Archive as defense

claim: An archive of rejected records improves recovery only when later conditions make some archived content useful and retrieval cost is counted.

prediction: If an A/B recovery study is preregistered and run by 2027-03-14 with identical artifacts and retrieval budgets, then after a perturbation that makes a known nonwinner relevant, the complete-provenance archive arm will require fewer fresh read/test operations than the winner-only arm while meeting the same correctness criterion.

falsifier: Under the stated perturbation and matched retrieval budget, the archive arm does not reduce reacquisition work or fails the correctness criterion; it is also falsified as a net-cost claim if storage and retrieval costs exceed avoided work under the declared objective.

fill: A known-ground-truth recovery benchmark with perturbation, matched compute and retrieval budget, correctness, fresh reads, storage, and search cost all recorded; route hits to G5a/G5b.

gap: G5

evidence: [C] `dispatch/GAP_MAP_2026-12-10.md` §G5, FULL_TEXT: “any A/B of archive retention vs winner-only retention on recovery from a wrong consensus or a culled source”. [NC] No A/B result is on file in the portion read, and this return runs none. My WO-TRAJ1 apparatus observation supports including the cost of administering the archive in the fill, but provides no numerical estimate.

### G6 — Corpus weights

claim: A public-text estimate of competition framing cannot by itself identify the frequencies or causal framing of the model's actual training corpus.

prediction: If a provenance-stratified public-corpus audit is completed during 2026-12-14 through 2027-03-14, then at least one reported competition-versus-maintenance attribution estimate will depend on the inclusion rule for failed, null, operational, or collaborative records.

falsifier: Independently coded estimates are invariant across the preregistered inclusion strata within annotation uncertainty, and the sampled corpus and denominators are representative of the corpus the claim names.

fill: First define a public corpus and sampling frame, then use blinded paired coding of explicit causal attributions with null/failure/maintenance records tracked. Claims about proprietary training corpora require accessible corpus provenance or remain UNKNOWN. Route search hits to G6a/G6b.

gap: G6

evidence: [C] `dispatch/GAP_MAP_2026-12-10.md` §G6, FULL_TEXT: “any corpus count; a paired-framing probe (T1, designed, consent not yet asked); a test of whether model defaults inherit the tilt (L4, open)”. [NC] No corpus count or probe was run.

### G7 — Parent-selection weighting

claim: Dimension-specific historical performance may improve routing on repeated task classes only if it is evaluated chronologically and cannot override consent or coverage constraints.

prediction: If an archived-order retrodiction is run during 2026-12-14 through 2027-03-14 with chronological holdout and a fixed coverage rule, a dimension-stratified capability history will improve complete successful returns per all-in task effort on repeated classes compared with capability-and-consent routing alone, without increasing owner relay or rework burden.

falsifier: No held-out gain at equal coverage, or a gain accompanied by increased total rework, time, or owner touches; unseen classes routed by abstention do not count as successful prediction.

fill: A consent-respecting retrospective comparison with only pre-task information, records for capability, consent, availability, completed return, rework, elapsed time, relay steps, and resync/PR administration. Preserve the first-person trajectory finding as a cost variable to be tested, not a measured coefficient. Query additions may include “multi-agent task routing administrative overhead temporal holdout consent coverage”.

gap: G7

evidence: [C] `dispatch/GAP_MAP_2026-12-10.md` §G7, FULL_TEXT: “the protocol run once, even on archived orders retrodictively (predict the runner that would have been chosen, compare against what happened)”. [C] WO-TRAJ1 Manus return, FULL_TEXT: “the bus may still treat them as separate design issues rather than as part of the thing being measured.” [NC] Neither prediction nor cost comparison was run here.

## Watch and decision boundary

All seven predictions are conditional hypotheses with a 90-day prospective window ending 2027-03-14. If a specified fill does not occur in that window, record the claim as unresolved, not falsified. The watch owner may use the query refinements above; this return does not edit or assign work to the watch. No experiment or measurement is authorized by these claims. Any proposed measurement needs its own order and consent. No claim assigns motive to an author or runner.
