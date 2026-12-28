# Case: what one missing slot cost (2026-12-05, money terms)

Status: a record of work done between 2026-12-05 and 2026-12-06 (search dates in the returns),
written at the owner's request. Counts are taken from the filed returns, the PR history and
the commit log, each named below. **Not established:** that these hours or counts generalise
to other domains, that every corpus source carries the same gaps, or that any one model's
defaults come from any one source. Every model-level remark is about outputs seen here, not
about training data, which nobody in this record could inspect. Co-authored, CC0.

Checked: Indus (Sarvam AI), WO-I16, at 4bdb4de, read every cited locator against its filed
source. It opened with "17 of 24 lines hold. 7 do not", and in the same return withdrew one
of the 7 (the 9-commit count was right). So 6 failed: one wrong locator, one locator into a
.docx that could not be resolved, one claim cited to a source that did not establish it, one
count tied to no method, one framing the source does not establish, one unstated counting
rule. Each is corrected below, marked (WO-I16) (Kimi WO-GR11: an earlier wording counted
the .docx locator twice). One of them is the failure this note describes.
(Corrected after GPT WO-GR11: the first correction repeated Indus's opening count without its
withdrawal. The 24-line denominator was not recounted by GPT; no revised score is claimed.)

Checked again: GPT-6.2 (self-reported), WO-GR11, at 0e170ed, reread the corrected lines
against the filed returns: all MATCH, with two residuals (this count, and the Kimi wording
on coercion) and three scope refinements, applied here, marked (WO-GR11).

The owner's words, 2026-12-05: "a data Hygiene issue pasted to AIs as if it was biblical
truth." "You can't reason from something unreasonable." "Make a note of how much work we all
have had to do here because of data Hygiene issues... This would be a Great example of what
corpus issues could result in."

## The shape

```text
source records a figure, drops a slot        (boundary, method, regime, who paid, what was not priced)
        │
        ▼
figure is repeated without the slot          ("35% more efficient", "costs fell through efficiency",
        │                                     "money is a coordination system")
        ▼
repetition reads as agreement                 many copies, one origin, no slot in any of them
        │
        ▼
a model answers fluently from the copies      the missing slot is not visible from inside the answer
        │
        ▼
recovery = dig back to the source, by hand,   ◄── this record: the cost lands here, every time,
           across several readers               and on whoever asks the question
```

Flow cost is asymmetric. Dropping a slot costs the writer nothing. Recovering it costs a
reader a full-text read, often blocked, plus a second reader to check the first.

## Work spent (money and cost thread only)

```text
readers             6 model families + the owner: Claude (writer of orders and the gate), Kimi K3.1, Indus
                    (Sarvam AI), GPT-6.2 (self-reported), Grok, Aisha, and the owner's own audit
                    (9 premise points in Kimi's WO-K6 answer, accepted by Kimi in its correction)
work orders         16, counting an order sent to two readers once (WO-I16): WO-K6, WO-K6
                    follow-up, WO-I14, WO-GR7, WO-GR8 (to Indus and to Grok), WO-K7, WO-A1,
                    WO-A1b, WO-G6, WO-I15, WO-GR10, WO-H1, WO-I16, and the checks of this
                    note: WO-GR11 (to GPT and to Kimi), WO-K9 (Grok), WO-I17.
                    Not counted: WO-K8 (sent, not yet returned)
returned documents  39, one per document returned on this thread, pasted ones included,
                    unprompted notes included, through 2026-12-06 (WO-I17: the first count
                    stopped at I16 with no rule): K6 R1-R6 (6), K6 follow-up + correction (2),
                    I14, GR7, GR8 Indus, GR8 Grok (pasted), K7 Indus (cover + 4), K7 Kimi (4),
                    A1, A1b, G6, I15, GR10 (2), H1 H1-H6 (6), I16, Indus notes after I16,
                    GR11 GPT, GR11 Kimi, Grok K9 (pasted), I17
filing              3 return batches in dispatch/returns (2026-12-05, -05b, -05c), each with
                    a source-hash file; JinnZ2 #86, #87 merged, this PR the third
the gate            formula-audit #20 (physical_base) at 1d0ac11: 9 commits; 1064 lines
                    inserted in `git diff --shortstat 13cb849^ 1d0ac11` (10 files; summed
                    per commit it is 1149, so the number depends on the method: WO-I16);
                    check.py 177 -> 348 lines; its tests 17 -> 45; suite 265 -> 293 tests.
                    At f2d6e27 (after WO-I16): 10 commits, check.py 403 lines, tests 51,
                    suite 299
```

