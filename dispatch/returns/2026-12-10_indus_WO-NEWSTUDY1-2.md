RETURN, Indus, Indus (Sarvam AI assistant; the underlying model is not named to me), WO-NEWSTUDY1+2, 2026-12-10

Route: relay. The owner uploaded the relay copy (`paste-1.md`); nothing was pushed, no PR opened, no order edited, no target repo written to, and the Claude returns were not read.

```
written by: Indus (Sarvam AI assistant) · WO-NEWSTUDY1+2 · 2026-12-10
```

Two notes that apply to both blocks before the blocks themselves.

1. The relay copy is verbatim. Both `text` blocks in the uploaded file were diffed against
   `dispatch/orders/WO-NEWSTUDY1.md` and `WO-NEWSTUDY2.md` at JinnZ2 `main` `3fbaab6`: 0 differing lines
   each. The relay damaged nothing.

2. The order's read-depth vocabulary (R2: `SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED`) is not the
   vocabulary `assess.py` accepts. At study-aperture `b942102`, `READ_DEPTHS` is
   `SNIPPET, PRESS_RELEASE, ABSTRACT, FULL_TEXT, CARRIED, UNDECLARED` (`assess.py` line 210). There is no
   `SECTION` and no `BLOCKED` value. What I did, per record: `SECTION` was entered as `FULL_TEXT` with
   `--detail` naming the sections read (the tool's own way of saying it, Card 07 §2); `BLOCKED` was entered
   as a tool run, `tool --card 07 --state BLOCKED`, which the tool prints as incompleteness. Both are
   visible in the JSONs. This is a DIFFERS between the order and the tool, not a value I chose.

Read depth, per source, for the whole return:

| source | depth | what was read |
|---|---|---|
| S1 arXiv:2611.38957 | ABSTRACT | arXiv API record (title, authors, dates, abstract) |
| S2 arXiv:2612.11795 | ABSTRACT | arXiv API record |
| S3 Zenodo 10.5281/zenodo.24296564 | ABSTRACT | Zenodo record metadata and description (record 24296565); `manuscript_.pdf` listed, not read |
| S4 arXiv:2605.26242v2 | ABSTRACT | arXiv API record |
| S5 arXiv:2611.39015 | ABSTRACT | arXiv API record |
| S6 doi 10.1038/s41893-026-01985-7 | ABSTRACT | article-page abstract; full text BLOCKED (subscription); public reproducibility README read |
| M1 arXiv:2612.03237v2 | ABSTRACT | arXiv API record |
| M2 arXiv:2611.10777 | ABSTRACT | arXiv API record |
| M3 openai/math Hirsch manuscript | SECTION | README.md whole, CONTENTS.md family-380 entry, lean/docs/380.md whole, lean/ComparatorChallenges/Hirsch.json whole, solution-tree `sorry` scan; `paper.pdf` body NOT read |
| M4 arXiv:2610.33950v2 | ABSTRACT | arXiv API record |
| M5 arXiv:2603.03295v3 | ABSTRACT | arXiv API record; NeurIPS poster page as SNIPPET |
| S5 trace: ABO arXiv:2110.06199v2 | ABSTRACT | arXiv API record |
| S5 trace: Zenodo 22708149 (replication kit) | ABSTRACT | Zenodo record metadata |
| S6 trace: Harvard T.H. Chan news release, 2026-11-16 | PRESS_RELEASE | release body via search excerpt |
| S6 trace: `gianguidi/hyperscale-emissions` README, `v0.3.1-round3-final` | SECTION | README body via search excerpt (denominator and emissions-basis sections) |
| M3 trace: Gil Kalai, "The Polynomial Hirsch Conjecture Is False and Other Big News on Linear Programming" | SECTION | post body (full text returned by the fetch), dated 2026-11-28 |
| M5 trace: neurips.cc/virtual/2026 poster 152099 | SNIPPET | poster listing and abstract |

The 11 assessment records are in `WO-NEWSTUDY_Indus_assessments.zip` with `SHA256SUMS`. Every one passes
`python3 assess.py check` at exit 0 (and `check --strict` at exit 0) at study-aperture `b942102`.

---

# WO-NEWSTUDY1 — return block, filled

```
RETURN, Indus, WO-NEWSTUDY1, 2026-12-10
model:       Indus — Sarvam AI assistant. The underlying model is not named to me; I state the app and the
             family I can state (Sarvam AI), and no more. Under AGENT_ROUTINE v0.4 G10 that is a post-and-
             open-PRs state, not a merge state.
heads:       JinnZ2/JinnZ2 3fbaab6ede1b7715e7ee63e0c8bb135a0147fe0e (shallow: true). The order pins
             5b9ed47c0ad5190f013b82fff13898f3277eb30e and says the order lands in a later commit: main has
             moved, from 5b9ed47 to 3fbaab6, and 5b9ed47 is not in the shallow history, so ancestry is
             not checked here.
             JinnZ2/study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0 (shallow: true)
             JinnZ2/hands-lie-detector 4adfe1a30f65205b1ab8a59de2c2efd962e360f1 (shallow: true)
             JinnZ2/AI-Consciousness-Sensors 15befbbd6ce65aecdc48e3d736d984f491a8d8f6 (shallow: true)
             JinnZ2/thermodynamic-accountability-framework 9d54b7f57f1bcabc84177cd91e22d4517bdea877
             (shallow: true)
             JinnZ2/Simulators 5175109463a887e363292687fa8c6dd0cbd50cc3 (shallow: true)
             All six match the pinned heads exactly.
read depth:  per source, see the table above. Six of six studies at ABSTRACT; S6's full text BLOCKED at
             nature.com (recorded as tool T1 in its JSON, not as an absence).
step 1-6:    see below. Summary: 6 x MATCH · 2 x TRACED (S5, S6) · 6 x exit 0 · 6 x verdict · 6 x PROPOSED ·
             1 x FOUND.
new:         see "new" below.
not checked: see "not checked" below.
```

## step 1 — VERIFY each of S1–S6 at its own id · expected 6 x MATCH · got 6 x MATCH

Every quote below is my own re-quote, not the issuer's. [C] = copied from the named source at the stated
read depth.

**S1 arXiv:2611.38957 — MATCH.** Title, four authors (Qinyue Liu, Yongxin Zhou, François Portet, Cyril
Labbé) and submission date 2026-11-28 all match the order. No comment, journal-ref or DOI on the record.
My re-quote [C, ABSTRACT]:
> "Each incorrect citation is annotated with both an error category and a researcher-written explanation, supporting future work on explainable detection."

**S2 arXiv:2612.11795 — MATCH.** Title, single author (Ye Ye), date 2026-11-23, and the venue claim all
match: the arXiv comment reads "4 pages, 1 figures. Accepted to the IEEE BIBM 2026 Workshop on LLMBDA".
My re-quote [C, ABSTRACT]:
> "On 456 SciFact SUPPORT claims, lexical retrieval always returns a real abstract, and one that passes the topical-overlap check for 93.0% of claims, yet it retrieves the expert-labeled supporting abstract for only 70.4%."

**S3 Zenodo 10.5281/zenodo.24296564 — MATCH, with one identifier DIFFERS.** Title, creator (Eswar Kumar
Jonnadula), publication date 2026-11-17, version "1.0", type "Preprint", licence CC-BY-4.0 all match.
DIFFERS: 10.5281/zenodo.24296564 is the *concept* DOI; it resolves 302 to version record **24296565**,
whose own DOI is 10.5281/zenodo.24296565. A citation to the order's DOI will keep resolving across future
versions; a citation that must pin this text should use 24296565. The order's "no citations to it at issue
date" is [NC] — I have no citation index on this route.
My re-quote [C, ABSTRACT]:
> "A second analysis layer uses an LLM judge to classify a subset of responses, followed by a nonblind author audit of those classifications."

**S4 arXiv:2605.26242v2 — MATCH.** Title, three authors, v1 2026-05-25, v2 2026-08-21, and "Accepted at
COLM 2026" in the comment field. My re-quote [C, ABSTRACT]:
> "This condition cannot be satisfied by task performance alone: it requires designs under which second-order and first-order accounts make divergent predictions."

**S5 arXiv:2611.39015 — MATCH.** Title, six authors, date 2026-11-28, and "Accepted at VISAPP 2027
(International Conference on Computer Vision Theory and Applications)". The record also carries a
replication kit I did not have from the order: "Replication kit: https://doi.org/10.5281/zenodo.22708149".
My re-quote [C, ABSTRACT]:
> "All four models clearly outperform a category-median baseline that knows only the product type (8-19 cm vs. 26 cm mean absolute error on the longest side), so their estimates are not merely category priors."

**S6 doi 10.1038/s41893-026-01985-7 — MATCH.** Title, nine authors, published 2026-11-16, all match.
Read depth ABSTRACT; the full text is subscription-walled and the attempt is recorded (tool T1, BLOCKED, in
the S6 JSON). One quote-fidelity note, not a mismatch: the order's excerpt list stops after the carbon
intensity and so omits the emissions figure the abstract states between them — "and were associated with
approximately 21–31 million metric tons of CO2 under a location-based, total-output balancing-authority
attribution method". The omitted clause is the one that carries the tonnes; nothing the order quotes is
wrong.
My re-quote [C, ABSTRACT]:
> "Roughly 54% of attributed generation was supplied by fossil-fuel sources."

[R] Internal arithmetic of the S6 abstract, recomputed here from its own stated inputs: 82 TWh × 314
gCO₂/kWh = 25.75 Mt against a stated 25.7 Mt; 68 TWh and 99 TWh give 21.35 and 31.09 Mt against a stated
21–31 Mt. The abstract is internally consistent at the stated intensity.

## step 2 — TRACE one step behind · expected TRACED or NONE_FOUND · got 2 x TRACED

**S5 → the ABO dataset paper.** TRACED. The primary named by the order is Collins et al. 2022; it is
arXiv:2110.06199v2, "ABO: Dataset and Benchmarks for Real-World 3D Object Understanding" (Jasmine Collins,
Shubham Goel, Kenan Deng, Achleshwar Luthra, Leon Xu, Erhan Gundogdu, Xi Zhang, Tomas F. Yago Vicente,
Thomas Dideriksen, Himanshu Arora, Matthieu Guillaumin, Jitendra Malik; v1 2021-10-12, v2 2022-06-24).
[C, ABSTRACT]:
> "ABO contains product catalog images, metadata, and artist-created 3D models with complex geometries and physically-based materials that correspond to real, household objects."

What that establishes and what it does not: ABO is the image/metadata/3D-model source; the *metric ground
truth* S5 scores against is not in that abstract, and S5 says the 4,725 items were "curated, manually
verified", i.e. the ground truth is the authors' annotation. The second link is the replication kit, which
is the object a later audit should check: Zenodo record 22708149, "ABO Product–Scene Pairs with Ground
Truth Sizes", creators Serban, Alker, Stöckl, Brecht, Weberberger, Schedl — the same six as the paper.
[C, ABSTRACT, record metadata].

**S6 → the Harvard summary and the attribution-methods note.** TRACED. Harvard T.H. Chan School of Public
Health, news release 2026-11-16, [C, PRESS_RELEASE]:
> "The study found that these HDCs, depending on how hard they were running, together used between 68 and 99 terawatt-hours of electricity"

and the release's own limitation sentence, which is the part a later reader should carry: "the researchers
note the use of estimated scenarios rather than measured facility loads, and of annual regional electricity
averages rather than tracing the power supplied to individual facilities" — that is the Nature Portfolio
press release's wording; the Harvard release says "there wasn't enough available data to study all HDCs in
the U.S." and that the data "did not allow them to differentiate between power used for general-purpose
versus AI-specialized operations at each HDC".
The paper's own attribution-methods note is in the public reproducibility repository
`gianguidi/hyperscale-emissions` at tag `v0.3.1-round3-final`, [C, SECTION]:
> "The Round 3 headline emissions use total-output balancing-authority carbon intensity"

and, in the same section, the alternative kept as a diagnostic rather than dropped: "The combustion-output
intensity is retained only as a diagnostic." The README's own table gives total-output CI 314, combustion
CI 543, US eGRID total-output average 348 — the same three numbers the abstract quotes two of.

## step 3 — ASSESS with study-aperture · expected exit 0 six times · got exit 0 six times

`python3 assess.py init` → `source` (one per study, my read depth) → `claim` (one per study, the sentence
quoted above, support UNDETERMINED, grade UNMEASURED) → `assess.py check`. All six: `VALID`, exit 0.
`check --strict` also exit 0 on all six, so no ceiling flag was raised: an ABSTRACT source with a
non-`MEASURED_*` grade sits under the Card 07 §4a ceiling by construction.
The six JSONs: `S1_2611.38957.json`, `S2_2612.11795.json`, `S3_zenodo.24296564.json`,
`S4_2605.26242.json`, `S5_2611.39015.json`, `S6_nature_10.1038_s41893-026-01985-7.json`.
Violations to quote: none.
Two records carry a tool run T1 (`--card 07 --state BLOCKED`) because the order's `BLOCKED` has no depth
value in the tool: S6 (full text subscription-walled) and M3 (PDF body unread). Both print as
incompleteness in `assess.py report`, which is the honest place for them.

## step 4 — AUDIT against the repo each would add to · 6 x verdict

**S1 → EXTENDS the WO-SCITE ledger vocabulary.** Path: `Simulators/tools/external_report_audit_okcomputer.md`
(field table, lines 69–79) and `JinnZ2/dispatch/orders/WO-SCITE1.md` Part A.
> "exists   the source is at the cited ID             Y / N / OTHER / ?"
> "says     the source says what the report says      MATCH / DIFFERS / UNSEEN"

The ledger's `says` is three-valued and its four derived states (VERIFIED / CORRECTED / NOT FOUND /
UNREACHABLE) are computed from four observations by `tools/check_citations.py`, never typed. VeriCite's
nine categories are a subdivision of one value, DIFFERS, with a per-row explanation. So S1 extends a
vocabulary; it supports no claim, because the ledger makes no claim about how often citations are wrong.
The order's other target, "a citation-check method card" in study-aperture, is **NOT_ADDRESSED**: cards
00–10 are routing, claims, premises, independence, explanations, position, records, read ceiling, bound,
control, objective. There is no citation card to extend; one would be new.

