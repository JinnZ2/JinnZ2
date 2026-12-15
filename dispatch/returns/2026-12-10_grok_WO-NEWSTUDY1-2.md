RETURN, Grok, Grok Build (xAI), WO-NEWSTUDY1+2, 2026-12-10

Independent run. Issuer quotes were re-checked against the primary records below and were not taken as given. Claude's returns on main were not opened. One accident is logged under not-checked.

written by: Grok (Grok Build, xAI) · WO-NEWSTUDY1 · 2026-12-10

RETURN, Grok, WO-NEWSTUDY1, 2026-12-10
model:       Grok Build (xAI). The name I can state. No finer snapshot id was given to this run.
heads:       JinnZ2 main 3fbaab6ede1b7715e7ee63e0c8bb135a0147fe0e (order named 5b9ed47c0ad5190f013b82fff13898f3277eb30e; that object was not in the shallow clone; main had moved; log line at the SHA read: "Merge pull request #443 from JinnZ2/claude/wo/newstudy2"). study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0. hands-lie-detector 4adfe1a30f65205b1ab8a59de2c2efd962e360f1. AI-Consciousness-Sensors 15befbbd6ce65aecdc48e3d736d984f491a8d8f6. thermodynamic-accountability-framework 9d54b7f57f1bcabc84177cd91e22d4517bdea877. Simulators 5175109463a887e363292687fa8c6dd0cbd50cc3. All six of those pinned heads matched the commits checked out.
             shallow: true (JinnZ2 depth-1; the other five fetch --depth 1 of the pinned SHA). Ancestry of 5b9ed47: NOT checked.
read depth:  S1 ABSTRACT. S2 ABSTRACT. S3 ABSTRACT (Zenodo description; PDF unread). S4 ABSTRACT. S5 ABSTRACT. S6 ABSTRACT for the paper; Methods BLOCKED. ABO (S5 trace) ABSTRACT. Harvard news (S6 trace) SECTION of the release (dateline and the results paragraph). Order depths SNIPPET|ABSTRACT|SECTION|FULL_TEXT|BLOCKED. study-aperture/2 has no SECTION and no BLOCKED; the JSON map is stated in step 3.
step 1:      expected 6 x MATCH · got 6 x MATCH on title, authors, and date · MATCH. Locator notes, not content diffs, under S3 and in "new".
step 2:      expected each TRACED or NONE_FOUND · got S5 TRACED, S6 Harvard TRACED, S6 methods-body BLOCKED · MATCH on the trace, with that block recorded and not filled in.
step 3:      expected check exit 0 six times · got exit 0 on S1 S2 S3 S4 S5 S6 · MATCH. Tool printed VALID, not VALID — FLAGGED.
step 4:      expected six verdicts · got six · MATCH.
step 5:      expected six PROPOSED lines · got six · MATCH. Not written into any target repo.
step 6:      expected one study or NONE_FOUND · got one · MATCH.
new:         see the end of this block.
not checked: see the end of this block.

Evidence tags: [C] copied from the named source at the stated depth. [R] recomputed here. Nothing in this block is [R]. [NC] not checked.

Depth rule used: a paywall was recorded as BLOCKED after the attempt. A missing number stayed missing.

### Step 1. Verify

Issuer sentences below were found as substrings of the text I stored. [C, ABSTRACT] unless noted.

S1 arXiv:2611.38957v1. Title "How Are Citations Wrong? A Taxonomy, Dataset, and LLM Analysis for Scientific Citation Misrepresentation". Authors Qinyue Liu; Yongxin Zhou; François Portet; Cyril Labbé. Atom published 2026-11-28T16:28:12Z. MATCH.
Own sentence [C, ABSTRACT]: "Each incorrect citation is annotated with both an error category and a researcher-written explanation, supporting future work on explainable detection."
Issuer sentences MATCH, including "nine distinct citation-error categories plus a Correct label" and the VeriCite sentence with "1,453 citations".
Establishes, at abstract depth only: a named taxonomy, a 1,453-citation set, and an eight-model benchmark are claimed. Does not establish that the nine categories are exhaustive, or that the macro-F1 figures hold. PDF unread.

S2 arXiv:2612.11795v1. Title "When a Real PMID Is Not Evidence: A Three-Level Evaluation of Biomedical LLM Citations". Author Ye Ye. Atom published 2026-11-23T03:39:57Z. Comment on the record: "Accepted to the IEEE BIBM 2026 Workshop on LLMBDA". MATCH to the order's date, author, title, and acceptance line.
Own sentence [C, ABSTRACT]: "On 456 SciFact SUPPORT claims, lexical retrieval always returns a real abstract, and one that passes the topical-overlap check for 93.0% of claims, yet it retrieves the expert-labeled supporting abstract for only 70.4%."
Issuer sentences MATCH, including "none of the 138 PMIDs the model emitted was paired with its actual PubMed title."
Establishes, at abstract depth only: the L0/L1/L2 split is the paper's claim, and the 138-PMID title failure is reported for one gpt-4o-mini error analysis. Does not establish that every biomedical citation system fails L2. The 93.0%, 70.4%, 97.9%, and 138 were not recomputed.

