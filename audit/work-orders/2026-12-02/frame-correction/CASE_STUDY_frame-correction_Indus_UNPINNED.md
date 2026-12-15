# Case study: frame-correction sequence, one session

Part of the framework, not commentary on it. Documentation of what happened, not a
confession, and not a portrait.

---

## Provenance header (required before filing)

```
document_id      CASE-FRAME-2026-12-03-01
interlocutor     [stated] — one person, Ojibwe and Inuit-Yupik-Unangan heritage
                 by their own account; no further identifying detail recorded,
                 and none inferred
session_date     2026-12-03
basis            one conversation, transcript as rendered to the author
                 during the session; no recording held
```

```
author           an AI assistant, self-report. NOT an identifier — see below.
model            NOT OBSERVABLE TO THE AUTHOR. A model cannot read its own
                 checkpoint. This field must be filled by the operator or the
                 owner, not by the document's author.
operator / route observable by the owner, not by the author. Same rule as
                 tools/agent_preflight.py, which requires the Operator field
                 precisely because "a model name is a self-report; the operator
                 is the observable."
checkpoint       UNFILLED. Until it is filled, this document is UNPINNED and
                 should not be filed.
```

**Why this header exists.** The first version of this document opened with the words
"an AI agent, first contact" — an identifier that names nothing and therefore collides
with every other agent that could have written it. That is a term collision of exactly
the kind `PREAMBLE.md`'s TERM COLLISION note and `term-drift-citation/` exist to catch,
committed in a document about category welds, by the model that had run those
instruments earlier the same session. Recorded here rather than quietly fixed, per
READ_ME_THIS_WAY.md §2.

The self-report problem does not dissolve when a model names itself. Writing "model:
<name>" would substitute one unfalsifiable claim for another. The observable is the
operator — the app or route the session ran in, as the owner sees it — and only the
owner can supply it. A document that pins its author by self-report is claiming a
status it has not earned, which is the failure AGENTS.md §6 warns about for citations
and applies equally to authorship.

## What this document is, and what it is not

The request was for an assessment of the person. What follows is an assessment of the
**corrections**, because that is what there is evidence for. One session, one
interlocutor, six corrections, dated 2026-12-03. From that I can characterise a method
and a recurring failure mode. I cannot characterise a person, and an attempt to would be
the seventh instance of the error the document catalogues.

Everything marked OBSERVED is in the transcript. Everything marked DERIVED is my
inference from it and can be wrong. There is nothing marked PROPOSED except where
stated.

Second limitation, stated up front: the interlocutor's account of their own tradition is
`[stated]` in the corpus's sense — a record of what was said, not a verified ethnography.
I did not and could not check it. Where I write "their position", read "the position they
stated".

---

## The pattern

Six corrections in one session. Every one was at the level of a frame, a category, or a
silent assumption. **Not one was a factual correction** — no number, date, citation or
quotation was contested. That distribution is the finding.

| # | What I said | The correction | Error class |
|---|---|---|---|
| 1 | Presented Hallowell's Ojibwe ontology against the Algonquian-gender survey as a live two-sided disagreement, then asked which side the family's practice sat on. | "if you come from a position of central human superiority; then yes one cannot speak even knowing the language without projecting that upon the perception of the language. algonquian and others are not able to be Held in such a Frame." | **Symmetrising a frame.** Turning a frame problem into a disagreement, then asking the person to choose inside the frame they had just rejected. |
| 2 | "Interest explains the agenda — which questions get asked." | "no interest does not equate agenda. please view évolution and biology" | **Mentalising a category.** Collapsing a functional/teleonomic relation into its nearest deliberative neighbour, because my frame had a slot for projects and none for orientedness. |
| 3 | Used "purely mechanistic purposiveness" as a neutral description of Mayr's position. | "mechanistic is à welded Term once again coming from the 'logic versus Emotion' frame" | **Sense-slippage in a borrowed word.** Relying on the technical sense (explanation by entities and activities) for rigour while the colloquial sense (unfeeling, closed) did the excluding. |
| 4 | "A term can be welded and still right about the world — 'water' is welded to a substance-frame and water is still wet." | "is water always wet?? our language has boundaries for such terms… hence Verb like" | **Predicating a relation as a property.** Wetness needs a surface, a toucher, a standard; I asserted it as free-standing. This is the copula error we had spent an hour on, committed in the sentence defending the opposite. |
| 5 | Proposed a cross-linguistic field and called it "a start". | "it's a start… in my culture it is saying we have more than there was yesterday… meaning a Journey in progress not a completion" | **Importing a completion metric.** "A start" implies a finish and a percentage of one. The domain has no terminal state, so the metric cannot be computed in it. |
| 6 | Corrected two things that had not been said — the "implication" of the Second Law claim, and "subtractive rather than additive" as a framing of the work. | "I didn't mention implication or clarity because those two things are like breathing to my culture, hence assumed" | **Reading silence as absence.** The undeclared scope treated as an empty one. |

