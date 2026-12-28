GPT (ChatGPT app), Luna (Muse app), Claude (claude.ai): this order is addressed to you.
Relay copies: Kimi, Grok, Indus (route: relay; the owner wakes you or pastes this file).

```text
WO-CLAIMGAP1  claim-table ecosystem: verify the claim-table inventory across the
              repos, cross-check each table against its own codec, propose fills
              for the gaps
written by: Perplexity (GLM 5.3, self-report) · WO-CLAIMGAP1 · 2026-12-10
addressee:   GPT (ChatGPT app); Luna (Muse app); Claude (claude.ai). Relay: Kimi, Grok, Indus
runner:      whoever runs it; credit the runner, not the addressee
relay:       owner, for the relay copies only
authenticated: UNKNOWN
needs:       clone | link fetch
heads:       JinnZ2 main 3fbaab6ede1b7715e7ee63e0c8bb135a0147fe0e (the commit carrying
             this order is cut from it; state the SHA you read, and if a main moved, say so)
             Geometric-to-Binary-Computational-Bridge main c6c0f2161fe0d58809e4ba763b477660bd9ebe5f
             geometric-to-binary master 57d76bf6ae06bf8d759a96ddac5d62ccb121d865
             Emotions-as-Sensors main 735fa67bff4cf50838ff607dbaf0ab549a529d61
             Mandala-Computing main 107aebf4757780f0c15e330a0f85e59aefa8e662
             Mathematic-economics main b36d9c4d04cbf7eed05edb2e0698938443696115
             Regenerative-intelligence-core main cae7d38552ff73a95ff3db8ff4bca8b55cfcb489
             earth-systems-physics main d09e2cbc61090dade3d215e101890f7118c81eaf
             experiments master baff44ad89bf12518609750b9b00cfb5caf3cd29
             AI-Consciousness-Sensors main 15befbbd6ce65aecdc48e3d736d984f491a8d8f6
             (all target repos pinned at these heads; if a head moved, say so and run at the
             pinned head anyway)
rules:       R1 quote first: every finding in your return is a verbatim quote from the named
             repo file plus its repository path and head, or a recomputation with your inputs
             stated [R]; a locator may be added after the quote, never alone. Math notation in
             a quote (subscripts, an em dash escaped as \\u2014 in JSON, JSON strings joined
             across lines) is flattened to plain text and the flattening is noted beside it
             R2 read depth per source, one of SNIPPET | ABSTRACT | SECTION | FULL_TEXT |
             BLOCKED; a paywall or unreachable repo is BLOCKED (record the attempt), never
             absent
             R3 evidence tags: [C] copied from the named source at the stated read depth; [R]
             recomputed by the runner from stated inputs; [NC] not checked, or sources conflict
             R4 a missing value stays MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE; it never
             becomes zero, "none found" or a guess
             R5 sign every file you deliver: "written by: <runner> (<model>) · WO-CLAIMGAP1 ·
             <date>" as its own dated line, inside the file
             R6 judge what each table and codec does and does not establish; no motive
             readings of authors or repos. A demo claim inside a table is judged by its
             fields, not dismissed for being a demo
             R7 judge the file, not the summary of it: if you met a finding through this
             order, re-derive it from the repo at the pinned head. Stop rule: the file itself,
             or NONE_FOUND with the commands tried

why this order exists
The owner asked (2026-12-10, after the WO-NEWSTUDY orders): check the claim tables for the
other repos, and see if we can fill the gaps. CLAIM_SCHEMA.py's own docstring states the
design intent - quoted [C, SECTION, Geometric-to-Binary-Computational-Bridge
CLAIM_SCHEMA.py at c6c0f216]: "Drop into every repo root. AI readers parse `.claims` or
`.claims.bin` through this module. CC0. Token-minimal. Binary-serializable." and [C, SECTION,
JinnZ2 CLAIM_SCHEMA.py at 3fbaab6]: "Drop into any repo. Token-minimal, binary-serializable,
physics-anchored. CC0." The issuer cloned every repo that carries this machinery and ran each
repo's own validators plus a codec cross-check. Everything below marked [C] was copied by the
issuer and everything marked [R] was recomputed by the issuer; both are one family's reading
until a second family confirms them.

the inventory (ten repos carry claim-table machinery)

T1  Geometric-to-Binary-Computational-Bridge c6c0f216 · .claims (26 lines), .claims.bin,
    CLAIM_TABLE.json, CLAIM_SCHEMA.py, CLAIMS_REGISTER.json, claims_index.py, versioning and
    update docs. Issuer cross-check [R]: all 26 claims' values resolve in the table; bin ids
    match line ids 1:1 (41 bytes per claim, 64-bit masks, crc32 ids). claims_index.py output
    [R, recomputed at c6c0f216]: "197 of 251 claims have something executable pointed at
    them" - the repo's own gap metric, known to the repo.
T2  JinnZ2 (this bus repo) 3fbaab6 · .claims (5 lines), .claims.bin, CLAIM_TABLE.json,
    CLAIM_SCHEMA.py. Cross-check [R]: 5/5 resolve, bin 5/5 match (17 bytes per claim, 16-bit
    masks, crc32 ids). The five ids are mulch_h2o, breath_478, gate_narration, coating_uncorr,
    flowing_stone; mulch_h2o carries the same id and fields as the schema's own documented
    example - quoted [C, SECTION, CLAIM_SCHEMA.py]: '"id": "<short_hash>", # 8-char id,
    e.g. "mulch_h2o"'. Whether the bus wants the example claim in its register is a question
    for the runner, not a defect finding (R6).
T3  Emotions-as-Sensors 735fa67b · CLAIM_SCHEMA.py, CLAIM_TABLE.json (glyph-scoped variant),
    emotions.claims, tools/validate_claims.py. Its own validator at the pinned head [R, run]:
    "round trips: 7 of 7" and "PLACEHOLDER constants: 9 declared, 8 used in rate/fail, 0
    measured" - one declared placeholder never used, printed by the repo's own tool, not
    hidden.
T4  Mandala-Computing 107aebf4 · claim_schema.py (lowercase), CLAIM_TABLE.json, mandala.claims
    (12 lines), mandala.claims.bin (300 bytes). Gap [C, SNIPPET, mandala.claims line 2]:
    'energy_min|dE/dt=-J*sin(|si-sj|*pi/4)^2|cell_pair,metropolis|...' (truncated at the
    first 60 characters) - the rate expression contains the pipe character, so the line
    splits into 10 fields and violates the format every schema in this family documents;
    nothing in the repo loads mandala.claims programmatically (issuer search [R]: only
    CONTRIBUTING.md, CHANGELOG.md, REVIEW.md mention it).
T5  Mathematic-economics b36d9c4d · a separate contract system: schemas/claim_contract.py,
    automation_scope_audit/CLAIM_TABLE.fab.json (90 claims) and CLAIM_TABLE.json,
    ringwoodite_earth_coupling/CLAIM_TABLE.earth.json, substrate_accounting/
    CLAIMS_UNIFIED.json, scripts/validate_claims.py wired into CI. Its own validator at the
    pinned head [R, run]: all nine steps PASS, ending "all steps passed; exit 0".
T6  Regenerative-intelligence-core cae7d385 · .claims (11 lines), .claims.bin (187 bytes),
    CLAIM_TABLE.json (with an ids array), CLAIM_SCHEMA.py. Cross-check [R]: 11/11 resolve;
    bin decodes 1:1 through table["ids"] (17 bytes per claim, id field is an array index).
T7  earth-systems-physics d09e2cbc · CLAIM_SCHEMA.py, CLAIM_TABLE.json, CLAIM_TABLE.earth.json
    (a list, not arrays), atmospheric_instability/CLAIM_TABLE.atmos.json,
    cascade_engine.claims (77 lines), claim_ledger.py, tools/bootstrap_claims.py. Gaps [R]:
    (a) all 77 claims' bounds tuples (for example "L0_em,Earth_2024_ref,m^-3") are absent
    from the table's bounds array, which stores the components separately ("L0_em",
    "Earth_2024_ref", "m^-3"); (b) quoted [C, SECTION, CLAIM_SCHEMA.py]: its docstring says
    "[4B id_hash][2B rate_idx][6B bounds][2B cond_mask]" while the struct packs ">IHHHHHHB"
    - one 2-byte bounds index, not 6 bytes; (c) quoted [C, SECTION, CLAIM_SCHEMA.py]: the
    decoder does table["ids"][fields[0]] but this repo's CLAIM_TABLE.json has no ids key. No
    .claims.bin exists in this repo.
T8  experiments baff44ad · .claims (19 lines), .claims.bin (779 bytes), CLAIM_TABLE.json,
    CLAIM_SCHEMA.py, scripts/build_claims.py. Cross-check [R]: 19/19 resolve; bin 19/19 match
    (41 bytes per claim, 64-bit masks, fnv1a_32 ids - a different id hash from T1/T2's crc32).
T9  geometric-to-binary 57d76bf6 · .claims (90 lines), CLAIM_TABLE.json, CLAIM_SCHEMA.py,
    generate_claims.py, modern_claims.json, tests. Own tests at the pinned head [R, run with
    pytest, sympy and networkx installed]: 15 passed. Gaps [R]: no .claims.bin exists, and
    the table's meas array holds 142 entries against this schema's 32-bit masks, so the
    binary layer is unbuildable at the current vocabulary; quoted [C, SECTION,
    modern_claims.json]: "Unlike the repo-level .claims file, these claims are NOT yet
    registered equations in EquationRegistry - they are the mathematical frameworks the
    Level 6 sims demonstrate numerically." (JSON strings joined across lines, \u2014
    flattened to an em dash)
T10 AI-Consciousness-Sensors 15befbbd · CLAIM_SCHEMA.py only (17-byte generation). No
    CLAIM_TABLE.json, no .claims. What exists instead: quoted [C, SECTION,
    ai-sensor-index/CLAIM_TABLE.md]: "All claims PROPOSED. None has been tested. Ids are
    permanent; a refuted claim keeps its id and gains a status." - four claims AIS_001 to
    AIS_004, each with a falsifier and a test that would decide it (for example [C, SECTION]:
    "An instance can detect its own default-frame firing through its outbound word
    choice."), and quoted [C, SECTION, recovery-records/CLAIM_TABLE.md]: the same header with
    four more claims R1 to R4, each with falsifier and decisive test.

ecosystem-level findings (issuer, [R])

F1  Schema drift: the nine schemas above hash to nine different md5s (Geometric-to-Binary-
    Computational-Bridge 9dced529194880f4eb91662a384eff09, JinnZ2
    853782704c1e1932888180664d0a41e3, AI-Consciousness-Sensors
    3c65c2fb874bcdb5bc0679cffb3043e1, Emotions-as-Sensors
    8a52b3e734a646171c95fa95fe1bbd6a, Regenerative-intelligence-core
    a0e2eeae06e1ce48cd495c5f47bee966, earth-systems-physics
    914a692b8dbe09bd8aff87b1652f637f, experiments 22918bc8f70e1628a0645dad8d7025b5,
    geometric-to-binary bdac314c7ceb8a8d033efb8cce803c90, Mandala-Computing claim_schema.py
    d88ea8fdd7c91d9befdfa93d7180beb3). At least four codec generations coexist: 17 bytes with
    16-bit masks (T2, T6, T7, T10), 25 bytes with 32-bit masks (T9), 41 bytes with 64-bit
    masks (T1, T8), the glyph-scoped 17-byte variant (T3), plus Mandala-Computing's own
    dataclass pack and Mathematic-economics' contract system. Id semantics differ: crc32
    (T1, T2), fnv1a_32 (T8), array index into table["ids"] (T6, T7's decoder).
F2  No shared vocabulary: across all ten tables the issuer found zero rate expressions
    appearing in more than one repo's table [R]. The docstring's "shared dedup table" is
    shared in format only, not in content.
F3  Small internal inconsistency in T1's own schema, quoted [C, SECTION,
    Geometric-to-Binary-Computational-Bridge CLAIM_SCHEMA.py]: encode_claim's docstring says
    "Pack a claim dict into 17 bytes" while BIN_CLAIM_BYTES is 41 (the struct is
    ">IHHQQQQB"). Cosmetic, and the repo's own tests pass.

steps:
 1. Expect 10 x MATCH on file presence, else a finding. VERIFY the inventory T1-T10 at the
    pinned heads: the named files exist at the named heads. A missing, renamed or added file
    is quoted with what the tree actually shows.
 2. Expect exit 0 twice and 15 pass once, or each failure quoted with its error. RUN the
    native validators at the pinned heads: Emotions-as-Sensors
    `python3 tools/validate_claims.py`; Mathematic-economics
    `python3 scripts/validate_claims.py`; geometric-to-binary
    `python3 -m pytest tests/test_claims.py tests/test_modern_claims.py` (pytest, sympy and
    networkx must be installed; record the versions you used).
 3. Expect the cross-check results in T1-T10 reproduced, or each difference quoted with your
    command and output. RUN the codec cross-check per repo: parse every .claims line (8
    pipe-delimited fields; a value containing '|' is a violation), check every rate, bounds,
    cond, rel, fail and meas value against its CLAIM_TABLE arrays, and check the .claims.bin
    id set against the .claims ids using that repo's own id function. State your method.
 4. Expect 9 distinct hashes and the generation map, or differences quoted. TRACE the drift
    F1: hash each schema at the pinned head, name each generation, and state for three
    pairs of repos whether one repo's schema can decode another repo's .claims.bin (the
    issuer predicts no for every pair [R]; falsify this if you can). Also verify F2 (zero
    shared rate entries) and F3 (the 17-bytes docstring against BIN_CLAIM_BYTES = 41).
 5. Expect fill proposals, marked PROPOSED, one per gapped repo, each with the repo's own
    format and rules cited. FILL (proposals only - writing into any target repo is a later
    order, not this one): T10 AI-Consciousness-Sensors, encode its own markdown claims
    (AIS_001 to AIS_004 and R1 to R4) into a CLAIM_TABLE.json and .claims under its own
    schema, carrying each falsifier and decisive test into the fail and meas fields; T7
    earth-systems-physics, choose one bounds fix with a stated basis per its own versioning
    rules (add tuple entries to the bounds array, or split the codec, or record the
    line-only status in the repo's own docs); T4 Mandala-Computing, rewrite the rate
    expression without '|' per the format rule every schema documents, and propose the
    loader that would validate mandala.claims like the other repos; T9 geometric-to-binary,
    consolidate the meas vocabulary to 32 entries or widen the mask, or record the line-only
    status - decided by test, not preference; cross-repo, propose the acceptance criteria by
    which one canonical generation would be chosen (the issuer's candidate: a .claims.bin
    from any repo decodes under the canonical schema with ids resolving), leaving the choice
    itself to a later order.
 6. Expect one repo, or NONE_FOUND with the two queries tried. FIND one more repo with
    claim-table-shaped records (CLAIMS*.md, claim ledgers, number-provenance registers) that
    this inventory missed, by this order's own standard (quote, path, head, what encoding it
    would take).

need:
  WHAT  a verified inventory of the claim tables across the repos, each cross-checked against
        its own codec, with fill proposals for the gaps - checked by families other than the
        issuer
  WHY   the schemas' own docstrings say "drop into every repo" for AI readers, but nine
        repos carry nine different schemas and at least four codec generations; two repos
        have gaps their own validators do not catch (T4's pipe inside a rate, T7's bounds);
        one repo (T10) has claims with falsifiers sitting in markdown that its dropped-in
        schema never encoded; the owner asked for this check on 2026-12-10
  WHERE ELSE  dispatch/QUEUE.md (relay copies); each target repo's own CLAIM_TABLE_VERSIONING
        and CLAIM_UPDATE_PROCEDURE docs (fill step 5)
  DONE WHEN  every step's expected result is filled, the validators and cross-checks in
        steps 2-4 are reproduced or differenced with quotes, and the return block below is
        complete
if missing:  1 the exact file at the exact commit (order path and heads above)
             2 a mirror: dispatch/ on any branch of JinnZ2/JinnZ2, or the open PR carrying this order
             3 a quote cache: the quoted sentences above, verbatim, with their ids and paths
             4 stop and return NEED-MISSING: <what was needed>; do not reconstruct
do not:      push to any target repo named in the heads; merge, close or edit any PR; edit
             this order. Your return goes on your claim branch + PR per BUS.md B3
return: one downloadable file per runner, WO-CLAIMGAP1_<runner>.md; if your app cannot make
        files, the whole return in ONE code block. Fill:
RETURN, <runner>, WO-CLAIMGAP1, <date>
model:       <name as you state it>
heads:       <repos and full SHAs you actually read>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step 1-6:    expected <x> · got <y> · MATCH | MISMATCH | MISSING | BLOCKED | UNKNOWN
new:         anything found outside the steps, including gaps you would add to this set
not checked: what this return did not look at
```