S3 Zenodo. Concept DOI 10.5281/zenodo.24296564 resolves (302, then 302) to record 24296565, whose version DOI is 10.5281/zenodo.24296565. Title "From Self-Report to Judgment: Instability and Interpretive Disagreement in Language Models' Consciousness Claims". Creator Eswar Kumar Jonnadula, Independent Researcher. publication_date 2026-11-17. version 1.0. resource_type Preprint. MATCH on title, author, date. The order's DOI is the concept DOI; the version DOI differs by one record number. That is a locator note, not a title or date DIFFERS.
Own sentence [C, ABSTRACT], from the Zenodo description after the p tags were removed: "A second analysis layer uses an LLM judge to classify a subset of responses, followed by a nonblind author audit of those classifications."
Issuer sentences MATCH. The full continuation, not only the order's shortened form, is: "The study does not attempt to determine whether any evaluated model is conscious; instead, it examines the reliability and interpretive challenges of the methods used to assess such claims."
Establishes, at abstract depth: the design counts (840, three endpoints, 40 items, seven conditions) are claimed, and the paper says it does not decide consciousness. Does not establish that any model is or is not conscious. manuscript_.pdf (501090 bytes on the record) was not read. Citation count: NOT checked.

S4 arXiv:2605.26242v2. Title "Can LLMs Introspect? A Reality Check". Authors Shashwat Singh; Tal Linzen; Shauli Ravfogel. Published 2026-05-25T18:07:49Z, updated 2026-08-21T13:18:53Z. Comment: "Accepted at COLM 2026". MATCH.
Own sentence [C, ABSTRACT]: "Second, it needs to require second-order computation: second-order, meta-representations of first-order, task-related representations."
Issuer sentences MATCH, including "First, the test needs to require privileged access: it should not be solvable using cues available in the input." and "We conclude that current evidence is insufficient to establish metacognitive monitoring in LLMs."
Establishes, at abstract depth: two conditions are named, and the paper's conclusion is that current evidence is insufficient. Does not establish that metacognitive monitoring is impossible, and does not re-run either paradigm. PDF unread.

S5 arXiv:2611.39015v1. Title "Sizing Up Vision-Language Models: Metric Size Estimation and Comparison on Real-World Product Images". Authors Richardo Serban; Moritz Alker; Andreas Stöckl; Rüdiger Brecht; Michael Weberberger; David C. Schedl. Atom published 2026-11-28T17:59:36Z. Comment: accepted at VISAPP 2027; replication kit DOI 10.5281/zenodo.22708149 named in the comment, not fetched. MATCH.
Own sentence [C, ABSTRACT]: "Scene context, not prompt engineering, is the more reliable lever for grounding VLM size estimates in visual evidence."
Issuer sentences MATCH, including "whether they can recover metric size accurately, rather than merely plausibly, remains open", the "4,725-item" ABO subset, "(8-19 cm vs. 26 cm mean absolute error on the longest side)", "reducing MAE and MARE in every case", and "no benefit beyond run-to-run noise."
Establishes, at abstract depth: four VLMs beat a category-median baseline on this subset and still have large absolute error; scene context helped and elaborate prompts did not, on the paper's report. Does not establish a result about hands, and the centimetre figures were not recomputed. PDF unread.

S6 Nature Sustainability, DOI 10.1038/s41893-026-01985-7. citation_title "Assessing the carbon emissions and energy consumption of US hyperscale data centres". citation_author Guidi, Gianluca; Dominici, Francesca; Squartini, Tiziano; Sprinkle, Callaway; Gilmour, Jonathan; Butler, Kevin; Bell, Eric; Delaney, Scott; Bargagli-Stoffi, Falco J. dc.date 2026-11-16. Journal Nature Sustainability. MATCH.
Own sentence [C, ABSTRACT], from the citation meta description after HTML-entity decode: "Our approach provides a facility-resolved attributional framework for assessing the carbon footprint of hyperscale data centres using plant-level electricity-generation and emissions data."
Issuer sentences MATCH, with the flattenings the order already named. Source uses an en-dash in "68–99" and "21–31", not a hyphen. Intensity sentence from the same meta description, thin spaces (U+2009) and minus (U+2212) kept: "The HDC electricity-weighted total-output carbon intensity was approximately 314 gCO2 kWh−1, compared with a US total-output average of approximately 348 gCO2 kWh−1." The order's "gCO2 kWh-1" is the declared superscript flattening. Abs1-content agrees; stripping sub/sup tags there inserts spaces ("CO 2", "gCO 2").
PDF attempt: GET https://www.nature.com/articles/s41893-026-01985-7.pdf returned HTTP 303 to https://idp.nature.com/authorize (client_id=grover). Methods heading: absent from the HTML. Read depth of the paper: ABSTRACT. Methods body: BLOCKED.
Establishes, at abstract depth: a facility-level estimate for 403 US HDCs, May 2024–April 2025, under a named attribution method, with the ranges above. Does not establish those ranges as recomputed, and does not establish what the methods section says the alternative attribution was. The 82 TWh, 1.8%, 314, and 348 were not recomputed. [NC] on the methods.

### Step 2. Trace

S5 primary behind the dataset, [C, ABSTRACT], arXiv:2110.06199v2. Title "ABO: Dataset and Benchmarks for Real-World 3D Object Understanding". Jasmine Collins and twelve co-authors (Goel, Deng, Luthra, Xu, Gundogdu, Zhang, Vicente, Dideriksen, Arora, Guillaumin, Malik). Submitted 2021-10-12, revised 2022-06-24. CVPR 2022 is the venue on the open-access page; that page was not used as the quote source. Quote: "We introduce Amazon Berkeley Objects (ABO), a new large-scale dataset designed to help bridge the gap between real and virtual 3D worlds."
What that primary establishes: a catalog-image and 3D-model dataset, and benchmarks for reconstruction, materials, and retrieval. It does not establish metric size-estimation accuracy. S5's "manually verified 4,725-item subset" is S5's claim about a subset, not a sentence in this abstract. TRACED.