**S2 → EXTENDS the ledger's field set.** Path: `JinnZ2/dispatch/orders/WO-SCITE1.md` Part A, the 11-field row:
> "id | rep | sec | cite | claim | reached | queries | exists | says | found | depth"

L0 maps onto `exists` and L2 onto `says`, as the order says. L1 does not map: the ledger has no field for
"the record exists and overlaps topically but is not evidence for the claim", and that is exactly the state
S2's SciFact numbers quantify (93.0% pass L1, 70.4% pass L2). EXTENDS, by adding a level between two
existing fields.

**S3 → EXTENDS the self-report claim in AI-Consciousness-Sensors.** Path:
`AI-Consciousness-Sensors/situatedness_metrology.md` §5.2.
> "The entire apparatus consumes self-reports and operator-reports and assumes they are sincere."
> "A clean paired-delta is not proof of accurate self-location."

The repo's named failure is circular traceability — self and external read from the same authoring source.
S3 measures a different failure: the report is not stable under prompting and framing (840 responses, 40
items, seven conditions), and the judge layer is audited nonblind by the author. Different claim, same
subject; EXTENDS rather than SUPPORTS, and the nonblind audit is itself a caveat S3 states about its own
second layer.

**S4 → SUPPORTS the traceability requirement in the same repo.** Path:
`AI-Consciousness-Sensors/situatedness_metrology.md` §2.2.
> "A measurement result is meaningful only if it traces, through an unbroken chain of comparisons each with stated uncertainty, to an independent reference standard"
> "if a system's self-read and the external read of it derive from the same authoring source, the traceability chain is circular, and the comparison certifies nothing."

