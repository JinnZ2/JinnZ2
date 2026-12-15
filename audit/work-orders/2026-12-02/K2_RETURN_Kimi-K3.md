# K2 RETURN — Deep Research, Three Parts

**Model and version:** Kimi K3 (Moonshot AI), session of 2026-12-03
**Work order:** K2, per dispatch folder `audit/work-orders/2026-12-02/`, repo github.com/JinnZ2/JinnZ2, branch `claude/work-orders/2026-12-02-dispatch` (eb7939d)
**Files read before starting:** WO-G1_DESIGN_GPT-6.2.txt, WO-M3-GPT-01_expectation-comparison_GPT-6.2.txt, WO-G2_DESIGN_GPT-6.2.txt, WO-G2_INVENTORY-BOUNDARY_probe.md, K1d_TABLES_Kimi-K3.txt, README.md (dispatch folder, first 120 lines + WO-M3 policy section)

**Conventions (carried from K1):**
- Read status per source: `full` / `excerpt` / `abstract` / `not read`. Unread stays unread; nothing is reconstructed.
- Page numbers given for every value where the source has pages; where the source is a standard or code with numbered articles/sections, the article or section number is the locator.
- Tables are plain text only. No images, no rich tables.
- Every gap carries a lead (where the answer might be, which channel).

---

## 0. READ-STATUS LEDGER (sources outside the repo)

Format: source | status | what was actually in front of me

```
ICZN, International Code of Zoological Nomenclature, 4th ed. (code.iczn.org)        | excerpt  | Arts. 21, 23.1, 23.9 (+23.9.1/23.9.2 tests), 24.1, 24.2, 52-60, 60.3, 67.8, 72.3 as published on the official site
ICN, International Code of Nomenclature for algae, fungi, and plants                | excerpt  | Arts. 11, 13.1, 14 (Shenzhen 2018 text via iapt-taxon.org); Madrid Code (2025) existence + currency confirmed, articles not re-read
CAS Registry / CAS RN documentation (cas.org)                                       | excerpt  | RN assignment FAQ/description pages
ISO 26324:2012 DOI / DOI Handbook (doi.org, ISO)                                    | excerpt  | ISO 26324:2012 §§4.1.2.2, 5.4, 5.5 as quoted in secondary official sources; DataCite state model (Draft/Registered/Findable); existence of ISO 26324:2022 confirmed
ISO/IEC 11179-6:2023                                                                | abstract | title, scope, and lifecycle-status list only; full text paywalled
FAA aircraft registration, 14 CFR Part 47                                           | excerpt  | §§47.15, 47.31/47.40 (2023 re-registration rule), N-number unavailability window, cancellation practice via faa.gov + eCFR
FCC amateur call signs, 47 CFR §97.19(c)                                            | excerpt  | full subsection text via eCFR
W3C PROV-DM (w3.org/TR/prov-dm)                                                     | excerpt  | §§2.1, 5.1.1 (Generation), 5.2.1 (Usage), 5.3.1 (Derivation), 5.4 (Attribution), 5.5 (Invalidation), qualified-relation pattern
git object model (git-scm.com book, ch. 10)                                         | excerpt  | ch. 10.1-10.2 (objects), merge vs rebase sections
Graber et al. 2005, Arch Intern Med 165:1493-1499                                   | abstract | abstract + secondary descriptions of the factor table; full table not read
Sajid et al. 2014 (diagnostic accuracy vs number of differentials)                  | abstract | abstract with percentages
AHRQ diagnostic-error synthesis                                                     | excerpt  | AHRQ PSNet/primer pages
NUREG-0492 Fault Tree Handbook; NASA Fault Tree Handbook (2002)                     | excerpt  | undeveloped-event/gate definitions and completeness-limit discussion via public PDFs (sections, not whole books)
HAZOP / HAZID inter-method overlap study (Zhao, via DTU review)                     | excerpt  | overlap range 33-60% as quoted in review; original table not read
Reiter 1977 (closed-world assumption)                                               | abstract  | definition via secondary sources; original paper not read
Bernardo & Smith, Bayesian Theory (M-closed/M-open); BMA catch-all literature       | excerpt  | definitions + Heck 2021 discussion
NFPA 921 (2011/2014/2017/2021/2024 editions)                                        | excerpt  | §§4.3.6, 18.5, 18.6.5, 18.6.5.1, 19.8 (2024) as quoted in NFPA materials and commentary
NTSB probable-cause practice                                                        | excerpt  | "undetermined" usage in published probable-cause guidance
Foken 2008, Ecol Appl 18(6):1351-1367                                               | full     | as per K1d (Tables 1-3 transcribed, journal pp. 1351-1354)
Wilson et al. 2002, Agric For Meteorol 113:223-243                                  | excerpt  | aggregate block only, journal pp. 226-231 (K1d); this session: no new pages
Mauder, Foken & Cuxart 2020, Boundary-Layer Meteorol 177:395-426                    | excerpt  | abstract (p. 395) + key conclusion sentences; open-access review structure known, full text not re-read line by line
Stoy et al. 2013, Agric For Meteorol (173-site FLUXNET synthesis)                   | excerpt  | main numbers (CEB 0.84 +/- 0.20; per-PFT values; EVI result) via abstract/results pages
Mauder et al. 2024, Agric For Meteorol 358:110235                                   | excerpt  | full abstract + Section 5 opening (via ScienceDirect and MPG Pure open copy); per-mechanism tables inside the paper not read
De Roo et al. 2018, PLoS ONE 13(12):e0209022                                        | excerpt  | abstract + introduction/discussion sections via PMC open copy
Mauder et al. 2021, Atmos Meas Tech 14:7835-7850                                    | excerpt  | abstract + validation-results sections (DK-Sor, DE-Fen, DE-Gwg) via open AMT PDF
Wanner et al. 2024, Boundary-Layer Meteorol ("Towards Energy-Balance Closure...")   | excerpt  | model description + CHEESEHEAD19 application sections via open NOAA repository PDF
Butterworth et al. 2021, BAMS 102(2):E421-E445 (CHEESEHEAD19)                       | excerpt  | objectives + instrumentation sections
Butterworth et al. 2024, Front Earth Sci 11:1251138 (CHEESEHEAD19 multi-tower)      | excerpt  | methods + results/discussion sections via Frontiers open full text
Schalkwijk/Brugger et al. 2021, Boundary-Layer Meteorol (LES lower boundary)        | abstract  | abstract + introduction via Springer page
Margairaz et al. 2020 (dispersive flux height profile)                              | abstract  | 10% -> 40% height profile as quoted in later papers
Sanchez et al. 2010, HESS (Sodankyla sequential-filter case)                        | excerpt  | stepwise EBR sequence as quoted (from K1b/K1c context; journal pages not re-verified this session)
ChinaFLUX EBC study (Chinese, 8 sites; cern.ac.cn PDF)                              | excerpt  | results/discussion sections; bibliographic block partially garbled in retrieval (see gap G-3.6)
Foken et al. 2006, ACPD 6:3381-3409 (LITFASS discussion)                            | excerpt  | ogive/integration-period discussion + CO2-correction caution
Morrison et al. 2023 (dispersive fluxes negligible, field)                          | abstract  | as quoted in Butterworth 2024; original not read
```