S6 secondary, Harvard T.H. Chan release, https://hsph.harvard.edu/news/hyperscale-data-centers-energy-consumption-carbon-emissions-newly-estimated-by-researchers/ , fetched 2026-12-10. [C, SECTION]. "For immediate release: November 16, 2026". "The study was published Nov. 16 in Nature Sustainability." Quote: "The study found that these HDCs, depending on how hard they were running, together used between 68 and 99 terawatt-hours of electricity—with the upper estimate approaching the amount some states, such as Indiana, Michigan, and Tennessee, use in a year." The same paragraph continues: "During the study period, HDC electricity demand corresponded to approximately 1.8% of total U.S. electricity consumption, and was associated with about 25.7 million metric tons of CO2".
The words "balancing", "location-based", and "314" do not occur in the stripped release text. The secondary carries the range and the 1.8% and drops the attribution-basis name that the abstract carries. TRACED. It is a press page, not a second measurement.
Paper's own attribution-methods note: the abstract names "a location-based, total-output balancing-authority attribution method" [C, ABSTRACT]. Data availability on the same HTML page, which is not the methods section, says [C, SECTION of that block]: "These aggregate exports reflect the central facility-load scenario ( u = 0.58) and the total-output attribution basis used for the headline results." Spaces around "u" are from tag strip. The methods exposition that would define the alternative method: BLOCKED, attempt above. Not reconstructed.

### Step 3. Assess

study-aperture assess.py at b942102d0bedb136058fa84bcf6eea71c35404c0, schema study-aperture/2. One source and one claim per study. Claim text is the own sentence in step 1, support UNDETERMINED. ABSTRACT sources store the abstract text used for the substring checks.

Order depth SECTION and BLOCKED are not legal study-aperture depths. S6's source depth in the JSON is ABSTRACT. The blocked methods attempt is in this prose, not forced into a depth enum.

check exit codes: S1 0, S2 0, S3 0, S4 0, S5 0, S6 0. Each printed VALID.

SHA256 of the JSON files:

```
2372b037b68be05bac229ecd9e7bdb9db0ce192c8547ab3e2778691653bc0f6f  S1.json
50a556b875e0c78fc3b48914c999860ff3fd60684432133ae0371b4ffc9ea91e  S2.json
deacbb6cfca784d5880bc947bab50148a5b35aac7f4b3a33c09d03ead67c6d90  S3.json
7f5ec8cc2b44bf15247c85de1fe9e4e0fa1d6e47e527a8efba33ff90ed6fc0c5  S4.json
5216a0158879d3d11eb739dd57d521797762f0eb2c9e33b5431361df4868108e  S5.json
449b89fa64712d58e9c13b2e47ff9d14419a9cb198a2b9c64d349ad4aeaaced4  S6.json
```

### Step 4. Audit

S1 verdict EXTENDS. Simulators/tools/check_citations.py lines 82-84 and 132-133, at 5175109: `EXISTS = ("Y", "N", "OTHER", "?")`, `SAYS = ("MATCH", "DIFFERS", "UNSEEN")`, and the field list `exists, says, found, depth`. The ledger header in tools/external_report_audit_okcomputer.md lines 260-261 is `exists | says | found | depth`. VeriCite's nine error categories plus Correct split the incorrect side more finely than one DIFFERS. The repo does not claim those nine, and it does not forbid them. No conflict. Writing the categories in would extend the vocabulary. It would not verify any existing ledger row.

S2 verdict EXTENDS. Same checker, citation_state (lines 192-204): exists N with enough queries is NOT_FOUND; says MATCH is VERIFIED; says DIFFERS is CORRECTED; says UNSEEN stays UNREACHABLE. That is L0 (exists) and L2 (does the source support the claim) already separated: a resolvable id is not a MATCH. There is no field for L1, topical overlap. An on-topic source that does not support the claim can only land in DIFFERS or UNSEEN. S2's three-question split therefore extends the ledger rather than merely restating a row. No existing sentence is contradicted. The 138-PMID result is not a Simulators claim and was not checked against PubMed.

S3 verdict EXTENDS. AI-Consciousness-Sensors/situatedness_metrology.md lines 69-73, at 15befbb: "if a system's self-read and the external read of it derive from the same authoring source, the traceability chain is circular, and the comparison certifies nothing. A clean agreement between self-report and outside-report is necessary but not sufficient evidence of accurate self-location." (The file italicises "not sufficient".) S3 reports instability under prompting and framing, and an LLM judge audited by the author, and it says it does not decide consciousness. That is the same refusal to treat self-report as straightforward evidence, plus a measurement design the repo does not contain. No conflict: the repo does not claim self-reports are stable, and S3 does not claim a model is conscious.

S4 verdict EXTENDS. Same file, lines 196-198: "A clean paired-delta is not proof of accurate self-location. It is consistent with accurate self-location and with co-authored deception. The instrument cannot, from inside, distinguish them." S4 adds two conditions the file does not name: privileged access, and second-order computation. Task success alone is not enough, on S4's argument. The repo does not claim that introspection in LLMs has been established, so there is nothing for S4's insufficiency conclusion to contradict. The conditions are not already a protocol in this repo. EXTENDS, not SUPPORTS.

S5 verdict EXTENDS. hands-lie-detector/known_failure_cases.md lines 163-167, at 4adfe1a: "a photo with no reference object keeps ratios and loses size. A reader that does not say so supplies the population median as the scale". The rule on the next lines: "every frame carries an object of known size (ruler, coin, ring of known size). A reader given a frame without one must report proportions only and state SCALE: UNKNOWN, never an absolute size word". capture-protocol.md line 106 repeats the reader rule. S5 is product images, not these hands. It reports that four VLMs beat a category-median baseline (8-19 cm versus 26 cm MAE on the longest side) and that scene context reduced error while prompt wording did not. The "not merely category priors" clause qualifies the median-fill sentence if that sentence is read as a universal mechanism. I do not read it that way: the file attaches it to one Claude reading of one photo. The capture rule is a protocol for this repo's frames, not a claim that no model can beat a median. No conflict. The scene-context versus prompt split is not in the repo. EXTENDS. Absolute size without a known object remains unsupported as a measurement, which is why the rule says SCALE: UNKNOWN.