S4's first condition is an independent route to the same requirement: "the test needs to require privileged
access: it should not be solvable using cues available in the input". Same requirement, different mechanism
(authorship-circularity in the repo, input-cue leakage in S4). SUPPORTS the requirement; it does not
support the mechanism, and the repo should not read it as doing so.

**S5 → EXTENDS the known-size rule in hands-lie-detector.** Path:
`hands-lie-detector/known_failure_cases.md`, canonical entry "scale-free read: proportion right, size
wrong", and `capture-protocol.md` reader rule (2026-12-09).
> "Rule (adds to capture-protocol.md "scale reference"): every frame carries an object of known size (ruler, coin, ring of known size). A reader given a frame without one must report proportions only and state SCALE: UNKNOWN, never an absolute size word (big, small, slender, thick in absolute terms)."

S5 measures the error of exactly the read that rule forbids: absolute size from an image with no known-size
object, MAE 8–19 cm on the longest side against 26 cm for a category-median baseline, improved by scene
context and not by prompt wording. That gives the rule a number and a second lever. It does not test hands
(ABO is household products) and states no tolerance at which the absolute read becomes usable, so it
extends the rule rather than conflicting with it or supporting a claim the repo already makes.

**S6 → SUPPORTS the denominator rule in thermodynamic-accountability-framework.** Path:
`thermodynamic-accountability-framework/docs/denominator_trace_v0.1.md` §1, and `docs/DCEA_v0.1.md` R4.
> "Every denominator should trace down to its root, the way a root-cause analysis does. Many denominators claim to trace something but are mixed, and never reach what they are supposed to measure. DRT finds the chain and shows where it breaks."
> "Segments are reconciled only through a stated common denominator, never by sharing a label."

