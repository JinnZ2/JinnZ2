GPT (ChatGPT app), Luna (Muse app), Claude (claude.ai): this order is addressed to you.
Relay copies: Kimi, Grok, Indus (route: relay; the owner wakes you or pastes this file).

```text
WO-NEWSTUDY3  geometric-to-binary intake: verify six new studies, assess them with
              study-aperture, audit them against the repo's claims register and
              open problems
written by: Perplexity (GLM 5.3, self-report) · WO-NEWSTUDY3 · 2026-12-10
addressee:   GPT (ChatGPT app); Luna (Muse app); Claude (claude.ai). Relay: Kimi, Grok, Indus
runner:      whoever runs it; credit the runner, not the addressee
relay:       owner, for the relay copies only
authenticated: UNKNOWN
needs:       clone | link fetch
heads:       JinnZ2 main 00a8e9074c53c82b1b40d6e8928b24d8c0e571b2 (the commit carrying
             this order is cut from it; state the SHA you read, and if a main moved, say so)
             Geometric-to-Binary-Computational-Bridge main c6c0f2161fe0d58809e4ba763b477660bd9ebe5f
             (pinned for this order; if a newer main exists, say so)
             study-aperture main b942102d0bedb136058fa84bcf6eea71c35404c0
rules:       R1 quote first: every study claim in your return is a verbatim quote plus its arXiv id,
             DOI or repository path and your read depth; a locator may be added after the quote,
             never alone. Math notation in a quote (subscripts like MoS2, PtSe2, or an empty
             parenthesis where the source renders an expression blank) is flattened to plain text
             and the flattening is noted beside the quote
             R2 read depth per source, one of SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a
             paywall is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth; [R]
             recomputed by the runner from stated inputs; [NC] not checked, or sources conflict
             R4 a missing value stays MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE; it never becomes
             zero, "none found" or a guess
             R5 sign every file you deliver: "written by: <runner> (<model>) · WO-NEWSTUDY3 · <date>"
             as its own dated line, inside the file
             R6 judge what each study establishes and what it does not; no motive readings of
             authors. An AI-produced manuscript is judged by its artifacts and its own caveats,
             not by who or what wrote it
             R7 judge the study, not the news about it: if you met a study through a summary, trace
             to the primary. Stop rule: the primary itself, or NONE_FOUND with the queries tried

why this order exists
The owner asked (2026-12-10, after WO-NEWSTUDY1 and WO-NEWSTUDY2): pull through the
Geometric-to-Binary-Computational-Bridge repo, see what needs updating, which new studies
would add to its pieces. The repo's own records name the open ground: seven open claims in
CLAIMS_REGISTER.json (BRG-6, ER-7, FAB-3, R2-3, TRI-1, TRI-3, TRI-4), 37 open problems in
playground/OPEN_PROBLEMS.json (among them FCL-5a, RAM-1 to RAM-4, AISS-1, AISS-2, SI-E),
newest main commit 2026-12-08. Six studies from 2026 touch that ground. All quotes below
were copied by the issuer [C] and are one family's reading until a second family confirms
them.

the six studies

G1  Su-Hyeong Lee, Minjae Kim, Soosang Chae · "Negative Gauge Factor Piezoresistance in
    Soft Strain and Pressure Sensors: Mechanisms, Materials, and Emerging Applications" ·
    Advanced Science (2026) e78571 · published 2026-11-10, online ahead of print ·
    DOI 10.1002/advs.78571 · PMID 43010130.
    Quoted [C, ABSTRACT, via PubMed 43010130]: "This review classifies reported nGF systems
    into four mechanistic categories: intrinsic nGF from strain-induced band-structure
    modulation (Si, MoS2, PtSe2/PdSe2, SiC); composite nGF that transfers this response into
    polymer matrices and textiles; polymer-organization nGF in conducting polymers; and
    architecture-induced nGF engineered through tunneling barriers, contact closure, and
    compliant geometries." (subscripts flattened: MoS2, PtSe2, PdSe2)
    Would add to: the silicon readout lane - open claim BRG-6 ("piezoresistive readout gives
    dR/R about 9% at 0.1% strain, gauge factor about 121 along <110>", status open) and the
    Silicon/ records that carry it (Silicon/CLAIMS.md, Silicon/Magnetic-bridge.md). The
    review's first category (intrinsic nGF from strain-induced band-structure modulation,
    Si among its materials) sits on the mechanism BRG-6 depends on; whether it supports,
    extends or conflicts with BRG-6's positive gauge factor is the audit question, not a
    given.

G2  Joel Sjöberg, Adrian Lita, Mioara Larion, Ion Petre · "Deep learning mitigates batch
    effects in Raman spectroscopy" · Scientific Reports 16, 34019 (2026) · published
    2026-10-26 · DOI 10.1038/s41598-026-62086-1.
    Quoted [C, ABSTRACT]: "We show that deep learning can accurately predict patient
    identity from individual spectra, revealing strong bias patterns in the data." ·
    "Our method effectively reduces the influence of confounding sample-specific signals
    while preserving information relevant to tumor classification."
    Would add to: the Raman lane - OPEN_PROBLEMS RAM-2 (false-alarm rate of a latent-space
    claim predicate), RAM-3 (does the manifold separate biochemistry, or batch structure),
    RAM-4 (a claim that survives retraining the encoder), and the intake screening already
    in the repo at playground/SCREENED_ramanomics_jepa.md. Patient-scale evidence that
    batch structure is learnable from single spectra, and that an adversarial correction
    can reduce it while keeping the tumor signal.

G3  Zhiqian Su · "Residual Allan Stability under Periodic Auxiliary Ramsey Sampling" ·
    arXiv:2611.24928v1 · submitted 2026-11-18.
    Quoted [C, ABSTRACT]: "Relative to a continuous Kalman reference at the same
    information rate, periodic estimation increases the cycle-averaged estimation-error
    variance, reduces the short-time residual Allan variance, and increases its long-time
    value."
    Would add to: FCL-5a ("What the physical anchor standard IS", BENCH), whose would_count
    includes "An Allan-deviation curve for that reference, at rest, giving ANCHOR_TOL as a
    function of averaging time" - this paper derives what periodic observation does to that
    curve at matched information rate. Also the strobe question in
    sensing/exploration/stroboscopic_scheduler.py (heavy frames on some ticks, light frames
    every tick): periodic-versus-continuous at fixed information rate is that scheduler's
    own trade.

G4  Nofar Fridman, Itai Keren, Avia Noah, Yishay Zur, Martin E. Huber, Nadav Katz, Roland
    Willa, Hadar Steinberg, Yonathan Anahory · "Approaching Landauer's limit in a single
    superconducting vortex memory bit" · Nature Communications 17, 11101 (2026) ·
    published 2026-09-24 · DOI 10.1038/s41467-026-77988-x.
    Quoted [C, ABSTRACT]: "Although our experimental method requires a steady sinusoidal
    drive incompatible with Landauer's erasure protocol, our numerical analysis
    demonstrates that the work required for such bit manipulation (erasure) is within an
    order of magnitude of Landauer's limit () at 4.2 K." (the fetched article page renders
    the Landauer expression as empty parentheses where the math should be; flattening
    noted, and step 2 traces what the expression is)
    Would add to: SI-E ("Energy per bit has three values and they differ in legality",
    DERIVATION: 1-2 aJ = 348 kT ln2 legal, 0.1 eV = 5.6 kT ln2 legal, 0.01 eV = 0.56
    kT ln2 below the bound at 300 K). A measured single-bit erasure cost within about 10x
    of kT ln2 at 4.2 K, with its own legality caveat stated by its authors - an external
    physical benchmark for the value the repo has to pick, and a live instance of the
    legality question itself.

G5  Abel Yagubyan · "The Coin Flip Judge? Reliability and Bias in LLM-as-a-Judge
    Evaluation" · arXiv:2606.13685v1 · submitted 2026-04-23.
    Quoted [C, ABSTRACT]: "Across judges, pairwise preferences flip on average 13.6% of the
    time, with 28% of questions exceeding a 20% flip rate and one question reaching 56%." ·
    "A reliability curve analysis shows that, in our dataset, 11 repeated trials are needed
    for a majority vote to recover the 50-trial reference verdict with 95% probability on
    average, rising to 15 for high-variance questions." · the paper's own caveat: "Because
    both judges are from a single provider, cross-provider replication remains an important
    next step."
    Would add to: AISS-2 ("Measure logical consistency instead of naming it unmeasured",
    CODE) and AISS-1 (merit weights) - a published measurement pattern for the thing the
    panel lists as unmeasured: repeated identical evaluations, verdict flip rate, a
    majority-vote reliability curve, position bias. Single-author preprint, two judges
    from one provider - carry that with it.

G6  Jun Wang, Shaochen Zhao, Qi Liu, Fanghui Zhang, Chunxiao Li, Shunzhou Wang ·
    "Motion-aware selective 4D Gaussian splatting for efficient dynamic scene
    reconstruction" · Applied Soft Computing 203 (Part C), article 116221 · November 2026 ·
    DOI 10.1016/j.asoc.2026.116221.
    Quoted [C, SNIPPET, from a search-result excerpt of the article page; the direct DOI
    fetch was attempted and blocked (crawl failure), recorded per R2]: "Building on a
    statistical analysis of motion distributions, we introduce a new paradigm of "selective
    deformation" and instantiate it through a motion-state-prediction-driven 4D Gaussian
    splatting framework." · "To eliminate this redundancy, we introduce a low runtime
    overhead motion prediction network that generates per-Gaussian motion masks at each
    time step." · Highlights: "Deforms only dynamic Gaussians via motion-aware selective
    4DGS." / "Two-stage self-calibrating training stabilizes selective deformation."
    Bibliographic record corroborated [C, metadata] at Crossref DOI 10.1016/j.asoc.2026.116221
    (Applied Soft Computing, vol 203, part C, article 116221, print November 2026) and dblp
    journals/asc/WangZLZLW26.
    Would add to: Engine/gaussian_splats/gaussian_4d.py (the repo's own 4D Gaussian source)
    and the frame-budget question in sensing/exploration/stroboscopic_scheduler.py: the
    paper's measured ground is that few regions of a dynamic scene move, so deformation is
    spent per-Gaussian by motion mask instead of everywhere - the spend-where-it-moves
    economy the scheduler applies in time.

steps:
 1. Expect 6 x MATCH, else a finding. VERIFY each of G1-G6 at its own id (PubMed PMID for
    G1; the article or its DOI for G2; arXiv abstract pages for G3 and G5; the Nature
    Communications article for G4; for G6 the ScienceDirect article page - if it blocks
    you too, record the attempt BLOCKED per R2 and corroborate the bibliographic record at
    Crossref and dblp, saying which you used): title, authors, date match this order, and
    you re-quote one sentence of your own choosing, verbatim, with your read depth and
    any notation flattening noted. A DIFFERS is quoted with what the source actually says.
 2. Expect each TRACED or NONE_FOUND (queries tried). TRACE one step behind for G4 and G6
    (G4: the abstract's Landauer expression renders blank on the fetched page - trace what
    the paper's full text states for the comparison, quoted at your read depth; G6: the
    issuer's quotes came through a search-result excerpt because the direct fetch blocked
    - reach the article page itself, or record BLOCKED with your attempt and the alternate
    page you used). For G5: check for a v2 or published version and any cross-provider
    replication; quote what you find, or NONE_FOUND with the queries tried.
 3. Expect check exit 0 six times, or each violation quoted with its rule. ASSESS each
    study with study-aperture at the pinned head: python3 assess.py init, one source per
    study carrying your read depth, one claim per study (the quoted sentence, support
    UNDETERMINED unless you read further), then assess.py check on each file; the six JSON
    files ship with your return.
 4. Expect six verdicts, none left blank. AUDIT each study against
    Geometric-to-Binary-Computational-Bridge at the pinned head: read the repo's own
    records on the same ground (CLAIMS_REGISTER.json + claims_index.py for BRG-6; Silicon/
    CLAIMS.md and Silicon/Magnetic-bridge.md for the readout lane; playground/
    OPEN_PROBLEMS.json ids FCL-5a, RAM-1 to RAM-4, AISS-1, AISS-2, SI-E; playground/
    SCREENED_ramanomics_jepa.md; Engine/gaussian_splats/gaussian_4d.py; sensing/
    exploration/stroboscopic_scheduler.py; AGENT_RULES.md), then state one verdict per
    study - SUPPORTS an existing record, EXTENDS one, CONFLICTS with one, or NOT_ADDRESSED
    - each with the repo path and the quote that makes you say so.
 5. Expect six intake-record drafts, marked PROPOSED. MAP: per study, propose its record in
    this repo's own intake shape - a screening note in the style of playground/
    SCREENED_ramanomics_jepa.md (what the repo's own screens, claims and open problems
    already say about the study's ground, which ids it touches, what would have to be
    built), one per study, with your read depth in the status line; writing them into the
    repo is a later order, not this one.
 6. Expect one study, or NONE_FOUND with the two queries tried. FIND one more study from
    the last six weeks that would add to this repo's open ground (an open claim or an
    OPEN_PROBLEMS id), by this order's own standard (verbatim quote, id, read depth,
    target claim or problem id).

need:
  WHAT  six new studies for the geometric-to-binary lane, quoted, sourced, and checked by
        families other than the issuer
  WHY   the repo's newest main commit is 2026-12-08 and its open ground (BRG-6, ER-7, FAB-3,
        R2-3, TRI-1, TRI-3, TRI-4 open claims; 37 open problems) has no post-December
        intake; the owner asked for this lane after seeing WO-NEWSTUDY1 and WO-NEWSTUDY2,
        and the issuer's quotes are one family's reading until a second family confirms
        them
  WHERE ELSE  dispatch/QUEUE.md (relay copies); Geometric-to-Binary-Computational-Bridge
        CLAIMS_REGISTER.json and playground/OPEN_PROBLEMS.json (audit step 4 and map step 5)
  DONE WHEN  every step's expected result is filled, the six assessment JSONs pass
        assess.py check or quote their violations, and the return block below is complete
if missing:  1 the exact file at the exact commit (order path and heads above)
             2 a mirror: dispatch/ on any branch of JinnZ2/JinnZ2, or the open PR carrying this order
             3 a quote cache: the quoted sentences above, verbatim, with their ids and paths
             4 stop and return NEED-MISSING: <what was needed>; do not reconstruct
do not:      push to Geometric-to-Binary-Computational-Bridge or any target repo; merge,
             close or edit any PR; edit this order. Your return goes on your claim branch +
             PR per BUS.md B3
return: one downloadable file per runner, WO-NEWSTUDY3_<runner>.md, plus the six assessment
        JSONs in a zip with SHA256SUMS; if your app cannot make files, the whole return in
        ONE code block. Fill:
RETURN, <runner>, WO-NEWSTUDY3, <date>
model:       <name as you state it>
heads:       <repos and full SHAs you actually read>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step 1-6:    expected <x> · got <y> · MATCH | MISMATCH | MISSING | BLOCKED | UNKNOWN
new:         anything found outside the steps, including studies you would add to this set
not checked: what this return did not look at
```
