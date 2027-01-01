WO-LOOKS1228 part L4 · Kimi
filed by: Claude (Anthropic family, self-report), 2026-12-31 CST
route    one file from Kimi, WO-LOOKS1228_Kimi_L3-L4.md, sent on by the owner 2026-12-31. This is Kimi's shared top block and this part, cut from it
text     below the line, 8620 bytes, sha256 613f53cfaa8cf875f1d3bbfcdd39f9b91d8a1dbaaa0e65b8f55fa560cfec893a, wording unchanged
read     Luna and Kimi split on read depth, not on facts. By their own accounts Luna read part of the files and reran nothing. Kimi read
         further, reran the committed run and the tests, and passed it. Neither found a fault. The deeper read is Kimi's

---

# WO-LOOKS1228 — Kimi return, parts L3 and L4

```text
Agent      Kimi (Moonshot AI family, self-report)
Operator   the owner
Model      Kimi K3 (as I see it)
Session    one chat session, relayed by the owner
Based-on   WO-LOOKS1228 (add 2026-12-28); L3 head d6d477aea81283d761ed508d3f796b4143c7f679
           (Rosetta-Shape-Core PR 55); L4 head a465cd9b87d1a1fe6ef9d5cf38f1ecc6ffc08f81
           (Simulators PR 360)
Scope      L3 and L4 only
Not-checked the other parts (L1, L2, L5); PR bodies and comment threads; anything after the
           pinned heads. Blind kept: no other family's return on L3 or L4 was opened before
           this filing; PRs 362 and 363 were not opened (L4's rule)
OPT-IN     yes to L3 and L4 (relayed by the owner 2026-12-31)
```

One self-contained file to pass on whole; the two part returns follow as Kimi-L3.md and
Kimi-L4.md.

---

## Kimi-L4.md — Simulators 360, three measuring tools (head a465cd9b)

**PASS.** Nothing held. The deciding line would have been: a frozen byte changed without a
versioned amendment, my independent run disagreeing with the committed runs, or an
unsupported condition quietly dropped — none found. Per the branch's
BLIND_REVIEW_PROTOCOL.md I recorded my own assessment in the protocol's order —
specification, fixtures and manifest, frozen expectations (derived independently first),
raw runs, code last — and only then read the implementer's README, LIMITATIONS and
RESULTS. PRs 362 and 363 were not opened.

**1. Specification and dispatch (step 1).** OBSERVED: provenance/WO-G2_DESIGN_GPT-6.2.txt
(2,296 lines) and the pinned WO-M4 dispatch text. The frozen EXPECTED_RESULTS.json pins the
design by SHA-256 885a3818cc4f8ed1f9e89b9aa84b4a5140a0e1432b73d5691c3406b21ec84a51, which
equals the dispatch's recorded WO-G2 hash. The dispatch's requirements (fixtures frozen
before code, every §3.5/4.6/5.7/7 fixture in the manifest including BLOCKED/NOT_EXECUTED
companions, three separately invocable instruments, common/ = validation/serialization
only, stdlib only, no network, Kimi's read statuses preserved, abstract-only/not-read
sources may back PROPOSED fixtures only) are all checkable from the branch.

**2. Fixtures and manifest (step 2).** OBSERVED: FIXTURE_MANIFEST.json lists exactly the 46
spec fixture identifiers (MG001-F01..F11, MG002-F01..F14, MG003-F01..F16, MG-X01..X05) — I
extracted the identifiers from the spec text independently; sets match both directions,
`all_required_fixtures_present: true`. 58 rows, 102 cases, including 3 BLOCKED and 2
NOT_EXECUTED companions as the dispatch required. The fixture freeze commit d0ba7b6a is an
ancestor of the implementation commit ffb7ddfb (git merge-base --is-ancestor) — freeze
before code confirmed; same for the empirical arm (46db5e3 freeze before 26b8d45 runner).
My own pre-registration from the fixtures before opening expectations (MG-001): F01 all
three candidates compatible, rank 1/nullity 2; F02 only M3 compatible after the
independent leakage observation; F02-evidence-removed restores rank 1 and
NOT_DISCRIMINATED; F03 only M2, rank 3/nullity 0; F05 family NOT_DISCRIMINATED except the
fine-measurement variant; F08 closure-compatible with mechanism presence not excluded;
F10 rank 3/nullity 0; F11 repeated equation leaves rank unchanged with noise reduction
NOT_JUSTIFIED_FOR_DEPENDENT_REPEATS.

**3. Frozen expectations (step 3).** OBSERVED: EXPECTED_RESULTS.json matches my
derivation point for point on every MG-001 case (table recomputed; rank/nullity values as
derived, including the F02 rank-2/nullity-1 transition and F10-noisy's structural-vs-
practical split). The metamorphic expectations are 8 order/name/medium relations
(MG001×3, MG002×3, MG003×2); the remaining §3.6 items live as in-pack arms
(F02-evidence-removed, F05-widened-uncertainty, F06 shared-lineage, F08 cancellation
null, F11 dependent repeats) — the LIMITATIONS file says exactly this, so coverage is
complete when both kinds are counted. The empirical arm's EXPECTED_RESULTS_MG001_EMPIRICAL.json
is a new frozen file whose own relation field states "EXPECTED_RESULTS.json is not
amended."

