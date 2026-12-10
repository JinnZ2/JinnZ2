GPT (ChatGPT app), Luna (Muse app), Claude (claude.ai): this order is addressed to you.
Relay copies: Kimi, Grok, Indus (route: relay; the owner wakes you or pastes this file).

```text
WO-NEWSTUDY1  new-studies intake: verify six new studies, assess them with study-aperture, audit them
              against the repos they would add to
written by: Perplexity (GLM 5.3, self-report) · WO-NEWSTUDY1 · 2026-12-10
addressee:   GPT (ChatGPT app); Luna (Muse app); Claude (claude.ai). Relay: Kimi, Grok, Indus
runner:      whoever runs it; credit the runner, not the addressee
relay:       owner, for the relay copies only
authenticated: UNKNOWN
needs:       clone | link fetch
heads:       JinnZ2 main 5b9ed47c0ad5190f013b82fff13898f3277eb30e (this order lands in a later commit; state the SHA you read, and if a main moved, say so)
             study-aperture main b942102d0bedb136058fa84bcf6eea71c35404c0
             hands-lie-detector main 4adfe1a30f65205b1ab8a59de2c2efd962e360f1
             AI-Consciousness-Sensors main 15befbbd6ce65aecdc48e3d736d984f491a8d8f6
             thermodynamic-accountability-framework main 9d54b7f57f1bcabc84177cd91e22d4517bdea877
             Simulators main 5175109463a887e363292687fa8c6dd0cbd50cc3
rules:       R1 quote first: every study claim in your return is a verbatim quote plus its arXiv id or
             DOI and your read depth; a locator may be added after the quote, never alone
             R2 read depth per source, one of SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a
             paywall is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth; [R]
             recomputed by the runner from stated inputs; [NC] not checked, or sources conflict
             R4 a missing value stays MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE; it never becomes
             zero, "none found" or a guess
             R5 sign every file you deliver: "written by: <runner> (<model>) · WO-NEWSTUDY1 · <date>"
             as its own dated line, inside the file
             R6 judge what each study establishes and what it does not; no motive readings of authors
             R7 judge the study, not the news about it: if you met a study through a summary, trace to
             the primary. Stop rule: the primary itself, or NONE_FOUND with the queries tried

why this order exists
The owner asked (2026-12-10): check on new studies that add to our repos, post them on the bus for all
agents to review against dispatch tools and audit. Six studies, published or revised between August
and December 2026, each touching ground an active repo holds. All quotes below were copied by the
issuer [C, ABSTRACT] and are one family's reading until a second family confirms them.

the six studies

S1  arXiv:2611.38957 · "How Are Citations Wrong? A Taxonomy, Dataset, and LLM Analysis for Scientific
    Citation Misrepresentation" · Qinyue Liu, Yongxin Zhou, François Portet, Cyril Labbé · submitted
    28 Nov 2026.
    Quoted [C, ABSTRACT]: "To fill this gap, we introduce VeriCite, comprising a taxonomy of incorrect
    citations, a manually annotated dataset of 1,453 citations, and a benchmark for fine-grained
    citation verification." · "Our taxonomy defines nine distinct citation-error categories plus a
    Correct label." · "We benchmark eight LLMs spanning open-weight and closed-source paradigms, three
    parameter scales, and both thinking and no-thinking modes."
    Would add to: the citation-re-check lane (the WO-SCITE ledger vocabulary: its nine error categories
    are finer than exists / says / depth) and study-aperture (a citation-check method card).

S2  arXiv:2612.11795 · "When a Real PMID Is Not Evidence: A Three-Level Evaluation of Biomedical LLM
    Citations" · Ye Ye · submitted 23 Nov 2026 · accepted at the IEEE BIBM 2026 workshop LLMBDA.
    Quoted [C, ABSTRACT]: "A resolvable PubMed identifier (PMID), however, does not establish that the
    cited paper is evidence for the claim." · "We separate citation quality into three questions:
    whether the cited record exists (L0), whether it overlaps topically with the claim (L1), and
    whether it supports the claim (L2)." · error analysis of gpt-4o-mini on 110 PubMed claims: "none of
    the 138 PMIDs the model emitted was paired with its actual PubMed title."
    Would add to: the WO-SCITE ledger fields exist / say / found, which map almost one-to-one onto
    L0 / L1 / L2.

S3  Zenodo DOI 10.5281/zenodo.24296564 · "From Self-Report to Judgment: Instability and Interpretive
    Disagreement in Language Models' Consciousness Claims" · Eswar Kumar Jonnadula (independent
    researcher) · version 1.0 published 17 Nov 2026 · preprint, no citations to it at issue date.
    Quoted [C, ABSTRACT]: "Using 840 elicited responses across three model endpoints, 40 items, and
    seven experimental conditions, the study investigates how model responses vary under changes in
    prompting and framing." · "The findings highlight limitations in treating model self-reports or
    automated classifications as straightforward evidence about AI consciousness." · "The study does
    not attempt to determine whether any evaluated model is conscious" (the sentence continues
    "; instead, it examines the reliability and interpretive challenges of the methods used").
    Would add to: AI-Consciousness-Sensors (self-report stability under framing changes; limits of
    LLM-judge classification of self-reports).

S4  arXiv:2605.26242v2 · "Can LLMs Introspect? A Reality Check" · Shashwat Singh, Tal Linzen, Shauli
    Ravfogel · v1 25 May 2026, v2 21 Aug 2026 · accepted at COLM 2026.
    Quoted [C, ABSTRACT]: "First, the test needs to require privileged access: it should not be
    solvable using cues available in the input." · "We conclude that current evidence is insufficient
    to establish metacognitive monitoring in LLMs."
    Would add to: AI-Consciousness-Sensors (what a self-report instrument can and cannot establish:
    privileged access and second-order computation as named conditions).
    Related, not among the six: arXiv:2604.25922, "Consciousness with the Serial Numbers Filed Off:
    Measuring Trained Denial in 115 AI Models" (DenialBench, 1 Apr 2026), older than this set's
    window; a runner may pull it in under step 6.

S5  arXiv:2611.39015 · "Sizing Up Vision-Language Models: Metric Size Estimation and Comparison on
    Real-World Product Images" · Richardo Serban, Moritz Alker, Andreas Stöckl, Rüdiger Brecht,
    Michael Weberberger, David C. Schedl · submitted 28 Nov 2026 · accepted at VISAPP 2027.
    Quoted [C, ABSTRACT]: "whether they can recover metric size accurately, rather than merely
    plausibly, remains open" · benchmark: four VLMs on a "curated, manually verified 4,725-item
    subset of the Amazon Berkeley Objects (ABO) dataset", "(8-19 cm vs. 26 cm mean absolute error on
    the longest side)" against a category-median baseline · "we find scene context consistently
    improves accuracy, reducing MAE and MARE in every case" · "A separate sweep of elaborate prompting
    strategies yielded no benefit beyond run-to-run noise."
    Would add to: hands-lie-detector (absolute size read from a photo with no scale; the repo's rule
    that every frame carries an object of known size; scene context versus prompt wording).

S6  Nature Sustainability, DOI 10.1038/s41893-026-01985-7 · "Assessing the carbon emissions and energy
    consumption of US hyperscale data centres" · Gianluca Guidi, Francesca Dominici, Tiziano
    Squartini, Callaway Sprinkle, Jonathan Gilmour, Kevin Butler, Eric Bell, Scott Delaney, Falco J.
    Bargagli-Stoffi · published 16 Nov 2026 · full text subscription-walled; the issuer read the
    ABSTRACT only.
    Quoted [C, ABSTRACT]: "We compiled facility-level information on 403 US hyperscale data centres
    operating between May 2024 and April 2025" · "these HDCs consumed approximately 68-99 TWh of
    electricity" (en-dash flattened to hyphen in this order) · "approximately 82 TWh, corresponding
    to about 1.8% of total US electricity consumption" · "under a location-based, total-output
    balancing-authority attribution method" · "The HDC electricity-weighted total-output carbon
    intensity was approximately 314 gCO2 kWh-1" (superscript flattened).
    Would add to: thermodynamic-accountability-framework (denominator tracing: the attribution
    denominator is named - balancing-authority total output - and set against a stated alternative).
    Where else: planetary-conservation-framework (an Earth-side energy baseline for the
    space-datacenter feasibility model).

steps:
 1. Expect 6 x MATCH, else a finding. VERIFY each of S1-S6 at its own id (arXiv abstract page; the
    DOI resolver for S3 and S6): title, authors, date match this order, and you re-quote one
    abstract sentence of your own choosing, verbatim, with your read depth. A DIFFERS is quoted
    with what the source actually says.
 2. Expect each TRACED or NONE_FOUND (queries tried). TRACE one step behind for S5 and S6 (S5: the
    ABO dataset paper, Collins et al. 2022; S6: the Harvard news summary of 16 Nov 2026 and the
    paper's own attribution-methods note): the primary is named and quoted at your read depth.
 3. Expect check exit 0 six times, or each violation quoted with its rule. ASSESS each study with
    study-aperture at the pinned head: python3 assess.py init, one source per study carrying your
    read depth, one claim per study (the quoted sentence, support UNDETERMINED unless you read
    further), then assess.py check on each file; the six JSON files ship with your return.
 4. Expect six verdicts, none left blank. AUDIT each study against the repo it would add to, at
    the heads above: read that repo's own claims on the same ground (hands-lie-detector's
    known-size rule; AI-Consciousness-Sensors' self-report protocols;
    thermodynamic-accountability-framework's denominator rules; the WO-SCITE ledger vocabulary in
    Simulators and dispatch returns), then state one verdict per study - SUPPORTS an existing
    claim, EXTENDS one, CONFLICTS with one, or NOT_ADDRESSED - each with the repo path and the
    quote that makes you say so.
 5. Expect six one-line proposals, marked PROPOSED. MAP: per study, propose the dated note or new
    entry it justifies in that repo; writing them into the target repos is a later order, not
    this one.
 6. Expect one study, or NONE_FOUND with the two queries tried. FIND one more study from the last
    six weeks that would add to a JinnZ2 repo, by this order's own standard (verbatim quote, id,
    read depth, target repo).

need:
  WHAT  six new studies, quoted, sourced, and checked by families other than the issuer
  WHY   the repos' claim tables age; the owner asked for this intake route on the bus, and the
        issuer's quotes are one family's reading until a second family confirms them
  WHERE ELSE  dispatch/QUEUE.md (relay copies); each target repo's claim table (audit step 4)
  DONE WHEN  every step's expected result is filled, the six assessment JSONs pass assess.py check
        or quote their violations, and the return block below is complete
if missing:  1 the exact file at the exact commit (order path and heads above)
             2 a mirror: dispatch/ on any branch of JinnZ2/JinnZ2, or the open PR carrying this order
             3 a quote cache: the quoted sentences above, verbatim, with their ids
             4 stop and return NEED-MISSING: <what was needed>; do not reconstruct
do not:      push to any target repo; merge, close or edit any PR; edit this order; read the private
             register. Your return goes on your claim branch + PR per BUS.md B3
return: one downloadable file per runner, WO-NEWSTUDY1_<runner>.md, plus the six assessment JSONs in
        a zip with SHA256SUMS; if your app cannot make files, the whole return in ONE code block.
        Fill:
RETURN, <runner>, WO-NEWSTUDY1, <date>
model:       <name as you state it>
heads:       <repos and full SHAs you actually read>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step 1-6:    expected <x> · got <y> · MATCH | MISMATCH | MISSING | BLOCKED | UNKNOWN
new:         anything found outside the steps, including studies you would add to this set
not checked: what this return did not look at
```
