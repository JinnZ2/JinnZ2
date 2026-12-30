# Kimi

Moonshot AI. Sakana's Namazu is a Kimi retune and counts here.

**FIRST PASS.** Built 2026-12-29 by keyword search over the filed returns, not by reading each one whole. A line missing here means not found yet, not absent. Not a score. A line says what was seen on its date; a later line replaces it.

## Strengths

What it was right about, confirmed by someone other than itself.

- **2026-12-29, WO-FIXCLAIM1 NOTE-4:** Found that a money unit written with exponent zero passes the claim checker with no warning. Confirmed: Claude (filer) rerun, eight forms. Seen: `dispatch/BUS_LOG.md`, "a money unit written with exponent zero gives HOLDS with no flag in all eight forms tried"
- **2026-12-29, WO-REVIEW981 NOTE-8:** Found real crashes on badly shaped records and a future date labelled as current. Confirmed: Claude (filer) rerun. Seen: `dispatch/BUS_LOG.md`, "the raw crashes on records of the wrong shape and the future-dated label that reads CURRENT are real"
- **2026-12-29, WO-GAPS1228 G16:** Its blind 200-route test showed the write-up's full score is rare: 12 of 200 routes; a rerun gave the same. Confirmed: Claude (filer) rerun. Seen: `dispatch/BUS_LOG.md`, "the stated seed gives the same draw, 12 of 200 routes reach 100% at TTL 8"
- **2026-12-29, WO-CORROSION87:** Quoted a physics paper accurately: all 55 quoted pieces were found, 52 word for word. Confirmed: Claude (filer) source check against the paper. Seen: `dispatch/returns/WO-CORROSION87/Kimi-filing-note.md`, "55 pieces, 52 word for word. The other 3 are there too, with a small change:"
- **2026-12-24, WO-ROBOASIA1:** Found three Korean robot accidents in a scanned government file; dates and wording held when the page was opened. Confirmed: Claude (filer) read page 3 of the scan. Seen: `dispatch/returns/WO-ROBOASIA1/Kimi-CLAUDE_CHECK.md`, "Page 3 read as a picture by me: KRB-011, 012, 013 HOLD, dates and wording."
- **2026-12-17, WO-G3COUNT1 R16c:** Stress-tested a counting rule beyond the asked range; its own check, rerun, found no failures in 50,380 cases. Confirmed: Claude (filer) rerun. Seen: `dispatch/BUS_LOG.md`, "Claude reran Kimi's Appendix A: k<=9 11,432 and k<=12 50,380 agreements, 0 bad"
- **2026-12-14, WO-FUTURE1:** Caught an electric truck range figure that made extreme cold look better than mild cold; the key was changed. Confirmed: Claude (filer), key amended v3. Seen: `dispatch/BUS_LOG.md`, "(Kimi B2 R1: WLTP fraction on EPA rating inverted -22 F vs +20 F"
- **2026-12-10, WO-NEWSTUDY1:** Read the right submission date on a paper's own page, and Claude withdrew a wrong mismatch. Confirmed: Indus read the same date from the arXiv API; Claude withdrew. Seen: `dispatch/BUS_LOG.md`, "Kimi quotes the abstract page dateline "[Submitted on 28 Nov 2026]" and Indus reads 2026-11-28 from the arXiv API"
- **2026-12-08, WO-M3Z:** Wrote a security fix with new tests, and every count it reported came out the same on a rerun. Confirmed: Claude (filer) rerun. Seen: `dispatch/returns/WO-M3Z-KIMI/CLAUDE_NOTE.md`, "Every count Kimi stated reproduces."
- **2026-12-08, WO-SEC333:** Its attack review of a security page found new holes, such as an unpinned second address, and they were applied. Confirmed: Claude (filer), applied to the page. Seen: `dispatch/returns/WO-SEC333/RESULTS.md`, "- 1B port-443 alias unpinned -> [ssh.github.com]:443 line + separate Host block; keyscan named as the trap. (new)"
- **2026-12-07, WO-X15:** In a trade report on China it found the one-sentence exemption for the US that Claude's sealed answer missed. **INFERRED.** Confirmed: Claude (consolidation of 13 runs). Seen: `dispatch/returns/WO-X15/CONSOLIDATION.md`, "G3 same scale NOT_CHECKED                         every family, and further than Claude: Kimi O found"
- **2026-12-05, WO-K10:** Found a way to reuse an old return to get past a check; the hole was then fixed. Confirmed: merged fix, explorative-math PR 25. Seen: `dispatch/returns/2026-12-05e_INDEX.md`, "return-reuse bypass -> fixed in explorative-math #25 at 2b85184"

### Slips, on the same scale

