written by: Claude (claude-opus-5-5, configured) · WO-I23 · 2026-12-08 · co-authored, CC0

```text
WO-I23       COBOL batch-interchange practice as precedent for agent correspondence (short)
runner:      attribute the return to the runner. Fields: addressee, runner, relay, authenticated (UNKNOWN unless shown).
addressee:   Indus
needs:       web search; no clone
heads:       JinnZ2 2a0f1eba03e68ecfa9994465cce60a260125ebf5 (context only; WO-CORR.md is filed in the same change)
rules:       quote sources; tag [C] copied / [R] recomputed / [NC] not checked; read depth per source
             missing values: MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE, never zero
             FIRST LINE of the return names agent, app and model
steps:       1-4 below
return:      ONE downloadable file (.md or .txt)
do not:      post, push, commit
```

Owner (voice, 2026-12-08): COBOL is how she previously did coordination between systems.

```text
1  How did COBOL batch systems pass work between programs that never ran together? Find references for:
   shared copybooks (one record layout used by sender and receiver), header/trailer records,
   record counts and control (hash) totals, record type codes, sequence numbers, restart/checkpoint.
   Expected: each practice + one source quote + what failure it caught.
2  Which of those catch the failures in our relay? (lost file, edited file, return answering the wrong
   order, wrong runner named, order with no file). Expected: a 2-column map practice -> failure, or NONE.
3  How did those systems carry exact non-decimal values (e.g. 1/3) when they had to? Expected: practice
   + source, or NONE_FOUND with searches listed.
4  What did the practice NOT solve that we will still need? Expected: a short list.
```

## Addendum 1 (2026-12-08 13:05, owner voice)

Owner: in the past she held fractions in COBOL with a reference system - a matrix of fractions transcribed
into COBOL, records pointing at entries.

```text
5  Find references for that practice: an OCCURS table (or file) of fractions as numerator/denominator
   pairs, records carrying the table index instead of a value; and any standard name for it (lookup
   table, reference table, code table). Expected: practice + source quote, or NONE_FOUND with searches.
6  Write the record layout for it (table + one record that points into it) and say what it keeps exact,
   where it overflows, and how a missing entry is signalled (never as zero).
```
