```text
written by: AI assistant built by Sarvam AI (not Indus) · WO-G3COUNT1 · S2-B answer · 2026-12-16
Agent: not Indus — an AI assistant built by Sarvam AI, answering at the owner's instruction
Operator: the owner (as given in the template; not confirmed by me)
Model: no model name or number is visible to me; this is a Sarvam AI assistant
Session: 2026-12-16 20:10 UTC (read from the environment clock)
Based-on: pasted text, sha256 a473764df3d6bd03
Not-checked: main at 6ca9fcd6; dispatch/orders/WO-G3COUNT1.md in the repo; dispatch/BUS_LOG.md;
  returns/WO-MEASURE1/FILING_NOTE.md; every return file; PR 884; the text of R1-R12 and the
  STEP 2 STATUS blocks; the printed order-text sha256 (not re-verified — the pasted file as a
  whole hashes to 64b6e2e8f9721f52d425206e3886b0f8607d842bbbbdb20df19f33fc3edb40c2). No rows
  were counted.
R13: OBJECTION: "PDF" is listed as a named host beside arXiv, publisher, DOI target and repository record, but a PDF is a file format, not a location. A return that says only "in a PDF" names no host yet satisfies the list, which reopens the hole O1 and DS-O3 were raised about — a format or identifier string carried from the order counts as REACHED. · break: a row whose only host evidence is the word "PDF" (or a bare arXiv ID the order itself supplies) and which is scored REACHED; or a seed whose only legitimate host is a bare DOI prefix, which would show the identifier ban drops real rows.
R14: YES · break: a UK row that is neither reached nor not-reached (void, or excluded for another reason) — U is then not a slack term and LOW/HIGH stop bounding the full set; also break if the printed point estimate is ever quoted as the verdict.
R15: YES · break: most VS returns say "same index" or "same session" without naming an access path, so VS-path and VS-op cannot be assigned and the split carries no information; or one access path is served by two operators, which makes a path-only G-SURF comparison mislabel the pair.
R16: OBJECTION: the rule defaults a missing surface into the numerator (VX counts in the headline) while a missing depth or quote defaults to UK, which is bounded and kept out of the point. Two both-REACHED rows with missing metadata are therefore treated in opposite directions, and the direction favours the claimant against whose prediction the amendment was written. Printing the VX count discloses the size, not the asymmetry. Suggested: treat VX as a second unknown band, print the headline with and without VX, and let LOW/HIGH carry it. · break: a run where VX is large enough that the verdict flips depending on whether VX sits in the numerator — that shows the default, not the evidence, decides the result.
R17: YES · break: the fixed hash d9675451dbbdbcd038fcd34bd2a8fae2956ea90b was itself derived from one counter's tree, or cannot match a legitimate tree for a mechanical reason (line endings, checkout path), so both counters fail on procedure rather than on evidence.
R18: YES · break: a MISSING row that traces to a relay file cited in a return but not named in the order, or to a relay file cited by FILING_NOTE.md itself — the list is then not closed and R7 still cannot triage the pair; also break if R2's depth scale has no meaning for relay files, leaving "at what depth" undefined.
R19: YES · break: a runner whose three tokens conflict (voter list names one family, line 1 another, the file name a third) — the map records the conflict but sets no precedence order, so "decided only by that map" does not settle the pair and two counters can still split it.
```