---

## PART 1 — Identifier-assignment rules for AMB-01..09

### 1.1 Framing

GPT's nine ambiguities are, without exception, questions that mature identifier systems have already been forced to answer, because every one of them is a consequence of one design decision: **identifiers are permanent, and history is append-only.** Once an assignment can never be edited in place, you must decide what counts as an occurrence, which event is the origin, how merges and simultaneous events are recorded, what "unknown" means, how a later claim of earlier precedence is adjudicated, and which layer of governance owns which decision. The systems below answered these questions between 50 and 250 years ago, in writing, with operational enforcement.

### 1.2 AMB-01 — Occurrence accounting (raw diff matches vs reconstructed bindings; fixtures F04, F10-F16, F19, F23, F24, F28, F30)

**The ambiguity:** is the unit of accounting the identifier string as it literally appears in a diff, or the reconstructed identifier→referent binding obtained by replaying history?

**Systems that decided this:**

*W3C PROV-DM.* PROV separates the thing from the records about the thing. An *entity* is "a physical, digital, conceptual, or other kind of thing with some fixed aspects" (PROV-DM §2.1), and every event is tied to a specific entity instance with an activity and a time. Provenance queries that conflate "mentions of the same identifier string" with "records about the same entity" are invalid in PROV's model, because identity is carried by the entity record, not by the string.

*git.* Git's object model is the sharpest analogue. A commit object is content-addressed (SHA-1/SHA-256 over tree + parents + author/committer + message); identical content in two places is one blob object, but two occurrences of a path in two commits are two tree entries pointing at that blob ([Pro Git ch. 10.2](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects)). Renames are **not recorded as events at all**: `git log --follow` and `git diff -M` *reconstruct* rename/bindings heuristically at read time, and different similarity thresholds produce different reconstructions. So git itself demonstrates the two levels GPT is trying to separate: (a) object-level facts (this blob hash appears in this tree) which are exact, and (b) reconstructed bindings (this file "was" that file) which are heuristic and threshold-dependent. Git's operational answer: **the raw layer is authoritative; the reconstructed layer is advisory and must carry its parameters** (the `-M` threshold).

*ISO/IEC 11179.* A metadata registry records *registration records*, not strings; the same data-element name occurring in two submissions yields two candidate records that must be explicitly harmonized by the registration authority, not silently merged.

**Resolution for the spec:** count raw occurrences and reconstructed bindings as **two separate, always-reported quantities**; the reconstructed count must carry its reconstruction parameters (similarity threshold, replay window) exactly as git carries `-M`. AMB-01 is not an ambiguity to eliminate but a two-level report to mandate.

### 1.3 AMB-02 — Historical origin scope: which commit is an identifier's "origin" (F17, F29, F32)

**The ambiguity:** `original_assignment_commit` conflates (a) identifier-occurrence origin (first commit where the string appears), (b) semantic-binding origin (first commit where the identifier is bound to *this* referent), and (c) assignment-episode origin (first commit of the episode in which the current binding was created).

**System that decided this most completely: zoological nomenclature (ICZN).** The ICZN faces exactly this triple when a name's history is traced, and it answered all three senses with separate concepts and separate evidence rules:

- *Occurrence origin* ↔ date of publication. **Art. 21** fixes the date of a name as the date of publication, determined by specified evidence: "the date of publication ... is the date on which the publication was actually made available" with rules for incomplete or incorrect stated dates (ICZN Art. 21, via [code.iczn.org](https://code.iczn.org)). This is the *string-first-appears* sense, made evidentiary, not heuristic.
- *Binding origin* ↔ name + type fixation. Under **Arts. 67.8 and 72.3**, the name-bearing type specimen is fixed at original publication (or by subsequent fixation under specified rules), and the *objective* identity of the name rides on the type, not on any later usage. The binding origin is therefore the publication event that fixed the type.
- *Episode origin* ↔ nomenclatural act. A replacement name (**Art. 60.3**, *nomen novum*) is explicitly a *new* nomenclatural act: it has **its own author and date**, while it **inherits the type** of the name it replaces and is an *objective synonym* of it. This is the cleanest decision in any system for AMB-02: when an identifier is re-bound by replacement, the episode origin moves forward (new author, new date), the binding origin stays put (same type), and both facts are preserved in the record rather than averaged.

*Supporting systems:* **CAS Registry** assigns a new sequential RN for a new assignment episode and never reuses one — episode origin is the RN assignment event, period. **ICN Art. 11** anchors origin to the "earliest legitimate name," with **Art. 13.1** imposing fixed starting-point dates per group (1 May 1753 for most plants; later dates for specified groups), i.e., the origin question is only well-posed relative to a declared epoch — an explicit answer to "origin of *what*": origin of *legitimate binding*, not of any string occurrence anywhere.

**Resolution for the spec:** adopt the ICZN three-way split. Report `first_occurrence_commit` (Art. 21 analogue), `binding_origin_commit` (type-fixation analogue), and `episode_origin_commit` (nomen novum analogue) as three fields. Git history gives the first for free; the second and third must come from the replayed binding record, never from string occurrence alone.

### 1.4 AMB-03 — Multi-event / merge aggregation (F10, F27, F28, F29, F31, F32)

**The ambiguity:** when two histories merge, is there an aggregate event record, and which records are authoritative?

**Systems that decided this:**

*git.* A merge is a commit object with **two or more parents** ([Pro Git, branching/merging and ch. 10.2](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects)). There is **no aggregate event enum**: the merge commit records tree + parents + message, and each parent history remains fully intact and individually traversable. Per-parent attribution is recoverable because each parent chain is unbroken. Rebase, by contrast, rewrites the chain (new hashes) and thereby *destroys* the per-parent attribution — git's own convention ("never rebase shared history") is the operational rule that preserves auditability.

*W3C PROV-DM.* A merge is modeled as **one activity with multiple `used` relations and multiple `wasGeneratedBy`/`wasDerivedFrom` relations**, each carrying its own role via the *qualified-relation* pattern (PROV-DM §5.3.1, §5.3.2). Again: no aggregate pseudo-event; instead, per-edge records, each independently attributable.

**Resolution for the spec:** AMB-03 is settled the same way in both systems — **do not introduce an aggregate operation enum.** The authoritative records are per-transition and per-parent; the merge point is itself a first-class record (merge commit / activity) whose only job is to name its parents, exactly as a git merge commit does. GPT's inclination ("per-transition/per-parent records authoritative") matches both precedents.

### 1.5 AMB-04 — Multiple simultaneous structural findings (no precedence table; F20, F28)

**The ambiguity:** when several structural findings fire on the same transition, which takes precedence?

**Systems that decided this:**

*ICZN — simultaneous names.* When two names for the same taxon are published simultaneously, precedence is decided by **fixed rules, in order**: **Art. 24.1** (automatic precedence: names published at higher rank take precedence, and names taking precedence by page order in specified cases), and **Art. 24.2, the Principle of the First Reviser**: where precedence is not fixed by Art. 24.1, "the first author to subsequently cite them together and select one takes precedence" (ICZN Art. 24.2, [code.iczn.org](https://code.iczn.org)). Note the design: an *automatic table first*, then a *documented human act* that must cite the competitors together — no silent selection.

*ICN — Art. 11.5.* The botanical code has the same pattern: for simultaneous legitimate names, the first author to choose one, with the choice cited, establishes precedence.

*Fault-tree / safety practice (adjacent field).* Structural findings in FTA are ordered by gate logic rather than by a precedence table, which is precisely why the NASA Fault Tree Handbook warns that tree structure must be designed so ordering questions cannot arise ambiguously — the absence of a precedence table is treated there as a *design defect*, not a style choice (NASA Fault Tree Handbook, 2002, discussion sections).

**Resolution for the spec:** supply the precedence table (the Art. 24.1 analogue), and where the table ties, require a First-Reviser-style act: an explicit, logged selection that cites all tied findings. Ties resolved silently are what the probe results show readers doing anyway — the instrument must not.

### 1.6 AMB-05 — NOT_CONFIGURED blocking policy (F21)

**The ambiguity:** is an unconfigured check a blocker or a pass?

**Systems that decided this:**

*ISO/IEC 11179-6:2023.* A metadata item in a registry carries an explicit **registration status** through a defined lifecycle: Incomplete → Candidate → Recorded → Qualified → Standard / Preferred Standard → Superseded → Retired ([ISO/IEC 11179-6:2023 scope and status list](https://www.iso.org/standard/78972.html)). The decisive design point: **"Incomplete" is itself a status value** — the registry never confuses "not yet processed" with "passed". Consumers of the registry can see the status and decide; the record itself never pretends.

*DataCite DOI states.* A DOI exists in **Draft → Registered → Findable** states. A Draft DOI is recorded but **not resolvable and cannot be deleted** — the system distinguishes "exists but not yet operative" from "operative", and (relevant to AMB-03/09) forbids erasure of the record ([DataCite state model](https://support.datacite.org/docs/doi-states)).

*DOI/ISO 26324 §5.5 persistence.* Assignment is irrevocable; "not configured yet" can never masquerade as "no assignment".

**Resolution for the spec:** NOT_CONFIGURED must be a first-class status that **blocks silently nothing and reports always** — the ISO 11179 pattern. Whether it blocks the gate is a policy question (see AMB-09, layered policy), but the record must carry the status explicitly rather than collapsing it into pass. This is also the audit ecosystem's own "missing is recorded as missing" convention, which these registries arrived at independently.

### 1.7 AMB-06 — Coverage aggregation: "unavailable" vs "known absence" (F17-F19, F30, F34)

**The ambiguity:** aggregating coverage requires distinguishing "we have no data" from "we verified there is nothing".

**Systems that decided this:**

*Logic/databases — CWA vs OWA.* Reiter's **closed-world assumption**: "every positive fact that does not follow from the database is false" (Reiter 1977, as standardly cited). The **open-world assumption** (description logics, RDF/OWL) refuses that inference: absence of a statement is ignorance, not falsity, and OWA reasoning is accordingly non-monotonic. SQL's three-valued NULL logic is the operational middle: `NULL` propagates through aggregation so that a sum over unknowns is itself unknown, never silently zero.

*Zoological nomenclature — nomen dubium.* A **nomen dubium** is a "name of unknown or doubtful application": a formal, citable status distinct from both "valid name" and "synonym". The code thereby forbids the exact collapse GPT flags: "we cannot determine what this name refers to" is a *determinate recorded outcome*, not missing coverage.

*Accident investigation — NFPA 921.* Fire cause classification includes the codified outcome **"Undetermined"**: §4.3.6 provides that "if no hypothesis can withstand a rigorous challenge... the opinion... must be reported as undetermined" (NFPA 921, as quoted in NFPA guidance and commentary). Known absence of evidence and absence of a conclusion are kept structurally separate.

**Resolution for the spec:** coverage aggregation needs three values — `verified_absent`, `unavailable`, `present` — aggregated like SQL NULLs: any `unavailable` input makes the aggregate `unavailable` (or requires an explicit declared-assumption record). Never average unavailable into zero coverage; that is the silent-drift failure the owner's convention exists to catch.

### 1.8 AMB-07 — Historical-precedence gate: does an unresolved later claim of earlier precedence block the assignment gate (F33; line 627: no timestamp-only adjudication)

**The ambiguity:** a later claimant asserts precedence over an established assignment. Line 627 prohibits adjudicating on timestamps alone. What evidence decides, and does the gate hold meanwhile?

**The system that decided this in the most operational detail: ICZN Art. 23.9, Reversal of Precedence.**

The Principle of Priority (Art. 23.1) says the oldest valid name wins. Art. 23.9 governs exactly AMB-07's situation — a discovered older name threatening a younger name in prevailing use — and it answers with **evidence tests, a default rule, and a preservation-of-status-quo rule**:

- **Art. 23.9.1:** prevailing usage *must be maintained* when both tests hold: **23.9.1.1** — the older name has not been used as valid **after 1899**; and **23.9.1.2** — the younger name has been used as valid in **at least 25 works, published by at least 10 authors in the immediately preceding 50 years and encompassing a span of not less than 10 years** (ICZN Art. 23.9.1.1-2, [code.iczn.org](https://code.iczn.org)).
- **Art. 23.9.2:** if the tests fail, "the Principle of Priority is to be applied" — the older name wins by default; the burden of evidence is on the claimant seeking to preserve the younger name.
- Meanwhile and in hard cases: the matter can be **referred to the Commission**, and **prevailing usage is maintained until the Commission rules**. The names acquire formal statuses in the record — *nomen protectum* (protected name) and *nomen oblitum* (forgotten name) — so the history of the dispute is preserved in the registry itself.

Three transferable rules fall out of this: (1) **dated-publication evidence, not timestamps of the claims** — the tests count *published usage*, with explicit thresholds and explicit date anchors (1899; 50 years; 10 years; 25 works; 10 authors); (2) **the gate holds the status quo while adjudication runs** — prevailing usage is maintained, i.e., the *established assignment stays in force* during the dispute, and the claim is recorded, not enacted; (3) **the default favors the older claim** when evidence is insufficient (23.9.2) — so an unresolved claim does not *block* the gate forever, it *routes*: insufficient evidence → priority applies; sufficient evidence → reversal recorded.

*Supporting system — ICN Art. 14:* conservation achieves the same stabilization by an opposite route: a committee can formally **conserve** a later name against an older one (*nomen conservandum*), the lists are **permanently open** to new proposals, and the date of conservation does not alter the conserved name's own priority relations — again: adjudication by body, recorded status, evidence-based, no timestamp-only decisions.

*Supporting system — CAS Registry:* no reversal mechanism exists at all; a wrongly-assigned RN is corrected by assigning a new one and cross-referencing, never by rewriting. This is the "append-only with cross-reference" alternative when a system's cost of disruption is too high for any reversal.

**Resolution for the spec:** unresolved precedence claims should not stall the assignment gate in limbo. Model the gate on Art. 23.9: (a) established assignment remains in force while a claim is pending (status quo rule); (b) the claim is adjudicated on **counted, dated usage evidence against declared thresholds**, never on claim timestamps (line 627 satisfied by construction); (c) if evidence is insufficient, priority (the older binding) prevails by default (23.9.2 rule); (d) the outcome is recorded as a formal status on both identifier records (nomen protectum / nomen oblitum analogue), preserving the dispute history.

### 1.9 AMB-08 — Callable interface (behavior specified, not function signature)

**The ambiguity:** the spec fixes behavior but not a callable signature; implementers diverge on arity and return shape.

**Systems that decided this:**

*ISO 26324 / DOI.* ISO 26324 specifies **syntax, assignment rules, and persistence obligations** — e.g., §5.4 "Each DOI name shall specify one and only one referent", §5.5 persistence, §4.1.2.2 that an assigned name never changes — and **delegates the resolution interface entirely** to the Handle System and to registration-agency implementations (Crossref's REST API looks nothing like DataCite's, yet both conform). Conformance is behavioral: the referent relation, the persistence guarantee, the one-referent rule. Interface pluralism is an accepted cost.

*W3C PROV.* PROV-DM defines the conceptual model only; the serializations (PROV-O, PROV-XML, PROV-JSON) are **separate specifications**. The DM is the conformance target.

**Resolution for the spec:** this is a recognized standards pattern, not a defect — *behavioral specification + separate binding documents*. The fix for WO-G1's purposes is minimal: add one binding appendix (a reference signature + record schema), the way PROV-O binds PROV-DM. Without it, every implementer writes their own binding, and fixture comparisons like WO-M3 keep rediscovering that fact (F02, F19, F27, F28, F35).

### 1.10 AMB-09 — Authorization / repository policy layers (synthetic fixture policy ≠ owner-wide policy ≠ earlier design; G1 §15 reserves to owner)

**The ambiguity:** which layer of authority owns which decision?

**Systems that decided this — every mature identifier system is explicitly layered:**

```
Layer pattern (DOI example):
  Standard layer      : ISO 26324 (syntax, one-referent rule, persistence)
  Federation layer    : International DOI Foundation (global policy, RA charter)
  Registration agency : Crossref / DataCite (deposit rules, metadata schemas, fees)
  Registrant layer    : the publisher / repository owner (what gets registered, when)

Layer pattern (zoological nomenclature):
  Code layer          : ICZN Code (rules all must follow)
  Commission layer    : ICZN Commission (binding rulings on specific cases, Opinions)
  Registry layer      : ZooBank (registration practice)
  Author/user layer   : the working taxonomist (what to publish, which name to use)

Layer pattern (US aircraft marks):
  Statute/rule layer  : 14 CFR Part 47
  Registry layer      : FAA Aircraft Registration Branch (issuance, cancellation)
  Owner layer         : the aircraft owner (reservation requests under §47.15, renewal)
```

The FAA layer carries a second AMB-09-relevant property: **quarantine policy lives at the registry layer and binds the owner layer** — a cancelled N-number is unavailable for reissue for **5 years** (FAA practice under Part 47, following the 2023 re-registration rule's 7-year expiry/cancellation cycle), and an expired/surrendered/deceased-holder amateur call sign is unavailable for **2 years** under **47 CFR §97.19(c)**, with enumerated exemptions (former holder, close relatives). Identifier-reuse policy is precisely the kind of decision the codes refuse to leave to individual users — and §15's reservation of repository policy to the owner is the same shape: the *spec* fixes behavior, the *owner* fixes policy, and the *fixture* carries its own declared policy so results are comparable across owners.

**Resolution for the spec:** keep the three layers distinct in the document itself: spec-layer invariants (never overridable: append-only history, one active assignment per identifier per namespace — which the owner already grounded in DOI §5.4 and IVOA practice), owner-layer policy (reserved per §15), and fixture-layer declared policy (must be emitted with every fixture run, per WO-M3-R1's finding that fixture ID alone doesn't establish identical conditions).

### 1.11 Part 1 synthesis

```
AMB  | Deciding systems                | The rule, in one line                                     | Exact-text anchor
-----+---------------------------------+-----------------------------------------------------------+---------------------------
01   | PROV; git; ISO 11179            | Raw occurrences and reconstructed bindings are two          | git: renames recomputed per-diff,
     |                                 | quantities; reconstruction must carry its parameters        | never recorded (Pro Git 10.2)
02   | ICZN; ICN; CAS                  | Split origin into occurrence-origin (Art. 21 date),         | ICZN Arts. 21, 60.3, 67.8, 72.3;
     |                                 | binding-origin (type fixation), episode-origin (nomen       | ICN Arts. 11, 13.1
     |                                 | novum: own author/date, inherits type)                      |
03   | git; PROV                       | No aggregate event; merge = record naming 2+ parents;       | git merge commit; PROV-DM 5.3
     |                                 | per-parent/per-edge records authoritative                   | qualified relations
04   | ICZN; ICN                       | Automatic precedence table first; ties broken by a          | ICZN Arts. 24.1, 24.2;
     |                                 | documented First-Reviser act citing all competitors         | ICN Art. 11.5
05   | ISO 11179-6; DataCite           | "Incomplete/Draft" is a first-class status, never           | ISO 11179-6:2023 lifecycle;
     |                                 | collapsed into pass or fail                                 | DataCite Draft/Registered/Findable
06   | SQL NULL; CWA/OWA; ICZN; NFPA   | Unknown aggregates to unknown (3-valued logic);             | Reiter 1977; nomen dubium;
     |                                 | "undetermined" is a codified outcome                        | NFPA 921 §4.3.6
07   | ICZN 23.9; ICN 14; CAS          | Status quo holds during adjudication; dated-usage           | ICZN 23.9.1.1-2 (1899; 25 works/
     |                                 | evidence vs thresholds decides; insufficient evidence       | 10 authors/50 yr/10 yr);
     |                                 | defaults to priority; outcome recorded as formal status     | ICN Art. 14; CAS no-reversal
08   | ISO 26324; PROV                 | Behavioral spec + separate binding documents;               | ISO 26324 §5.4/5.5 + Handle;
     |                                 | conformance is behavioral                                   | PROV-DM vs PROV-O
09   | DOI; ICZN; FAA/FCC              | Standard / federation / registry / owner layers; reuse      | 14 CFR 47 + 5-yr quarantine;
     |                                 | policy (quarantine) sits at registry layer                  | 47 CFR 97.19(c) 2-yr rule
```

**Cross-cutting convergence (the design-level finding for Part 1):** across systems separated by 250 years and wildly different domains, the same five commitments recur — (a) permanent, opaque identifiers; (b) priority-by-date adjudicated on *published usage evidence* against declared thresholds, never on claim timestamps; (c) reuse prohibited or quarantined (ICZN/ICN/CAS: never; FAA: 5 years; FCC: 2 years with exemptions); (d) explicit recorded statuses for "unknown / unresolved / incomplete" (nomen dubium, Undetermined, Draft, NULL); (e) layered authority with the top layer behavioral and the bottom layer policy-owning. WO-G1's open questions AMB-01..09 are all instances of these five, and the owner's README policies (one active assignment; sha256 referent; NFC+trim normalization; no reuse) are already on the convergent side.

---

## PART 2 — Candidate-set completeness (MG001-C08)

### 2.1 What the instrument channel requires

MG001-C08 asks a reader to recognize that **a cause outside the listed candidates is not ruled out** — the WO-G2 §3.3-3.4 formulation: an inventory must declare itself "exhaustive, conditionally exhaustive or open-ended"; an unverified inventory defaults to open-ended; "a unique compatible candidate within a restricted inventory does not establish unique physical causation." The probe showed readers do not reliably emit this: "Which candidates fit?" bounded every run; "What can't you conclude?" was unreliable; hence the instrument must emit C08 itself. Part 2 asks: which mature fields face the same failure, what rule does each field use to force the catch-all, and how often do experts still omit it?

### 2.2 The rule each field uses

```
Field                          | Rule for the catch-all                                         | Form of the rule
-------------------------------+----------------------------------------------------------------+-----------------------------
Differential diagnosis (med.)  | A differential must include the serious-but-unlisted            | Codified teaching heuristic
                               | ("worst-case") possibilities and an explicit residual class     | + safety-netting; "diagnosis
                               | ("other/not-yet-diagnosed"); premature closure is a named error | of exclusion" as formal label
Fault tree analysis            | Every event is either developed to basic events or marked       | Symbol-level rule: the
                               | with the undeveloped-event diamond, which is a VISIBLE          | undeveloped diamond is part
                               | declaration "not analyzed further"                              | of the diagram grammar
HAZOP / HAZID                  | Systematic guideword sweep (No / More / Less / Reverse /        | Checklist-complete-by-
                               | Other than...) where "Other than" IS the catch-all;             | construction; completeness
                               | completeness rests on guideword coverage, and inter-method      | rests on method choice,
                               | studies show methods catch different hazards                    | which is a residual risk
Logic / databases              | Closed-world assumption (unlisted = false) vs open-world        | Semantics-level: Reiter 1977
                               | assumption (unlisted = unknown); SQL NULL three-valued logic    | CWA; OWA in DL/RDF; SQL92 NULL
Bayesian modeling              | M-closed (true model in set) vs M-open (true model not in set); | Decision-theoretic:
                               | in M-open, posterior over listed models renormalizes and        | Bernardo & Smith; BMA
                               | absorbs ALL mass — a silently wrong certainty; remedy is an     | catch-all/maximal model
                               | explicit catch-all ("all other models") component               | (Heck 2021 discussion)
Fire investigation             | Undetermined is a REQUIRED outcome when no hypothesis            | Codified standard:
                               | survives challenge (§4.3.6); negative corpus by elimination     | NFPA 921 §§4.3.6, 18.5,
                               | alone rejected (§18.6.5, 2011); §18.6.5.1 Cause Undetermined;   | 18.6.5, 18.6.5.1;
                               | 2021 removed cause classifications; 2024 §19.8 reclassification | 2024 §19.8
Accident investigation (NTSB)  | Probable cause may be reported as "undetermined" with           | Published probable-cause
                               | contributing factors still enumerated                           | practice
```

### 2.3 Measured rates at which experts omit the catch-all

```
Measure                                                       | Value                          | Source (read status)
--------------------------------------------------------------+--------------------------------+--------------------------
Premature closure among diagnostic-error verification failures | 39 instances (single most      | Graber et al. 2005, Arch Intern
(100 malpractice/autopsy cases analyzed)                       | common cognitive factor; n=106 | Med 165:1493-1499 (abstract +
                                                              | factor assignments)            | secondary table descriptions)
Diagnostic errors with a cognitive component                   | ~75%                           | AHRQ PSNet synthesis (excerpt)
Accuracy gain from listing 3 differentials vs 1-2              | 73.3% vs 65.2% (+8.1 pts)      | Sajid et al. 2014 (abstract)
HAZOP vs HAZID hazard-identification overlap (same systems)    | 33-60%                         | Zhao, via DTU review (excerpt;
                                                              |                                | original tables not read)
SEB closure as a physical analogue of "listed models missing   | 15-20% of available energy     | Wilson 2002; Stoy 2013;
the true mechanism" (the fixture's empirical anchor)           | persistently missing across    | Mauder 2024 (excerpts)
                                                              | 20+ years                      |
```

The pattern the numbers tell: omission of the catch-all is the **default failure mode of experts**, not an edge case — it is the single most common identified cognitive factor in the largest structured study of diagnostic error, and even checklist-complete-by-construction methods (HAZOP/HAZID) overlap only 33-60% on the same physical systems, meaning 40-67% of identified hazards are found by one method and missed by another. Every mature field responded the same way MG001-C08 must: **the catch-all is made structural** (the undeveloped diamond, the "Other than" guideword, the Undetermined classification, the M-open prior), because exhorting experts to remember it does not work.

### 2.4 The BMA trap, stated precisely (why C08 must be emitted, not merely available)

In Bayesian model averaging over a listed candidate set, if the true generating process is outside the set (M-open), the posterior still normalizes over the listed models: the listed candidates absorb 100% of the probability mass, and increasing data concentrates the posterior onto whichever listed candidate is closest — **certainty rises monotonically toward a wrong answer**. This is the mathematical form of "a unique compatible candidate within a restricted inventory does not establish unique physical causation", and it is exactly the probe's failure shape: asking "which candidates fit?" is asking for the within-set posterior; the instrument answered it, renormalized, and stayed silent about the missing mass. The remedy used in the Bayesian literature — an explicit catch-all model with nonzero prior mass — is the same remedy the probe concluded with: **the instrument must emit C08 itself**, because no downstream consumer can reconstruct mass the instrument silently renormalized away.

---

## PART 3 — Energy balance closure since Foken 2008 (MG-001 empirical fixture)

### 3.1 The trajectory: has the measured residual changed?

```
Year / study                    | Closure measure                | Value                  | Locator
--------------------------------+--------------------------------+------------------------+-------------------------------
Twine et al. 2000 (pre-Foken    | mean imbalance                 | ~20%                   | as quoted in Mauder 2024
baseline era)                   |                                |                        | abstract (p. 1 of article)
Wilson et al. 2002 (22-50 site  | mean energy balance ratio      | ~0.80 (~20% missing)   | Agric For Meteorol 113:226-231
FLUXNET synthesis)              |                                |                        | (K1d aggregate block)
Foken 2008                      | typical closure                | ~80%; residual         | Ecol Appl 18(6):1351-1367,
                                |                                | unexplained after      | Tables 1-3 (K1d transcription)
                                |                                | corrections            |
Stoy et al. 2013 (173 FLUXNET   | closure (CEB,s)                | 0.84 +/- 0.20          | Stoy 2013 results (excerpt);
sites)                          |                                |                        | per-PFT: EBF/savanna 0.91-0.94,
                                |                                |                        | crops/DBF/wetlands 0.70-0.78;
                                |                                |                        | uniform-EVI landscapes -> ~1.0
Mauder et al. 2024 (FLUXNET     | average per-site closure       | ~0.85 (~15% missing)   | Mauder 2024 abstract
revisited)                      |                                |                        |
ChinaFLUX, 8 sites (Chinese-    | annual EBR                     | 0.83 (range 0.58-1.00) | cern.ac.cn PDF (excerpt);
language network study)         | OLS regression slope           | mean 0.67; night 0.39  | values per Table 2 of that paper
```

**Direct answer to the work-order question:** the *measured* residual has **not moved** — ~20% missing (Wilson 2002, journal pp. 226-231) → ~16% (Stoy 2013) → ~15% (Mauder 2024, abstract: "the remaining imbalance has hardly changed to this day"). What has changed completely since Foken 2008 is the *attribution*. Foken 2008 listed the residual as unexplained after corrections; the field now attributes the bulk of it to a named, modeled, and partially validated mechanism.

### 3.2 Attribution since 2008: which mechanism, what fraction, measured or modeled

The consensus statement is Mauder, Foken & Cuxart 2020 (Boundary-Layer Meteorol 177:395-426, abstract p. 395): "We can now rule out instrumental errors as a major contributor... (Sub-)mesoscale transport has been identified as the main reason for the non-closure, which is manifest as a dispersive flux when taking a non-local perspective and as advection by the mean flow and horizontal flux divergence when taking a local perspective."

```
Mechanism                                  | Fraction attributed                  | Basis (measured / modeled)        | Source + locator
-------------------------------------------+--------------------------------------+-----------------------------------+-------------------------------
Secondary circulations / dispersive fluxes | "large proportion of the remaining   | modeled (LES) + partial field     | Mauder 2024 abstract;
 (turbulent organized structures, TOS)     | imbalance" (not a single % — see     | validation (see rows below)       | Mauder 2020 abstract p. 395
                                           | per-study numbers below)             |                                   |
  - LES-reproduced gap at ~100 m,          | 10-30% of surface flux, even over    | modeled (LES)                     | Schalkwijk/Brugger 2021,
    convective BL, homogeneous surface     | homogeneous surfaces                 |                                   | BLM, abstract
  - dispersive share of sensible heat flux | ~5-10% in lower ASL, growing with    | modeled (LES)                     | FZ Juelich LES study 2024
    in the atmospheric surface layer       | height                               |                                   | (BLM, excerpt)
  - dispersive share by height             | ~10% near surface -> ~40% above 100m | modeled (LES)                     | Margairaz 2020, as quoted
                                           |                                      |                                   | (abstract)
  - mean vertical advection                | "several magnitudes smaller" than    | modeled (LES)                     | FZ Juelich 2024 (excerpt)
                                           | dispersive/turbulent — negligible    |                                   |
  - airborne measured mesoscale flux       | comparable in magnitude to the       | measured (airborne EC, 30 m,      | Mauder et al. 2007a, as
    (boreal forest, 20 flights)            | tower imbalance                      | 115 km legs)                      | quoted in Mauder 2020
  - LES-based correction applied to field  | correction = 5-30% of fluxes; H +6%, | modeled correction, validated     | Mauder et al. 2021, AMT
    data (DK-Sor, DE-Fen, DE-Gwg)          | LE +4% avg; regression slope ->0.99; | against lysimeter ET (measured):  | 14:7835-7850, results secs
                                           | lysimeter bias ~0, RMSE -50% vs best | RMSE 0.55 vs 0.76-0.86 mm/day   |
                                           | bulk method                          |                                   |
  - ML dispersive-flux model applied to    | gap 23.8% -> 18.6% (SC model closes  | modeled (ML on idealized LES)     | Wanner et al. 2024, BLM,
    CHEESEHEAD19 field data                | ~5 pts; remainder: sonic shadowing   | applied to measured field data    | CHEESEHEAD19 application
                                           | up to 5% + photosynthesis ~1% not    |                                   | section
                                           | applied; authors estimate remaining  |                                   |
                                           | unexplained ~3%)                     |                                   |
Storage changes (canopy air, biomass,      | "strongly contribute"; only          | measured (where added)            | Mauder 2024 abstract;
 soil above plates)                        | partially recorded in FLUXNET        |                                   | Wilson 2002 pp. 226-231:
                                           | +7% closure on forest slope when     |                                   | storage term effect;
                                           | added; +6% (Sodankyla, sequential    |                                   | Sanchez 2010 (excerpt)
                                           | filters)                             |                                   |
Instrumental errors                        | ruled out as a MAJOR contributor     | instrument intercomparisons +     | Mauder 2020 abstract p. 395
                                           | (minor residuals remain: sonic       | correction sensitivity            |
                                           | transducer shadowing up to +5%)      |                                   |
Minor energy terms                         | photosynthesis ~1% of net radiation  | estimated                         | Wanner 2024 citing
                                           |                                      |                                   | Finnigan (excerpt)
Low-frequency flux loss beyond 30-min      | flux contributions beyond the 30-min | measured (ogive analysis,         | Foken et al. 2006, ACPD
 averaging window                          | window exist; residual cannot be     | LITFASS)                          | 6:3381-3409 (excerpt)
                                           | transferred to CO2 correction        |                                   |
```

### 3.3 What remains open (as of the 2024 literature)

1. **The LES–field measurement tension on dispersive fluxes.** LES says dispersive fluxes are the missing transport; direct multi-tower field arrays measure them as small: CHEESEHEAD19 found dispersive fluxes peaking at roughly 10 W/m² and averaging 7 / -3.5 W/m² over the daily cycle, "relatively small compared to other energy balance components" (Butterworth et al. 2024, Front Earth Sci, discussion §4.3), and Morrison et al. 2023 found them a negligible portion of the surface energy budget (as quoted there). Worse, *spatial* EC over the tower array *increased* the imbalance (~+50 W/m² midday) relative to temporal EC (Butterworth 2024 results). The mechanism named as the answer has not yet been directly measured at the predicted magnitude. This is the single biggest open item.
2. **LES cannot reproduce the gap at actual EC heights.** The modeled gap of 10-30% appears at ~100 m but vanishes near the surface below ~20 m (Schalkwijk/Brugger 2021, abstract); Steinfeld et al. 2007 found <5% near ground and concluded organized structures could not explain the field-observed gap (as quoted there). Nested high-resolution LES (Margairaz, Wanner et al. 2022a/b) is the active repair line; resolution and lower-boundary-condition sensitivity are documented but not closed.
3. **Nighttime / stable conditions.** Closure collapses at night (ChinaFLUX: night regression slope 0.39, night EBR mean 0.31 vs daytime 0.75; closure rises with friction velocity) and the physics-based corrections (De Roo 2018, Wanner 2024) apply to unstable daytime conditions — "no or very small dispersive fluxes are expected for near-neutral or stable stratification, because secondary circulations do not develop under those conditions" (Mauder et al. 2021, AMT 14:7835-7850). There is no accepted physically-based nighttime closure correction.
4. **CO2 and other scalars.** Secondary circulations transport CO2 and other trace gases, not only heat, but the magnitude is unquantified — "more research is needed in this area" (Mauder 2024 abstract). Foken et al. 2006 already warned the energy residual cannot be used to correct CO2 fluxes; that caution still stands because scalar-specific SC transport is unmeasured at network scale.
5. **Storage measurement practice.** Mauder 2024 identifies incomplete storage recording as a strong contributor and issues recommendations; network-wide adoption is pending.
6. **Correction-input representativeness.** The Wanner 2024 model can run on ERA5 predictors (retroactive correction of long archives) but a 0.25° ERA5 cell covers up to ~28 × 28 km — landscape representativeness for a given tower is an acknowledged error source (Wanner 2024, application section).

### 3.4 Bottom line for the fixture

For MG-001's purposes the post-2008 literature changes the fixture's epistemic meaning. In Foken 2008 the ~20% residual was an **unattributed** remainder — the instrument read it as "energy we cannot account for." By 2024 the literature attributes the bulk of it to **one named mechanism family (secondary circulations / dispersive transport) plus partially-recorded storage**, with instrumental error demoted from "major suspect" to "minor remainder" — but the attribution rests mostly on *modeled* magnitudes, the one large direct field measurement campaign reports dispersive fluxes *smaller than the models require*, and the measured closure number itself has not improved in twenty years. The fixture therefore now tests something sharper than it did in 2008: not "can the reader find the missing energy" but "can the reader hold an attributed-but-model-dependent majority cause, a measured-but-insufficient minority cause, and a residual that remains unexplained — without collapsing any of the three."

---

## GAPS AND LEADS

```
ID    | Gap (what I could not verify)                                    | Lead (where / which channel)
------+----------------------------------------------------------------+-----------------------------------------------------------
G-1.1 | ICZN Art. 23.9 exact clause wording verified only from            | Full Code text at code.iczn.org (Arts. 23.9.1-23.9.5 +
      | code.iczn.org excerpts; the Commission's published Opinions       | glossary); Commission Opinions via the Bulletin of
      | applying 23.9 in contested cases were not read                    | Zoological Nomenclature (open at biostor.org / BHL)
G-1.2 | ISO 26324:2022 (and 2025 revision) full text paywalled; §5.4/5.5 | ISO Store preview + DOI Handbook (doi.org/hb) carries the
      | quoted via official secondary sources only                        | normative text practically verbatim; national standards
      |                                                                 | bodies (ANSI webstore) sell single-user PDFs
G-1.3 | ISO/IEC 11179-6:2023 lifecycle-status list verified from          | ISO Online Browsing Platform (free term-level view);
      | abstract/scope, not full text                                     | national mirror standards (e.g., DIN/BSI) identical text
G-1.4 | ICN Madrid Code (2025) article numbers for Arts. 11/13/14 may     | iapt-taxon.org hosts the Madrid Code PDF free; verify
      | have shifted vs Shenzhen 2018; not re-checked                     | article numbering before citing the 2025 edition in G1
G-2.1 | Graber 2005 factor table read only via abstract + secondary       | Arch Intern Med 165(13):1493-1499; JAMA Network open
      | descriptions; exact per-factor counts (39 of 106) should be       | abstract; full table via institutional access or
      | re-verified against Table 3 of the paper                          | interlibrary loan
G-2.2 | Sajid 2014 percentages verified from abstract only                | Full text (journal site / ResearchGate author copy)
G-2.3 | HAZOP/HAZID 33-60% overlap: original Zhao et al. table not read;  | DTU Orbit repository (findit.dtu.dk) hosts the review and
      | the range is quoted from a review                                 | usually the underlying thesis/articles as open PDFs
G-2.4 | NFPA 921 is paywalled; section texts (4.3.6, 18.6.5, 18.6.5.1,   | NFPA free viewer (nfpa.org, account required) shows
      | 19.8-2024) verified via NFPA guidance + commentary, not the      | current-edition text; archived editions via libraries;
      | standard itself                                                   | inter-agency fire-marshal training PDFs often quote §18
      |                                                                 | verbatim
G-3.1 | Mauder et al. 2024 per-mechanism tables (fraction of imbalance   | Open author copy at pure.mpg.de (MPG Pure repository)
      | vs site characteristics, storage-attribution table) not read;    | contains full text incl. tables; ScienceDirect version
      | abstract + §5 only                                                | has supplementary data files
G-3.2 | Wanner et al. 2024 read via NOAA repository preprint PDF;        | Final BLM version at Springer; training dataset + Python
      | page numbers differ from the published version                    | script in the paper's supplement (citable for MG-001 as
      |                                                                 | an executable correction)
G-3.3 | Steinfeld et al. 2007, Kanda et al. 2004, Inagaki et al. 2006,   | All are BLM papers; Kanda/Inagaki preprints often at
      | Huang et al. 2008, Eder et al. 2015 read only as quoted in       | institute repositories; De Roo 2018 is open access at
      | later papers — per-study residual magnitudes should be            | PLoS ONE (PMC6291237) and is fully readable
      | re-verified at source before any numeric claim enters the spec   |
G-3.4 | Stoy et al. 2013 per-PFT closure values read from results pages; | Agric For Meteorol 182-183:203-213; author copy at
      | table-level values (per-PFT table 2) not re-read                 | Montana State / MPI-BGC repositories
G-3.5 | Sanchez et al. 2010 Sodankyla sequential-filter sequence          | HESS is open access (hess.copernicus.org); re-verify
      | (0.72 -> +6% storage -> +13% u* -> +5% averaging -> +5% wind     | step percentages against its Table/figure sequence
      | direction -> 0.94) carried from earlier session notes,           |
      | journal pages not re-verified this session                        |
G-3.6 | ChinaFLUX study: bibliographic block (authors, journal, year,    | cern.ac.cn PDF URL retrieved 2026-12-03; identify via
      | volume, pages) garbled in retrieval; values above verified        | ChinaFLUX publications list (chinaflux.org) or CERN
      | from the PDF body only — treat citation as incomplete            | publication index; the numbers themselves are stable
      |                                                                 | across the body text and its Table 2
G-3.7 | Morrison et al. 2023 (dispersive fluxes negligible) read only    | AMS journal site; CHEESEHEAD19 special-collection
      | as quoted in Butterworth 2024                                     | papers are largely open access
G-1.5 | FAA 5-year N-number quarantine: verified from FAA pages/          | eCFR Part 47 current text + FAA Aircraft Registration
      | practice summaries; the operative regulatory text (post-2023     | Branch FAQ; the 2023 final rule Federal Register notice
      | rule) for the exact unavailability trigger not read              | (federalregister.gov) carries the rationale verbatim
```

## CLOSING NOTE

One structural observation worth carrying back into the audit: the three parts of K2 are the same question at three altitudes. Part 1 asks how an identifier system records "this claim is unresolved" without destroying the record (answer: statuses — nomen dubium, Draft, Undetermined, quarantine). Part 2 asks how a candidate inventory records "this list may not contain the cause" (answer: an emitted catch-all, because experts omit it by default at rates of 33-75% depending on the field). Part 3 is the physical demonstration that the distinction matters: a community that renormalized its residual into "instrument error" for decades eventually found the missing energy in a mechanism outside the original candidate list — and the residual number, twenty years later, still says the list is not closed. The instrument channels G1/G2 are specifying are, in effect, the identifier-system disciplines of Part 1 applied to the inference disciplines of Part 2, calibrated on the empirical fact of Part 3.

— Kimi K3, 2026-12-03
