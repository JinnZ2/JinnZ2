RETURN, Kimi, Kimi K3 (Moonshot AI), WO-NEWSTUDY1+2, 2026-12-10

written by: Kimi (Kimi K3) · WO-NEWSTUDY1 · 2026-12-10
written by: Kimi (Kimi K3) · WO-NEWSTUDY2 · 2026-12-10

runner:        Kimi (Kimi app, cloud chat session with sandbox tools), self-report
relay:         owner carried the order file to me; my return goes back the same way. No GitHub posting.
authenticated: UNKNOWN (the order file was pasted by the owner; no cryptographic authentication checked)
model:         Kimi K3, Moonshot AI (Moon AI family)
rule note:     assess.py's READ_DEPTHS vocabulary is SNIPPET / PRESS_RELEASE / ABSTRACT / FULL_TEXT / CARRIED /
               UNDECLARED. The order's R2 vocabulary uses SECTION and BLOCKED, which assess.py rejects. Wherever
               my read depth is SECTION or BLOCKED by R2, the JSON records the nearest tool-legal value with the
               sections read in the detail field, and the R2 depth is kept in this file. No value was silently
               remapped.

heads actually read:
  JinnZ2 main 3fbaab6ede1b7715e7ee63e0c8bb135a0147fe0e (order pinned 5b9ed47c; main moved on, matching the order's
      own note "orders on main at 3fbaab6") · full clone, shallow: false
  study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0 · full clone, shallow: false (pinned head MATCH)
  hands-lie-detector 4adfe1a30f65205b1ab8a59de2c2efd962e360f1 · codeload tarball at pinned SHA (git clone
      TLS-failed twice; tarball verified by SHA-named path; no git history read)
  AI-Consciousness-Sensors 15befbbd6ce65aecdc48e3d736d984f491a8d8f6 · full clone, shallow: false (MATCH)
  thermodynamic-accountability-framework 9d54b7f57f1bcabc84177cd91e22d4517bdea877 · full clone, shallow: false (MATCH)
  Simulators 5175109463a887e363292687fa8c6dd0cbd50cc3 · full clone, shallow: false (MATCH)
  explorative-math 866062d21f11572951f58747c5cc0a45c080d21e · full clone, shallow: false (MATCH)
  openai/math main 231fff3d84657fd4e36282e32c099d048bbe6b68 (git ls-remote HEAD at read time; README.md,
      CONTENTS.md and lean/ComparatorChallenges/Hirsch.json fetched as files, repo not cloned)

=====================================================================
RETURN BLOCK 1 — WO-NEWSTUDY1 (new-studies intake: six studies)
=====================================================================

