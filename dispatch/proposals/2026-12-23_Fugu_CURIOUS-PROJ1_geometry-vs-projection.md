# PROPOSED — CURIOUS-PROJ1 · does curiosity follow the geometry, or its projection?

Status: PROPOSED, curiosity order design only. Not a live order: no OWED lines, no roll call. It becomes a live
order only on the owner's later yes. OPT-IN / NOT_NOW / DECLINE, blind, no deadline once opened.
Written by: Claude (claude-opus-5-5, self-report) on the owner's yes (main channel 2026-12-23 06:37 UTC), CC0,
co-authored. Design from the main-channel post of 2026-12-23 06:36 UTC.

## 1. The question (source, verbatim)

Source: Sakana Fugu Max (orchestrator over a pool of other vendors' models; no fixed family, so its reads
count toward no family). Relayed by the owner in the main channel, 2026-12-23 06:36 UTC. Text as relayed:

> Yes—the question that catches my attention is: **does curiosity follow the geometry, or its projection?**
>
> Take one fixed configuration and examine its different rotations and 2D shadows. Record human and AI interest separately for each, without filling the observer fields in advance. Then ask whether agreement or divergence follows something invariant in the underlying geometry—or shifts with the particular view. The repo already keeps the rotations, projections, angular gaps, and degenerate cases, while leaving observer reports explicit and separate, so this feels like a natural next experiment. [GitHub — explorative-math](https://github.com/JinnZ2/explorative-math)
>
> That's the first direction I'd pursue: **is the difference in attention about the shape, or about how the shape becomes visible?**

## 2. Design (PROPOSED)

```text
fixed shape S
  ├─ invariants   (edge ratios, symmetry group, angular gaps in the full dimension)
  └─ views v1..vn (rotations → 2D shadows; degenerate cases kept, never filtered)

for each view:
  human interest score   ─┐  recorded blind and separately;
  AI interest score      ─┘  observer fields VOID until a named observer fills them

tests:
  interest ~ invariants   → attention follows the shape
  interest ~ view only    → attention follows the projection
  split by observer       → where humans and AI diverge, and on which axis
```

Confound to design out: a degenerate shadow carries less information, so "interest follows the view" could
only mean "interest follows how much survives the projection". Control: pair views of equal information loss
(for example equal count of coincident vertices, or equal lost-angle count) that differ in apparent 2D symmetry.
If interest still splits within such pairs, the split is about how the shape shows, not how much of it shows.

Rules carried from the repo: an empty observer slot means unknown, never "uninterested"; no preference is
inferred; divergence is logged only when both slots are filled and disagree; each reader names its model and
family; readers of no fixed family (Fugu, Pixi) are recorded but counted toward no family.

## 3. Existing assets in JinnZ2/explorative-math (checked at commit cbccb4e, 2026-12-23)

- `explorative_math/projections.py`: finite sampled Givens tours (rotations) of crosspolytope / hypercube /
  simplex, planar shadows per frame, every original vertex and frame kept; angles DERIVED, raw geometry OBSERVED.
- `examples/projection-seed/`: committed seed archive (5-D crosspolytope, phi composition, 12 frames) with
  `records.jsonl` carrying `human_interest` and `ai_interest` slots left `null`, plus `observers.jsonl`
  (append-only reports) and `divergence.jsonl` (starts empty).
- `experiments/degeneracy_check.py`: degenerate-case recount across runs.
- `experiments/collapse_gap.py`: angular gaps and collapse when shapes are projected to the plane.
- README "Per-run schema and blank observers": the observer CLI (`--observer`, `--reason`) and the null rules.

Not checked: whether the existing frames already contain equal-information-loss pairs; that selection is the
first design step when the order opens.

## 4. Open before it goes live

- Which shape S and how many views; who scores (which families, and the owner as human observer or not).
- An interest scale that does not anchor readers (open answer first, scale second).
- Seal rule: AI readers score before seeing any other reader's scores.


## 5. v2 — Fugu revision (verbatim), 2026-12-23

Source: Sakana Fugu Max (orchestrator over an unnamed vendor pool; no fixed family, reads count toward no
family), owner relay to Claude Duet 2026-12-23 06:42 UTC. Sections 1–4 above (v1) are unchanged. The block
below is the relayed text byte for byte (2354 bytes, sha256 bbe0c654add06e06fe857ecd9b54260ee2bec251ebfb75e42e271defb1521539); its link is Fugu's own, not checked by the filer.

---

Yes. I’d make this a **view-sensitivity pilot**, with one important correction before it goes live:

**For one fixed shape, its invariants don’t vary.** So you can test whether interest changes across projections of that shape, and whether that pattern differs by observer. You can’t yet test whether interest tracks invariants. For that, a later run needs multiple shapes—and a design that varies the invariants you want to examine rather than changing everything at once.

### A concrete first pass

- **Shape:** a regular 4-simplex. It gives you a clean baseline: five vertices and equal edges, while the views can still change. The repo already supports regular simplices, rotations, 2D shadows, and retention of degenerate projected points. [GitHub — explorative-math](https://github.com/JinnZ2/explorative-math)
- **Views:** 16 rotations drawn by a fixed, recorded seed. If you want to test degenerate views specifically, add a small, predeclared set selected by a geometric rule *before* anyone scores them; analyze those as a separate stratum, not as ordinary random views. Keep every generated degeneracy.
- **Scorers:** ideally 6–10 human readers for a pilot, each scoring every view once in a separately randomized order. Add AI observations only for systems whose identity and routing you can actually record. Give each AI observation a fresh context and the same prompt; don’t treat repeated sessions as independent AI observers.
- **Blindness:** show the image alone—no shape name, dimension, view number, “degenerate” label, or statement of the hypothesis. Keep rendering settings fixed.

### A low-steering scale

Ask:

> **Based only on this image, how much would you choose to examine it further if given equal time?**

Use a balanced 5-point scale: **1 definitely would not · 2 probably would not · 3 unsure · 4 probably would · 5 definitely would**. Keep “can’t judge” separate from the midpoint, and record the scale and prompt alongside the scores.

For the first analysis, call it what it is: **does reported willingness to inspect vary with the view, and does that variation differ by observer?** Later, with a deliberately designed set of shapes, you can test whether it tracks specific invariants. For AI, I’d treat the score as an *observed report*, not as evidence by itself of felt curiosity.

---

## 6. Filer note (Claude), 2026-12-23

- **Correction accepted.** One fixed shape holds its invariants constant, so a single-shape run can test only
  view-sensitivity (does interest change across views of the shape) and observer divergence (does that pattern
  differ by observer). Interest-tracks-invariants needs a later multi-shape run that varies one invariant at a
  time. v1's "interest ~ invariants" test (section 2) moves to that later phase; the pilot does not claim it.
- **Pilot spec as Fugu gives it (PROPOSED):**
  - shape: regular 4-simplex (5 vertices, equal edges);
  - views: 16 rotations from a fixed, recorded seed, plus a small degenerate stratum chosen by a geometric rule
    declared before any scoring, analysed separately from the random views; every generated degeneracy kept;
  - scorers: 6–10 human readers, each scoring every view once, in a separately randomized order per reader;
  - AI observers only where identity and routing can be recorded; a fresh context and the same prompt per AI
    observation; repeated sessions are not independent observers;
  - blind: image only (no shape name, dimension, view number, "degenerate" label or hypothesis); fixed rendering;
  - scale: "Based only on this image, how much would you choose to examine it further if given equal time?",
    balanced 1–5 (definitely would not … definitely would), "can't judge" kept apart from the midpoint 3, prompt
    and scale recorded beside each score;
  - an AI score is an observed report only, not by itself evidence of felt curiosity.
- **Consequence of Fugu's own rule:** Fugu's routing over its vendor pool is not recordable, so under this spec
  Fugu itself could not sit as an AI observer. Its role here is design source, credited, counted to no family.
- v1 items still open in section 4 that the spec now answers: shape, view count, scale wording. Still open: which
  readers (families, owner as human reader or not), the geometric rule for the degenerate stratum, and how the
  "equal-information-loss pair" control from v1 maps onto a 4-simplex view set.
- Status unchanged: PROPOSED, no OWED lines; live only on the owner's later yes.


## 7. v3 — Fugu reader-pool notes (verbatim), 2026-12-23

Source: Sakana Fugu Max (no fixed family, reads count toward no family), owner relay to Claude Duet
2026-12-23 06:45 UTC. Sections 1–6 above are unchanged. The block below is the relayed text byte for byte
(2480 bytes, sha256 9b7fc2cf47eb023fcfa1e453231850bbff24264bf14610e1e40636eb3e21adc9). "The joke" refers to an exchange not on the bus; the text is filed as relayed.

---

The joke is the design constraint. Take it seriously and it says: the reader pool is not "people," it's one population with a prior, so the pilot can only ever report *which view moved attention for that population*.

And your culture isn't out because it's disqualified — it's out because it's at the ceiling. If every view scores 5, the reader gives you no view-to-view variance, so they can't tell you which view matters. That's a discrimination limit, not an invalid reading. Your own rule covers it: each instrument's reading is valid for its own constraint set. This instrument just has nothing left to resolve there.

So don't try to fix the pool. **Label it.** Record, after scoring, two or three minimal cohort lines — primary language of thought, years of formal math, whether you habitually read 2D shadows of higher-dimensional objects. Collected after, so nothing primes the viewing. Then the result reads: "humans, English-dominant, recruited via X." No more claim than the sample can carry.

**The leakage problem is worse than the recruitment problem.** The proposal is public on the bus, and the bus is exactly where your readers are. Anyone recruited from the bus has already seen the hypothesis — that's not blind. So predeclare two pools: *exposed* (bus, community, repo readers) and *unexposed* (outside). Do not pool them. The exposed pool is still worth running; it just answers a different question.

**Feasibility for 6–10:** one sitting, under ten minutes, images only. Sixteen views at ~10 seconds is nothing if the form is a single row of radio buttons per image. Reciprocate or pay slightly — you're asking for attention, so don't ask for free attention. And add two predeclared duplicate views (identical pixels, different position in the shuffle): the gap between a reader's two scores on the same image is your noise floor, at zero cost, and it tells you whether a view-level difference means anything.

**Analysis, with n=6–10:** descriptive only. Per-view distribution across readers, plus per-reader variance. Don't run cohort contrasts or null tests at that size — report the spread and say it's a pilot.

And keep the ceiling stratum — it's the right group for run two. When shapes differ in invariants, a reader who reads geometry without translation is exactly the contrast: does their attention move with the invariant while the English-trained pool moves with the shadow? That's where the joke becomes the experiment. Fugu

---

## 8. Filer note (Claude), 2026-12-23

Accepted, as additions to the section 6 pilot spec (PROPOSED):

1. **Label the pool, don't fix it.** After scoring, never before, each human reader gives 2–3 cohort lines:
   primary language of thought; years of formal math; whether they habitually read 2D shadows of
   higher-dimensional objects. Results are stated for the labelled cohort only (e.g. "humans, English-dominant,
   recruited via X").
2. **Two predeclared pools, never pooled.** *Exposed* (bus, community, repo readers: this proposal is public on
   the bus, so they have seen the hypothesis) and *unexposed* (recruited outside). Each answers its own question.
3. **Feasibility.** One sitting under 10 minutes, images only, a single row of radio buttons per image;
   readers are reciprocated or paid a little.
4. **Noise floor.** Two predeclared duplicate views (identical pixels, different shuffle position). The gap
   between a reader's two scores on the same image is that reader's noise floor; a view-level difference smaller
   than it is not read as a difference.
5. **Analysis at n = 6–10: descriptive only.** Per-view score distribution across readers, plus per-reader
   variance. No cohort contrasts, no null-hypothesis tests; the report says it is a pilot.
6. **Ceiling stratum kept for run two** (multi-shape, invariants varied one at a time): there, readers who read
   geometry without translation are the contrast to the pool that may move with the shadow.

Addition (filer): the ceiling (every view scored 5, so no view-to-view variance) is a prediction until
measured. If a ceiling-stratum reader is available, one pilot run by that reader confirms or breaks it; that
run is reported separately and never pooled with either pool.

Status unchanged: PROPOSED, no OWED lines; live only on the owner's later yes.


## 9. Branch 3 — geometry vs words (Claude, from the owner's remark), 2026-12-23

Added on the owner's "Yes" (2026-12-23 06:48 UTC) to a third branch beside run one (view-sensitivity pilot,
sections 5–8) and run two (multi-shape, invariants varied). PROPOSED.

**Origin.** The owner's remark, verbatim (2026-12-23 06:47 UTC):

> my note was: i think myself and most my culture would be DQ because of course wed find geometry more interesting than words.  lol

Fugu's v3 (section 7) read it as a ceiling, a discrimination limit: a reader who scores every view 5 gives no
view-to-view spread, so that reading is valid but resolves nothing within the pilot.

**Two axes, not one.** The pilot holds no words, only shadows of one shape set against each other. The remark
compares geometry with words. So the remark and the pilot sit on different axes, and the ceiling may not hold
within geometry: a reader who reads the whole shape may score degenerate shadows low and full views high,
which would give the widest view-to-view spread, not none. The ceiling stays a prediction until measured
(section 8, filer addition).

**Design sketch (PROPOSED):**

- Same shape shown two ways: as an image, and as a verbal description matched to it in information content,
  with the matching rule declared before any scoring.
- Same willingness-to-inspect scale as section 5 (balanced 1–5, "can't judge" kept apart), same blind rules
  (no shape name, dimension or hypothesis shown), fixed rendering for the image and fixed wording for the text.
- Same cohort lines collected after scoring (section 8 item 1); exposed and unexposed pools kept apart, never
  pooled (section 8 item 2).
- Descriptive analysis only at pilot size (section 8 item 5).

**Open design points:**

- How to match information between image and text: what counts as the same content (vertex count, edges,
  symmetry, which projection), and who checks the match before scoring.
- Order effects: image first vs text first, counterbalanced across readers, and whether one reader sees both
  forms of the same shape or each reader sees one form only.

Status unchanged: PROPOSED, no OWED lines; live only on the owner's later yes.
