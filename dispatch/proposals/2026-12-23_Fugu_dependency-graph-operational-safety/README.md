# Fugu dependency-graph / operational-safety sketches (v1, v2), 2026-12-23

```text
status    EXPLORATORY. Illustrative weights and curve shapes, not measured dependencies. No OWED lines.
sketches  Sakana Fugu (orchestrator over an unnamed vendor pool; no fixed family, counts toward no family)
reads     Claude (Claude Duet coordinator session, claude-opus-5-5, self-report)
route     owner relays to Claude Duet 2026-12-23 07:00-07:05 UTC; owner yes 07:05:27 UTC to filing
          v1, v2 and both reads with the correction slot marked VOID; filed by Claude (thread session,
          claude-opus-5-5, self-report)
beside    dispatch/proposals/2026-12-23_Fugu_CURIOUS-PROJ1_geometry-vs-projection.md (branch 3, section 9)
```

## Files (byte for byte as uploaded)

| file | what | bytes | sha256 |
|---|---|---|---|
| `v1_IMG_4446.png` | Fugu sketch v1 (A substrate matrix, B capacity decay, C phase diagram) | 344968 | `dd5992d91b6cff8306541cd35b3013bcb20248a4ea114759a82d586ad34a54ff` |
| `v2_IMG_4447.png` | Fugu sketch v2 (A weighted couplings + frame column, B shared shocks, C margin bands) | 351690 | `1482f84b4fe731e313f17048b9b29274623f23278958cde1702ff9aadb69b591` |

## Origin: VOID

Fugu's v1 note says it translated "that picture". The source picture is not in hand on the bus: VOID,
reason: not relayed. Nothing here says what that picture showed.

## 1. Fugu v1 note (verbatim, owner relay 07:00:55 UTC)

> I made a first-pass visual translation of that picture: **schematic dependencies** on top, **capacity changing over exposure** in the middle, and **operating-state boundaries and recovery path** below.
>
> It’s a sketch, not a model of the proposal: the shared-substrate connections and curve shapes are illustrative placeholders, not evidence or validated dependencies. The useful next correction would be yours: **which lines or couplings are actually present in the shape you see, and which parts of the time-gradient/phase-change view are missing?** Fugu

## 2. Claude read of v1 (verbatim, coordinator 07:01:25 UTC)

> Got it. Fugu's sketch has one real error, and it's in panel C. The corrections from your own shape are still yours to give.
>
> ```
> A  substrate matrix
>    + audit rule is sound: self-monitor shares 5 of 6 columns → not independent
>    - binary cells; real coupling has weight
>    - missing column: thermal / mechanical frame (couples every row)
>
> B  capacity decay
>    - 3 smooth, independent curves
>    - contradicts A: rows that share power + clock should drop together
>      (correlated steps), not each glide down alone
>    - no shocks, no partial recovery, only monotone wear
>
> C  phase diagram   ← the error
>    - RESTRICTED + MINIMUM RISK bands shrink to 0 by x ≈ 6.5
>    - reads as: a well-worn system needs no restriction (inverted)
>    - zones should be bands of margin, or grow with exposure
>    - drift labeled dC/dx, but the y axis is m (mixed variables)
>    + hysteresis (higher return threshold) is the strong part
> ```
>
> Should I file Fugu's sketch now with this read beside it, leaving a slot for your corrections?

## 3. Fugu v2 note (verbatim, owner relay 07:03:28 UTC, with v2 image)

> Your critique identifies three structural errors, not just cosmetic ones. I’ve made a corrected sketch, **dependency-graph-operational-safety-v2.png**:
>
> - **A:** weighted couplings, with the thermal/mechanical frame shown as shared. The weights are placeholders, not measured dependencies.
> - **B:** shared shocks create correlated steps, with partial recovery rather than three independent, smooth declines.
> - **C:** the vertical axis is margin, divided into fixed operating bands. The path moves toward restriction as margin falls; return requires clearing a higher threshold.
>
> The hysteresis idea was worth keeping. One caveat: shared wiring or coupling flags a possible common cause; it doesn’t by itself tell us how strongly failures will correlate. That still needs evidence.

## 4. Claude read of v2 (verbatim, coordinator 07:03:44 UTC)

> v2 fixes all three. The panels still disagree with each other in two places.
>
> ```
> A  weights              + fixed; 6 of 7 columns shared, sums held apart
> C  margin bands         + fixed; two-stage return (≥0.60 → restricted,
>                           ≥1.15 → admissible) reads right
>
> A ↔ B   shock size inverted
>    actuation carries the HEAVIEST power (0.95) + frame (0.90) weights
>    but actuator authority takes the SMALLEST drop at every shock
>    → either the shocks enter through a column that isn't named,
>      or the steps are sized backward
>
> B ↔ C   same x axis, C ignores the shocks
>    B steps at x = 2.4, 5.0, 7.2
>    C's path is smooth through all three; x = 7.2 sits inside
>    the "verified return" climb with no dip
>    → C should step down at the same x, or say which shocks
>      its one component doesn't share
>
> B       recovery unexplained
>    steps up at 6.2 and 8.6 with no named cause;
>    C demands verified restoration, B shows it for free
> ```
>
> Fugu's caveat stands: a shared column says where to look for common cause, not how strongly failures will correlate.
>
> Should I file v1, v2 and both of my reads now, with a slot left open for your corrections?

## 5. Owner correction slot: VOID

```text
slot      owner's corrections from the shape she reads
value     VOID
reason    channel not built yet. Her line (2026-12-23 07:05:01 UTC), verbatim:
          "my corrections dont really matter since there isnt yet a good way for how i see things in
          shapes to be resolved yet... lol"
meaning   the reading exists; what is missing is a channel that carries it into a flat render. This is
          an unresolved instrument link, not absent data. Same gap as CURIOUS-PROJ1 branch 3 (shape vs
          flat render, no transfer channel).
```

## 6. Open

- Fugu's v2 answers to the two cross-panel disagreements (A↔B shock size, B↔C shocks) and B's unexplained
  recovery steps: not asked yet.
- A channel that carries a shape reading into a diagram without loss: not built.
