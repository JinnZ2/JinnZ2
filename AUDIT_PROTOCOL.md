# Independent Code Audit, Anchor Resilience and Historical Precedence Protocol

Version: 0.1 — Proposed
Scope: Repository-independent
Basis: Scientific investigation, reproducibility, functional preservation and evidence traceability.

## 1. Purpose

Establish a repeatable procedure through which independent reviewers investigate, test, reconcile and verify repository implementations without erasing historical evidence, introducing undocumented assumptions or compromising the anchors required for subsequent investigation.

The procedure applies to code, mathematical implementations, simulations, experimental instruments, data structures, documentation, dependencies and audit mechanisms themselves.

Reviewer consensus is not a substitute for evidence. Disagreement is an investigative aperture.

## 2. Foundational Evidence Chain

Every substantive conclusion must be traceable through:

Source → Observation → Assumptions → Derivation → Experiment → Result → Independent Verification → Scoped Conclusion

Missing or interrupted links must be explicitly registered.

A conclusion cannot acquire stronger evidentiary standing merely through repetition, reviewer agreement, documentation changes or incorporation into subsequent code.

## 3. Anchor Establishment

Before review begins, establish and register:

* Repository and commit SHA.
* Original work order and declared requirements.
* Original mathematical and functional specifications.
* Source artifacts and their checksums.
* Dependency versions and execution conditions.
* Known-answer fixtures and expected results.
* Existing limitations and unresolved questions.
* Historical sources and implementation lineage.
* Original reviewer instructions.

The baseline must remain unchanged throughout initial review and reconciliation.

Corrections occur on separate branches.

## 4. Anchor Resilience

An anchor is not sufficiently resilient merely because it possesses a checksum.

If an artifact and its checksum manifest can be modified together, apparent integrity can be maintained while historical correspondence is lost.

Establish independently verifiable reference points through mechanisms such as externally retained commit identifiers, signed manifests, independently held records and content-addressed snapshots.

Test the anchor system against:

* Accidental modification.
* Coordinated modification of artifact and manifest.
* Missing or corrupted files.
* Branch divergence.
* Dependency loss.
* Historical record loss.
* Incorrect reference substitution.
* False integrity confirmation.
* Failure of the verification mechanism itself.

The anchor must support reliable return to the registered baseline.

4.1 Four Dimensions of Preservation

Preserve and assess four distinguishable dimensions:

Function: What operation or capability is performed?

Artifact: What physical or digital implementation carries that function?

Relationships: What dependencies, interactions and structural correspondences enable the function?

Enabling conditions: Under what conditions does the function remain achievable?

These dimensions are not presumed causally independent.

Preservation of one does not establish preservation of the others.

4.2 Resilience Classification

For each dimension, register applicable outcomes:

* PRESERVED
* TRANSFORMED
* RECONSTRUCTABLE
* SUBSTITUTABLE
* LOST
* UNRESOLVED
* NOT_TESTED

Reconstruction and substitution must be demonstrated under declared conditions before being treated as established capabilities.

4.3 Anchor Return Test

Periodically attempt to reconstruct the original investigation from its registered anchors without relying on undocumented knowledge from the original implementer.

Record what can be recovered, what cannot, and what additional dependencies were discovered.

Failure to return to the anchor is itself an audit finding.

## 5. Historical Precedence and Semantic Lineage

Preserve the chronological and evidentiary relationships among:

* Original observations.
* Historical knowledge and prior implementations.
* Original specifications.
* Subsequent translations.
* Mathematical derivations.
* Code implementations.
* Reviewer findings.
* Corrections.
* Revised conclusions.

Historical precedence establishes lineage, not automatic correctness.

Earlier knowledge must not be erased because a newer implementation uses different terminology, representation or technology.

Where correspondence is uncertain, retain both records and register the uncertainty.

5.1 Transformation Register

Every substantive revision must identify applicable transformations:

* PRESERVED
* OMITTED
* ADDED
* GENERALIZED
* SPECIALIZED
* STRENGTHENED
* WEAKENED
* RECLASSIFIED
* CONDITION_REMOVED
* CONDITION_ADDED
* RELATIONSHIP_CHANGED
* OPERATION_CHANGED
* UNRESOLVED

