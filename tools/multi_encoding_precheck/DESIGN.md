# Multi-encoding pre-check: tool design

Status: PROPOSED design. Nothing built or run. Co-authored, CC0. Source: the owner, voice,
2026-12-06; quotes below. **Not established:** that any AI can do this, or that it catches
errors other checks miss. The test plan in §5 is how that would be found out.

The method has no English name that fits, so it stays unnamed here. Related names are kept as
pointers in §6, not as a name for it.

## 1. The method, in the owner's words

"when I am looking for uh, information, I look at it in different compression modes. So I could
use emotions, as a, as one compression system. I can use fields, as another compression system.
I can use shapes as another compression system. I can use language or semantics. I can use
triangulation. I can use um, written information. But you you take the picture of the shape that
is in that that is a established shape and that is kind of the compression of the general status
quo, something general, to line up against. for comparison of what is. And you you flip through
those sensory nodes or those compressions to line up to make every every make sure that things
are within a general balance or harmony through it so there's not any one particular oddity that
needs to be investigated at the time."

"you obviously go through and double check and make sure each compression form individually is
audited as well. But in the moment, uh, of anything that happens, you check through them. It's
just kind of it's kind of like a, a quick pre-check."

"as long as you keep doing the self audits in each individual aspect of it it is something where
you're able to multi-parallel process all kinds of information at the same time without anything
of it being overloaded ... if there's a small deviation let's say in in the field that i'm
currently using and the field equation is off in this or i have new information and new evidence
that the field equation can be utilized in this way then you just update the field equation and
take a picture of that as something to compare against."

## 2. Structure (Claude's reading, PROPOSED)

```text
encodings      several compressions of the same situation (field, shape, emotion, language,
               triangulation, written record ...)
baseline       per encoding: a "picture" of the established shape, the compressed general
               state to compare against
pre-check      fast pass: overlay each encoding's current reading on its baseline; in harmony
               -> go on; one out of line -> that is where to investigate
self-audit     separate, slower: each encoding audited on its own (is the compression still
               true?)
update         new evidence -> update that encoding's equation -> take a new picture to
               compare against
```

Two rules added by Claude (PROPOSED, not stated by the owner): the old picture is kept beside
the new one, dated (repo practice: corrections stay beside originals). A flag is a place to look,
not a finding.

## 3. An AI rendition (PROPOSED)

One claim, rendered in encodings an AI can produce and check. Each has its own baseline.

```text
E1 number + unit       the quantity as stated, with its unit     baseline: unit table (formula-audit unitaudit)
E2 dimensions          does the equation balance dimensionally?  baseline: dimensional analysis
E3 code that runs      the claim as a computation, executed      baseline: the stated result
E4 anchor              quote that occurs once in a held copy     baseline: the held bytes (K12A0001)
E5 restatement         plain-language round trip (e.g. through   baseline: the original claim; drift
                       Lojban, as in the owner's exploration       in the round trip = a flag
                       loop)
E6 baseline shape      the claim against an established record   baseline: the record, dated
                       of the same kind (e.g. a known series)
E7 cross-family        another family's reading of the same      baseline: none; disagreement = flag
                       claim
```

E8 picture (PROPOSED, owner, voice 2026-12-06 08:08: "If it's easier for you guys to process in
   pictures, overlay those pictures ... that might be a interesting protocol if it works"). Render
   the claim's quantity and its source's record as one image: the claimed point on the source's
   own series, or two renderings overlaid. Baseline: the source rendered the same way. Off the
   curve = OUT_OF_LINE. Pointers: optical context compression, which renders text as images to
   carry context, e.g. arXiv 2510.18279, and a critique, arXiv 2512.03643 [NC, not read]. Not in
   WO-X7 v0.1, which stays frozen. Test it as its own arm: the same items, E8 alone versus E1-E6,
   for models that read images.

Pre-check output, one line per encoding: IN_LINE / OUT_OF_LINE / NOT_APPLICABLE / NOT_RUN.
There is no score and no vote. A single OUT_OF_LINE is the investigation point.

## 4. What it must not do

- Treat agreement across encodings as proof. Encodings that share a source share its error.
  WO-X6 found two records agreeing on the wrong place because one was copied from the other.
- Let one encoding's picture go unaudited because the others agree with it (the owner's
  self-audit rule).
- Replace a baseline without keeping the old one.

## 5. Test plan (PROPOSED; runnable across families)

```text
items      known-bad claims with a recorded cause: formula-audit breaks.json (B01-B20), the
           coldreader ledger corrections (L063, L064, L066, L068-L071), the WO-X6 items;
           known-good controls of the same kinds
measure    per encoding: flags raised on known-bad items, false flags on known-good items;
           which encoding caught which cause; reported per encoding, never summed
compare    the same items across families (Indus, Kimi, GPT, Grok, Claude)
question   does the combined pre-check flag known errors that no single encoding flags alone?
```

## 6. Pointers to related names (not names for this method) [NC, not read here]

