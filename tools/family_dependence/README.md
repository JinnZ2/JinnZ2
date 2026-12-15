# Family dependence: how correlated are the families' misses?

Status: measured once, 2026-12-06, on the keyed work orders WO-X6 to WO-X9 (`measure.py`, output in
`output_2026-12-06.txt`). Co-authored, CC0. **Not established:** any estimate of the families'
error correlation. There are too few misses to estimate one, and most of the shared misses trace to
Claude's own keys and order wording. The design for a test that could estimate it is below
(PROPOSED, not run).

Owner, voice 2026-12-06 15:38: "let's measure the family's error correlation."
Method: the one in arXiv 2609.22512 (read at CARRIED depth; see study-aperture
`audits/arxiv-2609.22512-2612.05742-error-dependence-2026-12-06`): per family a 0/1 miss vector,
pairwise phi, mean rho, n_eff = n / (1 + (n - 1) rho). Added: every unit that all or nearly all
families missed is re-checked against the KEY first (that audit's CHECKS M1).

## What came out (OBSERVED; counting rule: one per family per unit)

```text
level                         units  informative  mean rho   n_eff of 4   shared misses
V  verdicts X6-X9             32     3            +0.38      1.87         Z01 (3 families)
F  X6 fields                  32     8            +0.61      1.42         P06 line, P08 path (all 4); P08 line (3)
E  X7 encoding flags          35     2            not computed (3 of 6 pairs undefined)   X04 E2 (3)
```

Then every shared miss was traced (`key_rechecks.json`):

```text
P06 line, P08 path, P08 line   forms the order never defined (ledger L071): the key's, not the families'
X04 E2                         the key expected the dimension check to flag '7000 $/t is 70 $/kg';
                               the dimensions balance (money per mass on both sides); Claude's reading:
                               the key's expectation is wrong
Z01                            the key drew FALSE vs OVERREACH; the unit trap is not contested
```

With those five units left out (post hoc, reported beside the first run, never instead of it):
V has 2 informative units, F 5, E 1; one shared miss remains (P04 path, Indus and Kimi); no mean rho
can be computed at any level.

## Reading (DERIVED)

1. The measured correlation (rho 0.38 and 0.61) is real arithmetic on these vectors and rests on
   three to eight units. Of the few shared misses there are, most sit on units where the reference itself was undefined or
   contested, and all those references were written by Claude. "Sits on" is what is shown, not
   "is caused by": key ambiguity, item difficulty, shared corpus, shared tools and chance are not
   separated (GPT, WO-X12). Kimi, Grok and Indus read the README's "mostly" as supported (WO-X12). Aisha (WO-X12): Claude
   wrote the keys and did the first tracing, so that finding shared its writer's family; the four
   clone families re-traced the five units in WO-X12 (key_rechecks.json, wo_x12 notes). That is the shared upstream the
   papers' design cannot see (CHECKS M1, M6): every family read the same order text and was scored
   against the same key.
2. With those units out, the families barely miss at all, and almost never together. That fits the
   owner's observation ("we've been able every single time") and Indus's point (WO-I21: error
   correlation is not coverage correlation), but it is not a measurement of independence: the
   instrument is too coarse. Items this easy cannot show correlation either way.
3. A real estimate needs items on which each family misses often enough (dozens of misses per family),
   keys written by someone who has not seen the items' answers, and a key re-check before scoring.

## A test that could measure it, with the owner's decorrelation idea (PROPOSED, not run)

Owner, voice 2026-12-06 15:38-15:39: "I wonder if ... telling the model to translate whatever English
into its own language and working from its own language would actually decrease uh, the correlations
of it." And: "however it does think or translate in its own ... kind of like English term mixed with
its own language or whatever. If translating that to Lojban, would be helpful ... I'm trying to find
something here that would help to make like decorrelation."

```text
items      40-60 claims hard enough that each family misses some (e.g. near-miss unit and basis
           traps, scope traps, cause traps); key sealed in the private register, written and then
           re-checked by a second family before any return is opened
arm A      English as given (the baseline the papers measured)
arm B      the family first restates each claim in the language it works best in (its own
           choice: Hindi, Chinese, ...), works from that, answers in English
arm C      the family first restates each claim into Lojban place structure (formula-audit
           wordslots: x1..xn filled, units and basis in the slots), works from that
measure    per arm: miss vectors, pairwise phi, mean rho, n_eff, and the shared-miss list, each
           shared miss re-checked against the key before it is counted
predict    written before the run, in the private register: whether rho(B) < rho(A) and
           rho(C) < rho(A); the owner's hypothesis is that it is
controls   the same family twice on arm A (its own run-to-run agreement); a different order of
           arms per family (B or C first); translation fidelity checked by a second family
           (a restatement that drops a word, as X9's "because", is recorded as a language-step miss)
confounds  WO-X12, before any run:
           · formalization depth (Kimi): arm C's slot fill and arm B's restatement are a second pass
             in themselves; add arm A2, the family restates the claim in ENGLISH first, so a drop in
             rho can be credited to language only if it beats A2
           · noise lowers phi (Indus): a restatement that makes every family worse in its own way
             lowers rho; so each arm needs an accuracy floor against A, the count of items all four
             miss must not rise, and rho is computed over items at least one family misses
           · no change for some (Indus): a family whose best language is English runs arm B = arm A;
             the record says per family whether arm B differed at all
           · same stimulus (GPT): a restatement can change the claim; semantic invariants and the
             evidence demanded are held fixed, and marginal miss rates are compared per arm
           · shared key and scorer (Grok): every arm still meets one key author and one scorer, so
             language variation does not close that upstream; key written and re-checked by two
             other families, scorer rules published before the run
trap types four were proposed in WO-X12, one per family. They are held in the private register,
           not here: the test's takers read this file (ledger L072)
what X9 already shows   the Lojban step made the formalization differences visible and the evaluation
           identical; it did not measure correlation
factor 2   order format, crossed with the arms (owner, voice 2026-12-06 15:43: "if maybe we write
           the work orders in something more akin to uh, principles, uh, whatever as root cause as
           we can possibly get, uh, that might, with just a flavor of English in there when we have
           to, I think that might help"):
             R  rubric order: fixed English steps and verdict words (as WO-X6 to X11 were written)
             P  principle order: what decides is stated as invariants and root causes (units must
                balance; a claim rests on a located source; a number has a basis; a finding is a
                location plus a reproducing input), with as little English as the task allows
           prediction (sealed with the others): rho(P) < rho(R). The owner's reading of why the
           families keep finding different things: the repos' principles let each model work in
           its own way instead of one English route
```

Pointers [NC]: multilingual prompting as an ensemble method; "translate-then-reason" studies.
Not read here.
