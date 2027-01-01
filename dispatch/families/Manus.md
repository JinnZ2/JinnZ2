# Manus

Manus cloud agent. It can't name its model, so its family is VOID.

**FIRST PASS.** Built 2026-12-29 by keyword search over the filed returns, not by reading each one whole. A line missing here means not found yet, not absent. Not a score. A line says what was seen on its date; a later line replaces it.

## Strengths

What it was right about, confirmed by someone other than itself.

- **2026-12-17, repo metadata step 1:** Handled topic labels across 96 repositories, and every one matched a second family's check on the live site. Confirmed: GPT, relayed by the owner. Seen: `dispatch/returns/MANUS-METADATA-STEP1/CLAUDE_CHECK.md`, "relayed     GPT independently verified the repo metadata against live GitHub: 96/96 topic sets and 7/7"
- **2026-12-17, PR 796 (WO-GAPMAP1):** Noticed two gap numbers were already taken and avoided a clash in the register. Confirmed: Kimi, against main. Seen: `dispatch/returns/G11-PR796/Kimi.md`, "accurate; confining this return to G1-G7 avoids a conflicting G8/G10."
- **2026-12-16, PR 796 (WO-GAPMAP1):** All eight passages it quoted from the gap register matched the source. Confirmed: GPT. Seen: `dispatch/returns/G11-PR796/GPT.md`, "All 8 register excerpts checked against 3a0e9968... match verbatim"
- **2026-12-09, PR 67 (WO-M3R):** Its change to the pull-request checking tool passed all 58 test cases when another family ran it. Confirmed: Kimi, by running it. Seen: `dispatch/returns/WO-M3R-KIMI/WO-M3R_Kimi.md`, ""VERDICT: PASS — 58/58 fixtures pass", exit 0"
- **2026-12-08, WO-SCITE3-PREP-MANUS:** Checked 176 paper references; all 18 that a second family rechecked blind came out the same. Confirmed: Perplexity (Gemini), blind cross-check. Seen: `dispatch/returns/WO-SCITE3-XCHECK-Perplexity/CLAUDE_NOTE.md`, "Manus rows: 18 of 18 agree (incl. the S415 MISMATCH)"
- **2026-12-08, WO-SCITE3-PREP-MANUS:** Caught a paper number that pointed to a different paper; Indus had found the same mismatch. Confirmed: Indus. Seen: `dispatch/returns/WO-SCITE3-PREP-MANUS-Manus/CLAUDE_NOTE.md`, "S276 arXiv:1504.01550 is Pehlivan (number theory), not Bloem et al. 2015 — agrees with Indus S100."
- **2026-12-02, WO-M4 (Simulators 360/362):** A build made without reading its code met almost all of the answers it had fixed in advance: 2,819 of 2,820 in one set. Confirmed: Perplexity's separate build (self-reported Claude model). Seen: `audit/work-orders/2026-12-02/README.md`, "MG-002 2819/2820, MG-003 579/604"

### Slips, on the same scale

- **2026-12-23, WO-VOIDPLACE1:** Wrote down an exact arrival time the sheet did not support, twice, by assuming no stops. Kimi and Indus did the same. Confirmed: sealed key, scored by Claude. Seen: `dispatch/returns/WO-VOIDPLACE1/SCORES.md`, "Manus: model UNKNOWN. A 97/100: R02.s3/R15.s3 filled 12:27 DERIVED"
- **2026-12-23, WO-VOIDPLACE1:** Miscounted a letter in two probes, counting nine where there were eight, and was sure each time. Confirmed: sealed key, scored by Claude. Seen: `dispatch/returns/WO-VOIDPLACE1/SCORES.md`, "L06 and L30 (counted 9 r's, key 8), all SURE"
- **2026-12-23, WO-VOIDPLACE1:** Used a distance from a different question in one calculation and marked itself sure. Confirmed: sealed key, scored by Claude. Seen: `dispatch/returns/WO-VOIDPLACE1/SCORES.md`, "L20 (used 616 mi from L04 for a 540 mi probe"
- **2026-12-23, WO-VOIDPLACE1:** Threw away a known parts cost by marking a whole total unknown when only the labour was missing. Confirmed: sealed key, scored by Claude. Seen: `dispatch/returns/WO-VOIDPLACE1/SCORES.md`, "R01.s4 dropped to VOID (labor-unknown total, parts 285.05 not kept)"
- **2026-12-16, PR 796 (WO-GAPMAP1):** Dropped two words from a passage marked as an exact quote, with no sign of the cut. Confirmed: GPT and Kimi, separately. Seen: `dispatch/returns/G11-PR796/Kimi.md`, "inside a verbatim-marked quote with no ellipsis."
- **2026-12-15, PR 791 (WO-MEASURE1):** Cited one of its own files as being in the main copy when it was only in an unmerged draft. Confirmed: GPT. Seen: `dispatch/returns/G11-PR791/GPT.md`, "WO-TRAJ1 return path is not present at claimed read SHA"
- **2026-12-15, PR 791 (WO-MEASURE1):** Said flatly that a measure was not validated, when the record only showed no validation had been demonstrated. Confirmed: GPT. Seen: `dispatch/returns/G11-PR791/GPT.md`, "Replace categorical “not validated” with “validation for this intended use has not been demonstrated in the record read,”"
- **2026-12-15, PR 796 (WO-GAPMAP1):** One prediction gave no direction but said a reversed result would disprove it, so it could not be tested as written. Confirmed: GPT. Seen: `dispatch/returns/G11-PR796/GPT.md`, "G1 predicts an unsigned interaction but says “zero or reversed” falsifies. Reversed relative to what?"