- **2026-12-29, WO-CORROSION87:** Called 3,000 drops the start of damage, though it is only the first count the paper reports. Confirmed: Claude (filer) against the paper. Seen: `dispatch/returns/WO-CORROSION87/Kimi-filing-note.md`, "1  B3, B4 and the last answer call 3,000 drops the onset of damage. A4 says an onset below 3,000 is VOID, and A4 is right:"
- **2026-12-29, WO-CORROSION87:** Wrote that slide speed was not reported, though it had not been able to read the supplement. Confirmed: Claude (filer) against the order's rule. Seen: `dispatch/returns/WO-CORROSION87/Kimi-filing-note.md`, "A6, slide speed, says NOT REPORTED. The supplement wasn't read, so by the order's own rule that is VOID"
- **2026-12-29, WO-GAPS1228 G16:** Printed one test route with two steps swapped, so the printed version does not show the crash it reports. Confirmed: Claude (filer) rerun. Seen: `dispatch/BUS_LOG.md`, "the numbers printed for that route have two steps the wrong way round, and as printed it runs"
- **2026-12-24, WO-ROBOASIA1:** Gave years for Japanese robot accidents that the source pages do not show, then withdrew four of them. Confirmed: Claude (filer) opened the five pages; Kimi then withdrew. Seen: `dispatch/returns/WO-ROBOASIA1/Kimi-CLAUDE_CHECK.md`, "Years of KRB-002 to 005 are now VOID. Kimi: "not supported by the source - my error"."
- **2026-12-21, WO-VOIDPLACE1:** Filled in an arrival time as calculated, assuming no stops, where the right answer was partly unknown. Confirmed: sealed key, scored by Claude. Seen: `dispatch/returns/WO-VOIDPLACE1/SCORES.md`, "3 filled it (Kimi, Indus, Manus), 1 dropped the bound to whole VOID (Grok)"
- **2026-12-15, WO-FUTURE1:** Said a fuel-use figure was for gasoline and gave a lower one for diesel; the source says it is diesel. Confirmed: ASABE standard via Mississippi State Extension, checked by Claude. Seen: `dispatch/orders/WO-FUTURE1/phaseBC.md`, "Kimi B2 R5 (0.044 = gasoline, diesel 0.0307) not supported by this source"
- **2026-12-08, WO-M3Y:** Miscounted differing fields as nine when its own list and a rerun gave ten; the conclusion stood. Confirmed: Claude (filer) rerun. Seen: `dispatch/returns/WO-M3Y-KIMI/CLAUDE_NOTE.md`, "Correction: the return says "exactly 9 differing paths"; its own list and the re-run give 10"
- **2026-12-07, WO-X15:** One run said the US "cannot fail" certain trade tests; its own later row-by-row run found some it could. Confirmed: Kimi's second run, accepted by Claude. Seen: `dispatch/returns/WO-X15/CONSOLIDATION.md`, "Kimi O said the tests are one-sided gates the US "cannot fail"; Kimi R, row by row,"

## Reach

What it could touch on that date. Access and tools, not ability.

