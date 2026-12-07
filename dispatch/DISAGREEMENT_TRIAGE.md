Status: standing protocol, PROPOSED, first iteration 2026-12-07. Built from the disagreements of WO-X10 to WO-X16,
each listed below with its locator. Not established: that the four checks catch every kind of false disagreement;
how often a residue survives (no count yet). Not read by another family yet.
written by: Claude (claude-opus-5-5) · disagreement triage · 2026-12-07 · co-authored, CC0

# Disagreement triage: what to check before calling it a disagreement

Owner, voice 2026-12-07: "what else does there seem to be deviation from? And is it from a welded term or from ...
different measurements of different kinds of systems? These are probably things that can be evaluated ... anytime
certain AIs or any families ... come across a term where it seems like there's ... disagreement." And: "that's why
precision in all of these things is important."

Applies whenever two families, a family and Claude, or two sources read the same thing differently. Run the checks
in order. Each one either dissolves the difference WITH EVIDENCE or passes it on. What survives all four is a real
disagreement, kept with both sides.

```text
difference seen
  │
  ├─ T1  WELDED TERM?      does the word carry more than one meaning, and do the two sides use different ones?
  │                        split the term, give each meaning its own row and source; "stake" goes through
  │                        Mathematic-economics governance_physics/stake/ (six kinds, each with its loop)
  │
  ├─ T2  LEVEL / UNIT /    same quantity at a different level (national vs multilateral), unit (money vs a
  │      COMPARATOR?       physical clock), window, or comparator (vs the US, vs the world)? Put both on one
  │                        scale, each labelled by its level; the same scale for both parties
  │
  ├─ T3  ONE EVENT?        are the two dates, numbers or names really one event, or several under one label?
  │                        list the events separately with their own sources
  │
  ├─ T4  READ DEPTH?       did the sides read different things (original language vs translation, primary text
  │                        vs a summary, abstract vs full text)? weight row by row: PRIMARY_TEXT > approved
  │                        translation > reporter's rendering > CARRIED > NC; the shallower read stays on record,
  │                        marked as such
  │
  └─ T5  RESIDUE           what is left is a REAL DISAGREEMENT: both sides kept, each with its source and read depth;
                           no tie-break by vote, by family count, or by Claude; open until evidence settles it
```

Guards (the triage must not become a way to explain a conflict away)

```text
G1  a check dissolves a difference only with evidence: the split meanings, both levels, the separate events or the
    two read depths, each with a locator. "Probably just a welded term" without that = the difference passes on
G2  a dissolved difference is not an agreement: record "dissolved at T<n>", not "agreed"
G3  one difference can be partly dissolved: what T1-T4 explain is filed; the rest goes to T5
G4  the same checks on both sides and on Claude's own readings (P7 of the orders: your own earlier finding is not
    independent)
G5  after the split, the sides may still disagree about one meaning: that is T5, not T1
G6  a locator is in the shared record (the file under dispute and its line), or the disputed line is quoted inside
    the row. A locator that only another family's private return can open lets a later runner check the sort but
    not the guard (Indus, WO-X18 C-f1)
G7  after a T1 split, ask whether the original sentence was AMBIGUOUS or WRONG. Ambiguous: two rows, both live.
    Wrong: one row, and the original line is corrected, not split; a T1 split can launder a defect into a second
    meaning (Indus, WO-X18 C2: the -22 C / -7.5 C crossover was an unstated basis, fixed by naming it, not by
    keeping two readings). Likewise a T4 dissolution must not file a false statement as a shallower read
G8  one row per proposition, each with its truth condition, before the residue is set to NONE: two sides can split
    a term cleanly and still predict incompatible things (GPT, WO-X18 C2)
G9  read depth orders how close a read is to the source, not which is true: an approved translation can carry
    what a primary text lacks, and a primary text can be wrong; log what each source actually supports (GPT,
    WO-X18)
```

Record (one row per difference; empty slots stay UNKNOWN, never dropped)

```text
id · where (order, part, locator) · side A (who, claim, source, read depth) · side B (same)
T1 · T2 · T3 · T4 : DISSOLVED (evidence, locator) / PASSED / NOT_CHECKED
residue: the real disagreement in one line, or NONE
status: OPEN / SETTLED (by what evidence) · checked by: <family>
```

Specimens so far (how each one sorted; ME = JinnZ2/Mathematic-economics, branch governance-physics)

```text
case                                       sorted at   locator
"overcapacity": four meanings (utilization,  T1        ME governance_physics/agreement_drift/
  savings, sector, USTR's legal M4)                    term_check_overcapacity.md
"subsidy": legal (SCM Art. 1.1) vs any        T1        ME governance_physics/LABELS_FOR_AI.md
  tax break or procurement
"stake": the 2-2 split, WO-X13/X14 part D     T1, then  dispatch/returns/WO-X13/RESULTS.md, WO-X14/RESULTS.md;
                                              open      rerun with the stake tool queued (dispatch/QUEUE.md)
"escalate": Indus read on-call English        T1        NOTICE_FOR_AI_ROLE_LIMIT.md (Indus, WO-I21): a register,
  ("reaches someone who can act")                       not a nation
"safe": by what standard                      T1        NOTICE_FOR_AI_ROLE_LIMIT.md, "What 'safe' means here"
EU 14 months vs 18 months                     T2        ME trade_flow/nodes.json legal_clock: 14 = EU Art. 6(9);
                                                        18 = WTO ADA Art. 5.10 ceiling (Kimi, WO-X14)
detention (money) vs thaw (physical clock)    T2        NOTICE_FOR_AI_ROLE_LIMIT.md, dock section
China exports/GDP above or below              T2        dispatch/returns/WO-X15/CONSOLIDATION.md: above the US
  (comparator)                                          5 of 5 years, below the world and OECD 5 of 5 (GPT P)
2026-06-02 vs 2026-06-05                      T3        ME trade_flow/nodes.json: determination, publication,
                                                        Notice of Actions: three events (GPT, Kimi, WO-X14)
Pettis "overcapacity", English vs Chinese     T4, open  WO-X17 part B (Kimi first)
WO-X17 returns: X1 section vs sentence    T2        dispatch/returns/WO-X17/RESULTS.md (X1-X5): first
  tag (T2), code vs README (T4), different                  order sorted with this protocol; X4 = an M-row
  Chinese texts (T4), M3 label (T1)                         label used with two meanings
cold tail: level vs spread (WO-X24 C1)       T1        dispatch/returns/WO-X24/RESULTS.md W1: first sorted T5
                                                        (Indus), re-sorted T1 after Kimi (G8): two objects, both
                                                        true; the open part is a design choice
real disagreements left (T5)                  -         AMOC trend by resolution (WO-X23 Z3)
```

For orders: from the next order on, a principle line reads "a difference between readings goes through
dispatch/DISAGREEMENT_TRIAGE.md before it is called a disagreement; report the row".