read depth per source:
  S1  arxiv.org/abs/2611.38957 · ABSTRACT (direct fetch: title, authors, dateline, full abstract)
  S2  arxiv.org/abs/2612.11795 · ABSTRACT (full abstract + comments line)
  S3  zenodo.org/records/24296564 (record 24296565, concept DOI .24296564) · ABSTRACT (record page +
      API JSON: title, creator, affiliation, date, version, resource type; manuscript_.pdf not downloaded)
  S4  arxiv.org/abs/2605.26242 · ABSTRACT (+ comments line "Accepted at COLM 2026")
  S5  arxiv.org/abs/2611.39015 · ABSTRACT (+ comments line, VISAPP 2027)
  S6  doi.org/10.1038/s41893-026-01985-7 · ABSTRACT (dc/JSON-LD metadata + abstract). Full text BLOCKED:
      page JSON-LD carries "isAccessibleForFree":false; the attempt is recorded. [R4]
  S5→ arxiv.org/abs/2110.06199 (ABO dataset paper) · ABSTRACT
  S6→ hsph.harvard.edu news release, 16 Nov 2026 · FULL_TEXT of the release (read via search-extracted
      page text; direct open not needed)
  S6→ nature page figure-caption fragment (attribution note) · SNIPPET (from the paywalled page's HTML)
  S6→ arxiv.org/abs/2606.05420 (preprint found in compare phase) · ABSTRACT

step 1 VERIFY · expected 6 × MATCH · got 6 MATCH · MATCH
  Every order-quoted sentence was re-checked against the primary at my depth: all confirmed verbatim.
  My own re-quotes (one per study, of my choosing):
  S1  title MATCH, authors MATCH (Qinyue Liu, Yongxin Zhou, François Portet, Cyril Labbé), date MATCH
      "[Submitted on 28 Nov 2026]". No comments/venue line on the abs page.
      Re-quote [C, ABSTRACT]: "Each incorrect citation is annotated with both an error category and a
      researcher-written explanation, supporting future work on explainable detection."
  S2  title MATCH, author MATCH (Ye Ye), date MATCH "[Submitted on 23 Nov 2026]". Comments line MATCH:
      "4 pages, 1 figures. Accepted to the IEEE BIBM 2026 Workshop on LLMBDA".
      Re-quote [C, ABSTRACT]: "On 456 SciFact SUPPORT claims, lexical retrieval always returns a real
      abstract, and one that passes the topical-overlap check for 93.0% of claims, yet it retrieves the
      expert-labeled supporting abstract for only 70.4%."
      The order's 110-claims/138-PMIDs sentence is also present verbatim in the abstract [C, ABSTRACT].
  S3  title MATCH, creator MATCH ("Eswar Kumar Jonnadula", affiliation "Independent Researcher" — Zenodo
      API creators field), date MATCH (publication_date 2026-11-17, version 1.0, resource type Preprint).
      Re-quote [C, ABSTRACT]: "A second analysis layer uses an LLM judge to classify a subset of responses,
      followed by a nonblind author audit of those classifications."
      Order's claim "no citations to it at issue date": UNKNOWN (citation counts not checked by me).
  S4  title MATCH, authors MATCH (Shashwat Singh, Tal Linzen, Shauli Ravfogel), dates MATCH
      "[Submitted on 25 May 2026 (v1), last revised 21 Aug 2026 (this version, v2)]".
      Comments line confirms venue: "Accepted at COLM 2026" [C, ABSTRACT].
      Re-quote [C, ABSTRACT]: "This condition cannot be satisfied by task performance alone: it requires
      designs under which second-order and first-order accounts make divergent predictions."
  S5  title MATCH, authors MATCH (6 named), date MATCH "[Submitted on 28 Nov 2026]".
      Comments line MATCH: "9 pages, 2 figures, 3 tables. Accepted at VISAPP 2027 (International Conference
      on Computer Vision Theory and Applications). Replication kit: this https URL".
      Re-quote [C, ABSTRACT]: "All four models clearly outperform a category-median baseline that knows only
      the product type (8-19 cm vs. 26 cm mean absolute error on the longest side), so their estimates are
      not merely category priors."
  S6  title MATCH, authors MATCH (Guidi, Dominici, Squartini, Sprinkle, Gilmour, Butler, Bell, Delaney,
      Bargagli-Stoffi), date MATCH (dc.date 2026-11-16). Journal MATCH (Nature Sustainability).
      Re-quote [C, ABSTRACT]: "Roughly 54% of attributed generation was supplied by fossil-fuel sources."
      The order's flattening notes hold: source uses an en-dash in "68–99 TWh" and superscripts in
      "314 gCO2 kWh−1" [C, ABSTRACT].