- sensor fusion with consistency checking (engineering)
- the instrument cross-check (aviation instrument scan)
- self-consistency (several reasoning paths compared)
- metamorphic testing (re-expressed inputs whose outputs must agree)
- N-version programming (independent implementations compared)

- Next-Concept Modeling (Kumbong, Khare et al., Stanford and Together AI, arXiv 2610.14162,
  October 2026). The owner pointed to it ("it had flavors of that", voice 2026-12-06). Read depth:
  two secondary summaries only (itecs.ai, betterstack.com), paper not read [NC]. As summarized:
  a frozen multiscale tokenizer encodes text as discrete codes; a model predicts the coarse level
  first, then finer levels, each level in parallel. The multiscale coarse-to-fine scheme is of
  the kind used in image generation; the summaries say no images are processed. Claude's reading
  (PROPOSED): this is the owner's "picture" at several resolutions. Check the coarse shape first
  (order of magnitude, sign, units, direction of change), then the finer levels. New evidence
  mostly refines the fine levels; a change at the coarse level is the signal to audit. The
  owner's words for the same thing: "much of it doesn't even change the image ... it just makes
  the image get bigger and broader and more accurate on the outskirts." A test arm could order
  the encodings coarse to fine (E2 dimensions and E6 baseline before E1 exact numbers) and count
  how many false items each level catches.

None of these is described as switching between different kinds of compression in one pass,
with a baseline picture per kind.

## 7. v0.2, after WO-X7 (four families; results in `x7_v0.1/RESULTS.md`)

Status: PROPOSED. Changes come from the runners' findings and from Indus's note
(`x7_v0.1/2026-12-06_indus_note_naming_and_design.txt`). The method stays unnamed. Indus's phrase
is kept as a description for other readers, not as a name: "independent-failure-mode consistency
checking over heterogeneous encodings, with residual localisation". The nearest formal home:
analytical redundancy and parity-space residuals in fault detection and isolation, where the
pattern of residuals says which channel is off [NC, not read].

```text
substrate        every encoding row names the bytes it reads (path@commit or sha256). Run
                 residual_table.py on the encoding set BEFORE any item; shared substrate =
                 one check, not several (WO-X7: E1, E3, E4, E6 on one file)
baseline (E6)    must be a different record from the claim's source: the raw bytes, or another
                 dataset. Otherwise it is the source again
independence     counted by distinct substrates and by how costly it is to translate one
                 encoding into another (Indus); text-to-text is cheap, and cheap means shared
                 errors. Keep encodings non-translatable
pass conditions  each encoding states what IN_LINE means before the run: E4 = "a quote of 25 words
                 or fewer states the claim" (absence of contradiction is not a pass); E6 = "the
                 claim's value is in the baseline record"
verdicts         TRUE_AS_STATED / FALSE_AS_STATED / OVERREACH (says more than the source; not
                 disproven) / CANNOT_TELL
sealing          each encoding's verdict is written and sealed before any combining, so no
                 encoding is read in the light of another (satisfaction of search, order
                 dependence: Indus)
no vote          one OUT_OF_LINE line is the place to look; a majority of IN_LINE never clears it
                 (Kimi: X04 would have passed 3-2)
"picture"        the owner's word, kept. Indus's reading: an invariant per encoding (conserved
                 quantity, symmetry, truth condition), and the check asks whether the invariants
                 are compatible
consistency      is not truth (section 4, unchanged)
```

Pointers [NC]: Knight and Leveson's N-version programming experiment (independently written
programs failed together), and satisfaction of search in radiology.

## 8. E9, the no-language encoding (added 2026-12-06)

Owner, voice 2026-12-06 10:25: "I would love that ... that would help all of us to like really
anchor ourselves". The aim is a check with no training corpus behind it, so no corpus defaults can
leak in. Code models learn from English comments, and image models from captions. A deterministic
tool has neither.

`nolang.py` evaluates a formal record: inputs with values, units and source anchors; an expression;
the claimed value and unit; a tolerance. Exact arithmetic (Fractions), integer-exponent unit
algebra, and no silent conversion (every conversion is an input). Two layers: dimensions
(DIM_MATCH / DIM_MISMATCH) and value (VALUE_MATCH / VALUE_MISMATCH / NOT_EVALUATED).

Pilot (`formal_v0.1.json`, output `formal_v0.1_output.txt`): every numeric item from WO-X7 and
WO-X8 with a published answer.

```text
9 items      5 false caught (X02, X04, Y02, Y06 by value; X08 by dimensions), 4 true passed,
             0 false flags. Counting rule: one per formal record
not covered  scope and cause (X05, X06, X07, Y04, Y07, Y08): E9 is NOT_APPLICABLE; only the
             language encodings reach them
```

Two limits, stated before anyone relies on the 9/9:
1. The formalization is a language step. Claude wrote these records and also wrote both keys,
   so the setup shares its author with the answers. E9 removes language from the evaluation, not
   from the setup.
2. The tolerance decides close cases. Y05 is 8.3 percent off "about half", under the declared
   10 percent. The rule ("about" = 10 percent) was declared once for all items, by someone who
   knew the answers.

