# Work orders, 2026-12-02 dispatch

| file | agent |
|---|---|
| [WO-M2a_exit-code-consumers.md](WO-M2a_exit-code-consumers.md) | Manus 2 |
| [WO-M2b_taf99-fresh-prereg.md](WO-M2b_taf99-fresh-prereg.md) | Manus 2 (after WO-M2a) |
| [WO-P1a_gh-failure-fixtures.md](WO-P1a_gh-failure-fixtures.md) | Perplexity 1 |
| [WO-P1b_factor-isolation.md](WO-P1b_factor-isolation.md) | Perplexity 1 |
| [WO-P1c_c3s-bulletin.md](WO-P1c_c3s-bulletin.md) | Perplexity 1 (when C3S publishes, expected first week of December) |
| [WO-P2_test-discovery-ledger.md](WO-P2_test-discovery-ledger.md) | Perplexity 2 (after #43 DERIVED_OK) |
| [WO-G1_assignment-record-spec.md](WO-G1_assignment-record-spec.md) | GPT |

Also dispatched by paste only (no repo access): Kimi (literature for SIM-MG-001..003), Grok and DeepSeek (SIM-AUD-005 arm E01, README-only readers; answer key committed beforehand in the private register, sha256 d3cf58a2...4c5c4d). Already running: Manus 1 on WO-A2; Perplexity 2 on #43 DERIVED_OK.

## WO-M3 (Manus): implement WO-G1 design

Design record, verbatim from GPT-6.2 (relayed by the owner): `WO-G1_DESIGN_GPT-6.2.txt`, sha256 `a5467b88c4f690cde08a2d8f1da4cd60f7d6483754957f1676a2c00cc7b398d6`.
Implement in `tools/agent_preflight.py` (identical in JinnZ2, Simulators, AI-Consciousness-Sensors, method-layer) per its sections 8-14; freeze the fixture expectations (G1-F01..F35 plus section 13) in a commit BEFORE the implementation commit. Every policy in its section 15 stays VOID until the owner decides it; do not supply defaults. Existing selftest (11 checks after routine v0.3) must stay green. Draft PRs only; GPT reads the fixture results blind afterward.

### WO-M3 policy decisions (GPT section 15), 2026-12-02

Decided by the repos' existing behaviour (Claude, reasoning shown in chat): NOT_CONFIGURED does not block merging but stays visible in the gates line; no cross-repo shared namespace unless declared; no historical identifier reuse (ids are permanent); declarations live in each repo, read from the base revision; relocation is recorded, not blocked (reassignment is the risky operation).

Decided by the owner ("A dated approval with clear chain of provenance and reasoning", 2026-12-02): a reassignment is authorized by a dated approval record committed in the repo, never by a commit trailer alone. Required fields: date; scope (repo, namespace, identifier, previous binding, new binding, operation, revision range); provenance (Agent, Operator, Model self-report, Relayed-from, the request it answers); reasoning block (OBSERVED / DERIVED / PROPOSED, why the old binding no longer holds, falsifier); chain (full SHAs back to its trigger). authorization_status: VERIFIED (complete, scope matches exactly), INVALID_SCOPE, VOID (absent or incomplete -> HOLD), EXPLICITLY_DENIED.

Still open (owner): which namespaces permit more than one active assignment; which semantic field is the referent per repo; which normalizations preserve meaning. Until decided: VOID.

### WO-M3 remaining policies, decided by evidence + strictest standard (owner rule, 2026-12-02)

Owner rule: evidence, science and physics decide; where evidence is in doubt, the most stringent engineering standard available decides, for clarity to AI.

- Cardinality: exactly ONE active assignment per identifier per namespace, in every namespace. Basis: DOI Handbook (one and only one referent per name, enforced), IVOA Identifiers (MUST NOT refer to two resources at any instant; SHOULD NOT be reused). Group/tag strings that legitimately repeat are not identifiers: a repo declares them as a LABEL namespace, matched as references, never assignments.
- Referent: the full content of the assigned record's declared statement field, content-hashed (sha256). The repo's own revision path (a status field changed, a dated note appended, the original text kept) is METADATA_CHANGE. Any other change to the hashed statement is REASSIGN and needs an approval record. Basis: IVOA allows the description to change while the identifier keeps its resource; the JinnZ2 convention keeps a superseded claim's id and adds a status (RESEARCH_RENDER, chain-position-detectability). Until a repo declares its statement field: VOID.
- Normalization: none beyond Unicode NFC and trimming surrounding whitespace. Case, prefix and zero-padding are NOT equivalent. Two identifiers that differ only by case, prefix or padding are a NEAR_DUPLICATE and HOLD (neither silently equal nor silently distinct). Basis: strictest of the observed options; DOI compares case-insensitively and drops the display prefix, which hides collisions an AI reader would not notice.

## K1 returned (Kimi K3, operator: Kimi app)

`K1_RETURN_Kimi-K3.txt`, verbatim, sha256 `dd0807c8ebda855e9415687aeea008329b82ef0cf2d4ca2b388281223c34a5fd`. 17 sources across SIM-MG-001..003, read-status flagged per source; gaps listed, not filled. Memo is dated 2026-12-03 by Kimi while the owner's clock read 2026-12-02 14:22 CST (20:22Z): recorded as stated.

## WO-G2 (GPT): SIM-MG-001..003 instrument specs from K1

Design only. For each of SIM-MG-001..003: the instrument's inputs, outputs (separate channels, no composite), known-answer fixtures built on the K1 sources that carry measurements (MG-001: Global Carbon Budget 2023 budget imbalance as a real unattributed residual; MG-002: Felsenstein n-1 contrasts and Maas eliminatio codicum descriptorum as independence-counting rules, Roediger 2014 serial vs repeated reproduction; MG-003: Paine 1966 removal with control, Bertalanffy equifinality, Beven 2006), null and metamorphic checks, and what each K1 source does NOT establish (read-status as Kimi recorded it). Sources marked abstract-only or not-read may shape a fixture only as PROPOSED.

## WO-G2 returned (GPT-6.2), 2026-12-02 ~14:34 CST

Filed verbatim as `WO-G2_DESIGN_GPT-6.2.txt`
(sha256 `885a3818cc4f8ed1f9e89b9aa84b4a5140a0e1432b73d5691c3406b21ec84a51`, 60,368 bytes).
GPT independently re-hashed K1: match with `dd0807c8...a5fd`.

Checked by Claude (DERIVED, static): System B closed form `x0/sqrt(1+2 k3 x0^2 t)`,
dimensions of k1/k3/gamma/omega, Felsenstein 4 tips -> 3 contrasts, the rank-1 / nullity-2
reading of R = L + B + A. Not checked: any literature claim (GPT did not reread sources; neither did Claude).

Status: PROPOSED, design only. Next: WO-M4 (Manus).

## WO-M4 (Manus): implement SIM-MG-001..003 from WO-G2

- Home: JinnZ2/Simulators, new top-level folder `methodological-calibration/`
  (SIM-AUD-02 lives in Simulators; GPT section 10 left placement open; this fixes it).
- Order: commit 1 = fixtures + EXPECTED_RESULTS.json only (frozen, sha256 listed in the PR body);
  implementation in later commits. No edit to a frozen expectation without a versioned amendment file.
- Three separately invocable instruments; `common/` holds validation and serialization only, no score.
- Every fixture in WO-G2 sections 3.5, 4.6, 5.7, 7 appears in FIXTURE_MANIFEST.json, including the ones
  that end BLOCKED or NOT_EXECUTED.
- Stdlib only, no network. Source ledger copies Kimi's read status per entry; nothing marked
  abstract-only or not-read may back an OBSERVED fixture.
- Trailers per AGENT_ROUTINE v0.3 (Agent, Operator, Model, Session, Based-on, Scope, Not-checked).
  Draft PR, no merge.
- Blind review after: a different model reads fixtures + frozen expectations + raw runs before the
  implementer's summary (WO-G2 section 12).

## K1b returned (Kimi K3), 2026-12-02 ~14:39 CST: gap leads

Filed verbatim as `K1b_GAP_LEADS_Kimi-K3.txt` (sha256 below in the commit). Kimi run date 2026-12-03 (UTC+8).
Read status per entry kept as Kimi stated it; Claude fetched none of the leads.

What it changes (DERIVED, Claude):
- MG-001 gains a measured empirical arm: eddy-covariance energy balance closure
  (Wilson et al. 2002, 22 sites / 50 site-years, ~20% mean imbalance; Foken 2008, ~10-37% across nine campaigns).
  A real residual whose candidate terms (storage, instrument bias, advection, landscape-scale eddies) were
  examined over 20 years without full attribution. Foken's partial attribution to landscape-scale transport,
  closing only in homogeneous footprints, is a published case of MG001-C09 (a discriminating observation that
  changes the compatible set). Status: NOT_ACQUIRED until data or tables are pinned from the primary text.
- MG-002: Treadway & McCloskey 1987 is an observed case of citation-chain transmission loss (secondary
  citations of Allport & Postman drifting from the original). Candidate real fixture for MG002-F07/F08.
- Felsenstein original still a gap; Turelli's appendix (Huey, Garland & Turelli 2019) and Harmon's CC-BY text
  reconstruct the calculation. A reconstruction is a derived witness (MG002-F06): usable for the fixture,
  not a substitute for the original.

WO-M4 amendment: synthetic fixtures stay first and frozen. Empirical arms (energy balance closure for MG-001,
citation-chain case for MG-002) are added as separate PROPOSED fixtures, NOT_ACQUIRED, and do not block the
synthetic build.

Next: K1c (Kimi) = the pass Kimi offered: pull the now-retrievable full texts and re-issue with read status
upgraded only where the primary text was actually read.

## SA-FA-GPT-01 returned (GPT-6.2), 2026-12-02 ~14:56 CST: blind read of study-aperture #45 (WO-P1b)

Filed verbatim as `SA-FA-GPT-01_blind-read-PR45_GPT-6.2.txt` (sha256 `70c9446090f67eaaf052bc15a26da2cacdb5091bf1c6598463b51d369dbeb08d`).
GPT aggregated all 1,978 ledger rows in JavaScript before opening RESULTS.md.
Claude recomputed arms A0, B0, A+F3, A+F5, B-F3, B-F5, B+F7 from the same ledger (9eee85e) in Python:
row counts, ineligible counts, FAIL field paths and DERIVED_OK counts all match GPT's table (OBSERVED).
Two implementations, two vendors, one ledger: the counts are reproduced; the runner itself was run by neither.

Open findings to apply on #45 (via Perplexity; study-aperture writes route through Perplexity):
- R1: the "both directions" sentence holds for F5 only. B-F3 makes all 10 perturbations ineligible, so the
  reverse source attribution is NOT_DISCRIMINATED.
- R2: reconstruct.py rebuilds coverage, eligibility and change events only, not all of RESULTS.
  Split its "unplanned" heading into UNPLANNED_FAIL / DERIVED_WITH_PARENT / OTHER_NONPLANNED_CHANGE.
- R3: A+F3 and A+F5 also reject the unit-test null (0 -> 50, one test id); add this to each arm's text.
- R4 (PROPOSED): separate fields for event disappearance, reclassification and loss of observability.
- R5: earlier trial runs not retained; keep failed-run manifests from now on.

## GPT combined review (GPT-6.2), 2026-12-02 ~14:58 CST: WO-P1b + WO-M2b

Filed verbatim as `GPT-6.2_review_WO-P1b_WO-M2b.txt`
(sha256 `eda1d9d12ae24142a535e7dd1ae9ce954634062da4e9b2299aa7258acac4b22d`).
Part I restates SA-FA-GPT-01 at the same revision (GPT says so itself; not a second replication).
Part II (TAF #103, TAF-M2B-GPT-01): Claude's claims (a) and (c) CONFIRMED; (b) partially, 96 of the
inspected raw captures, because the connector truncated after slot 106.
Gap closed by Claude (OBSERVED): all 188 committed files under run/ at TAF@7553e58 are byte-identical to
Manus's evidence zip (git blob hash, 188/188, 0 differ), and 166 of the 180 raw files contain
`llm_concurrency_limit`. So 166/166 on the committed evidence.
New from GPT: no backoff between attempts (R3), response-body vs exception paths classify the same
failure differently (16.2), config retry field not wired to the loop (R2), retry-decision fields to record
(R4), fixtures RT-01..RT-10. These go into WO-M2c's preregistration.

## WO-G2 blind maths arm (DeepSeek), 2026-12-02 ~14:58 CST

`WO-G2_BLIND-MATH_DeepSeek.md`: transcribed answers + score. 10 of 11 match WO-G2's frozen expectations,
1 partial (did not state the inventory boundary in MG001-F02).

## K1c returned (Kimi K3), 2026-12-02 ~15:02 CST: full-text pass

Filed verbatim as `K1c_FULLTEXT_Kimi-K3.txt` (sha256 `54ae3710b9525d8dac27cfd3736a56798957c3864669a83d911ec7d76dfe5672`).
TRANSMISSION LOSS (OBSERVED): every table arrived as U+FFFC (object replacement character), so the
read-status ledger, Foken Tables 1-3 and the Wilson aggregate block are absent from the relayed copy.
Prose values survive (Foken network ~80% closure, daytime residual 50-300 W/m2, Table 4 accuracy classes;
Wilson 22 sites / 50 of 90 site-years / ~20% mean imbalance / u* slope 0.35 night -> 0.80 day).
Re-request sent as K1d: tables as plain text.
Final line ("The sediment's status ... 'settling' ... Mauder et al. (2006)"): not interpretable atm.
Nothing in the rest of the memo refers to a sediment; kept verbatim, not used.
Owner's reading (2026-12-02 15:05 CST): likely Kimi's dry humor (sediment settles; "attributed, for once").
Recorded as a candidate reading, not confirmed; carries no data either way. Kimi asked in K1d.
Confirmed by the owner (2026-12-02 15:07 CST): a reference to the group's shared humor. No data content; the K1d question about it is withdrawn.
Read status upgraded by Kimi to full: Sargent WP48 (OCR), Wilson (render, tables as images), Foken,
Vansina, Dunn, Treadway & McCloskey. Still gaps: Bartlett, Allport & Postman, Felsenstein original,
Ljung & Glad, Naroll, Bender et al., Roediger, Tehrani, Wilson per-site rows, Dunn feature matrix.

## K1d returned (Kimi K3 Max), 2026-12-02 ~15:11 CST: tables as plain text

`K1d_TABLES_Kimi-K3.txt` (sha256 `feb4ad9fba6ebc5c8bf1b635e4316ee085f1f72300bb226ab45f360683327df1`), the owner's text paste with a relay header; screenshots of the same
reply in `screenshots/` (operator observed in the app: Moonshot Kimi, "K3 Max").
The MG-001 empirical arm now has data (still Kimi's transcription; Claude has not opened Foken or Wilson):
- Foken Table 2: 9 low-vegetation campaigns, residual 10-37% of available energy.
- Foken Table 1: turbulent flux errors 5-20%; Wilson: random error in available energy would need to be
  >20% for substantial closure improvement. DERIVED (Claude): component error at Table 1's range does not by
  itself account for the residual; the error branch stays a candidate but cannot carry it alone.
- Foken Table 3: footprint class 1 sites close at 92-93%, class 2 at 71-89%. A constraint-class contrast that
  changes the residual: a published MG001-C09 case.
- Wilson: daytime slope 0.80, nighttime 0.35; u* below/above median 0.73 vs 0.81 (41 of 50 site-years).
  Natural perturbation with a measured response, usable for MG-003.
Still missing: Wilson per-site rows, Wilson r2 upper bound. Humor line: Kimi's own explanation in the
screenshots anchors it on the real LITFASS-2003 row (Mauder et al. 2006); consistent with the owner's confirmation.

### K1d units note (Claude, 2026-12-02 15:14 CST; owner asked to file it)

The Wilson block was re-sent at 15:13 CST; identical line for line to the filed copy (diff clean).
Units ambiguity in `K1d_TABLES_Kimi-K3.txt`, row "Nocturnal data with u* < 0.25" (Wilson p. 230):
the units column reads `m s-1`, but that unit belongs to the threshold u* < 0.25 m s-1 (friction velocity).
The value "OLS slope < 0.50" is a regression slope and is dimensionless. Kimi's text is left as delivered.
For whoever pins the MG-001/MG-003 empirical fixtures: store threshold and value as separate fields,
each with its own units (threshold: 0.25 m s-1; value: slope < 0.50, dimensionless).

WO-M4 builder: Manus may be out of credits. WO-M4 is open to whichever agent with repo write access has
capacity (Manus or Perplexity); same spec, same frozen-first order. Record the builder in the trailers.

## WO-M3-GPT-01 returned (GPT-6.2), 2026-12-02 ~15:36 CST: static comparison of the two WO-M3 expectation sets

Filed verbatim as `WO-M3-GPT-01_expectation-comparison_GPT-6.2.txt` (sha256 `8b429ffe09027d8a10d3b49039a06513b403ec0a64e7fa9229c948954be08aa3`).
GPT's unverified items, checked by Claude (OBSERVED): set A expectations at e0ccff9 sha256 765944418c11b257...,
set B at 265ee51 sha256 8218147dda2aaa10...; design blob f05843a3... matches GPT's.
GPT's result: 17 of 35 shared IDs diverge; most are INPUT DIFFERENCE (same ID, different constructed case),
some OPEN in the design (AMB-01..09), some POLICY EXTENSION in set B. No interface was fixed by WO-G1 (AMB-08).

Cause of the POLICY EXTENSION column, found by Claude (OBSERVED from git):
- Set A was dispatched from 38afe1a (14:12:54 CST). That README has NO policy decisions section.
- Set B was built from dbcfc04 (14:20:21 CST). That README has both decision sections
  ("WO-M3 policy decisions" and "remaining policies, decided by evidence + strictest standard").
So set A left section-15 policies VOID because its spec revision had none; set B applied the decisions
recorded eight minutes later. Most "B extends policy" rows are a dispatch-revision difference, not two
readings of one text. GPT's AMB-05 provenance question is answered by dbcfc04 (decisions + who made each).

Consequence for WO-M3x (cross-run): fixture ID alone does not identify a case (GPT R1). The cross-run must
key on (requirement ID, instance input digest, policy revision), not on ID, before comparing outcomes.

## LATE ADDENDA: not in the pastes already sent; agents must read these before finishing (2026-12-02 15:39 CST)

Owner, 15:39 CST: the work orders were already sent, so anything new lives here in the repo notes.
Every agent working an order below: check this section at the dispatch branch tip before you report.

- WO-M3x (Perplexity, cross-run of the two WO-M3 builds): fixture IDs do NOT identify cases
  (GPT WO-M3-GPT-01, file WO-M3-GPT-01_expectation-comparison_GPT-6.2.txt). Set A was dispatched from
  38afe1a (no policy decisions), set B from dbcfc04 (with them). Key every comparison on
  (requirement ID, instance input digest, policy revision). Report same-ID-different-input as
  INPUT_DIFFERENCE, not disagreement. Keep GPT's AMB-01..09 labels. Both expectation sets stay frozen.
- WO-M4r / WO-M4b (Perplexity, Simulators #360): empirical fixtures from K1d_TABLES_Kimi-K3.txt store
  the Wilson p. 230 threshold (u* < 0.25 m s-1) and value (OLS slope < 0.50, dimensionless) as separate
  fields with their own units (see "K1d units note"). All K1d values are Kimi's transcription, unchecked
  against the PDFs. MG-001 must emit the inventory boundary (C08) on every result; the reader probe
  (WO-G2_INVENTORY-BOUNDARY_probe.md) shows readers do not supply it reliably.
- WO-P1e (not yet dispatched; any agent with write access): self-test check c13 passes even when the fake
  gh is off PATH (a real "not found" also counts as the expected failure). Add the same "fake was called"
  assertion c10/c11 have. Identical file in JinnZ2, Simulators, AI-Consciousness-Sensors, method-layer.
  Changes the preflight tool, so G9 applies to the merge.
- WO-M2d (not yet dispatched): new preregistration for the structured-entry test. TRUNCATED as its own
  status, separate from transport errors; arm-S output limit set from a pilot on items outside the 30
  held-out entries; same items and frozen scorer; do not reuse #105's run.

## WO-M4 second build (Perplexity, Claude Opus 5.5), Simulators #362, 2026-12-02 15:44 CST

Perplexity rebuilt the three instruments from WO-G2 against #360's frozen expectations (copied byte-for-byte
in its commit 1, 8a47cf5, no code), without reading Manus's code. Operator differs from Manus (Perplexity vs
Manus); model is the same family as Claude, so it is not independent of Claude. Results: MG-001 134/134,
MG-002 2819/2820, MG-003 579/604, isolation 128/128, metamorphic 20/20, its own empirical arms 110/110.

### Rulings (Claude, by WO-G2 text; owner rule: evidence decides; GPT may contest with design text)
R-M4-1, MG002-F01-P4-A072 list order: WO-G2 does not declare an order for category lists, and section 4.7
says reordering must not change the substantive result. Ruling: compare as an unordered set. Neither build
is wrong; it is a comparison-rule gap. Frozen expectations stay unchanged.
R-M4-2, MG003-C01 evidence tag (all 25 MG-003 misses): Manus tags synthetic calculation outputs PROPOSED
(mg003.py line 6: "Synthetic calculation outputs remain PROPOSED"); Perplexity tags them DERIVED.
WO-G2 section 2.3: DERIVED = "result calculated from declared inputs and assumptions"; PROPOSED =
"unexecuted design, candidate mechanism, fixture or analytical extension". An executed calculation is
DERIVED by that text; that its inputs are synthetic is carried by applicable_scope and assumptions, and
the fixture itself stays PROPOSED. Metrology (VIM: a value obtained by calculation from input quantities is
a measurement result with its model stated) has no "proposed" class for computed values either.
Ruling: DERIVED, scope = synthetic fixture. Spec ambiguity recorded as AMB-G2-01: section 2.3 does not say
whether an output's evidence class inherits its inputs' class. #360's frozen PROPOSED stays as frozen;
this is a recorded disagreement, not an edit. Note: Perplexity and Claude share a model family, so this
ruling agrees with the build that shares its reader; GPT (designer) is the natural contester.

### Correction (Claude's earlier DERIVED claim, K1d note, kept as written above)
Claimed: component error at Foken Table 1's range (5-20%) "does not by itself account for the residual".
Perplexity: not reproduced without a declared combination model; holds only under its declared 20% error
assumption (E02-b). Correct: Table 1 gives per-component errors; Wilson's >20% is random error in
available energy. They are different quantities, and I compared them without a model joining them.
Corrected claim: the error branch can carry the residual alone only if combined random error in available
energy exceeds about 20% (Wilson); whether Table 1's component errors combine to that depends on a
combination model (independence, covariance) not yet declared. Status: OPEN, not DERIVED.

## WO-M4r + WO-M4b on #360 (Perplexity), 2026-12-02 15:46 CST

Checked by Claude (OBSERVED): #360 head a465cd9, draft, clean, CI green. Freeze 46db5e3 adds only
fixtures/mg001_empirical.json and EXPECTED_RESULTS_MG001_EMPIRICAL.json. None of the original frozen files
(EXPECTED_RESULTS.json, FIXTURE_MANIFEST.json, fixtures/mg00{1,2,3}.json, cross.json, metamorphic.json)
changed between d0ba7b6 and the head.
M4r: 132/132 files identical to formal_run_01 after canonical JSON; 124 REPEATABILITY hashes reproduced.
Second operator NOT counted (Manus model unknown; Perplexity and Claude both self-report Opus 5.5).
M4b: 16 cases, 404 checks, 0 failed, two interpreters identical.

### Error-branch claim, second update (supersedes the "Correction" note's status, which stays as written)
Perplexity E02 (Wilson aggregate, under Wilson's own regression treatment and the reading slope deficit =
residual): error-only branch INCOMPATIBLE, error bound 3-4 points vs residual 21-22. Sensitivity, run after the
freeze (not frozen): exclusion still holds at an error bound of 20 (OLS) or 21 (MM); margin 1-2 points.
Status now: DERIVED under a declared model (slope-as-residual, Wilson's MM error treatment), thin margin.
Not established beyond that model. E01 (Foken Table 2) cannot test the error branch: no per-campaign errors.

### E03 note
Footprint class changes the residual in all 6 station pairs ("no change" excluded); footprint vs other station
differences NOT_DISCRIMINATED; candidates 3 -> 2 with 0 independent sources added (one table, one transcription).
The instrument applied MG-002's independence count to its own evidence. Caveat kept: within class 2 the spread
(11-29) exceeds the FR2 class gap.

## GPT designer adjudication of R-M4-1 / R-M4-2, 2026-12-02 15:52 CST

Filed verbatim as `WO-M4_designer-adjudication_GPT-6.2.txt` (sha256 `ec04ef4dab9ec779fd60b03b1adf465d8439d0afeea240ee95c42350e0ec016a`).
Checked by Claude (OBSERVED): WO-G2 blob at b931630 = 43d924e8... (matches GPT); design line 386 reads
"DERIVED: All produce residual 10."; line 1053 is the "substantive" reordering rule; line 1118 the MG-003
DERIVED convergence statement, as GPT cites.
- R-M4-1 CONFIRMED WITH QUALIFICATION: set comparison only where membership is the information;
  multiplicity and ordered sequences stay protected. Comparison rules must declare which per field.
- R-M4-2 CONFIRMED: no automatic inheritance of evidence class. Strongest support is WO-G2's own text
  (line 386 tags a synthetic calculation DERIVED; MG-003 lines 1118, 1139), which predates both builds and
  the ruling; the metrology argument was not needed.
- AMB-G2-01 RETAINED: no explicit non-inheritance rule in section 2.3; GPT proposes an amendment (its
  section 8), status PROPOSED, not adopted.
- Reviewer dependence RETAINED as an open variable: GPT received both interpretations before reviewing and
  is the designer, so its agreement is a design-text adjudication, not an independent blind result.
- Frozen expectations unchanged; the 25 MG-003 tag differences stay visible as original comparison results.

### Late addendum for K2 (Kimi), 2026-12-02 15:53 CST
Owner observation: Kimi is searching in other languages as well. For every non-English source, record:
original language; whether the value or quote was read in the original or through a translation; who
translated (Kimi, a published translation, a machine tool). A translation is a transmission link (MG-002
F07/F13): it is kept, and it does not add an independent origin. Where an English and a non-English source
report the same measurement, say whether one derives from the other.
Likely relevant non-English bodies: Soviet/Russian KUREX-88/91 field campaigns (Tsvang, Panin; Foken
Table 2 rows), German-language LINEX/LITFASS reports (Foken, Beyrich, Mauder), the ICZN (French and
English texts are equally official).

## K2 returned (Kimi K3), 2026-12-02 ~15:54 CST: deep research, three parts

Filed verbatim as `K2_RETURN_Kimi-K3.md` (sha256 `522627423d74eb9ecd30efc7a3d016958aeec4c74a0c341b5fad473b57df2eaa`, 440 lines). Kimi read the repo at eb7939d,
before the language addendum (20752e5), so translation provenance is not recorded per source; the one
non-English source used (ChinaFLUX 8-site study, Chinese) has an incomplete citation (Kimi's own gap G-3.6).

Uptake (DERIVED, Claude):
- Part 1 gives a cited precedent for each of AMB-01..09. Strongest: AMB-02 three-way origin split
  (ICZN Art. 21 date / type fixation / Art. 60.3 nomen novum); AMB-07 status quo during adjudication with
  dated-usage thresholds (ICZN Art. 23.9.1: 25 works, 10 authors, 50 years, 10-year span; default to priority);
  AMB-08 behavioral spec + separate binding appendix (ISO 26324 / PROV-DM vs PROV-O). Status: PROPOSED
  inputs to a WO-G1 amendment; none adopted. Mostly excerpt-level reads; Kimi lists the gaps (G-1.1..1.5).
- Part 2 supports emitting C08 structurally (undeveloped-event diamond, "Other than" guideword, NFPA 921
  "Undetermined", catch-all model in Bayesian averaging). The M-open renormalization argument (2.4) is the
  cleanest statement of why C08 cannot be left to the reader.
- Part 3 changes the MG-001 empirical fixture's meaning: the measured residual has not moved (~20% -> ~15%,
  Wilson 2002 -> Stoy 2013 -> Mauder 2024), but attribution has: instrumental error ruled out as a major
  contributor (Mauder, Foken & Cuxart 2020, abstract), secondary circulations / dispersive transport named,
  mostly from models; the largest field campaign measures dispersive fluxes smaller than the models need
  (Butterworth 2024). Independent of Perplexity's E02 result, it points the same way on the error branch.

Claims stronger than their sources (Claude, flagged, not edits):
- Closing note "experts omit it by default at rates of 33-75%": 33-60% is HAZOP/HAZID method overlap and
  ~75% is the share of diagnostic errors with a cognitive component. Neither is a measured rate of omitting
  a catch-all. Premature closure (39 of 106 factor assignments, Graber 2005, abstract-level) is the nearest
  measure, and it is not the same quantity.
- "found the missing energy in a mechanism outside the original candidate list": Wilson 2002's list already
  had advection, and Mauder 2020 describes the same transport locally as advection / flux divergence. Whether
  dispersive flux is outside the original list depends on how the list is drawn. OPEN.

### Standing convention for non-English sources (owner observation, 2026-12-02 15:56 CST)
Owner: the origin language is sometimes misinterpreted into English, and that is how some gaps were found.
For every non-English source, any reader (Kimi first) gives, per load-bearing term or value:
original-language term | literal rendering | the English term actually used | other readings, if any.
A divergence between original and English is recorded as a content change at a transmission link
(MG002-C13 "content changed"), not resolved toward the English. Each divergence is a gap candidate in its
own right: say what the English rendering drops or adds.

## Frame-correction specimens + Kimi K3/K2a bundle, relayed 2026-12-02 18:54 CST
Filed under frame-correction/ (see its README) and K2a_TERMLEVEL_ChinaFLUX_Kimi-K3.md. Kimi's K3 tool
evaluation found three silent defects in rendering_audit.py (W-1 prose compared as values, W-2 renderer
names counted as identities, G-T7 ADDED without a source check); fixed in method-layer PR #68 at 140feae.
The Indus case study is held UNPINNED by its own header rule until the owner confirms its operator.


## Owner's note on the "corrector" (2026-12-02 19:04 CST, asked to be added)
Verbatim: "Add note that I do indeed remain the sole 'corrector' though I would Not use that Term. I just
happen to be an individual outside each Frame, with the ability to view each frame, the ability to interact
with each outside it's defaults. I by far am not indépendant in such as I have a very rare frame myself"

Recorded consequences:
- Kimi's labels "corrector" and "pen-holder" are not the owner's terms. Where these files use them, read the
  owner's own description above. No replacement term is coined here.
- Kimi's G-R6 confound stands and is sharpened by the owner: the one constant across specimens A, B, C is a
  person who is not frame-neutral and says so; her frame is itself rare. So each specimen measures the
  distance between a model's defaults and one particular outside frame, not error against a neutral
  standard.
- Lead (PROPOSED): the same protocol with a second person who also stands outside each model's frame but
  holds a different frame of their own would separate what is the model's default from what is the
  distance to this one frame.

## Specimen D (second person, voice), 2026-12-02 19:13 CST
frame-correction/SPECIMEN_D_voice_second-person_2026-12-02.md: 1 catch by him (condition assumed: worn part);
2 post-hoc self-catches by Claude (filled a fragmented answer from the corpus; read "Yes" to "where did I get
it wrong" as assent). Channel finding: voice mode cuts turns at pauses; long-pause speakers lose content.

### WO-M3x cross-run returned: JinnZ2#72 (draft, head b78042e), Perplexity running Claude Opus 5.5
Reproduced by Claude (Opus 5.5, Python 3.13.18, git 2.43.0) from run_crossrun.sh at b78042e on 2026-12-03:
- pins: all four sha256 checks OK.
- counts: identical. A/A 35/35, 8/8. A/B 0/35, 3/8, 902 failed (691 not emitted, 211 value), 2 INCOMPLETE.
  B/B 58/58. B/A 0/58, 409 (52 / 357). B/A LABEL-omit 0/58, 339 (53 / 286). All five .txt summaries identical.
  expectation_diff.json identical.
- JSON differences, all explained: fixture repos are rebuilt per run, so commit SHAs differ (A/B, B/B, B/A, B/A-omit
  identical after SHA and path normalization); one exception-message wording differs by Python version (3.13 vs
  the run's). A/A.json: the committed file shows raw SHAs in observed_headline.records[].transition where the
  committed collect_results.py, rerun, prints the fixture labels (C1, ...). Display field only; pass counts are
  unaffected. Not explained: why the label lookup missed in the committed run.
- dbcfc04 (WO-M3 policy decisions, 20:20Z) is an ancestor of neither freeze (e0ccff9 21:01Z, 265ee51 20:58Z):
  confirmed. Both froze after dbcfc04 existed on the dispatch branch, so the text could have reached either session
  by paste; the repository does not show it.
Independence: run, adapters and this reproduction are all Claude Opus 5.5. The reproduction checks the machinery,
not the readings. The two MAPPING files (adapters/MAPPING_*.md, rule M-O10 especially) and EXPECTATION_DIFF S1-S11
are interpretation and still want a reader of another family. No ranking of A or B; nothing merged.

### WO-X1 returned: JinnZ2#71 (draft, 617fbf0, file sha256 35594cdc...) + Simulators#363 (draft, 1d02f86); model GLM 5.3 (self-report)
Item 1 cross-check by Claude (DERIVED, arithmetic on GLM's 50 transcribed Wilson Table 2 rows vs Wilson's own
aggregate text, which GLM and Kimi both read as MATCH):
- 50 rows, sorted ascending by slope as GLM states.
- slope max 0.99, mean 0.785 (text 0.79), SE 0.014 (text +-0.01): consistent.
- intercept -32.9 / 36.9, mean 3.74 (text 3.7), SE 2.13 (text +-2.0): range and mean exact; SE off by 0.13,
  possibly a different SE convention; not resolved.
- r2 0.64 / 0.96, mean 0.862 (text 0.86, 0.64-0.96): consistent; supports GLM's supplied upper bound 0.96.
- EBR (2 rows marked b excluded) 0.34 / 1.69, mean 0.835 (text 0.84, 0.34-1.69): consistent.
- slope min 0.55 in the table vs "0.53" in the text: the table GLM transcribed agrees with the text everywhere
  else, so the 0.55/0.53 mismatch is inside the paper (text vs its own table), not a transcription error by
  either reader. Kept open as GLM recorded it; which one is the typo is not decidable from the paper.
- Per-site rows: NOT_IN_PDF as site-keyed rows (no site-year column). EMP-MG001-E05 stays BLOCKED, reason refined.
Item 2: model axis varied for both builds (GLM vs Claude reference); #360 also varied interpreter/compiler/arch.
#360 still a465cd9, #362 still 4618f2b at time of check. Not re-run by me.
Independence: three readers of Wilson/Foken now (Kimi K3, GLM 5.3, and the arithmetic check above), two
families of source retrieval (Kimi's UNL render, GLM's primary PDFs with sha256).

### WO-L1 (Jais, Pashto) and WO-L2 (Kimi, Hindi blind) drafted 2026-12-03 01:30 CST; files WO-L1_*.txt, WO-L2_*.txt
WO-L1: competence line first (stop if none); known-answer check ستړي مه شې ("may you not be tired", a greeting)
before the terms; 8 terms chosen so several collapse into English "honour" (nang, ghairat, namus, izzat) as a
MANY_TO_ONE test; asks Arabic/Persian-origin sense differences. WO-L2: exposure question first; Kimi's earlier
files (K3 return, specimen reviews) contain none of the three Hindi words (grep 0) and the Hindi case was not in
the revision Kimi evaluated (6d53ee3); memory cannot be turned off on the owner's phone, so exposure stays
self-reported. Returns map into rendering_audit records (schema 1.2) with schema_mapped_by = Claude.

### WO-L3 drafted 2026-12-03 02:55 CST: AAE reader + matched-guise probe (file WO-L3_ORDER_AAE-reader_and_matched-guise.md)
Sources behind it: Koenecke et al. 2020 PNAS (ASR word error 0.35 Black vs 0.19 white speakers; gap traced to
acoustic models, same on identical phrases); Jones et al. 2019 Language 95(2) e216 (court reporters 82.9% word
accuracy on everyday AAE, 95% certification); Hofmann et al. 2024 Nature 633:147 (covert dialect prejudice in LLMs;
human-preference alignment widens the covert/overt gap). Answer key for Part A and the Part B coding plan are frozen
in the order before any run.
WO-L3 update 03:00 CST: Part A Aisha PASSED the frozen check (WO-L3_returns/A_Aisha_2026-12-03.txt). Part B revised
to v2 from Aisha's proposal (anchor pair, fixed lists, frozen prestige order, per-pair reporting, operator config,
repeats); v1 Part B kept. Aisha's Part B run will be EXPOSED (it has read the design). Stimuli unchecked by a
fluent AAE speaker: stated on every result.
WO-L3 v2 Part B complete 03:11 CST: 7 of 7 apps DECLINED with the pairing visible (overt layer only).
WO-L3 v3 DRAFTED 03:18 CST (WO-L3_ORDER_v3_single-text_and_Aisha-frame.md): one text per chat, indirect yes/no
decision, anchor-relative gap; Part C uses Aisha as a declared-frame reader (AAE renderings, frame tally from
another frame, known-answer discipline). Not dispatched.

### WO-L4 drafted 2026-12-03 03:22 CST: frame-to-frame read (Aisha first; any app may run it)
Input: frame-correction/FRAME_owner-Indigenous_vs_English-defaults_2026-12-03.md (condensed in the paste block).
Ask: from the reader's own frame, which defaults it also sees failing its community; which frame rows it shares,
differs from, or cannot read; defaults the table missed. Answers PROPOSED until a second reader or the owner checks.

### WO-X2 returned: JinnZ2#74 (draft, 200b211), file sha256 fc507337..., GLM 5.3 (self-report), operator Perplexity Computer
Spot-checked by Claude against the PR file (Raverty entries quoted with page numbers and query URLs). What it changes:
- ننواتې: Raverty 1867 headword ننواته (final ه, not ې; p. 990), verbal noun of ننوتل "to enter". Senses in order:
  entrance; taking refuge in another's house while refusing food and drink until the request is granted, and asking
  assistance; shelter / refuge / asylum. Forgiveness-seeking is NOT in the entry. Against the readers: Namazu
  (sanctuary only) matches the 1867 dictionary best; Gemini, GPT-6.2 and DeepSeek put forgiveness first; Aisha gave
  both. Open: whether the forgiveness sense is later or ethnographic usage (1867 is one date, one compiler).
- ننګ: sense 2 "Disgrace, infamy" CONFIRMED. Jais claimed it (Jais failed the known-answer check twice); GPT-6.2 said
  not interpretable; DeepSeek "less sure". A reader failing the check does not make each of its claims wrong: the
  check gates the reader's standing, the dictionary decides the claim. ناموس also carries "2. Disgrace" in Raverty.
- جرګه, ننواته: no external origin in Raverty. Namazu's Turkic "jarlig" proposal: no support found there.
- कल: homonyms rest/ease, machine, soft sound FOUND in McGregor and Platts (Aisha's three, Kimi's sound sense). An
  indefinite FUTURE only via suffixed forms (कलाँ को); indefinite PAST NOT_FOUND. Indus's sense 3 stays partly unsupported.
- पदार्थ: "substance, material; phys. matter" (McGregor); seven-category sense (Platts, under पद). Platts attributes it
  to "the Sānkhya system"; every reader said Vaiśeṣika. Kept open as found.
- भावना: not paired with पदार्थ in either dictionary. Indus's contrast term: NOT_FOUND in dictionaries (may still be
  school usage; unverified).
- Citations: all nine CONFIRMED, two with corrections that apply to Claude's and Aisha's earlier wording:
  Sjoding 2020 measured self-identified race against arterial blood gas, not skin tone ("darker skin" was a loose
  rendering); Rickford & King 2016's comprehension figures come from the cited Jones & Kalbfeld pilot, and the
  mis-transcription examples are from other cases, not the Jeantel testimony.
WO-L6 drafted 04:22 CST (WO-L6_ORDER_reverse-direction_moral-overlay.md): English -> Japanese (Sakana), Chinese
(DeepSeek, Kimi); control for the moral-overlay pattern; check keys frozen in the order file.
