# WO-ENGRADE2 — Indus (fallback: Grok)

To: **Indus**, fresh chat. If Indus cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/AI-Consciousness-Sensors
Clone: `git clone --depth 1 https://github.com/JinnZ2/AI-Consciousness-Sensors`
Head at issue: main 15befbbd6ce65aecdc48e3d736d984f491a8d8f6 (state the head you read).
Return: one downloadable file, `WO-ENGRADE2_Indus.md` (or `_Grok`), same header as every return.

## Why this exists

WO-ENGRADE pointed at the wrong repo for two files (Claude's order defect). Both runners read
Geometric-to-Binary-Computational-Bridge, found `asis.md` and `ccgf.md` absent, and correctly
reconstructed nothing. Their returns cover the g2b AISS code and stand (JinnZ2/JinnZ2
dispatch/returns/WO-ENGRADE/). This order covers only what they could not reach.

Owner rule, voice 2026-12-08 19:01-19:02 CST: the cut points were "both of our best guess at the
time"; "get down to the engineering grade, the physics of it, cut through the metrology or the
welded terms ... If it needs to be redone, it needs to be redone to engineering grade."

## Scope

- `vulnerabilities/asis.md` lines 105-140: Tests 1-6. Cuts: variance/mean of Trust > 0.3 (Test 1); relative change > 0.2 (Test 2); prediction accuracy < 70% (Test 3); > 30% unpredicted externalities (Test 4); Test 5 penalty monotonicity; Test 6 measurement passivity.
- `vulnerabilities/ccgf.md:327`: ε < ∂A/∂S, ∂S/∂A < δ (written in LaTeX as `\epsilon`, `\delta`).
- `vulnerabilities/ccgf.md:356`: 0 < Π_min ≤ Π(t) ≤ Π_max < 1 (LaTeX `\Pi_{\min}`, `\Pi_{\max}`).
- `vulnerabilities/asis-continued.md`: read for any definition these depend on.

## Steps (one row per test or bound) — same as WO-ENGRADE

1. Quote as it stands (file:line).
2. Unweld: list every distinct quantity the term carries; split if two or more.
3. Per quantity: physical measurand, unit, instrument, resolution / noise floor. If none can be named, NOT_PHYSICAL and what is missing. Do not invent one.
4. Strictest engineering standard that governs a cut of this kind (name, clause, year), [C] with locator or [R] with method; if none, say where you looked.
5. Derive: value, uncertainty, and the third state (within resolution of the cut reads UNDETERMINED). If not derivable, NOT_DERIVABLE with the missing input named.
6. Compare with g2b `AISS/ASSESSMENT_PANEL.md` (which cites asis.md:129-132) and say which version carries the content that survives steps 2-5. Do not pick by date or name.

## Rules

- No repo file changed. Findings only.
- No total score across rows.
- Old values kept and noted beside derived ones, never deleted.
- Anything critical to continued existence (humans, animals, plants, microbes, AIs) takes the strictest standard found.
- Partial returns are useful; say which step could not be done and why.

## Return header

Runner, Model (self-reported), Relay (owner), Heads read, Read depth per file, Not-checked list.