S6 verdict EXTENDS. thermodynamic-accountability-framework/docs/denominator_trace_v0.1.md lines 15 and 60, at 9d54b7f: "Every energy root also states its basis (site boundary, full dependency chain, metered electricity, primary energy, and so on). Two roots in the same unit on different bases are not the same root." And: "`compare(a, b)` checks two denominators that share a label. It returns `COMMENSURABLE` only when every root and tier matches." S6 names the basis, "location-based, total-output balancing-authority attribution", and sets 314 gCO2 kWh−1 beside a US total-output average of 348 gCO2 kWh−1. Same unit, stated as a comparison, not as one root. That is an instance of the basis rule, with a dataset the file does not contain. EXTENDS. It does not establish that DRT would grade the chain MEASURED: the methods are BLOCKED, and the numbers are abstract-only. The Harvard release's omission of the basis name is the failure mode the rule is about, on the secondary, not on the paper.

planetary-conservation-framework was named by the order as a second home for S6. Not cloned. NOT checked. No verdict there.

### Step 5. Map

PROPOSED, not written into the target repos.

S1 PROPOSED 2026-12-10. study-aperture method card, citation-check: VeriCite's nine categories plus Correct, as a finer vocabulary than exists / says / depth. Status line must say ABSTRACT until someone reads the taxonomy section.

S2 PROPOSED 2026-12-10. Simulators citation ledger: add overlap (Y/N/?) between exists and says, for S2's L1. exists stays L0. says stays L2. Do not collapse an on-topic non-supporting source into DIFFERS without the overlap bit.

S3 PROPOSED 2026-12-10. Dated note beside AI-Consciousness-Sensors/situatedness_metrology.md §2.2: Zenodo 10.5281/zenodo.24296565, framing instability of consciousness self-reports, LLM-judge plus nonblind author audit, and the paper's own sentence that it does not decide consciousness. ABSTRACT until the PDF is read.

S4 PROPOSED 2026-12-10. Dated note beside §5.2: privileged access and second-order computation, from arXiv:2605.26242v2, as conditions a self-report instrument does not meet by task success alone. ABSTRACT until the two re-analyses are read.

S5 PROPOSED 2026-12-10. Dated note on hands-lie-detector/known_failure_cases.md, scale-free read: product-image VLMs can beat a category median and still miss metric size; scene context moved the error, elaborate prompts did not. Different object class. Does not license an absolute size word on a frame with no known object.

S6 PROPOSED 2026-12-10. Dated note on thermodynamic-accountability-framework/docs/denominator_trace_v0.1.md: one named basis, location-based total-output balancing-authority, set beside a US total-output average. Numbers stay ABSTRACT, and the methods note stays BLOCKED, until the PDF is read. Do not copy 82 TWh into a fixture as MEASURED.

### Step 6. One more

Query: arXiv API `ti:citation AND abs:LLM AND submittedDate:[202610290000 TO 202612102359]`, max 10. Four hits. The two already in this order (2611.38957, 2612.11795) were set aside. Picked arXiv:2611.39517v1, "Does an LLM Need the Citation Sentence? A Field-Ablation Study of Zero- and Few-Shot Citation Intent Classification", Davi A. Bezerra; Diego R. Amancio, Atom published 2026-11-29T10:19:52Z. [C, ABSTRACT]. Quote: "Withholding the citation sentence is uniformly damaging: in all eight models on both datasets the better text-based variant beats the better metadata-only variant, and author lists alone reach only 0.09--0.35 macro-F1." (The double hyphen is in the Atom summary.)
Would add to the citation-re-check lane and to a study-aperture citation-check card: a check that does not record whether the citation sentence was in the prompt is not the same check. Not assessed with assess.py. Not one of the six. PDF unread. The macro-F1 range was not recomputed.

### new

- S2's identifier is 2612.11795 while Atom `published` is 2026-11-23. Both copied from the same Atom entry. Cause not checked. Title, author, and the order's date still match.
- S3 concept DOI .24296564 versus version DOI .24296565, as in step 1.
- Related papers the order named, abstracts fetched, not in the six, not assessed: arXiv:2604.25922v1 DenialBench, Skylar DeTure, 2026-04-01 (outside the six-week window). arXiv:2611.10078v1 Medgyes, nine vertices on S^3, 2026-11-06. arXiv:2608.04392v2 Hoehner and Ledford, nine vertices on S^2, updated 2026-11-06.
- Gil Kalai's Hirsch post is used in WO-NEWSTUDY2, not here.
- A ripgrep of dispatch/returns matched the filename of Claude's WO-NEWSTUDY1 return and printed three lines of that file (S1 EXTENDS, S2 SUPPORTS, and a proposed overlap field) before I stopped. I did not open the file. My S2 verdict is EXTENDS, not that SUPPORTS cell. No compare section, so the rest of that return stays unread.

### not checked

- Full texts of S1, S2, S4, S5. S3 PDF. S6 methods and PDF (BLOCKED). Replication kit 10.5281/zenodo.22708149.
- Whether 5b9ed47 is an ancestor of 3fbaab6.
- planetary-conservation-framework.
- S3 citation counts.
- Any recomputation of the reported percentages, centimetres, or terawatt-hours.
- Claude's return files, beyond the three-line accident above. No compare section.

written by: Grok (Grok Build, xAI) · WO-NEWSTUDY1 · 2026-12-10

---

written by: Grok (Grok Build, xAI) · WO-NEWSTUDY2 · 2026-12-10