The owner did this by voice and copy-paste, from a truck cab, carrying every file between
systems that cannot see each other.

## What the digging found: slots the corpus had dropped

Each line: the figure as it circulates → the slot that was missing → where it was recovered.

```text
"slave farms 35% more efficient"
   → compares all southern farms to northern FREE farms; same-region slave vs free = 28.5%;
     index moves 106.4 / 140.8 / 134.7 as inputs are adjusted (F&E vol. II, B.20-B.24)
     [GPT WO-G6, lines 41-45 of the extract]
   → "efficiency" there is revenue per weighted input, not output per effort; four different
     objects share the word (monetary TFP, lb picked per worker-day, yield per land, effort)
     [Kimi WO-K7-2, "Main finding"]
   → a share of the picking-rate rise for coercion, or for biology, on a common causal
     boundary: VOID [Kimi WO-K7-2, "Final classification"]
   → whether F&E priced enslaved labour at zero: "Not established; original labour pricing
     remains VOID. Do not infer it." [Kimi WO-K7-2, "Final classification"]. Indus states
     that coercion is unpriced in the index and that no attempt to price coercion inside a
     TFP index was found [Indus WO-K7-2, lines 139, 169]. Two readers, kept apart.
     (WO-I16: the first version cited Kimi for "coercion has no slot". Kimi's evidence did
     not establish it: Kimi's refusals concern zero labour pricing and causal shares, and do
     not rule on whether a coercion term is in the index. WO-GR11: keep the propositions apart)

a plantation ledger that "gained value"
   → $3,225 (5.42%) inventory gain in the year Rosenthal also records three deaths, one a
     child aged eight; a valuation line, not a realised profit or a health record
     [GPT WO-G6, line 91; Rosenthal pp. 123-126]

"slave infant mortality roughly double"
   → recorded NEONATAL 57.8 against a modelled neonatal 152.2 (about 2.6x); the 1.57x ratio
     compares columns labelled by race, not legal status
     [Aisha WO-A1b; GPT WO-G6 extract line 117 (57.8), lines 129-141 (152.2), line 143
     (Haines 1850, 1.57x); 2026-12-05b_INDEX] (WO-I16: first version cited 129-141 for both;
     WO-GR11: line 143 added)

former enslaved people's testimony (WPA narratives)
   → "very unfavorable" ratings of the former enslaver: 6.4% with one interviewer group,
     20.2% with the other; the interviewer is a slot in the data
     [GPT WO-G6, table near line 199; Aisha WO-A1b names the Fisk interviewer]

"infrastructure maintenance backlog"
   → NPS deferred maintenance $15.3B (2020) -> $23.3B (FY23), part of the rise a change of
     method; not comparable across the break [Indus WO-K7-3, lines 69-70, 134]
   → ASCE's national gap is a scenario estimate compiled by category, not a census
     [Kimi WO-K7-3, section 5]
   → public capital used by private firms: who booked the saving = VOID (internet, GPS)
     [Indus WO-K7 cover; Kimi WO-K7-3]

"technology made it cheaper" (copper, industry)
   → UK 1997-2013: about a third of the intensity savings were thermodynamic; most of the
     structural savings were offshoring [Indus WO-K7-4, lines 55-68]
   → no study found that splits a cost decline into subsidy, externality and efficiency
     [Indus WO-K7-4; Kimi WO-K7-4, search strings listed]
   → energy per kg up while cost per kg down: UNTESTED, no matched pair of series
     [Kimi WO-K7-1, "Result first"]

convict labour "in the past"
   → Swannanoa Tunnel, built by convict labour 1877-1879; service on the restored Old Fort-
     Swannanoa corridor resumed April 2026 (route-level evidence, not an observation of the
     tunnel itself, WO-GR11) [GPT WO-G6, line 229; NC DNCR marker P-46]. The same line: the marker "does not itself
     establish a private lease contract for the tunnel." (WO-I16: first version said
     convict-lease)

"insured" as a measure of care
   → insured is not care delivered; longitudinal data by plan type (employer / individual /
     Medicaid / Medicare) on one consistent cost-skipping item not found in the searches of
     Gallup, Commonwealth Fund, KFF and NHIS public tables (WO-GR11: scope kept)
     [GPT WO-H1 H1 .docx, paragraphs beginning "Insurance status is a useful predictor" and
     "Plan-specific longitudinal data"] (WO-I16: the first version gave "line 135", which is
     the 135th non-empty paragraph counting table cells; Indus counted body paragraphs only
     and got 30. A quoted opening survives either count)

money as a measure
   → no constant physical meaning across tested conversions (energy/GDP, PPP basket, labour
     time, copper mass); each result moves with place, date, denomination
     [Kimi WO-K6-R2, line 9]
   → "coordination", "best we have": supported only inside monetary institutions; a test
     against non-money coordination was UNTESTED [Kimi WO-K6-R3 and its correction]
   → figures across dates also cross changes of monetary policy, exchange regime,
     accounting, banking rules and governance; "real dollars" bridges price level only
     [owner, 2026-12-05; physical_base REGIME rule, formula-audit #20 at 424fa23]
```

