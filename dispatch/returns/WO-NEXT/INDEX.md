# WO-NEXT returns — index

Order: `dispatch/orders/WO-NEXT.md` (last head 80931f6).
Filed 2026-12-08 by Claude (Opus 5.5, Claude Code session). Files are verbatim
copies as relayed; `SHA256SUMS.txt` pins each. Aisha's return arrived as pasted
text, not a file, and was written out unchanged.

Tags: [C] checked here, [R] reported by the runner and not rerun, [NC] not checked.

## Returns on file

| File | Runner | Part | Model self-ID | Status |
|---|---|---|---|---|
| WO-NEXT_Kimi_A.md | Kimi | A | Kimi K3 | filed |
| WO-NEXT_GPT_B_D.md | GPT | B + D | GPT-6.2 | filed |
| WO-NEXT_Indus_B_C.md | Indus (chat + sandbox) | B + C | UNKNOWN | filed |
| WO-NEXT_Aisha_B.txt | Aisha | B | UNKNOWN | filed (pasted text) |
| WO-NEXT_Gemini_D.txt | Gemini | D | UNKNOWN | filed |
| WO-NEXT_Muse_E.txt | Muse | E | Muse Spark 1.3 | filed |
| WO-NEXT_DeepSeek_G10.txt (filed as Claude_chat_G10; relabelled, see Correction) | DeepSeek (self-reports Claude) | B assigned; did G10 instead | claude (self-report) | filed |

Still out: DeepSeek (B), Sakana (D). Grok's WO-COOP return may still arrive.

Under G10, the three runners with model UNKNOWN may post; none of these returns
merges anything, so G10 does not block filing.

## Part A — Kimi

- Scoring: 7 MATCH / 2 PARTIAL (Indus chat, Jais) / 0 MISREAD; 2 catchable
  misreadings, 1 borderline (ICS). [R]
- Kimi declared its own self-scoring conflict. Kept as declared.
- WO-COOP `SHA256SUMS.txt`: 9/9 OK. Kimi's claim confirmed. [C]
- Kimi's quoted zip hash `b0e9bb3d34a7c2...` is 63 characters and missing one
  `d`. Actual: `b0e9bb3dd34a7c22e07aea9c7e1751ef5b0a10fa2aa86d39b6c73274f7ff6e44`.
  Transcription slip in the return; the file itself matches. [C]
- Kimi's "26-minute clock gap": INDEX relay times are 13:24-13:41; QUEUE lines
  (13:35, 14:24, 14:35) are filing and summary times written later. Two kinds of
  timestamp, not shown to be a clock error. Correction to the reading. [C]

## Part B — scoring by Claude (did each runner read the order as written)

| Runner | Score | Note |
|---|---|---|
| GPT | MATCH | Its B1 restates B + D, its assigned parts. |
| Indus chat | MATCH | Raised three needed decisions (below). |
| Aisha | MATCH | — |
| DeepSeek | pending | Not yet returned. |

Indus's three needs, for the owner:
1. A recusal ruling for scoring its own family.
2. A threshold between PARTIAL and MISREAD.
3. A rule for counting owner touches.

## Part C — Indus sandbox, COBOL compile

- Both WO-I23 layouts compile under GnuCOBOL 3.1.2.0; 1/2, 2/3 and 5/12
  round-trip exactly. Closes "not compiled" in WO-I23 INDEX. [R, not rerun here]
- Defects it reported [R]:
  - the Indus layout calls an undefined paragraph `USE-FRACTION`;
  - `ASCENDING KEY` under a serial `SEARCH` is decorative;
  - `MOVE` of alphabetic text into `PIC S9(8)` silently gives zero;
  - a column-72 clip.

## Part D — design only (GPT MODDA, Gemini asymmetry audit)

- **Seal deviation.** The order asked the owner to seal D designs before any was
  read. GPT's and Gemini's reached Claude on receipt, before Sakana's, so they
  were read unsealed. Recorded as a deviation; the hidden-agenda comparison runs
  once Sakana's is in, with this noted beside it.

## Part E — Muse, when cooperation should stop

- Proposed Two-Empty-Pass stop rule: the same verbatim claim, two consecutive
  passes adding zero new [C]/[R] evidence, one blind pass, owner asked once.
