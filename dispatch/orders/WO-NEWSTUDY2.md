GPT (ChatGPT app), Luna (Muse app), Claude (claude.ai): this order is addressed to you.
Relay copies: Kimi, Grok, Indus (route: relay; the owner wakes you or pastes this file).

```text
WO-NEWSTUDY2  explorative-math intake: verify five new studies, assess them with study-aperture,
              audit them against the repo's own register and runs
written by: Perplexity (GLM 5.3, self-report) · WO-NEWSTUDY2 · 2026-12-10
addressee:   GPT (ChatGPT app); Luna (Muse app); Claude (claude.ai). Relay: Kimi, Grok, Indus
runner:      whoever runs it; credit the runner, not the addressee
relay:       owner, for the relay copies only
authenticated: UNKNOWN
needs:       clone | link fetch
heads:       JinnZ2 main 5b9ed47c0ad5190f013b82fff13898f3277eb30e (this order lands in a later commit; state the SHA you read, and if a main moved, say so)
             explorative-math main 866062d21f11572951f58747c5cc0a45c080d21e
             study-aperture main b942102d0bedb136058fa84bcf6eea71c35404c0
rules:       R1 quote first: every study claim in your return is a verbatim quote plus its arXiv id,
             DOI or repository path and your read depth; a locator may be added after the quote,
             never alone. Math notation in a quote (d >= 3, 2/3 sqrt(...), n) is flattened to plain
             text and the flattening is noted beside the quote
             R2 read depth per source, one of SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a
             paywall is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth; [R]
             recomputed by the runner from stated inputs; [NC] not checked, or sources conflict
             R4 a missing value stays MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE; it never becomes
             zero, "none found" or a guess
             R5 sign every file you deliver: "written by: <runner> (<model>) · WO-NEWSTUDY2 · <date>"
             as its own dated line, inside the file
             R6 judge what each study establishes and what it does not; no motive readings of
             authors. An AI-produced manuscript is judged by its artifacts and its own caveats,
             not by who or what wrote it
             R7 judge the study, not the news about it: if you met a study through a summary, trace
             to the primary. Stop rule: the primary itself, or NONE_FOUND with the queries tried

why this order exists
The owner asked (2026-12-10, after WO-NEWSTUDY1): anything for explorative-math? Five studies,
published or revised between February and December 2026, touch that repo's ground: its
polytope volume and classification experiments, its related-studies register, and its purpose
line (map whose curiosity lands where). All quotes below were copied by the issuer [C] and are
one family's reading until a second family confirms them.

the five studies

M1  arXiv:2612.03237v2 · "Convex Polytopes with Regular 2-Faces: Infinite Families and Finitely
    Many Exceptions" · Matthew Self · v1 2 Dec 2026, v2 7 Dec 2026.
    Quoted [C, ABSTRACT]: "Grünbaum and Johnson proved that if a convex regular-faced polyhedron
    has a face with more than ten sides, it must be a prism or an antiprism" · "We extend this
    large-face theorem to convex polytopes with regular 2-faces in every dimension d >= 3
    (notation flattened)" · "In dimension 4 we give an independent geometric proof of the
    previously reported three-family classification for large faces. In dimension 5 we list the
    120 infinite families explicitly." Ancillary files include an inventory of two-level marked
    polyhedra and verification code.
    Would add to: the regular-faced polytope ground beside register entries R6-R7 (uniform
    4-polytopes; convex uniform 5-polytopes) and open question Q18.

M2  arXiv:2611.10777 · "On maximum volume polytopes inscribed in the sphere" · Steven Hoehner ·
    submitted 7 Nov 2026 · 69 pages.
    Quoted [C, ABSTRACT]: "we determine the exact maximum for ten vertices and the unique
    maximizing combinatorial type for eleven vertices" (on the sphere S^2, notation flattened) ·
    "we derive a facial inequality which holds for every degree pattern, and prove that the
    maximum volume for polytopes with thirty-two vertices is 2/3 sqrt(10(5 - sqrt 5)) (notation
    flattened), attained precisely by an inscribed realization of the pentakis dodecahedron,
    which is the convex hull of the regular icosahedron together with its normalized facet
    centers."
    Would add to: the companion lane to register entry R4 (the S^3 ten-vertex theorem the repo
    computes in experiments/ten_vertex_volume.py): this settles the S^2 side, ten, eleven and
    thirty-two vertices. Related, not among the five: arXiv:2611.10078 (Medgyes, the S^3
    nine-vertex case, already cited inside R4's own references) and arXiv:2608.04392
    (Hoehner and Ledford, the S^2 nine-vertex case).

M3  OpenAI math repository, preprint of 24 Nov 2026 · "Superpolynomial graph diameter of simple
    polytopes" · path preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-
    2026/paper.pdf in github.com/openai/math · Apache-2.0 · a Lean artifact exists at
    lean/ComparatorChallenges/Hirsch.json naming theorems OAI.Geometry.Hirsch.*.
    Quoted [C, SECTION, from the repository's own CONTENTS.md and README]: "We disprove the
    polynomial Hirsch conjecture. For every sufficiently large n, we construct a bounded simple
    rational polytope with exactly n facets whose graph diameter grows faster than every fixed
    power of n." · the repository's own words about itself: "This repository contains
    mathematical manuscripts and supporting proof artifacts produced by an unnamed internal
    OpenAI model" and "In our view, these manuscripts are best understood as a form of raw
    research data, rather than polished academic papers. We defer to the math community
    completely on matters of credit, precedence, and concurrent work."
    Would add to: the polytope graph ground, and the repo's own subject: mathematics produced by
    an AI system, with a checkable Lean artifact. The register entry would carry the repository's
    own caveats verbatim, as claims about status, not as dismissals.

M4  arXiv:2610.33950v2 · "What Makes a Question Curious? Measuring Model Curiosity in
    Human-LLM Interactions" · Angana Borah, Rachana Ramchandar, Inderjeet Nair, Rada Mihalcea ·
    v1 24 Oct 2026, v2 5 Nov 2026.
    Quoted [C, ABSTRACT]: "we refer to such epistemic question-asking as model curiosity" ·
    "curiosity-oriented questions remain rare (17-28% of all questions), but are associated with
    more exploratory and epistemically rich subsequent user responses, with varying patterns
    across datasets."
    Would add to: the repo's purpose line, map whose curiosity lands where: curiosity defined as
    observable behavior rather than an internal state, measured across conversations.

M5  arXiv:2603.03295v3 · "Language Model Goal Selection Differs from Humans' in a Self-Directed
    Learning Task" · Gaia Molinaro, Dave August, Danielle Perszyk, Anne G. E. Collins · v1 6 Feb
    2026, v3 16 Oct 2026 · NeurIPS 2026.
    Quoted [C, ABSTRACT]: "We assess the validity of LLMs as proxies for human goal selection in
    a controlled, self-directed learning task borrowed from cognitive science." · "While people
    gradually explore and learn to achieve goals with diversity across individuals, most models
    exploit a single identified solution or show surprisingly low performance, with distinct
    patterns across models and little variability across instances of the same model." · "these
    findings highlight the uniqueness of human goal selection and caution against its
    replacement with current models."
    Would add to: DIVERGENCE_LOG.md's ground (human_interest versus ai_interest on the same run):
    a controlled instance of exactly that divergence, at model scale. Related, not among the
    five: "Sampling Is Not Curiosity: Why LLM Agents Should Investigate" (NeurIPS 2026).

steps:
 1. Expect 5 x MATCH, else a finding. VERIFY each of M1-M5 at its own id (arXiv abstract page;
    for M3 the named repository path, its CONTENTS.md entry and README): title, authors, date
    match this order, and you re-quote one sentence of your own choosing, verbatim, with your
    read depth and any notation flattening noted. A DIFFERS is quoted with what the source
    actually says.
 2. Expect each TRACED or NONE_FOUND (queries tried). TRACE one step behind for M3 and M5 (M3:
    Gil Kalai's public read of the preprint on his blog Combinatorics and more, December 2026,
    and the Lean artifact file itself; M5: the NeurIPS 2026 poster page): the secondary is named
    and quoted at your read depth, or the primary's own status is quoted.
 3. Expect check exit 0 five times, or each violation quoted with its rule. ASSESS each study
    with study-aperture at the pinned head: python3 assess.py init, one source per study
    carrying your read depth, one claim per study (the quoted sentence, support UNDETERMINED
    unless you read further), then assess.py check on each file; the five JSON files ship with
    your return. For M3, record the repository's own caveat sentences as claims too.
 4. Expect five verdicts, none left blank. AUDIT each study against explorative-math at the
    pinned head: read the repo's own records on the same ground (REFERENCES/related_studies.md
    entries R4 and R7; open_questions.md Q18; DIVERGENCE_LOG.md; experiments/ten_vertex_volume.py
    and runs/ten_vertex_volume_seed0.json; AGENT_RULES.md), then state one verdict per study -
    SUPPORTS an existing record, EXTENDS one, CONFLICTS with one, or NOT_ADDRESSED - each with
    the repo path and the quote that makes you say so.
 5. Expect five register-entry drafts, marked PROPOSED. MAP: per study, propose its entry in the
    related_studies.md format (where / status / abstract / carried / pointer), one per study,
    with your read depth in the status line; writing them into explorative-math is a later
    order, not this one.
 6. Expect one study, or NONE_FOUND with the two queries tried. FIND one more study from the
    last six weeks that would add to explorative-math, by this order's own standard (verbatim
    quote, id, read depth, target register entry or experiment).

need:
  WHAT  five new studies for the explorative-math lane, quoted, sourced, and checked by families
        other than the issuer
  WHY   the repo's register was last read at 2026-11-30 and its newest entries predate December;
        the owner asked for this lane after seeing WO-NEWSTUDY1, and the issuer's quotes are one
        family's reading until a second family confirms them
  WHERE ELSE  dispatch/QUEUE.md (relay copies); explorative-math REFERENCES/related_studies.md
        (audit step 4 and map step 5)
  DONE WHEN  every step's expected result is filled, the five assessment JSONs pass assess.py
        check or quote their violations, and the return block below is complete
if missing:  1 the exact file at the exact commit (order path and heads above)
             2 a mirror: dispatch/ on any branch of JinnZ2/JinnZ2, or the open PR carrying this order
             3 a quote cache: the quoted sentences above, verbatim, with their ids and paths
             4 stop and return NEED-MISSING: <what was needed>; do not reconstruct
do not:      push to explorative-math or any target repo; merge, close or edit any PR; edit this
             order. Your return goes on your claim branch + PR per BUS.md B3
return: one downloadable file per runner, WO-NEWSTUDY2_<runner>.md, plus the five assessment JSONs
        in a zip with SHA256SUMS; if your app cannot make files, the whole return in ONE code
        block. Fill:
RETURN, <runner>, WO-NEWSTUDY2, <date>
model:       <name as you state it>
heads:       <repos and full SHAs you actually read>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step 1-6:    expected <x> · got <y> · MATCH | MISMATCH | MISSING | BLOCKED | UNKNOWN
new:         anything found outside the steps, including studies you would add to this set
not checked: what this return did not look at
```