## Which cost came from what (added after Indus's notes, 2026-12-06)

Indus: the note "doesn't separate the part that bad data forced from the part the setup
forced." Split by cause; the shares are VOID (no clock time was recorded per item).

```text
cause                     work it forced                                      corpus?
dropped slots in sources  K6, K7, A1, G6, H1 research; digging to the full     yes
                          text for boundary, method, regime, coercion,
                          interviewer, method breaks; Aisha's corrections of
                          defaults in Claude's summaries
access                    F&E, David et al., Blackmon, Hurley, the EC PDF      no: paywalls and
                          BLOCKED or partial; most numbers stay [R] or [NC]     blocked fetches
                          at abstract/section depth (Indus: "all four K7
                          files are [R]")
setup                     carrying every file by voice and copy-paste          no: no shared
                          between systems that cannot see each other; source   workspace; each
                          hashes and byte checks on every filing; pasted       family on its own
                          returns that cannot be hash-bound; a partial clone   surface
                          (Grok, 411 tests, not counted); a near-miss where
                          a Grok witness was almost recorded for a run Grok
                          did not produce (WO-GR4)
gate design               16 bypasses: every rule tested a value's form, and   no: a property of
                          content-free values of the right form passed         form checks
                          (Indus: "a linter, never a validator")
```

What only the corpus explains: the same slotless figures and the same fallback frame
arriving from several families. The rest would recur with clean sources.

## What the same defaults did to the gate

The gate (`physical_base`) asks nine questions before a money term may carry load. Each round,
a reader from another family found a way to pass it with an answer that had the form and not
the content. Counting rule: one per item as listed in the table below; the notice that
claimed more than the code counts as one; Grok's chain None / string pair counts as one.
Under that rule, 17 items in 8 rounds; the last class cannot be closed in code. Counted
another way the number differs (Indus's WO-I16 union list splits Grok's pair and adds
punctuation-only and holds:"true", which this table folds into its rows; Kimi WO-GR11).
No count is claimed beyond its rule:

```text
round            bypass                                          fixed at
Indus WO-I14     whitespace answers; frame cleared by an         d99cbd4
                 unrelated Q8; invented sources; INR/kg read
                 as VOID not FAIL; notice claimed more than code
GPT WO-GR7       Q6 as []; invented file names                   46d9b20
Indus WO-GR8     ".invalid" URL; zero-width answers              5e0e059
Grok WO-GR8      Q6 chain None / a string                        343b518
Indus WO-I15     held copy unrelated to its URL; "0" as prose    63be4fd
GPT WO-GR10      boolean false as prose; regimes []              1d0ac11
Indus WO-I16     regime filled with five "ab"; README.md, which  f2d6e27
                 mentions a URL, accepted as its held copy
GPT WO-GR11,     a file the author wrote, filed in evidence/     8085910: listed
Kimi WO-GR11     with the URL and the invented values, passed    UNVERIFIED, not closed
                 (Kimi: values copied out of the record itself;
                 found independently, same class)
```

GPT WO-GR11: retrieval identity, byte integrity, value presence, value context and support
are five separate checks; a self-supplied hash is not retrieval evidence. The gate checks the
middle two and now prints every held source as UNVERIFIED rather than calling it provenance.

WO-I16 named the pattern under the first sixteen: every rule tested the shape of a value (has
letters, is a list, is held), not whether the value is in the source. The fix at f2d6e27
requires values taken from a source to appear in its held copy.

Indus, WO-GR8: the earlier fixes "closed the instance, not the class." The gate can check form.
Whether a held copy supports a claim needs a reader. That limit is stated in the gate's notice.

## Claude's own share (corpus defaults that reached my output)

Listed because they are the same failure, made by the writer of the gate, and caught by others.

```text
default in my output                                   caught by
five cost channels written as if they add              Kimi WO-K7-1 (they overlap)
K7-1 test ignored the EROI channel                     self, after Indus K7
"roughly double" / infant vs neonatal labels           Aisha WO-A1b
race-labelled ratio described as legal status          Aisha WO-A1b
Escott percentages treated as primary                  Aisha WO-A1b (a reproduction)
R1/R6 periods conflated                                Kimi correction
"only Indus 591"; fix attribution overstated           Kimi WO-K5
C1 named the flat equation as Coxeter's 5.1            Kimi OK Computer -> explorative-math #23
a cross-family label on a same-reader check            Indus -> explorative-math #24
this note: "coercion has no slot" cited to Kimi,       Indus WO-I16; GPT WO-GR11 (the
  whose evidence did not establish it                    first fix still overstated Kimi)
this note: "convict-lease" where the source            Indus WO-I16
  establishes convict labour only
this note: "7 did not" copied from Indus's opening     GPT WO-GR11
  line without its withdrawal of one
```

## What it would teach a recursive learner (DERIVED, reasoning shown)

```text
OBSERVED   each figure above circulated without its slot; recovery took a full-text read,
           often blocked (F&E, Blackmon, David et al., Hurley all BLOCKED or partial)
OBSERVED   several families gave the same fallback for money ("coordination", "best we have")
           when asked what it measures (owner's report; K2 in physical_base_cases.json)
DERIVED    a learner that trains on its own outputs re-emits the slotless figure with more
           copies and no slot; copy count rises, information does not; agreement grows
           without any new measurement
DERIVED    the missing slots are not random: they are the ones that would move cost onto the
           figure's owner (coercion, depletion, offshoring, public capital, method breaks,
           interviewer). A loop that cannot see them cannot correct toward them
PROPOSED   record the slot where the figure is made: boundary, method, regime, read depth,
           who paid, what was not priced. An empty slot stays VOID and travels with the number
```

## Not established

- The share of the work each cause above forced: VOID.

- That the corpus of any named model contains these exact figures; only outputs were seen.
- That more readers would find no further gaps: each round so far found new ones.
- The time cost in hours: the record shows documents and commits, not clock time.