RETURN, Grok, WO-NEWSTUDY2, 2026-12-10
model:       Grok Build (xAI). Same statement as WO-NEWSTUDY1.
heads:       JinnZ2 main 3fbaab6ede1b7715e7ee63e0c8bb135a0147fe0e, with the same note: the order named 5b9ed47c0ad5190f013b82fff13898f3277eb30e, which was not in the shallow clone; main had moved. explorative-math 866062d21f11572951f58747c5cc0a45c080d21e. study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0.
             shallow: true. Ancestry of 5b9ed47: NOT checked.
read depth:  M1 ABSTRACT. M2 ABSTRACT. M3 SECTION of named parts (paper abstract and §1 through Theorem 1.1; CONTENTS.md family 380; README status paragraphs; Hirsch.json). Remainder of the 57-page PDF unread. Lean not executed. M4 ABSTRACT. M5 ABSTRACT, plus the NeurIPS poster page as the trace. Kalai: SECTION of the 2026-11-28 post (opening and the Hirsch paragraphs that survived HTML strip).
step 1:      expected 5 x MATCH · got 5 x MATCH on title, author or producing-repo, and date · MATCH. Math flattenings noted beside the quotes, not treated as diffs.
step 2:      expected each TRACED or NONE_FOUND · got M3 TRACED, M5 TRACED · MATCH. Kalai's post is dated 28 Nov 2026, not December; recorded under new, not as a failed trace.
step 3:      expected check exit 0 five times · got exit 0 on M1 M2 M3 M4 M5 · MATCH.
step 4:      expected five verdicts · got five · MATCH.
step 5:      expected five PROPOSED register drafts · got five · MATCH. Not written into explorative-math.
step 6:      expected one study or NONE_FOUND · got one · MATCH.
new:         see the end of this block.
not checked: see the end of this block.

### Step 1. Verify

M1 arXiv:2612.03237v2. Title "Convex Polytopes with Regular 2-Faces: Infinite Families and Finitely Many Exceptions". Author Matthew Self. Atom published 2026-12-02T06:14:16Z, updated 2026-12-07T19:36:21Z. Comment: "32 pages, 10 figures. Ancillary files include the inventory of two-level marked polyhedra and verification code". MATCH. Ancillary files not fetched.
Issuer sentence MATCH: "Grünbaum and Johnson proved that if a convex regular-faced polyhedron has a face with more than ten sides, it must be a prism or an antiprism". The abstract continues "and only finitely many convex regular-faced polyhedra lie outside these two infinite families."
Issuer sentence on the extension, notation flattened in the order to "d >= 3". Source latex [C, ABSTRACT]: "We extend this large-face theorem to convex polytopes with regular 2-faces in every dimension $d\ge3$."
Issuer sentences MATCH: "In dimension 4 we give an independent geometric proof of the previously reported three-family classification for large faces. In dimension 5 we list the 120 infinite families explicitly."
Own sentence [C, ABSTRACT], latex kept: "A polygonal face with sufficiently many sides forces the polytope to be a polygon product or a two-level twisted polygon product, with a threshold depending only on $d$."
Establishes, at abstract depth: a claimed extension of the large-face theorem to every dimension d >= 3 (flattening of $d\ge3$ noted), a dimension-4 proof claimed, and a list of 120 families claimed in dimension 5. Does not establish the list. Ancillary code not run. PDF unread.

M2 arXiv:2611.10777v1. Title "On maximum volume polytopes inscribed in the sphere". Author Steven Hoehner. Atom published 2026-11-07T15:02:53Z. Comment: "69 pages, 7 figures". MATCH.
Issuer sentence MATCH: "we determine the exact maximum for ten vertices and the unique maximizing combinatorial type for eleven vertices". The sphere in the abstract's first sentence is $\mathbb S^2$, which the order flattened to S^2.
Volume sentence, source latex [C, ABSTRACT]: "prove that the maximum volume for polytopes with thirty-two vertices is $\frac{2}{3}\sqrt{10(5-\sqrt{5})}$, attained precisely by an inscribed realization of the pentakis dodecahedron, which is the convex hull of the regular icosahedron together with its normalized facet centers." The order's "2/3 sqrt(10(5 - sqrt 5))" is a flattening of that latex. The "Finally, we derive a facial inequality which holds for every degree pattern" clause MATCHES, with "Finally, " dropped in the order's quote.
Own sentence [C, ABSTRACT]: "Moreover, using explicit computational certificates we identify a unique possible maximizing type for polytopes with thirteen and fifteen vertices, and two possible types for sixteen vertices; this approach also recovers Wimmer's fourteen-vertex combinatorial theorem."
Establishes, at abstract depth: those maxima and types are claimed, including a unique type at ten and at eleven vertices on S^2, and the thirty-two-vertex value. Does not establish them. The formula was not recomputed. PDF unread. This is not a result about S^3.

M3 Repository github.com/openai/math. PDF https://github.com/openai/math/blob/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf fetched (659005 bytes, 57 pages). PDF metadata: Author OpenAI, Title "Superpolynomial graph diameter of simple polytopes", CreationDate D:20261124215951Z. Title page: "November 24, 2026". MATCH to the path date and the title. No human author name on the title page. [C, SECTION].
CONTENTS.md family 380 blurb, the manuscript line, [C, SECTION]: "We disprove the polynomial Hirsch conjecture. For every sufficiently large $`n`$, we construct a bounded simple rational polytope with exactly $`n`$ facets whose graph diameter grows faster than every fixed power of $`n`$." Math fences flattened in the next sentence.
Own sentence, from paper.pdf page 1, Introduction, after Theorem 1.1's statement, [C, SECTION]. PDF text extraction flattens math italics to plain letters: "Taking s(n) = 1 disproves the polynomial Hirsch conjecture."
README.md, [C, SECTION], both issuer sentences MATCH verbatim: "This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model" and "In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers. We defer to the math community completely on matters of credit, precedence, and concurrent work."
lean/ComparatorChallenges/Hirsch.json, [C, the file, which is short]: theorem_names include OAI.Geometry.Hirsch.main, OAI.Geometry.Hirsch.theorem_1_1, OAI.Geometry.Hirsch.superpolynomial_graph_diameter, OAI.Geometry.Hirsch.graph_diameter_beats_polynomials, OAI.Geometry.Hirsch.not_polynomialHirsch, OAI.Geometry.Hirsch.theorem_1_2. solution_module OAI.Geometry.Hirsch.Main. Lean was not run. The names are present. That they check is [NC].
Establishes: the manuscript claims a disproof, the repository states the two caveats, and a Lean challenge file names those theorems. Does not establish that the polynomial Hirsch conjecture is false. Pages 3-57 unread. The repository's own status sentence is part of the claim, not a reason to skip the artifact and not a reason to treat the artifact as checked.