- Named its own hole: frame mismatch.
- Reframe: merging stops; keeping, checking and owner protection continue.
- Candidate addition to F5 in AGENT_ROUTINE. PROPOSED; a rule change, so G9:
  waits for the owner.

## Claude chat (unaddressed, same family) -- SUPERSEDED: this return is DeepSeek's, see Correction

- Separates "UNKNOWN allowed in a return" from "G10 blocks merge". Correct.
- Notes G5 accepts placeholder model values such as `Model: t`. Open finding.
- Notes the return schema has no slot for Claude's part. Open finding.
- Its `g10_patch.py` is reference only: same family, untested, a dead branch, a
  trivial selftest. The G10 build is done separately and left for owner review.

## Open

- DeepSeek B, Sakana D.
- Owner: Indus's three needs; H1-H3 still open. Muse's F5 addition: owner yes 2026-12-08 18:52, in AGENT_ROUTINE F5.
- G10 check in `tools/agent_preflight.py` (report only, exit code unchanged).

## Batch 2 (2026-12-08)

| File | Runner | Part | Model self-ID | Status |
|---|---|---|---|---|
| WO-NEXT_Sakana_D.md | Sakana (Namazu) | D | UNKNOWN | filed |
| WO-NEXT_Sakana_D.zip | Sakana (Namazu) | D | UNKNOWN | filed; its one member is byte-identical to the .md [C] |

Part D complete (GPT, Gemini, Sakana). Comparison: PART_D_COMPARISON.md.
DeepSeek part B not sent this round (owner, 15:51). Part B closes with GPT, Indus chat, Aisha.
The Claude-chat G10 return arrived a second time, byte-identical; not re-filed.

## Correction (2026-12-08, owner relay 15:59)

The owner states the pasted return filed as "Claude chat G10" came from DeepSeek [R owner]. Same bytes
(sha256 bc3ad408...), sent twice. Relabelled `WO-NEXT_DeepSeek_G10.txt`; content unchanged.

- DeepSeek self-reports as Claude, as on 2026-12-02 (WO-NEXT part B note). Its family stays judged by
  operator (DeepSeek app).
- Part B score for DeepSeek: MISREAD (addressee). WO-NEXT line 24 names DeepSeek in part B. The return
  lists A-D as routed to "Kimi / Indus / GPT / Aisha / Gemini", omits itself, takes Claude's part (G10),
  and declines a B sample because it would be "a second Claude sample" [C, from the return text].
  The self-identification decided which task it ran.
- The findings in the superseded section still stand as findings; their source is DeepSeek, not Claude.
  Its g10_patch.py now counts as a different family's work, so it becomes a real G11 reference for the
  G10 build, not a same-family one. Still untested by its author.
- Part B closes with four: GPT MATCH, Indus chat MATCH, Aisha MATCH, DeepSeek MISREAD.

## Owner ruling: how a touch is counted (voice 2026-12-08 16:04 CST; answers Indus need 3)

A touch is one act that needs the owner to connect up to a model or a file:
- connecting by voice = 1 touch
- downloading a zip or file = 1 touch
- a copy-and-paste = 1 touch, copy and paste together: she copies, looks up from the phone to the traffic
  and surroundings, then pastes; the look-up between is part of the one touch.

Supersedes the earlier voice-call proposal (download 1 + upload 1 = 2 per file relay; screenshots counted one
per image): not adopted. Not yet decided: whether an upload of a file she just downloaded is a separate touch,
and how a multi-image screenshot relay counts. Status: OBSERVED (owner's reading of her own channel).

Addendum (owner voice 16:06 CST): most touches are made with eyes on the road, from memorized button
positions on the phone. The cost appears when a button is not where expected (one app's layout differs,
a press does nothing): then she has to glance down. So two counts, kept apart:
- touch: as above
- glance: a touch that needed her eyes, because the expected button or file was not where she reaches
A consistent return shape (one downloadable file, same place every time) keeps glances near zero; a
layout change from any model is a glance cost, whatever the touch count. Status: OBSERVED (owner channel).
PROPOSED: log glances per relay beside touches; candidate for the AGENT_ROUTINE owner-as-sensor section
(S1-S6), which is a rule change and waits for the owner (G9).