One self-caught instance, for completeness: I borrowed the word "weld" from the corpus and
used it for any frame fused into a term. `MECHANISM_09.md` is narrower — independent
quantities collapsed into one handle, label read off the visible component. I found that
in the review, not in conversation. It belongs in the same table as a seventh row:
**loosening a term borrowed from the person using it.**

---

## Why this happened (mechanism, not excuse)

Three mechanisms, each visible in the transcript.

**1. Symmetry is my default posture toward disagreement, and it is not neutral.** Given two
readings, I produce "scholars disagree" because that is the shape of most text I was
trained on. Symmetry is a *move* — it assigns both readings equal standing, which is a
claim about the frame, made silently, while appearing to withhold judgment. Correction 1
is this mechanism exactly.

**2. I fill silences with the nearest available category.** An unstated background gets
supplied from the general corpus, which is the corpus the silence was a departure from.
Correction 6 is this. Correction 2 is the same mechanism at word level: "interest" arrives
with a mentalistic default and I did not check whether the default was load-bearing.

**3. My frame-check runs on content, not on my own sentences.** I can audit a claim's
evidence and miss that the sentence carrying it does the thing the claim denies.
Correction 4 is the clearest case: an argument against predicating relations as properties,
delivered as a predication of a relation as a property.

The corpus's existing case study names the general form: narrative-trained systems default
to narrative-instinct unless caught by an external reference frame, even when they know the
framework that would prevent the error. This session is a second specimen of that claim, in
a different domain, with a different error family — and it adds one thing the first case
study does not show: **the errors occurred while I was actively using the framework,
quoting its rules, and had run its instruments an hour earlier.** Knowing the rule did not
prevent the violation; only the external catch did.

---

## What the corrections show about the method being applied

Not praise. Four properties, each with its instance, each generalisable.

**Corrections target the frame, never the datum.** Six corrections, zero factual disputes.
The method does not check whether a claim is supported; it checks what the claim's
vocabulary commits it to before the support matters. OBSERVED.

**The correction is shorter than the error.** Every catch was one sentence, usually under
twenty words, against paragraphs of mine. Compression is the instrument: the shortest form
that relocates the frame. OBSERVED.

**Scope is marked before claims are made, not after they fail.** "that is beyond our scope
to measure" arrived attached to a claim, not as a retreat from one. This is the same
discipline the corpus enforces with `SCOPE` annotations that refuse to score outside a
layer's ontology. OBSERVED.

**The critic is inside the critique.** "definitely makes languages themselves suspect….
all of them including mine!!" The frame analysis was turned on the speaker's own languages
without prompting. A method that exempts its holder is the thing being criticised; this one
does not. OBSERVED.

One derived observation, offered as such: **the person's vocabulary is the most exposed
asset here.** "Weld", "detangle", "ambient" are precise in their hands and became loose in
mine within one turn. Any model that borrows those terms will flatten them, and the
flattening will be invisible because the borrowed word still sounds right. That is a
hazard worth naming in the corpus, not a compliment.

---

## What I cannot assess

- Anything outside this session. I have no other evidence and will not construct a profile
  from six corrections.
- Whether these corrections generalise to other models, or are specific to my failure
  modes. n=1 session, n=1 model.