The cross-model test this suggests (v0.3): each family writes the formal records itself from the
claim and the source, blind to the key, and nolang.py evaluates them. Where two families'
formalizations differ (a different unit, a different expression, a different reading of "about"),
the language layer has become visible as data. The evaluation itself is identical for everyone.

Other no-language checks, PROPOSED, not built: a proof kernel (Lean's accepts or rejects; the
owner's formula-audit is a stdlib relative), geometry kernels (do the shapes fit), and pixel
comparison of plots as numbers.

## 9. v0.3, after WO-X9 (four families; results in `x9_v0.1/RESULTS.md`)

Status: PROPOSED. Two parts are built and held open for a check by another family: JinnZ2 #127
(nolang relation) and formula-audit #23 (wordslots INCOMMENSURABLE). The rest is design only,
not built. **Not established:** that these rules close the gaps found. They are the next thing
to test (WO-X10).

```text
lineage          every source and encoding row may carry derived_from (sha256 or path@commit of
                 what it was made from). A transcription, OCR text or quote is not independent of
                 its original (Indus, X8). residual_table counts distinct ORIGINS, and a row whose
                 origin is unknown counts as UNKNOWN, never as a new origin            [design]
substrate label  the current count is of distinct substrate STRINGS. The report says so, until
                 lineage exists                                                         [design]
shared framing   different substrates can still share the claim's own framing: its units, its
                 terms, its choice of what to compare (Kimi, X8). Each row records whether it
                 takes the claim's framing as given (FRAMING_SHARED / FRAMING_INDEPENDENT /
                 UNKNOWN)                                                               [design]
tolerance        "about" carries a tolerance declared in the items file before the run, with
                 who declared it and whether they had seen the key                      [design]
claimed value    copied from the sentence, never computed (Grok's circular Z01, X9)     [rule]
relation         claimed.relation: eq | gt | lt | ge | le, evaluated exactly            [#127, held]
comparatives     each comparative slot filling carries its own value and unit; x1 and x2 with
                 different units FAIL as INCOMMENSURABLE                                 [formula-audit #23, held]
                 (on the families' own X9 records it caught nothing: the units were not in the
                 fillings; the rule above is what makes it bite)
Lojban table     equality / conversion (dunli), cause (rinka), assumption: PROPOSED additions to
                 places.json, waiting for the owner's confirmation                      [not built]
scanned sources  before recording NOT_FOUND in a scanned PDF, check the page image; the text
                 layer can miss a printed sentence (L077)                               [rule]
```

### 9.1 After WO-X10 (Grok, Indus, GPT, Kimi read section 9 at 915c724)

Status: PROPOSED. Built from WO-X10: the relation, now with the tolerance validated (#135), and
units as written (formula-audit 474f5ac). Not built: everything below. Full returns are in
`dispatch/returns/WO-X10/`.

```text
basis / referent  [3 of 4 families: Indus D2, GPT D2, Kimi D2] the unit trap fires when the strings
                  AGREE and the referents differ (Z01: kWh/t of metal vs kWh/t of ore; Kimi's own
                  X9 record passed). Each comparative records x3 and every conversion used to reach
                  a common basis, as inputs with value, unit and who chose them; a comparison with
                  no recorded basis is UNKNOWN, never PASS. The fix built for Z01 does not catch Z01
                  until this exists
alternatives      [GPT D2] when a sentence has two honest formalizations, keep both, each with its
                  own scoped verdict; do not pick one silently
quote span        [Indus, GPT D1] a claimed value carries the quote id and offsets it was copied
                  from, and which of several numbers in the sentence it is (Kimi: Z02); the
                  relation word is mapped from the quote, not chosen
which words survive [Kimi D2] a rule for which words of a claim must reach the record (X9 step 5:
                  dropping "because" flipped the verdict)
lineage           [all four] derived_from is honour-system: walk it transitively, resolve every
                  pointer against held bytes, and count an unresolved pointer as UNKNOWN
framing           [all four] FRAMING_* is self-declared: record what the encoding took from the
                  claim (scope, quantity kind, material basis, unit, operator) as fields, not a tag
tolerance         [Indus, GPT, Kimi, Grok] declared after seeing the key or the computed value →
                  the item is UNKNOWN, not merely annotated; a relative band treats all scales
                  alike; "at least about N" is written as an explicit moved bound (Kimi A3)
counting          [Indus D1] NOT_EVALUATED and UNKNOWN are never counted as pass or "not false";
                  a verdict line shows the margin (Kimi: +0.9% and +50% read the same)
Lojban table      [Indus, Kimi] pin the table version per run; a PASS on a PROPOSED entry is not
                  confirmation; filled cause slots are not evidence of cause (GPT)
scanned sources   [all four] an artifact, not a rule: page id, region, resolution, who read it;
                  illegible = UNKNOWN, never NOT_FOUND
multi-family step [Grok D2] the sentence-to-formula step itself is done blind by two families
                  before a formal record is trusted
```