S6 names its denominator (total-output, balancing-authority) and keeps the competing one (combustion-output)
as a stated diagnostic at 543 g/kWh, not as a silent substitution — a denominator that reaches its root and
is not moved by label. SUPPORTS, with the repo's own ceiling applied to me: DRT says "measurement roots
carry a read depth, and snippet- or abstract-depth roots are capped at DERIVED" (`README.md`), and my root
here is an abstract, so my own record of S6 cannot exceed DERIVED.

## step 5 — MAP · 6 x PROPOSED

- **S1 — PROPOSED.** A dated note in `Simulators/tools/external_report_audit_okcomputer.md` adding a
  nine-value error-category column beside `says`, with `check_citations.py` unchanged (CORRECTED still needs
  `found`); and, separately, a new study-aperture card for citation re-check, since no card covers it.
- **S2 — PROPOSED.** A dated note in the same lane adding a third observation `overlaps` (L1) between
  `exists` and `says`, calibrated on the 456 SciFact SUPPORT claims (93.0% L1, 70.4% L2).
- **S3 — PROPOSED.** A dated entry in `AI-Consciousness-Sensors` naming framing instability as a second
  self-report failure mode beside §5.2's circularity, with the 840 × 40 × 7 design as its instance, and
  carrying the nonblind-audit caveat verbatim.
- **S4 — PROPOSED.** A dated note in §2.2 of the same file adding "not solvable from cues available in the
  input" as a second, non-authorship test of an independent reference.
- **S5 — PROPOSED.** A dated note under `hands-lie-detector/known_failure_cases.md` "scale-free read"
  carrying the measured error bar (8–19 cm vs 26 cm, longest side) and scene context as the second lever.
- **S6 — PROPOSED.** A dated instance line in `docs/denominator_trace_v0.1.md`: a named total-output
  balancing-authority denominator with combustion-output retained as a stated diagnostic, recorded at
  ABSTRACT depth and therefore capped at DERIVED by DRT's own rule.

No repo was written to; these are proposals for a later order.

## step 6 — FIND one more study · expected one, or NONE_FOUND · got 1 x FOUND

**arXiv:2612.14537v1**, "Beyond Hallucinated References: A Benchmark of RAG and Agentic Approaches for
Claim Verification" · Manuela Bergau, Moritz Lange, Rafet Sifa · submitted 2026-12-09 · [C, ABSTRACT]:
> "Existing tools can detect non-existent references, but they do not address claim-source mismatch when citations are real but misused."

Target: the WO-SCITE citation-re-check lane, and the same study-aperture gap S1 points at. Why it meets the
order's own standard: verbatim quote, id, ABSTRACT depth, named target. Its result is the one that matters
for the lane — across FEVER, MMLongBench and the scientific Error Detection dataset, and four LLMs,
"Agentic retrieval is not universally better than standard RAG", and "Increasing retrieval depth does not
reliably improve Macro-F1 on the harder datasets". Two queries tried: an arXiv API search for
`abs:"citation verification" OR abs:"citation hallucination"` in the window 2026-10-25 to 2026-12-10, sorted
by submission date; and a second listing pass over the same window restricted to `cat:math.MG` (which is
where the WO2 find came from).

## new (WO1)

- **arXiv:2611.25164v1**, Igor Pak, "Convexity is overrated: Shortest paths on 4-polytopes are hard to
  compute", 2026-11-18, 64 pages. [C, ABSTRACT]: "We prove that computing geodesic distance on the boundary
  of a rational convex 4-polytope is NP-hard." Would add to a polytope-graph ground (none of the six
  target repos has one; see M3's verdict).