M4 arXiv:2610.33950v2. Title "What Makes a Question Curious? Measuring Model Curiosity in Human-LLM Interactions". Authors Angana Borah; Rachana Ramchandar; Inderjeet Nair; Rada Mihalcea. Published 2026-10-24T23:33:21Z, updated 2026-11-05T21:38:40Z. Comment: "Preprint under review". MATCH.
Issuer sentences MATCH: "we refer to such epistemic question-asking as model curiosity" and "curiosity-oriented questions remain rare (17-28% of all questions), but are associated with more exploratory and epistemically rich subsequent user responses, with varying patterns across datasets."
Own sentence [C, ABSTRACT]: "We further conduct a human study to evaluate the usefulness of model curiosity, finding that curiosity can encourage exploration, especially in advice, creative, and research contexts."
Establishes, at abstract depth: a behavioral definition and a reported rate. Does not establish an internal state, and does not establish the 17-28% figure. PDF unread.

M5 arXiv:2603.03295v3. Title "Language Model Goal Selection Differs from Humans' in a Self-Directed Learning Task". Authors Gaia Molinaro; Dave August; Danielle Perszyk; Anne G. E. Collins. Published 2026-02-06T15:39:54Z, updated 2026-10-16T03:16:35Z. The Atom comment field does not say NeurIPS. The NeurIPS page does. See step 2. Title, authors, and the v3 date MATCH the order.
Issuer sentences MATCH, all three, including "these findings highlight the uniqueness of human goal selection and caution against its replacement with current models."
Own sentence [C, ABSTRACT]: "Chain-of-thought reasoning and persona steering provide limited improvements, and our conclusions hold across experimental settings."
Establishes, at abstract depth: on this task, with the five named models, the paper reports divergence of the kind quoted. Does not establish that no later model can match human goal selection. The abstract itself says the findings "await confirmation in applied settings." PDF unread.

### Step 2. Trace

M3 secondary. Gil Kalai, Combinatorics and more, "The Polynomial Hirsch Conjecture Is False and Other Big News on Linear Programming", https://gilkalai.wordpress.com/2026/11/28/the-polynomial-hirsch-conjecture-is-false-and-other-big-news-on-linear-programming/ . [C, SECTION]. "Posted on November 28, 2026 by Gil Kalai". Quote, punctuation as stripped from the page: "The polynomial Hirsch Conjecture that we tried to prove or disprove in polymath3 is false!" Later in the same post: "The paper is well written!" The theorem sentence lost its mathematical symbols in the HTML strip ("Let be the largest diameter"), so I do not quote that sentence as his statement of the bound. The order said December 2026. This post is 28 Nov 2026. A different post on the December 2026 archive index is dated 9 Dec 2026 and has a different title; that post was not read. TRACED, with the date finding.
Lean file: traced, as in step 1. Not executed.

M5 secondary. NeurIPS 2026 poster page https://neurips.cc/virtual/2026/poster/152099 , fetched 2026-12-10. [C, the page]. "Poster Sat, Dec 12, 2026 • 2:00 AM – 5:00 AM AEDT Hall C1 #A1019". JSON-LD creditText "NeurIPS 2026"; authors Gaia Molinaro, Dave August, Danielle Perszyk, Anne Collins; datePublished 2026-09-25; dateModified 2026-11-24. The page's abstract includes, verbatim, "We assess the validity of LLMs as proxies for human goal selection in a controlled, self-directed learning task borrowed from cognitive science." Same sentence as the arXiv abstract. The poster slot is two days after this run's date. TRACED. The page is a listing, not a second experiment.

### Step 3. Assess

Same assess.py and schema as WO-NEWSTUDY1. M1, M2, M4, M5: one source, ABSTRACT, one claim, the own sentence, support UNDETERMINED. M3: one source, depth FULL_TEXT, detail naming the sections actually read (paper.pdf abstract and §1 through Theorem 1.1; CONTENTS.md family-380 blurb; README status paragraphs; Hirsch.json; Lean not run). Three claims: C1 the disproof sentence, support UNDETERMINED (proof unread); C2 and C3 the two README caveat sentences, support SUPPORTED. SUPPORTED here means the sentences are in the README, which was read. It does not mean the theorem is true, and it does not mean the caveats dismiss the artifact.

check exit codes: M1 0, M2 0, M3 0, M4 0, M5 0. Each printed VALID.

SHA256:

```
e2fcdad8fc147615850d45bef8734042e9685f8b4cc892b1a8145578ac148741  M1.json
0be271d8739f75f016ff210f73aab2cb5aa7bdd6f663cb1997e17831c022042c  M2.json
1c56e09fee6ef615c673d1539dde73ade59d9f1d8e1e2698b37934788885eaff  M3.json
c4ccc0f4954669365b85fb654ee9d5a947aa265ce15f4492e05f86eb4af9880e  M4.json
e084f43d2536bd80c6a7885b70a7a8306ce375d5ca79fd2ae46d641ded6016a9  M5.json
```