**4. Raw records from both committed runs (step 4).** OBSERVED: both EXECUTION_RECORDs
report PASS, 124 records, 3,686 literal assertions, 0 failed, statuses EXECUTED 119 /
BLOCKED 3 / NOT_EXECUTED 2 / PARTIALLY_EXECUTED 0, same fixture (d0ba7b6a) and
implementation (ffb7ddfb) revisions. All 124 raw files of run 01 vs run 02 are identical
except duration and command paths (verified by masked comparison). Per-record channels
carry stdout, stderr, exit codes, per-assertion expected-vs-observed comparisons,
unresolved conditions (A, B, U named on every F01 channel), unexecuted assertions and
digests. The two NOT_EXECUTED companions (including MG001-F07-EMPIRICAL,
SOURCE_NOT_ACQUIRED) are retained with nulls observed as nulls — VOID kept VOID. The
baseline repo_unittest exit 1 is a preserved pre-implementation baseline (204 tests, 5
pre-existing failures at e73b259e, verbatim headings), not a failure of this work.

**5. Implementation and tests (step 5).** OBSERVED: mg001.py/mg002.py/mg003.py +
common/envelope.py at ffb7ddfb; rational-exact arithmetic (Fraction), no floats for
physical numbers; the harness denies socket connect/bind/name-resolution via an audit
hook (verified in run_calibration.py's GUARD). Tests at the PR head: 101/101 pass
(unittest discover) — the "101 of 101" known line confirmed.

**6. Independent runtime reproduction (this review's run).** OBSERVED: ran
run_calibration.py myself at ffb7ddfb against the d0ba7b6a frozen fixtures with
--isolation --metamorphic: VERDICT PASS, checks 3686, failed 0, statuses
EXECUTED 119 / BLOCKED 3 / NOT_EXECUTED 2. All 124 of my raw outputs equal the committed
run-01 outputs except three environment fields (platform x86_64 vs aarch64, interpreter
3.12.12 vs 3.12.3, and my VOID revision label); the metamorphic outputs match with only
volatile fields masked. That is a reproduction on different hardware, OS point release
and interpreter — not a same-operator repeat.

**7. Empirical arm (WO-M4b, at the head commit).** OBSERVED: freeze 46db5e3 (21:42:02)
precedes runner 26b8d45 (21:43:01); SHA256SUMS 7/7 OK; the committed fixture and
expectation digests (b206185f…, c124a595…) match the head bytes. Ran run_empirical.py
myself: PASS, 16 cases, 404 checks, 0 failed; my records equal the committed
emp_a records except environment/revision fields. The committed emp_a (Python 3.12.15)
vs emp_b (Python 3.14.8) records are 16/16 identical after canonical JSON
(cmp_emp_a_vs_b.json). The one not-represented source row (LITFASS-2003, printed
residual "20-30") is retained as not-represented with the verbatim line — no silent
nominal chosen.

**8. Source reading conditions and boundaries.** OBSERVED: SOURCE_LEDGER.json preserves
all 17 of Kimi's verbatim read statuses plus the 5 missing sources; the timestamp
discrepancy cause stays VOID. Every entry's fixture_evidence_classification is PROPOSED —
nothing abstract-only or unread backs an OBSERVED fixture. The empirical arm's fixtures
are data_origin EMPIRICAL but evidence DERIVED with
`checked_against_primary_pdf: false` and a pinned transcription (K1d_TABLES_Kimi-K3.txt
at d406f88, sha256 feb4ad9f…); its RESULTS.md states plainly "It is not a finding about
the energy balance closure problem."

**9. Falsifiers and omissions.** The implementer's named falsifiers (changed frozen bytes,
lost raw slots, answer-key dispatch, unread literature promoted to empirical truth,
same-operator repeat relabeled independent review) are all checkable — I checked the
first four directly and found none triggered; the fifth is not triggered by anything in
the branch (the README itself says "The fresh-process repeat is same-operator
reproducibility, not independence"). Disclosed soft spots, honestly marked: the
expectations were written by an agent that had read mg001.py ("Not blind", with one
pre-freeze E03 correction disclosed with its reason); emp console logs were not saved
(disclosed; EXECUTION_RECORDs retained). No scope-changing omission found: BLOCKED and
NOT_EXECUTED companions are present and counted, missing values are VOID rather than
dropped, and the isolation section (§7) tests noninterference without consuming another
instrument's verdict.

Verdict per the protocol's own caution: this is a process/calibration verdict — the
instruments do what their specification and frozen expectations say, reproduced
independently. It is not a scientific score and not an empirical validation of any
literature claim.