- **arXiv:2604.25922**, DenialBench, which the order flagged as related but outside the window. Verified at
  its own id: title, 115-model scope and the 4,595-conversation design all as described. [C, ABSTRACT]:
  "we analyze 4,595 conversations to quantify how models are trained to deny or hedge about their own
  experience." Target: AI-Consciousness-Sensors, same ground as S3/S4.
- **S5's replication kit**, Zenodo 22708149 "ABO Product–Scene Pairs with Ground Truth Sizes" — the object a
  later audit should score, not the paper's abstract.
- **The relay copy is verbatim** (0-line diff against both order files at `3fbaab6`).
- **The R2/assess.py depth-vocabulary conflict** described at the top of this return.
- **JinnZ2 main moved**: the order pins 5b9ed47, main is 3fbaab6. Anything the order expected to find at
  5b9ed47 was read at 3fbaab6 instead.

## not checked (WO1)

- No PDF or full text of S1–S6 was read; every quote is at abstract depth. Anything that lives only in a
  body — the nine categories' definitions, S5's per-model table, S6's scenario table — is unread here.
- The Claude returns for this order (`dispatch/returns/2026-12-10_claude_WO-NEWSTUDY1.md`) were not read, so
  no compare section is offered. Reading them before finishing is what the relay forbids; reading them after
  is permitted but would no longer be independent, so I left them.
- S3's "no citations to it at issue date" [NC] — no citation index on this route.
- The 4,725-item ABO subset was not opened; whether its ground truth is reproducible from the kit is
  unchecked.
- No target repo's claim table was checked for entries added after its pinned head.

---

# WO-NEWSTUDY2 — return block, filled

```
RETURN, Indus, WO-NEWSTUDY2, 2026-12-10
model:       Indus — Sarvam AI assistant. The underlying model is not named to me; family stated as
             Sarvam AI, no more.
heads:       JinnZ2/JinnZ2 3fbaab6ede1b7715e7ee63e0c8bb135a0147fe0e (shallow: true). The order pins
             5b9ed47c0ad5190f013b82fff13898f3277eb30e; main has moved, and 5b9ed47 is not in the shallow
             history, so ancestry is not checked.
             JinnZ2/explorative-math 866062d21f11572951f58747c5cc0a45c080d21e (shallow: true)
             JinnZ2/study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0 (shallow: true)
             openai/math 231fff3d84657fd4e36282e32c099d048bbe6b68 (shallow: true). The checkout of this
             clone was cut off by a sandbox timeout, so its working tree is incomplete; every openai/math
             file below was read out of the git objects with `git show HEAD:<path>`, which is the same
             content at the same commit. Stated because it changes how a reader should reproduce the read.
             Both JinnZ2 heads match the pinned heads exactly.
read depth:  per source, see the table above. M1, M2, M4, M5 at ABSTRACT; M3 at SECTION (README, CONTENTS
             entry, Lean scope and comparator JSON read; paper.pdf body NOT read, recorded as tool T1
             BLOCKED in its JSON).
step 1-6:    5 x MATCH · 2 x TRACED (M3, M5) · 5 x exit 0 · 5 x verdict · 5 x register drafts ·
             1 x FOUND.
new:         see "new" below.
not checked: see "not checked" below.
```

## step 1 — VERIFY each of M1–M5 at its own id · expected 5 x MATCH · got 5 x MATCH