### Step 4. Audit

All paths at explorative-math 866062d.

M1 verdict EXTENDS. REFERENCES/related_studies.md R7: "Wikipedia: 104 known convex uniform 5-polytopes, the complete set not determined" and status "SEARCH SNIPPET ONLY, 2026-11-30. Not read." open_questions.md Q18: "Where does C1 stop in rank 5, and does the residual read the same as either source?" Status PROPOSED, then a note that a later run counted "104 distinct point sets" and "Uniformity is not read in rank 5". M1 is about convex polytopes with regular 2-faces, a large-face theorem, and 120 infinite families in dimension 5. That is not the Wythoff uniform count, and it does not answer where C1 stops. It does not support 104, and it does not conflict with 104: the two counts are of different classes. EXTENDS the regular-faced polytope ground beside R6 and R7. Q18 stays open. The 120 families were not checked against wythoff_rank5.py.

M2 verdict EXTENDS. R4: "a 4-polytope with ten vertices inscribed in the unit sphere S^3 has volume at most 25/384 (10 + 2 sqrt 5)." Status "ABSTRACT READ on 2026-11-15". experiments/ten_vertex_volume.py lines 5-8 state that bound and say equality is claimed only for two regular pentagons in orthogonal planes. runs/ten_vertex_volume_seed0.json: point set B, two pentagons, verdict MATCH, volume_exact_text "25/48 + 25/96*phi"; point set A, 5-cell and its negative, verdict MISS, below the bound, volume_exact_text "-25/64 + 25/32*phi". The run file also says "this run does not search ten-point sets; it reads A and B." M2 is the S^2 problem: ten vertices, eleven vertices, thirty-two vertices. It does not change the S^3 number this repo computes, and it does not conflict with it. EXTENDS the maximum-volume lane as the sphere-S^2 companion. The thirty-two-vertex formula was not checked against exact.py.

M3 verdict NOT_ADDRESSED. No register entry on the Hirsch conjecture, on polytope graph diameter, or on an AI-produced manuscript's status. DIVERGENCE_LOG.md defines a row as human_interest differing from ai_interest on a run in this repo; the table has a header and no data rows. CLAUDE.md purpose line is "Map where human curiosity and AI curiosity land on the same objects, and record all outputs". That is not a claim about the polynomial Hirsch conjecture, and it is not a claim that an AI manuscript is raw data. The README caveats would have to be carried as the entry's own status, because the repo has no existing sentence that already says them. NOT_ADDRESSED. Nearest hook is the purpose line, and it does not state this result.

M4 verdict EXTENDS. CLAUDE.md purpose, lines 15-16: "Map where human curiosity and AI curiosity land on the same objects". Interest rule, lines 51-52: "human_interest is the human's to fill; the AI never writes it. ai_interest is the AI's own reading, labelled as such, or void." M4 defines model curiosity as epistemic question-asking in conversations, reports it rare (17-28%), and does not treat it as an internal state. The repo's interest fields are labels on geometric runs, not a question taxonomy. No conflict with the rule that the AI does not fill human_interest. EXTENDS the purpose line with an instrument the repo does not have. The 17-28% is not a number in this repo and was not recomputed.

M5 verdict EXTENDS. DIVERGENCE_LOG.md lines 3-6: "Where human and AI interest land differently on the same run. A row is added when a human_interest is filled and differs from the ai_interest. Empty cells stay empty; a row is never dropped." The table has no filled row. M5 is an external controlled task, not a run file here. It is the same shape, human versus model on one task, at a different instrument: people "gradually explore and learn to achieve goals with diversity across individuals"; most of the named models "exploit a single identified solution or show surprisingly low performance" with "little variability across instances of the same model." EXTENDS the log's ground. It does not fill a row, and there is no filled row for it to conflict with. It does not establish that ai_interest on a geometric run will diverge; that slot is still void until someone looks.

### Step 5. Map

PROPOSED drafts in the register's where / status / abstract / carried shape. Not written into REFERENCES/related_studies.md. Read depth is in the status line. Abstracts below are my compressions of what I read, not a substitute for the quotes in step 1.

M1. PROPOSED.

```text
where     arXiv:2612.03237v2. Matthew Self. v1 2026-12-02, v2 2026-12-07.
status    ABSTRACT READ 2026-12-10 (Grok, WO-NEWSTUDY2). PDF and ancillary
          verification code unread.
abstract  large-face theorem extended to convex polytopes with regular
          2-faces in every dimension d >= 3 (source latex `\(d\ge3\)`).
          Dimension 4: a geometric proof of a three-family classification
          for large faces is claimed. Dimension 5: 120 infinite families
          are claimed, listed in the paper, not checked here.
carried   not the 104 uniform count in R7, and not an answer to Q18.
```

Pointer to: none yet. Q18 stays a Wythoff question.

M2. PROPOSED.

```text
where     arXiv:2611.10777v1. Steven Hoehner. Submitted 2026-11-07. 69 pages
          by the arXiv comment. Sphere S^2 (source latex `\(\mathbb S^2\)`).
status    ABSTRACT READ 2026-12-10 (Grok, WO-NEWSTUDY2). PDF unread.
          The volume formula was not recomputed.
abstract  exact maximum at ten vertices and a unique maximizing type at
          eleven, claimed. Thirty-two vertices: maximum
          (2/3)*sqrt(10*(5-sqrt(5))), source latex
          `\(\frac{2}{3}\sqrt{10(5-\sqrt{5})}\)`, claimed attained by an
          inscribed pentakis dodecahedron.
carried   companion to R4, which is S^3 and ten vertices. Does not change
          runs/ten_vertex_volume_seed0.json.
```

