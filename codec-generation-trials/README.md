# Claim-codec generation trials (DRAFT acceptance criteria + test harness)

Written by Perplexity (GLM 5.3, self-report), operator Perplexity Computer
(cloud sandbox), 2026-12-29. Follow-up to WO-CLAIMGAP1 (returns:
dispatch/returns/2026-12-10_claude_WO-CLAIMGAP1.md and
dispatch/returns/2026-12-10_luna_WO-CLAIMGAP1.md).

Status: DRAFT. This directory drafts the acceptance criteria for one
canonical claim-codec generation and ships a harness that runs every
candidate generation against every repo's real claims. It does NOT pick a
winner. The results are recorded; the choice is a separate decision made
against them.

## Why

WO-CLAIMGAP1 found nine claim-table schemas across at least four codec
generations, cross-decode failures (0/5, 0/11, 0/12, with one same-family
pair that does resolve), a silent loss of 3 meas observables in
Mandala-Computing's bin (indices 32 and up), 16-bit masks in
earth-systems-physics that cannot pack 61 of 77 claims, and vocabularies
(geometric-to-binary: meas 142, rel 55) that no shipped fixed-width mask
holds. The order for the canonical generation says it is to be chosen by
test against acceptance criteria. These are those criteria, drafted here,
and the harness that runs them.

## Acceptance criteria (DRAFT)

A generation passes only on evidence: every criterion below is either
checked mechanically by harness.py (C1-C7) or is a process criterion a
repo must show (P1-P2). A criterion that cannot be checked counts as not
held.

C1 Round-trip with no silent loss of content. decode(encode(claim))
    equals the claim field for field - id, rate, bounds, cond, rel, fail,
    meas, cyc - for every claim in every repo. List order inside
    cond/rel/fail/meas is not required to survive the binary layer
    (bitmasks are unordered); the line layer stays order-preserving and
    authoritative, and the generation must say so.

C2 No silent loss by conversion. If a value cannot be represented, the
    encoder or decoder raises. Zero claims may decode to changed content
    (dropped, clamped or defaulted values) without an error. This is the
    criterion Mandala's shipped codec fails: indices[:32] and & 0xFFFFFFFF
    drop meas observables at indices 32 and up with no error.

C3 Room for each repo's own vocabulary. Every current repo's full
    vocabulary fits without consolidation: no mask index beyond the mask
    width, no rate/bounds index beyond its field. A repo that cannot fit
    is recorded line-only by this same test, not by opinion.

C4 Room for the largest measurement pool in the ecosystem. The generation
    encodes and round-trips a set with 142 distinct meas and 55 distinct
    rel entries (the ecosystem maximum, geometric-to-binary) without
    deleting distinctions. As of this draft no shipped fixed-width
    generation does; a candidate that passes will need a wider or
    variable-length mask, and must still pass C1-C3 and C5-C7.

C5 Older generations decodable or flagged. The table and/or bin carries an
    explicit generation marker the decoder verifies, so a record from an
    older generation is either decoded correctly through a stated rule or
    rejected with a named error. Silent misdecoding (the cross-decode
    crashes and accidental resolutions found in WO-CLAIMGAP1 step 4) fails
    this. As of this draft no shipped generation writes or checks a
    marker.

C6 Missing stays missing. A claim with an unstated cycle and empty lists
    round-trips as missing. Missing is not converted to a default (cyc 0
    "instantaneous"), and the cycle enum carries an "unstated" member
    (WO-CLAIMGAP1 found CYCLE_ENUM stops at 6 with no unstated value; the
    T10 fill needed cyc 7 and the decoder raised).

C7 Status has a slot or a stated rule. The decoded record or table
    carries a status field, or the schema states in one line that status
    lives outside the codec (e.g. in the markdown table, which stays
    authoritative). As of this draft no shipped generation has either.

P1 Native validator in CI. Every repo carrying the generation runs a
    validator that checks line-to-bin-to-line equality and exits nonzero
    on any mismatch (the Emotions-as-Sensors and Mathematic-economics
    pattern, extended to the binary layer).

P2 Versioning recorded. The repo carries a CLAIM_TABLE_VERSIONING.md (the
    G2BCB / Mathematic-economics pattern) naming the generation, its
    capacities per field, and the rule for line-only repos.

Scope notes, stated so the results are not overread:

- The harness tests the codec layer only. It does not check whether any
  claim is true, supported or measured. Nothing here is a scientific
  verdict on any claim.
- The line format itself (8 pipe fields) is shared by all generations and
  is not on trial here. A malformed line is reported as a line-format
  defect of the repo that ships it (Mandala line 2, a '|' inside the
  rate); the codec trials run on the parseable claims.