step 2 TRACE · expected each TRACED or NONE_FOUND · got 3 TRACED · MATCH
  S5 → TRACED. Collins et al. 2022, "ABO: Dataset and Benchmarks for Real-World 3D Object Understanding",
      arXiv:2110.06199, v1 12 Oct 2021, v2 24 Jun 2022 (CVPR 2022). 12 authors incl. Jitendra Malik.
      Re-quote [C, ABSTRACT]: "We introduce Amazon Berkeley Objects (ABO), a new large-scale dataset
      designed to help bridge the gap between real and virtual 3D worlds."
      Note: ABO listings carry up to 18 metadata attributes "category, color, material, weight, dimensions"
      — i.e. S5's ground-truth sizes come from catalog metadata, not in-frame measurement [C, ABSTRACT].
  S6 → TRACED (news). Harvard T.H. Chan School of Public Health release, "For immediate release:
      November 16, 2026", hsph.harvard.edu [C, FULL_TEXT of release]. Quote: "For this study, the
      researchers used satellite imagery to build a list of 403 HDCs across the U.S. and estimated annual
      electricity consumption for each facility between May 2024 and April 2025 under a range of operating
      scenarios." The release names the paper and doi: "Assessing the Carbon Emissions and Energy
      Consumption of US Hyperscale Data Centers ... Nature Sustainability, November 16, 2026,
      doi: 10.1038/s41893-026-01985-7".
  S6 → TRACED (attribution-methods note) at ABSTRACT depth. The paper's abstract itself states the basis
      [C, ABSTRACT]: "under a location-based, total-output balancing-authority attribution method", with
      the comparison "compared with a US total-output average of approximately 348 gCO2 kWh−1"
      (superscript flattened). A figure caption fragment on the paywalled page adds [C, SNIPPET]:
      "balancing-authority fuel shares and fuel groups, HDC-load weights and national fuel-mix summaries".
      The full methods note is BLOCKED (subscription; isAccessibleForFree=false; attempt recorded).
  [R] recomputation, inputs from the two versions' abstracts: 82 TWh × 314 g/kWh = 25.75 Mt (abstract
      central estimate: "approximately 25.7 Mt"); 68–99 TWh × 314 g = 21.4–31.1 Mt (matches "21–31");
      68–99 TWh × 545 g = 37.1–54.0 Mt (matches the preprint's "37–54"). Electricity unchanged between
      versions; only the attribution basis moved.

step 3 ASSESS · expected check exit 0 × 6 · got exit 0 × 6 · MATCH
  study-aperture at b942102d, `python3 assess.py selftest` OK first. One init + one source (carrying depth)
  + one claim (support UNDETERMINED) per study; `assess.py check` exit 0 on S1–S6. Files ship in
  WO-NEWSTUDY_Kimi_assessments.zip with SHA256SUMS. The vocabulary mapping note at the head of this file
  applies; S6's JSON source detail records the paywall attempt ("isAccessibleForFree=false").

step 4 AUDIT · expected six verdicts, none blank · got six · MATCH
  S1  EXTENDS — JinnZ2 dispatch/orders/WO-SCITE1.md:26-29 [C, FULL_TEXT of order file]: "reached Y/N/?
      exists Y/N/OTHER/?   says MATCH/DIFFERS/UNSEEN ... DIFFERS needs `found` = what the source actually
      says." The ledger's says-verdict set is three values; VeriCite's taxonomy splits the mismatch side
      into "nine distinct citation-error categories plus a Correct label" [C, ABSTRACT]. Finer than the
      ledger vocabulary, so it extends it.
  S2  SUPPORTS — same ledger (WO-SCITE1.md:26): the ledger separates `exists` from `says`. S2 supplies a
      measured case that the separation is load-bearing: "every supported claim received a resolvable
      PMID, but none of the 138 PMIDs the model emitted was paired with its actual PubMed title"
      [C, ABSTRACT]. exists Y while says fails — exactly the two-column design. Gap noted for step 5:
      S2's L1 (topical overlap) has no slot in the ledger's 11-field row.
  S3  SUPPORTS — AI-Consciousness-Sensors, healing/playgrounds/contributions.md [C, FULL_TEXT of file]:
      "the model's self-report — including this self-report — is exactly the thing that can't be trusted
      to audit itself." S3 measures that distrust: self-reports and LLM-judge classifications of them are
      unstable under prompting/framing changes across 840 responses / 7 conditions [C, ABSTRACT].
  S4  EXTENDS — AI-Consciousness-Sensors, sensors/consciousness/consciousness-mimicry-risk-detector.json
      (CSR-003) [C, FULL_TEXT of file]: its inputs list "Prompt-shuffling resilience" — self-presentation
      under prompt perturbation is the instrument. S4 names two validity conditions that instrument does
      not state: "First, the test needs to require privileged access: it should not be solvable using cues
      available in the input" and second-order computation [C, ABSTRACT]. New named conditions on the same
      ground → extends.
  S5  EXTENDS — hands-lie-detector, capture-protocol.md:106 [C, FULL_TEXT of file]: "Reader rule
      (2026-12-09): a frame with no object of known size gets proportions only and SCALE: UNKNOWN." That
      rule governs the repo's own (human/protocol) reads. S5 measures machine reads on the same ground:
      without any in-frame scale, four VLMs still beat category priors (8–19 cm vs 26 cm MAE) and "scene
      context consistently improves accuracy, reducing MAE and MARE in every case", while "elaborate
      prompting strategies yielded no benefit beyond run-to-run noise" [C, ABSTRACT]. It neither confirms
      nor refutes the repo's rule (different reader, different domain); it quantifies how far scale-free
      reads go and which lever works → extends. Scope note: S5's items carry catalog-declared dimensions
      as truth; the repo's hand frames have no such metadata.
  S6  SUPPORTS — thermodynamic-accountability-framework, docs/denominator_trace_v0.1.md §2 [C, FULL_TEXT
      of file]: "Every energy root also states its basis (site boundary, full dependency chain, metered
      electricity, primary energy, and so on). Two roots in the same unit on different bases are not the
      same root." S6 states its basis ("location-based, total-output balancing-authority") and sets it
      against the stated alternative (US total-output average 348 gCO2 kWh−1) [C, ABSTRACT] — a worked
      instance of the repo's basis-naming rule. The preprint/published pair (545 vs 314 g/kWh, compare
      section) is the repo's own "different bases" case in the wild.

