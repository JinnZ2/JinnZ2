# Cross-repository independent audit project

Project setup began on 2026-12-01. The governing draft is [Independent Code Audit, Anchor Resilience and Historical Precedence Protocol v0.1](../AUDIT_PROTOCOL.md), retained as **PROPOSED**. Publication and repository linking do not resolve its outstanding governance decisions or certify any implementation.

Read existing repository context before interpreting its artifacts. Names, prior readings, correction specimens, dead ends, duplicates, relationships and local attribution terms remain intact. This project adds audit records; it does not replace repository-specific acceptance criteria or impose a different interpretation of the work.

## Oldest-first work queue

The queue is ordered by GitHub repository `created_at`, ascending, with full repository name as a tie-breaker. This is an observable scheduling proxy, not a claim about original intellectual precedence, first implementation date or semantic lineage. Historical precedence must be investigated separately against commits and source artifacts.

Start with `JinnZ2/Symbolic-sensor-suite`, followed by `JinnZ2/open-source-plastic-lab` and `JinnZ2/Bio-Grid-American-Manufacturing-`. A repository stays visible when blocked. Record the blocker, next action and reason for any temporary departure from the order; do not silently skip it.

The readable queue is [REPOSITORY_STATUS.md](REPOSITORY_STATUS.md). Machine-readable records are [REPOSITORY_STATUS.json](REPOSITORY_STATUS.json) and individual files in `repositories/`. Public records include public repositories only. Private repository records remain in private repositories; their identities, descriptions and evidence are not copied into the public index.

## What the current state means

`IN_PROGRESS — ANCHOR_REGISTRATION` means initial repository commit references and a file-tree snapshot have been captured and baseline registration has begun. It does not mean independent review, functional testing, anchor resilience or closure has occurred.

`QUEUED` means the repository is scheduled but substantive audit work has not begun. Metadata may already have been captured. Existing test or audit files and previous workflow results are recorded as observations only; their presence does not establish coverage, correctness, independence or successful completion under this protocol.

`BLOCKED` means a recorded requirement cannot currently be satisfied. Keep the unavailable reference, missing artifact, dependency or decision explicit and record what would unblock it.

Later active stages are `INVENTORY`, `INDEPENDENT_REVIEW`, `REPRODUCTION`, `RECONCILIATION`, `ROOT_CAUSE`, `CORRECTION`, `REGRESSION`, `INDEPENDENT_VERIFICATION` and `SCOPED_CLOSURE`. Stage progression is not a correctness score. Individual findings can be in different stages, and an unresolved branch may remain open after another scope closes.

The separate fields for inventory, review, reproduction, correction, verification, anchor resilience, historical traceability and remaining uncertainty must stay separate. No unmeasured field becomes zero, absent, correct, complete or successful by default.

## First repository: next work

For the registered pre-publication SHA of `Symbolic-sensor-suite`, complete the work order, declared requirements, source checksums, mathematical and functional specifications, dependency and execution conditions, known-answer fixtures, limitations, historical sources and original reviewer instructions. Register missing items as gaps rather than inventing them.

The collected file tree is only a starting inventory. Extend it to persistent identifiers for applicable functions, methods, branches, mathematical operations, interfaces, transformations, dependencies, exception handling, boundaries, state transitions, experimental controls, documentation correspondence, declared capabilities and audit instruments.

Retain commit references outside mutable repository manifests and test reconstruction from those references. A GitHub SHA and a checksum file held in the same repository are not, on their own, demonstrated independent anchor resilience. No anchor return, corruption, dependency-loss or audit-instrument test has been performed during setup.

Only after the acceptance contract and frozen review packet are registered should reviewers begin independent review. Minimum reviewer count, independence requirements and closure authority remain open under protocol section 20; do not silently invent universal thresholds.

## Updating the progress list

Update the affected repository's record with an observation timestamp, evidence links, scope, next action and unresolved gaps. Keep prior records in Git history and append the transition to `PROGRESS_LOG.md`; do not rewrite an original finding or earlier evidence. The central public index and repository-local record should agree, while private evidence stays private.

For every substantive finding, use the fields required by protocol section 8. Preserve the original source, native diagnostic output, reproduction commands and artifacts. Mark proposed experiments `PROPOSED`; keep observations, derivations and estimates distinct. Test cross-repository correspondence independently rather than carrying a defect or verdict from one repo to another.

Corrections belong on separate branches against the registered baseline. Documentation-only project publication does not authorize operational changes, refactoring, removals, renaming, dependency installation or code execution. No repository code was executed as part of the setup inventory.

This is a manually maintained project register, not a scheduled background audit. Future additions and state transitions need explicit recorded updates; no unattended service or recurring job is configured.