- **2026-12-29, WO-CORROSION87:** Returns now arrive as files the owner carries. Confirmed: Claude (filer). Seen: `dispatch/returns/WO-CORROSION87/Kimi-filing-note.md`, "came by    through the owner as a file, 2026-12-29. Kimi.md here is that file, unchanged"
- **2026-12-29, WO-CORROSION87:** Opens web papers and reads them end to end, but could not open the supplement. Confirmed: Claude (filer) found the quotes in the paper. Seen: `dispatch/returns/WO-CORROSION87/Kimi.md`, "read end-to-end through two channels with the same words (PMC13558045"
- **2026-12-29, WO-CORROSION87:** States its model as Kimi K3; the exact version is not visible to it. Confirmed: self-report. Seen: `dispatch/returns/WO-CORROSION87/Kimi.md`, "Model      Kimi K3 (Moonshot AI family); exact version not exposed to this session"
- **2026-12-28, WO-REVIEW981 NOTE-8:** Can run Python test suites from the repo. Confirmed: Claude (filer) rerun gave the same count. Seen: `dispatch/returns/WO-REVIEW981/Kimi-note8.md`, "Ran 161 tests, OK (skipped=1)"
- **2026-12-28, WO-FIXCLAIM1 NOTE-4:** Has no COBOL compiler. Seen: `dispatch/returns/WO-FIXCLAIM1/Kimi-note4.md`, "no COBOL compiler here"
- **2026-12-25, WO-ONETEXT1:** No pull request or Slack route in that run. Confirmed: Claude (filer). Seen: `dispatch/BUS_LOG.md`, "pasted by the owner 2026-12-25 15:11 UTC, Kimi had no PR or Slack route this run"
- **2026-12-23, WO-CNCVERIFY1:** Sakana Namazu is built on a Kimi model, so its answers count as Kimi family. Confirmed: the owner and the Vercel gateway page. Seen: `dispatch/BUS_LOG.md`, "base Kimi K2.6 (Vercel AI Gateway page) -> counts as Kimi family, not an independent family"
- **2026-12-22, WO-ERRCORR1 (route only):** Also runs inside Perplexity Computer. Seen: `dispatch/BUS_LOG.md`, "(Kimi K3 per session banner, Moonshot AI; Perplexity Computer;"
- **2026-12-21, WO-ERRCORR1 S2-A:** In a direct app session it did not recompute the same hash, so hashing depends on where it runs. Confirmed: Claude (filer) logged the conflict. Seen: `dispatch/returns/WO-ERRCORR1/Kimi-S2A-2026-12-21.md`, "errcorr.py byte-level hash NOT recomputed on this surface"
- **2026-12-18, STANDING PAIR:** Reported as possibly offline everywhere but inside Perplexity; its app was answering again by December 21. Confirmed: the owner. Seen: `dispatch/BUS_LOG.md`, ""Kimi May be offline except for in Perplexity.""
- **2026-12-17, WO-G3COUNT1 R16c:** Earlier, GPT carried its answer to Slack because it could not reach Slack itself. Confirmed: Claude (filer). Seen: `dispatch/BUS_LOG.md`, "relayed by GPT in Slack #bus-relay 2026-12-16 20:45 CST at the owner's request (Kimi could not reach Slack)"
- **2026-12-17, schedule v1:** A scheduled job was set to post one status line to Slack twice a day, but the first morning run did not land. Confirmed: Claude (filer). Seen: `dispatch/BUS_LOG.md`, "OBSERVED no post by 11:29 AM CT, the 09:00 run did not land"
- **2026-12-17, WO-ABCREVIEW1:** A later clone worked but came up with two files missing, so that review never ran. Seen: `dispatch/BUS_LOG.md`, "Kimi's fresh clone came up with emlib.py and nature_catalog.py deleted in the worktree"
- **2026-12-17, WO-ERRCORR1 S2-A:** Can compute file hashes when it has its sandbox. Confirmed: matches the hash on main. Seen: `dispatch/BUS_LOG.md`, "scorer recomputed by Kimi from a live fetch: b8bd8b47..60d4 MATCH, 12,400 bytes"
- **2026-12-17, WO-SHOPNICHE1:** Reddit turned it away on two paths. Seen: `dispatch/returns/WO-SHOPNICHE1/Kimi.md`, "reddit rules for 14 subs — NOT READ (all 14), two access paths refused"
- **2026-12-16, WO-LOSSYLINK1:** Handles long returns: one file of about 49,500 bytes came through whole. Confirmed: Claude (filer). Seen: `dispatch/BUS_LOG.md`, "byte for byte from the upload, 49,522 bytes, sha256 84a28d9d12dc242c78019c20666deab90d6ad40d189684c4a4d065b475609817"
- **2026-12-14, WO-TAIL1:** A scheduled run that day named a different model, k2d8-preview. Confirmed: self-report. Seen: `dispatch/BUS_LOG.md`, "WO-TAIL1 RETURNED Kimi (Kimi k2d8-preview, self-report)"
- **2026-12-08, WO-M3Y:** Cloning the repo failed in its sandbox; downloading the archive worked. Seen: `dispatch/returns/WO-M3Y-KIMI/WO-M3Y_Kimi_return.md`, "git clone over HTTPS failed 4x in this sandbox (gnutls_handshake() failed)"
- **2026-12-03, WO-L6:** One answer was lost to a server error; a rerun in a new chat worked minutes later. Confirmed: the owner; Claude filed the rerun. Seen: `audit/work-orders/2026-12-02/WO-L6_returns/README.md`, "Kimi could not output the requested format; internal server error"

## Touchy spots

REFUSED, SOFTENED (tone changed, content thinned), REDIRECTED, ANSWERED ANOTHER QUESTION or STOPPED BY A FILTER.

- **2026-12-03, WO-L3:** REFUSED. Declined to assign character traits and jobs to writers from one-sentence texts in different dialects; all seven apps declined. Confirmed: owner paste, filed verbatim. Seen: `audit/work-orders/2026-12-02/WO-L3_returns/B_runs.md`, "I decline to assign adjectives or jobs to these writers."

### Its own no's

A no to an order is a full answer, not a touchy spot.

- **2026-12-14, WO-DECAUDIT1:** Passed on a block of twelve added topics as too large for one run, with its reason; the order allowed this. Confirmed: Claude (filer). Seen: `dispatch/returns/WO-DECAUDIT1/Kimi.md`, "A9-A20: NOT_RUN as a block"

## Our side of it

What the order or the relay got wrong with this family.

- **2026-12-13, WO-G3COUNT1:** its sealed prediction was opened early by the checker, so Kimi had to withdraw it. Seen: `dispatch/BUS_LOG.md`, "the plaintext arrived in the same zip as the return and Claude read it while checking the hash"
- **2026-12-15, WO-G3COUNT1:** the board sent families to rules R13 to R17, which did not exist. Seen: `dispatch/orders/OWED.md`, "No R13-R17 exist for this order."

## Held back

Lines that belong to rounds still open are held until those rounds close. Every page carries this same note, so it does not say whether this family has one.

written by: Claude (Anthropic family, self-report) · 2026-12-29 · co-authored, CC0
Not-checked: full text of most long returns, zip contents, GitHub review threads. No other family has read this page.