Record the original source, revised representation, reason for transformation, supporting evidence and functional consequences.

A correction must not overwrite the original finding.

A strengthened claim requires additional supporting evidence.

## 6. Complete Coverage Inventory

Construct an inventory of repository elements before declaring audit completeness.

Include:

* Executable files.
* Functions and methods.
* Conditional branches.
* Mathematical operations.
* Input and output interfaces.
* Data transformations.
* Dependencies.
* Exception handling.
* Boundary conditions.
* State transitions.
* Experimental controls.
* Documentation-to-code correspondence.
* Declared capabilities.
* Verification and audit instruments.

Each element receives a persistent identifier and a coverage record.

Distinguish execution coverage from behavioral, mathematical, semantic and experimental coverage.

Executing every line does not establish correctness.

## 7. Independent Review

Provide each initial reviewer with the same frozen baseline and work order.

Where feasible, withhold other reviewers’ findings until the initial review is complete.

Register reviewer provenance, model or instrument version, execution environment, available tools, prior exposure and known shared dependencies.

Different reviewers must not automatically be treated as statistically independent.

Record independence conditions and limitations explicitly.

Each reviewer may identify additional investigative branches without silently expanding the original acceptance contract.

## 8. Finding Registration

Every finding must contain:

* Persistent finding identifier.
* Reviewer provenance.
* Baseline reference.
* Exact source location.
* Relevant requirement.
* Observation.
* Expected behavior.
* Actual behavior.
* Assumptions.
* Reproduction procedure.
* Supporting evidence.
* Scope and limitations.
* Proposed discriminating experiment.
* Unresolved variables.

Separate observations, derivations, estimates and proposals.

Preserve native diagnostics and machine-generated results.

## 9. Independent Reproduction

Investigate every registered reviewer claim against the frozen baseline.

Where feasible, reproduction must be performed by a party other than the original implementer or finding author.

Use known-answer fixtures, negative controls, null cases, paired comparisons and boundary-condition tests where applicable.

A check counts toward a finding once someone has planted an error it should catch and seen it fail; `dispatch/WORK_ORDER_FORMAT.md`, "A check counts once it has failed", says how and what the return records.

Record commands, inputs, environment, outputs and resulting artifacts.

Distinguish:

* Successful reproduction of behavior.
* Demonstrated violation of the declared contract.
* Implementation defect.
* Methodological defect.
* Specification ambiguity.
* Unmeasured coverage.
* Proposed capability expansion.

Reproducing behavior does not, by itself, establish that the behavior is incorrect.

Contract interpretation must be documented before implementing a correction.

## 10. Differential Investigation

When reviewers disagree, preserve each finding independently.

Investigate whether the difference arises from:

* Different assumptions.
* Different execution conditions.
* Different semantic interpretations.
* Different mathematical representations.
* Different dependency states.
* Different coverage.
* Different measurement sensitivity.
* Reviewer or instrument limitations.
* Undetected implementation behavior.

Construct experiments capable of distinguishing competing explanations.

Do not resolve disagreements through voting, averaging or reviewer preference.

Where multiple explanations remain compatible with available evidence, retain them.

## 11. Root-Cause and Pathfinding Investigation

Trace each confirmed defect backward through its dependency and transformation chain until it reaches a verified anchor or an explicitly registered gap.

Distinguish:

* Observable symptom.
* Immediate mechanism.
* Contributing conditions.
* Upstream dependencies.
* Propagation pathways.
* Root-cause candidates.
* Demonstrated causal mechanisms.

A plausible pathway is not an established causal pathway.

Test proposed causal mechanisms through controlled interventions where feasible.

If the investigation cannot reach a verified anchor, register the broken path rather than inventing a root cause.

## 12. Correction Isolation

Implement corrections on a separate branch.

Preserve the frozen baseline, original findings, reproduction artifacts and reconciliation records.

Separate:

* Defect corrections.
* Specification revisions.
* Methodological changes.
* Refactoring.
* Capability expansions.

Where changes cannot be isolated, document their coupling and investigate the consequences.

Experimental arms must remain distinguishable from corrective implementation sequences.

## 13. Regression and Resilience Testing

Following correction, test:

* The original defect.
* Previously functioning capabilities.
* Adjacent dependencies.
* Boundary conditions.
* Failure and recovery behavior.
* Mathematical invariants.
* Historical correspondence.
* Anchor integrity.
* Reconstruction capability.
* Audit mechanism integrity.

A correction must not receive credit for resolving one defect while silently removing another capability.

Record both intended and unintended transformations.

## 14. Evidence and Outcome Classification

Maintain separate classification fields.

Evidence basis:

* OBSERVED
* DERIVED
* ESTIMATED

Measurement validity:

* VALID
* CONDITIONAL
* INVALID
* NOT_ASSESSED

Outcome:

* DETECTED
* NOT_DETECTED — scoped
* BELOW_DETECTION_FLOOR
* UNRESOLVED
* UNKNOWN
* NOT_TESTED

Proposed claims and experiments must be marked PROPOSED separately from established evidence.

NOT_DETECTED must identify the conditions, coverage and sensitivity under which detection was attempted.

UNKNOWN must include a resolution or reassessment condition where identifiable.

No missing value may be silently converted into zero, absence, correctness or success.

## 15. Independent Re-Audit

Review the corrected implementation against:

* The original work order.
* The frozen baseline.
* All registered findings.
* The transformation register.
* The coverage inventory.
* Regression results.
* Anchor resilience requirements.
* Historical precedence requirements.

Verify the correction itself and the evidence supporting it.

The implementer’s declaration of completion is not independent verification.

## 16. Closure Conditions

Closure applies to individual findings and declared scopes, not automatically to the entire repository.

A finding may be closed when its applicable requirements, reproduction evidence, correction evidence and verification results support closure.

Unresolved and untested elements remain visible.

Repository-wide audit status must distinguish:

* Inventory completeness.
* Review completeness.
* Reproduction completeness.
* Correction completeness.
* Verification completeness.
* Anchor resilience.
* Historical traceability.
* Remaining uncertainty.

An audit may be administratively complete while technical questions remain unresolved.

These conditions must not be conflated.

## 17. Audit the Audit

The audit procedure and its supporting instruments are themselves subject to independent review.

Test for:

* False positive and false negative findings.
* False closure.
* Mutable trust roots.
* Reviewer contamination.
* Shared reviewer failure modes.
* Coverage inflation.
* Semantic distortion.
* Evidence loss.
* Unsupported causal attribution.
* Incorrect historical reconstruction.
* Verification mechanisms that validate their own corrupted references.

Use synthetic known-answer fixtures containing deliberate defects, valid implementations, ambiguous cases and corrupted anchors.

Preserve the results of failed audit-instrument tests.

## 18. Repository Implementation Structure

Suggested portable structure:

AUDIT_PROTOCOL.md
audit/
    anchors/
    historical_lineage/
    coverage/
    independent_reviews/
    findings/
    reproduction/
    reconciliation/
    root_cause/
    corrections/
    regression/
    independent_verification/
    unresolved/
    meta_audit/

Repository-specific acceptance criteria remain separate from this general protocol.

Audit instruments should remain isolated from operational implementations where feasible.

For portable implementations, prefer standard-library-only tools without runtime network dependencies.

## 19. Cross-Repository Learning

When an audit identifies a methodological defect potentially applicable to other repositories, register it as a candidate for cross-repository investigation.

Do not assume that a defect observed in one repository exists in another.

Test the correspondence independently.

Preserve the originating repository, evidence, applicable conditions and subsequent results.

The general protocol may evolve through versioned amendments, but previous audit records must remain interpretable under the protocol versions that produced them.

## 20. Outstanding Governance Decisions

The following remain open pending investigation and explicit adoption:

* Minimum reviewer count.
* Required independence conditions.
* Coverage thresholds by repository type.
* Anchor replication requirements.
* Required verification sensitivity.
* Closure authority.
* Re-audit intervals.
* Protocol amendment authority.

No universal numerical thresholds are established by this draft.

## Governing Principle

Preserve the source.

Preserve the relationships.

Preserve the conditions.

Preserve the history.

Test the function.

Test the correction.

Test the instrument performing the verification.

Maintain a recoverable path to the original anchor.

Where evidence ends, register the boundary rather than manufacturing continuity.

End of proposed protocol.