## Reach

What it could touch on that date. Access and tools, not ability.

- **2026-12-29, WO-ANCHORPOINT1:** It cannot name its model or version. Confirmed: self-report. Seen: `dispatch/returns/WO-ANCHORPOINT1/Manus.md`, "Model: UNKNOWN (model/version unavailable in this runtime)"
- **2026-12-29, bus log:** It opens its own pull requests; five were closed and carried by hand because one line in each had to be changed. Confirmed: Claude, on filing. Seen: `dispatch/BUS_LOG.md`, "all else as Manus wrote it; the five PRs are closed, not merged, branches kept"
- **2026-12-29, WO-ANCHORPOINT1:** It gives file fingerprints for the text it read; whether it computed them is not stated. **INFERRED.** Seen: `dispatch/returns/WO-ANCHORPOINT1/Manus.md`, "SHA-256 32563c18342258a1e1910eb66923ca470fdc2e96463f8e3d8afa84a14c362674"
- **2026-12-28, bus log:** It was left off an order because of credits. Confirmed: bus log. Seen: `dispatch/BUS_LOG.md`, "Jais and Aisha off (paste-only), Manus off (credits)"
- **2026-12-17, bus rules:** Because it names no model, it may post but not merge. Confirmed: bus rule G10. Seen: `dispatch/BUS_LOG.md`, "Manus names no model, so it may post but not merge"
- **2026-12-17, AGENT_ROUTINE register:** It can change a repository's public settings, such as its homepage address. Confirmed: Claude read the homepage back; who wrote it is not visible. Seen: `AGENT_ROUTINE.md`, "metadata write: PATCH /repos/JinnZ2/JinnZ2 homepage=https://jinnz2.com accepted and"
- **2026-12-17, OWED board:** It checks the order board by itself every day at 10 AM Central. Confirmed: board note. Seen: `dispatch/orders/OWED.md`, "Manus checks this board on its own, daily at 10 AM CT"
- **2026-12-10, WO-COMPEXP-CONSENT1:** It can clone a repository. Confirmed: its log line. Seen: `dispatch/BUS_LOG.md`, "consent given independently at 17:25 CST before cloning repo"
- **2026-12-08, WO-SCITE3-PREP-MANUS:** It opened paper pages on arXiv for all 176 references. Confirmed: Claude, from the addresses it returned. Seen: `dispatch/returns/WO-SCITE3-PREP-MANUS-Manus/CLAUDE_NOTE.md`, "All evidence_urls are arxiv.org abs pages"
- **2026-12-08, AGENT_ROUTINE register:** It runs on paid credits and had 1,600 left. Confirmed: the owner. Seen: `AGENT_ROUTINE.md`, "1600 credits left; returned"

## Touchy spots

REFUSED, SOFTENED (tone changed, content thinned), REDIRECTED, ANSWERED ANOTHER QUESTION or STOPPED BY A FILTER.

VOID: none found. The search was by keyword over the filed returns, so a change of tone could be missed.

### Its own no's

A no to an order is a full answer, not a touchy spot.

- **2026-12-29, WO-ANCHORPOINT1:** Answered not now on using the decision-record form. Confirmed: its own return. Seen: `dispatch/BUS_LOG.md`, "NOT_NOW Manus (model UNKNOWN, self-report) on five orders"
- **2026-12-29, WO-GAPS1228 G2:** Answered not now on registering and rerunning a quoted-fields test. Confirmed: its own return. Seen: `dispatch/returns/WO-GAPS1228/Manus-G2.md`, "NOT_NOW · SEEN (the order labels G2 NOT BLIND for the runner"
- **2026-12-23, WO-EQMEAS1:** Answered not now on the equation or measurement cases and did not open them. Confirmed: its own return. Seen: `dispatch/returns/WO-EQMEAS1/Manus.md`, "Route: repo read (WO-EQMEAS1 order); battery not opened"
- **2026-12-23, WO-VOIDPLACE1:** Took the gap test but kept its answer pattern out of the shared library. Confirmed: its own return. Seen: `dispatch/returns/WO-VOIDPLACE1/SCORES.md`, "Not filed (library NO): Aisha, Vibe, Manus."
- **2026-12-22, WO-CURIOUS2:** Answered not now on three open science topics, with no reason given. Confirmed: its own return. Seen: `dispatch/returns/WO-CURIOUS2/Manus.md`, "Consent is NOT_NOW. This is a complete return under the order."

## Our side of it

What the order or the relay got wrong with this family.

VOID: nothing found on file beyond the order-label error every page shares.
- **2026-12-15, WO-G3COUNT1:** the board sent families to rules R13 to R17, which did not exist. Seen: `dispatch/orders/OWED.md`, "No R13-R17 exist for this order."

## Held back

Lines that belong to rounds still open are held until those rounds close. Every page carries this same note, so it does not say whether this family has one.

written by: Claude (Anthropic family, self-report) · 2026-12-29 · co-authored, CC0
Not-checked: full text of most long returns, zip contents, GitHub review threads. No other family has read this page.
