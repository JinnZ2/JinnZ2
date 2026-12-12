> **WO-REVIEWPLACE1 I6 · posted copy of the 2026-12-10 match check**
> Changes: personal name replaced by "owner" (3 places); Drive file ids removed. Nothing else.

# Entries 2–5 verdicts — copy match check (2026-12-10)

RESULT: MATCH. Zero text mismatches. Co-authored (owner / Claude). Read-only; neither file changed.

## Inputs
| copy | Drive file | size | read |
|---|---|---|---|
| A (Markdown) | Entries 2–5 — Verdicts returned (owner / Luna, 2026-12-09).md | 27,682 bytes | whole, download_file_content |
| B (Word) | Entries 2–5 — Verdicts returned (owner / Luna, 2026-12-09).docx | 47.4 KB | whole, download_file_content, word/document.xml parsed |

Cut short: neither. OBSERVED: both end on the same last line of the Entry 5 box ("...not the thing itself.").
docx parts: document, styles, numbering, settings, fonts, theme. No footnotes, comments, headers or tables part. OBSERVED.

## Normalization (format-only)
- md: heading marks (#, ##, ###), bullet marks (- ), bold marks, backslash escapes removed. Escapes present: 0.
- docx: paragraph style tags removed; line breaks inside paragraphs kept.
- horizontal rule: md "---" ↔ docx "— — —", both mapped to one marker.
- blank lines and trailing spaces ignored.

## Checks
| check | A (md) | B (docx) | status |
|---|---|---|---|
| word tokens (NFC) | 4,206 | 4,206 | identical sequence, 0 diff ops — OBSERVED |
| line-by-line text (wraps included) | — | — | identical — OBSERVED |
| H1 | 1 | 1 | same text |
| H2 (Entries 2,3,4,5, Cross-entry finding, Ledger status, Appendix) | 7 | 7 | same text, same order |
| H3 (Entry 1–5 boxes) | 5 | 5 | same text, same order |
| bullet items | 23 | 23 | match |
| section rules | 6 | 6 | match |

## Mismatches by entry
- Entry 2: none
- Entry 3: none
- Entry 4: none
- Entry 5: none
- Front matter, Cross-entry finding, Ledger status, Appendix boxes: none

## Scope / unresolved
- Compared: text, wraps, heading levels, list membership, rules.
- Not compared: fonts, spacing, colour, page layout (format-only, outside scope).
- Diacritics and non-ASCII (à, é, ś, ā, ἐνέργεια) compared after Unicode NFC; identical.