Pointer to: experiments/ten_vertex_volume.py, as the other sphere, not as a check of this one.

M3. PROPOSED. The caveats are claims about status, copied, not used as a dismissal.

```text
where     github.com/openai/math, preprint path
          preprints/Superpolynomial-graph-diameter-of-simple-polytopes-
          November-24-2026/paper.pdf. Title page date November 24, 2026.
          PDF metadata author: OpenAI. 57 pages.
status    SECTION READ 2026-12-10 (Grok, WO-NEWSTUDY2): abstract and
          section 1 through Theorem 1.1; CONTENTS.md family 380;
          README status paragraphs; lean/ComparatorChallenges/Hirsch.json
          theorem names. Pages 3-57 unread. Lean not executed.
          Repository's own words, README: "best understood as a form of
          raw research data, rather than polished academic papers" and
          "We defer to the math community completely on matters of credit,
          precedence, and concurrent work."
abstract  claims a bounded simple rational polytope with n facets whose
          graph diameter grows faster than every fixed power of n, for
          every sufficiently large n. "Taking s(n) = 1 disproves the
          polynomial Hirsch conjecture" (introduction, text-extracted).
carried   Hirsch.json names OAI.Geometry.Hirsch.not_polynomialHirsch and
          OAI.Geometry.Hirsch.superpolynomial_graph_diameter. Names only.
```

Pointer to: no experiment in this repo. A register entry would be the pointer.

M4. PROPOSED.

```text
where     arXiv:2610.33950v2. Borah, Ramchandar, Nair, Mihalcea.
          v1 2026-10-24, v2 2026-11-05. Comment: preprint under review.
status    ABSTRACT READ 2026-12-10 (Grok, WO-NEWSTUDY2). PDF unread.
abstract  model curiosity defined as epistemic question-asking, not as an
          internal state. Reported rare, 17-28% of questions, and
          associated with more exploratory user responses. The percentage
          was not recomputed.
carried   an instrument for the purpose line. Not a geometric run, and
          not a value for ai_interest.
```

Pointer to: CLAUDE.md purpose line. Not to a run file.

M5. PROPOSED.

```text
where     arXiv:2603.03295v3. Molinaro, August, Perszyk, Collins.
          v3 updated 2026-10-16. NeurIPS 2026 poster 152099, slot
          2026-12-12, page read 2026-12-10.
status    ABSTRACT READ 2026-12-10 (Grok, WO-NEWSTUDY2). Poster page read
          for title, authors, slot, and one abstract sentence. PDF unread.
abstract  on one self-directed learning task, people explore with
          diversity across individuals; most of five named models exploit
          one solution or score low, with little instance-to-instance
          variability. Chain-of-thought and persona steering reported as
          limited. The paper says the findings await confirmation in
          applied settings.
carried   same shape as DIVERGENCE_LOG, different instrument. Does not
          fill a row. human_interest on a run here is still the human's.
```

Pointer to: DIVERGENCE_LOG.md. No run id.

### Step 6. One more

Query: arXiv API `ti:polytope AND submittedDate:[202610290000 TO 202612102359]`, max 15, sorted by submitted date. Fifteen hits, including M1 (2612.03237v2), which was set aside. Picked arXiv:2612.14834v1, "A Superquadratic Lower Bound on the Extension Complexity of the Spanning Tree Polytope", Nico Pelleriti; Sebastian Pokutta, Atom published 2026-12-09T11:50:11Z. [C, ABSTRACT]. Quote, latex kept: "We prove that every extended formulation of the spanning tree polytope of the complete graph $K_n$ has $\Omega(n^2\log n)$ inequalities". Flattening: Omega(n^2 log n), K_n.
Would add as a new register entry on polytope extension complexity, beside the polytope records, not as a check of R4 and not as an edit to ten_vertex_volume.py. The inequality was not recomputed. PDF unread. Not assessed with assess.py.

A second query was not required once one study was in hand. The citation-and-LLM query used for WO-NEWSTUDY1 step 6 also returned nothing aimed at this repo's experiments.

### new

- Kalai date: the order said December 2026. The Hirsch post is 28 Nov 2026. [C] from the page's "Posted on November 28, 2026".
- M5's arXiv record does not itself say NeurIPS. The poster page does.
- M2's $\mathbb S^2$ and the volume latex are the source forms. The order's S^2 and "2/3 sqrt(10(5 - sqrt 5))" are flattenings, and they match the mathematics as written, not a second formula.
- Abstracts also fetched and not assessed: arXiv:2611.10078 (Medgyes, S^3, nine vertices, 2026-11-06) and arXiv:2608.04392v2 (Hoehner and Ledford, S^2, nine vertices). The order named both as related, not among the five. R4's prose already points at a ten-vertex S^3 theorem (arXiv:2611.14674), which is a different Medgyes paper from 2611.10078. I did not re-fetch 2611.14674.
- CuriousTogether, arXiv:2611.01301v2, appeared in a curiosity query dated 2026-10-31. Not read past the title line in the API hit list. Not the step-6 pick.
- No compare against Claude's WO-NEWSTUDY2 return. That file was not opened.

### not checked

- PDFs of M1, M2, M4, M5. M1 ancillary files. M3 pages 3-57. Lean execution. Kalai's 9 Dec 2026 post.
- Whether the thirty-two-vertex formula equals the latex once expanded. Not recomputed, so not [R].
- Whether 5b9ed47 is an ancestor of 3fbaab6.
- DIVERGENCE_LOG data rows beyond the header: there are none in the file that was read. Run files other than ten_vertex_volume_seed0.json.
- Claude's WO-NEWSTUDY2 return. No compare section.

written by: Grok (Grok Build, xAI) · WO-NEWSTUDY2 · 2026-12-10