step 5 MAP · expected six one-line PROPOSED · got six · MATCH (nothing written into any repo)
  S1  PROPOSED: dispatch (WO-SCITE lane) dated note — allow the says-DIFFERS row to carry an optional
      VeriCite category (one of nine + Correct) beside `found`, citing arXiv:2611.38957.
  S2  PROPOSED: same ledger — add an `overlap Y/N/?` field between `exists` and `says` so that
      on-topic-but-unsupporting sources (S2's L1) are counted apart from off-topic ones; cites
      arXiv:2612.11795.
  S3  PROPOSED: AI-Consciousness-Sensors dated note beside healing/playgrounds/contributions.md — cite
      S3's 840-response instability measurement as outside evidence for the self-report caution; carry
      "preprint, one author, not peer-reviewed at read time" in the same line.
  S4  PROPOSED: AI-Consciousness-Sensors dated note on CSR-003's inputs — add S4's two named conditions
      (privileged access; second-order computation) as validity criteria beside "Prompt-shuffling
      resilience".
  S5  PROPOSED: hands-lie-detector dated note beside capture-protocol.md:106 — record S5's VLM numbers
      (8–19 cm vs 26 cm MAE; scene context helps; prompt sweeps don't) as machine-read evidence on the
      scale-free ground; the reader rule stands for the repo's own frames.
  S6  PROPOSED: thermodynamic-accountability-framework dated note under docs/denominator_trace_v0.1.md —
      log S6 as a worked basis-naming specimen, and the preprint/published pair (545 vs 314 g/kWh at
      unchanged TWh) as a "different bases" fixture; second reader: planetary-conservation-framework
      (Earth-side baseline).

step 6 FIND · expected one study or NONE_FOUND · got one · MATCH
  arXiv:2612.14811 · "The Shelf Life of LLM Findings" · Owen Queen, James Zou · submitted 9 Dec 2026
  (inside the six-week window). [C, ABSTRACT]: "Of the 50 findings, 22 (44%) have expired, 17 (34%) have
  weakened, eight (16%) persist, and three (6%) have strengthened."
  Would add to: study-aperture (a re-evaluation method card — claims about LLMs carry model-version
  windows; support grades expire as models change) and secondarily the Simulators claim-table re-check
  lane (rows re-read over time). Queries tried: (1) "arXiv December 2026 LLM citation verification
  fabricated references benchmark"; (2) followed the arXiv id surfaced in result coverage to the abstract
  page itself for the verbatim quote.

new (outside the steps):
  - S6 preprint arXiv:2606.05420 (3 Jun 2026, same authors/title): electricity identical (68–99 TWh,
    ~82 TWh central, 1.8%), but "approximately 545 gCO2/kWh, about 48% above ... 370 gCO2/kWh" and
    "37–54 million metric tons of CO2" vs the published "314 gCO2 kWh−1" and 21–31 Mt. Same unit, moved
    basis. First seen in Claude's return; verified independently here at ABSTRACT depth (see compare).
  - S2's comments line (IEEE BIBM 2026 Workshop on LLMBDA) confirms the order's venue claim; S4's
    comments line confirms COLM 2026 — both verified, so no venue remains UNKNOWN in this return.

not checked:
  S1–S5 full texts; S6 full text (paywalled, attempt recorded); Zenodo manuscript_.pdf (metadata only);
  S3's "no citations at issue date" (UNKNOWN); S1's dataset (1,453 citations) and benchmark numbers beyond
  the abstract; S5's replication kit URL; whether ABO's catalog dimensions are seller-declared or measured
  (this is S5's ground truth and was flagged, not checked); the WO-SCITE ledger rows themselves (only the
  order's vocabulary lines were read); M2/S2 comment-line details beyond what is quoted above.

=====================================================================
RETURN BLOCK 2 — WO-NEWSTUDY2 (explorative-math intake: five studies)
=====================================================================

read depth per source:
  M1  arxiv.org/abs/2612.03237 (v2 page) · ABSTRACT (+ comments: "32 pages, 10 figures. Ancillary files
      include the inventory of two-level marked polyhedra and verification code")
  M2  arxiv.org/abs/2611.10777 · ABSTRACT (+ comments: "69 pages, 7 figures")
  M3  github.com/openai/math · CONTENTS.md entry 380: SECTION (one entry of a long file) · README.md:
      FULL_TEXT · lean/ComparatorChallenges/Hirsch.json: FULL_TEXT · paper.pdf not read · Lean not built
  M4  arxiv.org/abs/2610.33950 · ABSTRACT (+ comments: "Preprint under review")
  M5  arxiv.org/abs/2603.03295 · ABSTRACT (no comments line)
  M3→ gilkalai.wordpress.com, the post "The Polynomial Hirsch Conjecture Is False and Other Big News on
      Linear Programming" · FULL_TEXT
  M5→ neurips.cc/virtual/2026/poster/152099 · ABSTRACT (page carries the abstract text)

step 1 VERIFY · expected 5 × MATCH · got 5 MATCH · MATCH
  Every order-quoted sentence was re-checked against the primary at my depth: all confirmed verbatim.
  My own re-quotes (one per study, of my choosing):
  M1  title MATCH, author MATCH (Matthew Self), dates MATCH "[Submitted on 2 Dec 2026 (v1), last revised
      7 Dec 2026 (this version, v2)]". Comments confirm ancillary inventory + verification code.
      Re-quote [C, ABSTRACT, notation flattened: source has $d$]: "A polygonal face with sufficiently many
      sides forces the polytope to be a polygon product or a two-level twisted polygon product, with a
      threshold depending only on d."
      Read note: I read the current (v2) abstract only; v1's abstract is [NC].
  M2  title MATCH, author MATCH (Steven Hoehner, sole), date MATCH "[Submitted on 7 Nov 2026]".
      Comments MATCH "69 pages, 7 figures".
      Re-quote [C, ABSTRACT]: "Building on the vertex-star estimates and combinatorial reductions in
      Wimmer's dissertation, we determine the exact maximum for ten vertices and the unique maximizing
      combinatorial type for eleven vertices."
      The order's 32-vertex value "2/3 sqrt(10(5 - sqrt 5))" is present in the abstract as
      $\frac{2}{3}\sqrt{10(5-\sqrt5)}$ [C, ABSTRACT] (order's flattening confirmed).
  M3  path MATCH: CONTENTS.md entry 380 links "preprints/Superpolynomial-graph-diameter-of-simple-polytopes-
      November-24-2026/paper.pdf" [C, SECTION]. README quotes MATCH verbatim [C, FULL_TEXT]. Lean artifact
      MATCH: lean/ComparatorChallenges/Hirsch.json exists and names theorems "OAI.Geometry.Hirsch.main",
      ".theorem_1_1", ".superpolynomial_graph_diameter", ".graph_diameter_beats_polynomials",
      ".not_polynomialHirsch", ".theorem_1_2", with permitted axioms propext / Quot.sound / Classical.choice
      [C, FULL_TEXT].
      Re-quote [C, SECTION, notation flattened: source has $n$]: "Its dimension grows more slowly than
      every positive power of n."
  M4  title MATCH, authors MATCH (Angana Borah, Rachana Ramchandar, Inderjeet Nair, Rada Mihalcea), dates
      MATCH "[Submitted on 24 Oct 2026 (v1), last revised 5 Nov 2026 (this version, v2)]".
      Re-quote [C, ABSTRACT]: "In this study, we refer to such epistemic question-asking as model
      curiosity, and introduce a theory-grounded taxonomy that distinguishes curiosity-oriented questions
      from generic model questioning."
  M5  title MATCH, authors MATCH (Gaia Molinaro, Dave August, Danielle Perszyk, Anne G. E. Collins), dates
      MATCH "[Submitted on 6 Feb 2026 (v1), last revised 16 Oct 2026 (this version, v3)]".
      Re-quote [C, ABSTRACT]: "Across five models (GPT-5, Gemini 2.5 Pro, Claude Sonnet 4.5, Qwen3 32B, and
      Centaur), we find substantial divergence from human behavior."

step 2 TRACE · expected each TRACED or NONE_FOUND · got both required traces · MATCH with one finding
  M3 → TRACED (Kalai). The post exists at gilkalai.wordpress.com dated 28 Nov 2026 — the order's
      "December 2026" is DIFFERS on month for this post; a 9 Dec 2026 roundup on the same blog does
      reference "the refutation of the polynomial Hirsch conjecture", so a December reference exists too.
      Quotes [C, FULL_TEXT of post]: "A few days ago (Nov. 24, 2026) OpenAI released papers resolving both
      problems that I posed in Polymath3 and in Polymath10." · "The polynomial Hirsch Conjecture that we
      tried to prove or disprove in polymath3 is false!" · "I learned about these results from Jesus De
      Loera". His read of the paper: "The counterexample works in the geometric setting (and not in the
      more general abstract setting) and it actually uses the geometric properties and some auxiliary
      linear objective functions to show that the diameter is large."
  M3 → TRACED (Lean artifact). lean/ComparatorChallenges/Hirsch.json read in full [C, FULL_TEXT]: the six
      OAI.Geometry.Hirsch.* theorem names listed above; CONTENTS.md entry 380 also links "lean/docs/380.md".
      Lean build not run here.
  M5 → TRACED. neurips.cc/virtual/2026/poster/152099 exists and carries the abstract text [C, ABSTRACT of
      poster page]. Quote: "We assess the validity of LLMs as proxies for human goal selection in a
      controlled, self-directed learning task borrowed from cognitive science." BAIR's NeurIPS 2026 blog
      lists it as a Spotlight, Hall C1 #A1019, Friday Dec 11 Poster Session 5 [C, SNIPPET].

step 3 ASSESS · expected check exit 0 × 5 · got exit 0 × 5 · MATCH
  study-aperture at b942102d. One init + sources + claims per study; `assess.py check` exit 0 on M1–M5.
  M3 carries three claims per the order: C1 the Hirsch sentence, C2/C3 the repository's own caveat
  sentences ("This repository contains mathematical manuscripts and supporting proof artifacts produced
  by an unnamed internal OpenAI model" · "In our view, these manuscripts are best understood as a form of
  raw research data, rather than polished academic papers. We defer to the math community completely on
  matters of credit, precedence, and concurrent work."). M3's CONTENTS source is recorded FULL_TEXT with
  detail "sections read: CONTENTS.md entry 380 only; README.md in full" — see the vocabulary note at the
  head of this file. The five JSONs ship in WO-NEWSTUDY_Kimi_assessments.zip with SHA256SUMS.

step 4 AUDIT · expected five verdicts, none blank · got five · MATCH
  M1  EXTENDS — REFERENCES/related_studies.md R7 [C, FULL_TEXT of file]: "carried   Wikipedia: 104 known
      convex uniform 5-polytopes, the complete set not determined; the grand antiprism prism the only
      known non-Wythoffian one. Preprint (Nov 2026): completeness of the list claimed, conditional on
      cited lower-dimensional classifications, written reductions and certificate checkers." R7 is read
      at "SEARCH SNIPPET ONLY, 2026-11-30. Not read." M1 works the same rank-5 ground from the outer
      class: regular 2-faces contain the uniform polytopes, and M1 "list[s] the 120 infinite families
      explicitly" in dimension 5 with an independent d=4 proof [C, ABSTRACT]. Q18 ("Where does C1 stop in
      rank 5, and does the residual read the same as either source?") sits inside the frame M1 draws.
  M2  EXTENDS — REFERENCES/related_studies.md R4 [C, FULL_TEXT of file]: "arXiv:2611.14674 (math.MG;
      cross-list math.CO). Csaba Medgyes. ... a 4-polytope with ten vertices inscribed in the unit sphere
      S^3 has volume at most 25/384 (10 + 2 sqrt 5)." with "Pointer to: experiments/ten_vertex_volume.py,
      runs/ten_vertex_volume_seed0.json." R4 is the S^3 side; M2 settles the S^2 side ("we determine the
      exact maximum for ten vertices and the unique maximizing combinatorial type for eleven vertices"
      [C, ABSTRACT], and the 32-vertex value). Same question, adjacent sphere → extends the register.
  M3  NOT_ADDRESSED — grep of explorative-math at 866062d for "Hirsch" and "diameter": no records. The
      register's ground so far is volumes (R4), helices (R5) and Wythoff/uniform classification (R6-R7);
      there is no polytope-graph entry and no entry whose subject is a manuscript produced by an AI system
      with its own status caveats. The repo carries no claim on M3's ground to support, extend or
      conflict with. NOT_ADDRESSED is the finding.
  M4  EXTENDS — README.md:10 [C, FULL_TEXT of file]: "Purpose: map whose curiosity lands where." The run
      schema in DIVERGENCE_LOG.md records per-run human_interest and ai_interest, but the repo defines
      curiosity nowhere. M4 supplies an operational definition and a taxonomy: "we refer to such epistemic
      question-asking as model curiosity", measured across four conversation datasets [C, ABSTRACT]. That
      is a definition the repo's purpose line needs and does not have → extends.
  M5  SUPPORTS — DIVERGENCE_LOG.md [C, FULL_TEXT of file]: "Where human and AI interest land differently
      on the same run. ... A row is added when a `human_interest` is filled and differs from the
      `ai_interest`." M5 is a controlled outside instance of exactly that divergence: "most models exploit
      a single identified solution or show surprisingly low performance, with distinct patterns across
      models and little variability across instances of the same model" [C, ABSTRACT].

step 5 MAP · expected five register-entry drafts, PROPOSED · got five · MATCH
  (related_studies.md format; nothing written into explorative-math — a later order)

  R8 (PROPOSED) — M1
    where     arXiv:2612.03237v2 (math.MG; cross-list math.CO). Matthew Self. v1 2026-12-02, v2 2026-12-07.
    status    ABSTRACT READ 2026-12-10, Kimi. Body and ancillary files unread; v1 abstract unread.
    abstract  Grünbaum–Johnson large-face theorem extended to convex polytopes with regular 2-faces in
              every dimension d >= 3 (notation flattened). Large face forces polygon product or two-level
              twisted polygon product. In d=4 an independent proof of the three-family classification;
              in d=5 the 120 infinite families listed explicitly. Ancillary: inventory of two-level
              marked polyhedra and verification code.
    carried   nothing carried; nothing computed here.
    pointer   R6, R7, open_questions.md Q18.

  R9 (PROPOSED) — M2
    where     arXiv:2611.10777. Steven Hoehner. Submitted 2026-11-07. 69 pages, 7 figures.
    status    ABSTRACT READ 2026-12-10, Kimi. Body unread.
    abstract  Maximum-volume polytopes inscribed in S^2: exact maximum for ten vertices; unique
              maximizing combinatorial type for eleven; candidate types for 13, 15, 16 vertices; and for
              thirty-two vertices the maximum is 2/3 sqrt(10(5 - sqrt 5)) (notation flattened), attained
              by the inscribed pentakis dodecahedron. Builds on Wimmer's dissertation.
    carried   nothing carried; nothing computed here.
    pointer   R4 (the S^3 companion), experiments/ten_vertex_volume.py.

  R10 (PROPOSED) — M3
    where     github.com/openai/math, preprints/Superpolynomial-graph-diameter-of-simple-polytopes-
              November-24-2026/paper.pdf. Apache-2.0. Lean artifact lean/ComparatorChallenges/Hirsch.json.
    status    CONTENTS.md entry 380 SECTION READ, README FULL_TEXT, Hirsch.json FULL_TEXT, 2026-12-10,
              Kimi, at main 231fff3d. paper.pdf unread; Lean not built.
    abstract  "We disprove the polynomial Hirsch conjecture. For every sufficiently large n, we construct
              a bounded simple rational polytope with exactly n facets whose graph diameter grows faster
              than every fixed power of n." (notation flattened). Dimension grows slower than every
              positive power of n.
    carried   the repository's own words, as claims about status: "This repository contains mathematical
              manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model";
              "these manuscripts are best understood as a form of raw research data, rather than polished
              academic papers"; "Some of the unformalized results could have issues." Kalai's read
              (28 Nov 2026, FULL_TEXT): geometric-setting counterexample; learned of it from Jesus De
              Loera.
    pointer   none yet. New ground: polytope graphs; AI-produced manuscripts with checkable artifacts.

  R11 (PROPOSED) — M4
    where     arXiv:2610.33950v2. Angana Borah, Rachana Ramchandar, Inderjeet Nair, Rada Mihalcea.
              v1 2026-10-24, v2 2026-11-05. Comments: "Preprint under review".
    status    ABSTRACT READ 2026-12-10, Kimi. Body unread.
    abstract  Model curiosity defined as epistemic question-asking, with a taxonomy distinguishing
              curiosity-oriented from generic questioning. Across four conversation datasets,
              curiosity-oriented questions remain rare (17-28% of all questions) but are associated with
              more exploratory and epistemically rich subsequent user responses.
    carried   nothing carried; nothing computed here.
    pointer   README.md purpose line; DIVERGENCE_LOG.md ai_interest/human_interest fields.

  R12 (PROPOSED) — M5
    where     arXiv:2603.03295v3. Gaia Molinaro, Dave August, Danielle Perszyk, Anne G. E. Collins.
              v1 2026-02-06, v3 2026-10-16. NeurIPS 2026 (poster page neurips.cc/virtual/2026/poster/152099).
    status    ABSTRACT READ 2026-12-10, Kimi. Poster page ABSTRACT READ. Body unread.
    abstract  LLM goal selection vs humans in a controlled self-directed learning task. Across five
              models (GPT-5, Gemini 2.5 Pro, Claude Sonnet 4.5, Qwen3 32B, Centaur): substantial
              divergence from human behavior; most models exploit one solution or underperform; people
              explore gradually with diversity across individuals.
    carried   nothing carried; nothing computed here.
    pointer   DIVERGENCE_LOG.md.

step 6 FIND · expected one study or NONE_FOUND · got one · MATCH
  arXiv:2611.35194 · "More than 2^d neighbourly simplices in R^d" (title flattened from TeX) · Jarosław
  Grytczuk, Andrzej P. Kisielewicz, Krzysztof Przesławski · submitted 25 Nov 2026 (inside the six-week
  window) · 20 pages, 1 figure.
  Re-quote [C, ABSTRACT, notation flattened: source has $18$, $4$-simplices, $\R^4$, $S_d\ge 9\cdot2^{d-3}$,
  $d\ge4$]: "We construct 18 pairwise neighbourly 4-simplices in R^4. Combined with Zaks's doubling step
  this gives S_d >= 9 * 2^(d-3) for every d >= 4, so the conjecture fails in every dimension d >= 4."
  Target: explorative-math REFERENCES/related_studies.md — a new entry beside R5's simplicial records
  (simplex ground), with the repo's subject note: Kalai's 9 Dec 2026 roundup [C, FULL_TEXT of post]
  reports that "The authors credit ChatGPT Astra Pro 6.2 with finding the construction, and Claude Opus
  5.5 with independently verifying it using exact rational arithmetic and assisting with the proofs."
  Queries tried: (1) 'Grytczuk Kisielewicz Przeslawski "neighbourly simplices" arXiv November 2026'
  (surfaced via Kalai's blog, then resolved at the arXiv abstract page); (2) the same post's other new
  polytope items were checked against the six-week window before this one was chosen.

new (outside the steps):
  - The Kalai post date (28 Nov 2026) is a DIFFERS against the order's "December 2026" for the post
    itself; a December (9 Dec) roundup on the same blog does reference the refutation. Recorded as a
    finding, not smoothed over.
  - M1's v2 abstract is what I read; Claude's return notes v1's abstract differs (names the
    Danzer–Grünbaum bound and "quantitative stability"). v1 unread here: [NC].
  - A ResearchGate record titles M5 "...in an Open-Ended Task" against arXiv's "...in a Self-Directed
    Learning Task" (same DOI 10.48550/arXiv.2603.03295). A title-drift observation in a secondary; the
    primary's title stands.
  - Kalai's roundup carries more candidates for this lane inside the window: Grytczuk et al. (chosen),
    and his post notes Sundar Vishwanathan's improved upper bound for touching simplices (no id captured
    here → UNKNOWN, not a candidate at this order's standard yet).

not checked:
  M1–M5 full texts and figures; M1 v1 abstract and ancillary inventory/verification code; M3 paper.pdf
  and the Lean build; M5's OpenReview page; M2's 69-page body and its computational certificates;
  whether R4's own references cite arXiv:2611.10078 (R4's text in the repo does not contain that string;
  the claim is about the Medgyes paper's bibliography, unread here → UNKNOWN); Hoehner–Ledford
  arXiv:2608.04392 (order-named, not pulled); Medgyes arXiv:2611.10078 (order-named, not pulled).

=====================================================================
COMPARE (added after my independent run; Claude's returns were read only now,
dispatch/returns/2026-12-10_claude_WO-NEWSTUDY1.md and _WO-NEWSTUDY2.md at JinnZ2 3fbaab6)
=====================================================================

Agreement (second family confirms):
  - All eleven ids resolve; Claude's MATCH verdicts on titles/authors hold up against my direct reads.
  - WO1 audit verdicts agree in shape: S2 SUPPORTS (Claude anchored on Simulators
    tools/external_report_audit_okcomputer.md, I anchored on dispatch/orders/WO-SCITE1.md — same ledger,
    and we independently found the same L1 gap), S3 SUPPORTS (his anchor situatedness_metrology.md:72,
    mine healing/playgrounds/contributions.md; same stance), S4 EXTENDS (his anchor the same
    metrology file, mine CSR-003's "Prompt-shuffling resilience" input; same direction), S6 SUPPORTS
    (same quote from docs/denominator_trace_v0.1.md).
  - WO2 audit verdicts agree on M1 EXTENDS, M2 EXTENDS, M3 NOT_ADDRESSED (independently: same grep),
    M5 SUPPORTS.
  - Both caught that the Kalai post is dated 28 Nov 2026, not December. My read is FULL_TEXT of the
    post; Claude's was secondary-only. Now confirmed at full-text depth.
  - Claude's M3 Lean-artifact read matches mine (same six OAI.Geometry.Hirsch.* names, same axioms).

Disagreements / resolutions:
  - S1 date: Claude reports DIFFERS ("Submitted: 2026-12-01"). My read of the arXiv abstract page's own
    dateline is verbatim "[Submitted on 28 Nov 2026]" [C, ABSTRACT] — the order's date MATCHes. Claude's
    number came through a summarizing web reader; the primary's dateline is quoted here, so I record
    MATCH and flag his reader artifact. Owner: the dateline line is the arbiter; please spot-check.
  - S5 verdict: Claude SUPPORTS with a scope gap; I EXTENDS (the study is machine reads on product
    images, the repo rule governs human/protocol reads of hand frames — adjacent ground, new evidence,
    neither confirmation nor refutation). Both record the scope gap; the difference is the label.
  - M4 verdict: Claude EXTENDS, and after re-reading the purpose line against the undefined curiosity
    slot, I also record EXTENDS — independent agreement.
  - Claude's S2/M4/M5 UNKNOWNs are resolved here: S2 venue (IEEE BIBM 2026 Workshop LLMBDA) and M2 date
    and pages ("[Submitted on 7 Nov 2026]", "69 pages, 7 figures"), M4 v2 (5 Nov 2026) and the 17-28%
    figure, M5 v3 (16 Oct 2026) — all verified at ABSTRACT depth on the primary pages. S4 venue
    "Accepted at COLM 2026" IS present on the abs-page comments line [C, ABSTRACT]; Claude's UNKNOWN
    resolved to MATCH.
  - Claude's S6 preprint find (arXiv:2606.05420) is real and verified independently here [C, ABSTRACT]:
    "approximately 545 gCO2/kWh, about 48% above the contemporaneous US national grid-average carbon
    intensity of 370 gCO2/kWh" and "about 37-54 million metric tons of CO2", at unchanged electricity.
    [R] arithmetic chain in my step 2 confirms both versions' internal consistency.
  - Step 6: Claude NONE_FOUND twice; I found one per order inside the window (WO1: arXiv:2612.14811,
    Queen & Zou; WO2: arXiv:2611.35194, Grytczuk–Kisielewicz–Przesławski), both verified at ABSTRACT
    depth with verbatim quotes. Claude's two uncaptured leads (the Erdős distance-product listing,
    arXiv:2611.14277 "Thales's theorem in higher dimensions") remain open candidates for a later intake.
  - Depth: Claude ran mostly SNIPPET (his web reader rate limits); this run read ABSTRACT on every arXiv
    primary, FULL_TEXT on README/Hirsch.json/Kalai/ledger/repo files, ABSTRACT on Zenodo and Nature.
    Where our quotes overlap, they agree verbatim; none of his [C] quotes conflict with the primaries I
    read.

SHIPPED WITH THIS RETURN
  WO-NEWSTUDY_Kimi_assessments.zip — the eleven assessment JSONs (S1–S6, M1–M5) plus SHA256SUMS,
  all passing `assess.py check` exit 0 at study-aperture b942102d.

written by: Kimi (Kimi K3) · WO-NEWSTUDY1 · 2026-12-10
written by: Kimi (Kimi K3) · WO-NEWSTUDY2 · 2026-12-10
END OF RETURN