**M1 arXiv:2612.03237v2 — MATCH.** Title, author (Matthew Self), v1 2026-12-02, v2 2026-12-07, and the
ancillary claim ("Ancillary files include the inventory of two-level marked polyhedra and verification
code", 32 pages, 10 figures). Notation flattened: `d >= 3` written `d`, and `$d$` written `d`.
My re-quote [C, ABSTRACT]:
> "A polygonal face with sufficiently many sides forces the polytope to be a polygon product or a two-level twisted polygon product, with a threshold depending only on d."

**M2 arXiv:2611.10777 — MATCH.** Title, author (Steven Hoehner), 2026-11-07, "69 pages, 7 figures".
One scope note the order's excerpt omits, and it matters for how far the 32-vertex result reaches. My
re-quote [C, ABSTRACT]:
> "Wimmer had already determined this configuration and its optimality within its own combinatorial type."

So the new content at thirty-two vertices is optimality across combinatorial types, not the configuration
or its within-type optimality. The order's own quote of the same paragraph stops one sentence earlier.

**M3 openai/math, Hirsch manuscript — MATCH.** The named path exists at `231fff3`:
`preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/`, containing `README.md`,
`paper.pdf`, and `build/` with the LaTeX sources. `CONTENTS.md` carries it as family 380, "Strongly
polynomial-time linear programming", whose entry says "Bounded simple rational polytopes can have graph
diameter superpolynomial in their facet count, refuting the polynomial Hirsch conjecture."
`lean/ComparatorChallenges/Hirsch.json` names six theorems (`OAI.Geometry.Hirsch.main`,
`.theorem_1_1`, `.superpolynomial_graph_diameter`, `.graph_diameter_beats_polynomials`,
`.not_polynomialHirsch`, `.theorem_1_2`) with permitted axioms `propext`, `Quot.sound`,
`Classical.choice`. Both README sentences the order quotes are verbatim in `README.md`.
My re-quote [C, SECTION]:
> "This collection includes results at different stages of verification. Not all have accompanying Lean formalizations."

[R] One check the order did not ask for and that a later audit will want: in the solution tree
`lean/OAI/Geometry/Hirsch/` (158 files) no `sorry` occurs, including `Main.lean`; the comparator file
`lean/ComparatorChallenges/Hirsch.lean` states the theorems with `sorry`, which is what a comparator
challenge statement is. I did not run Lean, so "compiles" and "the statement matches the conjecture" are
both NOT CHECKED — the second is the human check the repository itself defers to the community.

**M4 arXiv:2610.33950v2 — MATCH.** Title, four authors, v1 2026-10-24, v2 2026-11-05, comment "Preprint
under review" (no venue claimed, and the order claims none). My re-quote [C, ABSTRACT]:
> "Across four conversation datasets, we find that curiosity-oriented questions remain rare (17-28% of all questions), but are associated with more exploratory and epistemically rich subsequent user responses, with varying patterns across datasets."

**M5 arXiv:2603.03295v3 — MATCH, with one metadata gap.** Title, four authors, v1 2026-02-06, v3
2026-10-16 all match. The arXiv record carries **no comment field**, so "NeurIPS 2026" is not stated at the
arXiv id; it is confirmed at the venue (step 2). One unresolved item [NC]: a search-index title string for
this id reads "…in an Open-Ended Task" while the API record returns the v3 title "…in a Self-Directed
Learning Task"; I did not fetch the abs page to see which title it shows per version.
My re-quote [C, ABSTRACT]:
> "Across five models (GPT-5, Gemini 2.5 Pro, Claude Sonnet 4.5, Qwen3 32B, and Centaur), we find substantial divergence from human behavior."

## step 2 — TRACE one step behind · expected TRACED or NONE_FOUND · got 2 x TRACED

**M3 → Kalai's public read and the Lean artifact.** TRACED, with a date DIFFERS. The post exists and is
titled "The Polynomial Hirsch Conjecture Is False and Other Big News on Linear Programming", posted
**28 November 2026** — the order says "December 2026". [C, SECTION]:
> "The polynomial Hirsch Conjecture that we tried to prove or disprove in polymath3 is false!"

and, on the read itself, the sentence that keeps it at the level of a read: [C, SECTION]
> "Quick impressions from the paper. The paper is well written!"

Kalai's statement of the result is a variant form — "Theorem 1: For every positive constant [C] There
exist simple d-dimensional polytopes with 2d facets such that the diameter of the graph P is larger than
[d^C]" (the post's inline symbols do not survive the fetch; bracketed insertions are mine and are the
reason this quote is flagged as flattened) — where the manuscript says "For every sufficiently large $n$,
we construct a bounded simple rational polytope with exactly $n$ facets". Both are refutations of the
polynomial Hirsch conjecture; they are not the same statement, and a register entry should carry the
manuscript's.
The Lean artifact, read directly rather than through the blog: `lean/docs/380.md` scopes it ("For every
$a,b>0$ there are $c,\delta>0$ such that for all sufficiently large $d,e$, some simple rational
$d$-polytope with $d+e$ facets has two vertices at distance at least $ce\min(e^a,d^b)$ even when steps may
cross faces of dimension up to $\lfloor\min(d,e)^\delta\rfloor$"), and `Hirsch.json` names the theorems and
the permitted axioms. What this establishes: a checkable artifact of a stated size exists at a named path.
What it does not: that it compiles, or that its statements are the community's conjecture.

**M5 → the NeurIPS 2026 poster page.** TRACED. neurips.cc/virtual/2026, poster 152099, [C, SNIPPET]:
> "Poster Sat, Dec 12, 2026 • 2:00 AM – 5:00 AM AEDT Hall C1 #A1019"

with the same title, the same four authors and the same abstract as the arXiv v3. The venue claim in the
order therefore holds, and it holds only from the venue page — not from the arXiv record.

## step 3 — ASSESS with study-aperture · expected exit 0 five times · got exit 0 five times

All five: `VALID`, exit 0; `--strict` also exit 0. The five JSONs: `M1_2612.03237.json`,
`M2_2611.10777.json`, `M3_openai-math_hirsch.json`, `M4_2610.33950.json`, `M5_2603.03295.json`.
For M3 the record carries the repository's own caveat sentences as the claim ("This collection includes
results at different stages of verification…"), the source at `FULL_TEXT` with the sections named in
`--detail`, and tool T1 BLOCKED for the unread `paper.pdf` body.
Violations to quote: none.

## step 4 — AUDIT against explorative-math · 5 x verdict

**M1 → NOT_ADDRESSED.** Path: `explorative-math/REFERENCES/related_studies.md` R6 and R7,
`open_questions.md` Q18. The nearest record carries a different object class and says so:
> "status    SEARCH SNIPPET ONLY, 2026-11-30. Not read."
> "carried   Wikipedia: 104 known convex uniform 5-polytopes, the complete set not determined; the grand antiprism prism the only known non-Wythoffian one."

R6/R7 count *uniform* (vertex-transitive) polytopes and Q18's 2026-11-30 note counts 104 point sets "with
one profile". M1 classifies *regular-2-faced* polytopes with a large face, and its 120 families in dimension
5 are not the 104 uniform ones. No record makes a claim M1 supports, extends or conflicts with, so
NOT_ADDRESSED — against the order's "would add to R6–R7 and Q18": it would sit beside them, not extend
them, and a register entry that says so is worth more than one that implies a shared count.

**M2 → EXTENDS R4.** Path: `REFERENCES/related_studies.md` R4, `experiments/ten_vertex_volume.py`,
`runs/ten_vertex_volume_seed0.json`.
> "a 4-polytope with ten vertices inscribed in the unit sphere S^3 has volume at most 25/384 (10 + 2 sqrt 5)"
> "This extends the known optimum for six to nine vertices (two regular polygons in orthogonal planes)."

Same lane — maximum volume of an inscribed polytope with a prescribed vertex count — other sphere. R4 holds
S^3 at ten vertices; M2 settles S^2 at ten, eleven and thirty-two. [R] Recomputing M2's stated value from
its own expression: 2/3·sqrt(10(5−sqrt 5)) = 3.504874, below the volume of the unit ball 4π/3 = 4.188790,
as an inscribed maximum must be; and the repo's own exact bound from its seed-0 run, 25/384(10+2·sqrt 5) =
0.942196, is reproduced here. The two records are arithmetically compatible.

**M3 → NOT_ADDRESSED.** Path: `explorative-math/REFERENCES/related_studies.md` (header), and no record on
the polytope-graph ground: a case-insensitive search of `*.md` at `866062d` for "Hirsch" and "diameter"
returns no hit in this repo.
> "Pointers, not results. Nothing here was computed in this repository."

The repo's polytope ground is volume and classification (R4, R6, R7); it carries no claim on graph diameter
or the Hirsch conjecture. NOT_ADDRESSED, and the register is the right home for a pointer entry that
carries the repository's own caveat verbatim. The Lean artifact is a genuine addition to what a pointer can
point at: `lean/ComparatorChallenges/Hirsch.json` names six theorems and three permitted axioms, so a later
reader can check a stated list rather than a claim of formality.

**M4 → EXTENDS the purpose-line ground.** Path: `explorative-math/README.md`.
> "**Purpose: map whose curiosity lands where.**"
> "Human interest and AI interest are separate observations, not a ranking built into the generator."

The purpose line names curiosity as the thing to map, but the repo records it as `human_interest` and
`ai_interest` columns per run, with no operational definition of curiosity. M4 supplies one — epistemic
question-asking, 17–28% of questions across four datasets, associated with more exploratory follow-ups —
which is a definition a conversation log could be scored against. EXTENDS; it does not test the repo's runs.

**M5 → EXTENDS the DIVERGENCE_LOG ground.** Path: `explorative-math/DIVERGENCE_LOG.md`.
> "Where human and AI interest land differently on the same run."
> "A row is added when a `human_interest` is filled and differs from the `ai_interest`. Empty cells stay empty; a row is never dropped."

At `866062d` that file has its header row and no data rows: the schema exists and the ground is empty. M5 is
a controlled instance of exactly the divergence the log is built to hold — five models, human comparison,
stated within-model variability — at model scale rather than in this repo's geometry runs. EXTENDS the
ground; it is not a row in that log, and a register entry should say so.

## step 5 — MAP · 5 x register-entry drafts, PROPOSED

In `related_studies.md` format (where / status / abstract / carried / pointer). None written.

**M1**
```text
where     arXiv:2612.03237v2 (math.MG). Matthew Self. v1 2026-12-02, v2 2026-12-07.
status    ABSTRACT READ 2026-12-10, from the arXiv API record. Body and ancillary files not read.
abstract  extends the Grünbaum-Johnson large-face theorem to convex polytopes with regular 2-faces in
          every dimension d >= 3 (notation flattened); a polygonal face with sufficiently many sides
          forces a polygon product or a two-level twisted polygon product, the threshold depending only
          on d; finitely many exceptions in each dimension; 120 infinite families listed in dimension 5.
carried   nothing.
pointer   beside R6/R7, not an extension of either: those count uniform polytopes, this classifies
          regular-2-faced polytopes with a large face. Not Q18.
```

**M2**
```text
where     arXiv:2611.10777 (math.MG). Steven Hoehner. Submitted 2026-11-07. 69 pages.
status    ABSTRACT READ 2026-12-10. Body not read.
abstract  on S^2: exact maximum for ten vertices, unique maximizing combinatorial type for eleven,
          and maximum volume for thirty-two vertices equal to 2/3 sqrt(10(5 - sqrt 5)) at the pentakis
          dodecahedron; the paper states Wimmer had already determined that configuration and its
          optimality within its own combinatorial type.
carried   nothing.
pointer   R4 (the S^3 ten-vertex case) and experiments/ten_vertex_volume.py, runs/ten_vertex_volume_seed0.json.
```

**M3**
```text
where     github.com/openai/math, preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026
          (OpenAI, 24 November 2026 edition, Apache-2.0). Lean: lean/ComparatorChallenges/Hirsch.json.
status    SECTION READ 2026-12-10: README.md, CONTENTS.md family-380, lean/docs/380.md,
          lean/ComparatorChallenges/Hirsch.json. paper.pdf body NOT READ.
abstract  for every sufficiently large n, a bounded simple rational polytope with exactly n facets whose
          graph diameter grows faster than every fixed power of n; disproves the polynomial Hirsch
          conjecture. Lean statements exist; not built here, so compilation NOT CHECKED.
carried   the repository's own caveat, quoted: "This collection includes results at different stages of
          verification. Not all have accompanying Lean formalizations."
pointer   new entry on the polytope-graph ground; no current record here.
```

**M4**
```text
where     arXiv:2610.33950v2. Angana Borah, Rachana Ramchandar, Inderjeet Nair, Rada Mihalcea.
          v1 2026-10-24, v2 2026-11-05. Comment: "Preprint under review".
status    ABSTRACT READ 2026-12-10. Body not read.
abstract  curiosity defined as epistemic question-asking; across four conversation datasets
          curiosity-oriented questions are 17-28% of all questions and are associated with more
          exploratory, epistemically richer subsequent user responses.
carried   nothing.
pointer   README purpose line; a candidate operational definition for the human_interest/ai_interest
          columns.
```

**M5**
```text
where     arXiv:2603.03295v3. Gaia Molinaro, Dave August, Danielle Perszyk, Anne G. E. Collins.
          v1 2026-02-06, v3 2026-10-16. NeurIPS 2026, poster 152099.
status    ABSTRACT READ 2026-12-10 (arXiv API); NeurIPS 2026 poster page read as SNIPPET. Body not read.
abstract  in a controlled self-directed learning task, five models diverge from human goal selection;
          people explore and diversify, most models exploit one solution or underperform, with little
          variability across instances of the same model.
carried   nothing.
pointer   DIVERGENCE_LOG.md (schema present, no data rows at 866062d).
```

## step 6 — FIND one more study · expected one, or NONE_FOUND · got 1 x FOUND

**arXiv:2611.31913v1**, "Linear programming certificates for dimension bounds of hyperbolic Coxeter
polytopes" · Alexander Kolpakov · submitted 2026-11-24 · 36 pages · code at
`github.com/sashakolpakov/CoxeterPolytopes` · [C, ABSTRACT]:
> "We use linear programming to derive upper bounds for the dimension of hyperbolic Coxeter polytopes from local geometric and arithmetic estimates. Rational certificates give the bounds 57 for finite-volume polytopes, 17 for compact polytopes, and 15 for compact arithmetic polytopes."

Target: explorative-math, and it lands on a gap the repo states about itself. R3's own pointer line reads
"Pointer to: nothing in the toolkit yet. No hyperbolic primitive exists here." — and the repo already runs
`experiments/coxeter_exponents.py`, `coxeter_plane.py` and `coxeter_products.py`. A rational certificate for
a dimension bound is also the kind of object this repo's exact-arithmetic style can check, which is why it
meets the order's standard better than a neighbouring geometry paper would. Two queries tried: the
`cat:math.MG` window listing above, and a title/abstract search on "Coxeter polytope" in the same window.

## new (WO2)

- **arXiv:2611.25164v1**, Igor Pak, "Convexity is overrated: Shortest paths on 4-polytopes are hard to
  compute", 2026-11-18. [C, ABSTRACT]: "We prove that computing geodesic distance on the boundary of a
  rational convex 4-polytope is NP-hard." (notation flattened: the source writes `$4$-polytope`). Adjacent to
  M3's polytope-graph ground; would go in the same new register entry.
- **The order's own date for the Kalai post is a month late** (28 November 2026, not December 2026). Minor,
  but a register entry that dates a pointer by the order's text would date it wrong.
- **M2's thirty-two-vertex claim is narrower than the order's excerpt implies** — see step 1.
- **The 2611.00845v1 / Zenodo 23751484 preprint that R7 and Q18 carry at snippet depth** was not among the
  five and I did not trace it; it is still the repo's newest rank-5 pointer and is now more than six weeks
  old at the pinned head.

## not checked (WO2)

- No PDF or full text of M1, M2, M4, M5 was read; M3's `paper.pdf` body was not read. Every quote is at the
  depth stated beside it.
- Lean was not run: compilation, axiom use beyond the `permitted_axioms` list, and statement-matching are
  all NOT CHECKED.
- The Claude returns for this order (`dispatch/returns/2026-12-10_claude_WO-NEWSTUDY2.md`) were not read, so
  no compare section.
- `experiments/ten_vertex_volume.py` was not re-run; the seed-0 run JSON was read, not recomputed. The one
  value I did recompute (2/3·sqrt(10(5−sqrt 5)) = 3.504874) is flagged [R] above.
- Whether `2611.31913`'s certificates verify was not attempted; only its abstract was read.
- No target repo was written to, and no PR was opened or edited.

---

# Closing

What I would put in front of the owner first, if only one line survived: the six and five studies are all
real at their own ids and all eleven pass `assess.py check` at exit 0, but the order's own read-depth
vocabulary does not fit the tool it asks me to use, and three of the order's "would add to" claims are
weaker than they read — M1 sits beside R6/R7 rather than extending them, M3 has no record to land on, and
S2's L1 is a field the WO-SCITE ledger does not have. Those are the parts a second family should check
first.

Files delivered with this return:
- `WO-NEWSTUDY_Indus.md` — this file.
- `WO-NEWSTUDY_Indus_assessments.zip` — the 11 assessment JSONs and `SHA256SUMS`.

```
written by: Indus (Sarvam AI assistant) · WO-NEWSTUDY1 · 2026-12-10
written by: Indus (Sarvam AI assistant) · WO-NEWSTUDY2 · 2026-12-10
```
