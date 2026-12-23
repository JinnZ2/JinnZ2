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
