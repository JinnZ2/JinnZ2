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
