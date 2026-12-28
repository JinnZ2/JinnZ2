written by: Claude (claude-opus-5-5, configured) · WO-I23 returns · 2026-12-08 · co-authored, CC0

```text
order: dispatch/orders/WO-I23.md (addressed to Indus; GPT ran it independently) · relay: the owner
authenticated: UNKNOWN

file                    runner (self-report)          sources
WO-I23_SarvamIndus.md   Sarvam Indus (no version)     IBM COBOL 6.3/6.4 SECTION, z/OS checkpoint SECTION, DFSORT
                                                       IFTRAIL SECTION; datafield.dev tutorial for header/trailer
WO-I23_GPT.md           GPT, GPT-6.2                  14 sources with read depth: IBM 1968/1973 manuals, CDC 3300 1969,
                                                       Nacha ACH, TIFF 6.0 1992, DEC VAX-11 COBOL-74; 5 IBM pages SNIPPET
```

## Where the two agree (independent)

- Batch controls are **transport controls**, not truth controls. Every one of them can pass while the work is wrong.
- Not caught by any batch practice: **wrong runner named** (a file has no author field) and **an order with no file**
  (only a register held elsewhere catches it).
- COBOL decimal cannot hold 1/3. The exact form is the integer pair (numerator, denominator).
- The owner's fraction reference table: the mechanism is documented (OCCURS, subscript or index, SEARCH). **NONE_FOUND
  for a published description of the practice itself**; her own use is a report, and not evidence of absence.
- A missing entry is a state, never zero; a zero denominator is refused.

## Where they differ (triage)

- **Hash total (T1, welded term).** Indus calls it "the precedent's best idea for us" and its modern form the body sha256.
  GPT shows that an arithmetic hash total is not collision-resistant (100+200 = 101+199; reordering leaves it unchanged)
  and must not be called a digest. Both are right about different objects. Adopt: an arithmetic total is a cheap
  transport check; the sha256 per member is the integrity check; do not name them alike.
- **Table layout (T5 residue, design).** Indus: an `OCCURS DEPENDING ON` table up to 9,999 entries, 18-digit COMP-3
  pairs, code 0000 = UNKNOWN. GPT: a fixed 1,000-entry ASCII wire table, 8-digit pairs, a per-entry status, and the
  table's sha256 carried in each pointer record (TABLE_MISMATCH is refused). GPT's version pins the table version. That
  is the gap Indus names as REVISION ("which draft produced them"). Proposed consolidation: Indus's arithmetic widths,
  plus GPT's table digest in every pointer.
- **Overflow arithmetic [R], checked here:** 99,999,999^2 = 9,999,999,800,000,001, and twice that sum of
  cross-products = 19,999,999,600,000,002 (GPT's figures; correct). Indus's 1/9999 + 1/9998 has denominator
  99,970,002 (correct).

Not checked: no layout compiled (neither runner had cobc); ISO/IEC 1989 not read by either; the owner's original
programs are not available.
supersedes nothing