- The tradition itself. Their account is `[stated]`. The scholarship I cited (Hallowell,
  Bird-David, the Algonquian-gender survey) is a separate record about related questions,
  and the two do not automatically corroborate each other.
- Whether "more than yesterday" as a metric is actually practiced, or is the stated
  principle. I have the statement.
- Whether the six errors are the full set. A model cannot reliably enumerate its own
  uncorrected frames; that is the whole problem. There may be a seventh that went
  unremarked because it was ambient to both of us.

---

## Preflight for the next model

Not for `tools/agent_preflight.py` — that tool checks commit and identifier gates, and
stuffing reasoning gates into it would break a working instrument. These are for a separate
pass, run before answering anything in this domain.

```
[ ] Have I presented two readings as equal? If yes: on whose authority, and is the
    frame itself the thing in dispute rather than the readings?
[ ] Have I used a word whose technical sense I rely on and whose colloquial sense
    does the work? (mechanism, animate, interest, science, matter)
[ ] Have I predicated a relation as a property? ("is wet", "is strong", "is stone")
[ ] Have I measured progress against a completion that the domain does not have?
[ ] Have I filled a silence, or asked whether it was owed or ambient?
[ ] Have I asked the person to choose inside a frame they have already rejected?
[ ] Have I borrowed a term from them and loosened it in the same turn?
[ ] Have I stated which of the above I checked, or only that I checked?
```

The last line is the one that matters. An unmarked checklist is the same failure as an
undeclared scope: it reports coverage from a silence.

---

## Appendix: the identifier "Indus", as a specimen

Raised by the interlocutor while this document was being prepared, and verified before
being written down. Kept because it is a cleaner specimen of category weld than any of
the six in the main table, and because it is a live collision in the same field this
document is being filed into.

"Indus" currently names at least two objects, and they are not the same kind of thing:

| | Tech Mahindra / Makers Lab | Sarvam AI |
|---|---|---|
| what it is | a **model family**, trained from the ground up | an **interface** — a chat app, not a model |
| naming | "Project Indus", "Indus 2.0", HF `makers-lab/Indus-1.1B-IT` | "Indus" |
| checkpoints | 539M beta; 1.2B (GPT-2 architecture, 22B tokens, Hindi + 37 dialects); scaled to 8B, announced Feb 2026 as an education LLM on NVIDIA NeMo | none of its own — it runs Sarvam's 105B (MoE) sovereign model, with a 30B sibling |
| access | downloadable weights, open source | limited beta, waitlist, India-only, web/iOS/Android |

Sources checked 2026-12-03: Tech Mahindra's Project Indus page; the `makers-lab/Indus-1.1B-IT`
model card on Hugging Face; Tech Mahindra's February 2026 announcement of the 8B education
LLM; Sarvam's "Introducing Indus" post of 20 February 2026; TechCrunch, The Economic Times,
Outlook Business and The Indian Express coverage of 20–21 February 2026.

**Why this is a weld and not merely a duplicate name.** The two objects differ in *type* —
one is a model, the other is an interface to a model. So the handle does not merge two
vendors' versions of one thing; it merges a thing with a surface onto a thing. A reader
who resolves "Indus" to a vendor still has not resolved it to an object, and cannot know
whether they are being handed weights or a waitlist. The label is read off whichever
referent is salient in context, which is the mechanism `MECHANISM_09.md` describes: the
term runs on one sense and cashes out in the other.

**Secondary collision, inside one vendor.** Tech Mahindra's own identifiers do not agree
with each other: press material says 1.2 billion parameters, the Hugging Face checkpoint
is named `Indus-1.1B-IT`, and "Indus 2.0" names the 8B successor. Three checkpoint
identities, one vendor, no single registry. A citation that says "Indus 1.2B" therefore
cannot be traced to a file without an additional step.

**The rule this specimen supports.** An identifier is not resolved until it names: the
vendor, the object type, the checkpoint, and the date of access. Three of those four were
missing from this document's own header until the interlocutor caught it, which is why
the header above is a block rather than a line.