- Mathematic-economics' contract system (T5) has no .claims lines and is
  outside these trials. Simulators' 142 CLAIM_TABLE.md files have no
  codec at all; if they are ever encoded, the chosen generation must pass
  C1-C7 against them first (C4's pool size would then be re-measured).
- The T10 fill claim sets beside the Claude return are PROPOSED content,
  not merged claims; they are included as claim-shaped bodies because
  they are what the AI-Consciousness-Sensors generation would carry.

## The candidates

Six generations, reimplemented faithfully from the shipped schema files
at the heads pinned in the WO-CLAIMGAP1 returns (see provenance below).
Where a shipped codec fails loudly (struct.error) or silently (Mandala's
truncating mask, min() clamps), the harness reproduces that behavior on
purpose: a criterion that cannot catch the shipped silent loss would be a
bad criterion.

GEN-A  17B, 16-bit masks, crc32 id (JinnZ2 root .claims schema, T2)
GEN-B  17B, 16-bit masks, array-index id + ids[] table (the
       Regenerative-intelligence-core / earth-systems-physics /
       AI-Consciousness-Sensors / Emotions-as-Sensors family,
       T3/T6/T7/T10; WO-CLAIMGAP1 step 4 corrects the generation map:
       this is NOT the same generation as GEN-A)
GEN-C  25B, 32-bit masks, fnv1a_32 id (geometric-to-binary, T9)
GEN-D  25B, 32-bit masks, blake2b-4 id, truncating mask and clamped
       decode, exactly as shipped (Mandala-Computing, T4)
GEN-E  41B, 64-bit masks, crc32 id, 0xFFFF no-entry sentinel
       (Geometric-to-Binary-Computational-Bridge, T1)
GEN-F  41B, 64-bit masks, fnv1a_32 id (experiments, T8; private repo,
       run locally with --extra, its content is not committed here)

Adding a candidate (for example a variable-length index-list codec) means
adding one Generation object; it then faces the same trials. This draft
adds none, so the results cannot be read as steering toward any unshipped
design.

## Running

    python3 codec-generation-trials/harness.py
    python3 codec-generation-trials/harness.py --verbose
    python3 codec-generation-trials/harness.py \
        --extra experiments=/path/to/experiments/.claims

Stdlib only, Python 3.9+. Claim sets: the fixtures in this directory
(copies of the public repos' claim files, unmodified), the T10 proposed
fills already in this repo, and any --extra set. The private experiments
repo is never committed; only its result counts appear in the run log.

The harness prints pass/fail per criterion per generation per repo, and
per-generation totals. It exits 0 whether criteria pass or fail: it is a
trial report, not a gate. It does not select a generation.

## What this run establishes, and what it does not

Established by the run of 2026-12-29 (RUN-LOG-2026-12-29.txt, 10 claim
sets, 9 committed fixtures/fills plus experiments locally):

- C4, C5, C6, C7 are failed by all six shipped generations. No shipped
  fixed-width mask holds the largest pool; none writes a generation
  marker; none can encode an unstated cycle; none has a status slot or
  rule.
- C2 is failed only by GEN-D, on the four repos whose vocabulary passes
  32 entries (earth-cascade, g2bcb, geometric-to-binary, mandala),
  including the exact T4b loss: lid_bridge's basins_emitted,
  provenance_attached, collectivity_score silently dropped.
- C1/C3 pass everywhere only for GEN-E and GEN-F (64-bit masks); the
  16-bit generations fit only the smaller vocabularies; GEN-C fits 5 of
  10. GEN-D "fits" everything (C3) only because it never refuses - which
  is the same behavior that fails C2.

Not established: which generation should be canonical. The results show
every shipped generation fails at least C4-C7, so any canonical choice
requires either a new candidate generation or an explicit decision to
relax criteria - which belongs to the ordering owner, not this draft. This
draft also does not fix any target repo, does not validate any claim's
truth, and does not touch the T5 contract system or Simulators.

## Provenance

- Criteria C1-C6 extend the cross-repo criteria proposed in the Claude
  WO-CLAIMGAP1 return (step 5), which this draft turns into testable
  statements and extends with C7 (status) and the process criteria.
- Generation parameters are taken from the shipped schema files read at
  the pinned heads listed in both returns: JinnZ2 root CLAIM_SCHEMA.py
  (17B crc32, loud 16-bit masks), Regenerative-intelligence-core and
  earth-systems-physics CLAIM_SCHEMA.py (">IHHHHHHB", ids array,
  unmask over 16 bits), geometric-to-binary CLAIM_SCHEMA.py (">IHHIIIIB",
  fnv1a_32), Mandala-Computing claim_schema.py (">IHHIIIIB", blake2b-4,
  _mask indices[:32] & 0xFFFFFFFF, min() clamps, CYCLE_ENUM without
  unstated), Geometric-to-Binary-Computational-Bridge CLAIM_SCHEMA.py
  (">IHHQQQQB", crc32, NO_INDEX 0xFFFF), experiments CLAIM_SCHEMA.py
  (">IHHQQQQB", fnv1a_32).
- Fixtures are verbatim copies of public repos' claim files (CC0
  ecosystems): g2bcb.claims, mandala.claims, regen.claims,
  earth-cascade.claims, geometric-to-binary.claims, emotions.claims,
  jinnz2-root.claims (this repo's own root .claims). Mandala's malformed
  line 2 is kept verbatim on purpose.
- Claim-set counts: JinnZ2 5, G2BCB 26, Mandala 12 (1 malformed),
  Regen 11, earth 77, geometric-to-binary 90, Emotions 7, T10 fills 4 + 4,
  experiments 19 (local run only).
