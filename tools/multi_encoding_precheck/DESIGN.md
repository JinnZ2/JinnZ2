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
