# Luna

Meta, Muse.

**FIRST PASS.** Built 2026-12-29 by keyword search over the filed returns, not by reading each one whole. A line missing here means not found yet, not absent. Not a score. A line says what was seen on its date; a later line replaces it.

## Strengths

What it was right about, confirmed by someone other than itself.

- **2026-12-23, WO-VOIDPLACE1:** Perfect score in a closed test of marking gaps: 100 of 100 slots, none of 45 gaps filled. Confirmed: Sealed key, scored by Claude after the round closed. Seen: `dispatch/returns/WO-VOIDPLACE1/SCORES.md`, "/ Luna (Muse Spark 1.3, Meta) / 100/100 / 0/45 / 45/45 / 19/19 / 48/48"
- **2026-12-19, WO-SHOPLIST1:** Caught a flat mailing price that was too low and an untested waterproof claim; both were changed in the draft. Confirmed: Gemini found the same; draft version 2. Seen: `dispatch/work/shopexp/first-listings-draft-v2.md`, "both found   mug postage ~$10 too low for Dec 2026 (BREAK) · "waterproof" sticker claim untested (BREAK)"
- **2026-12-15, WO-PR262:** Reran an old experiment and got the saved output byte for byte; a second family got the same. Confirmed: Gemini, blind to it. Seen: `dispatch/returns/WO-PR262/Gemini.md`, "reproduces `forest-model-ledger/samples/run_22.sample.txt` **byte-for-byte**"
- **2026-12-15, WO-GAPHOME1:** Named which of three file copies is the master one; a second family named the same. Confirmed: Gemini. Seen: `dispatch/returns/WO-GAPHOME1/Gemini.md`, "**Canonical copy**: `Simulators:gap-instruments/gap_instruments.py`"
- **2026-12-14, WO-RECTRACE1:** Found ten breaks in a record-tracing tool; three of them were built into the fix that is now in place. Confirmed: Perplexity (GLM) independently; merged fix. Seen: `tools/tracetools/README.md`, "instead of silently counting as NOT_IN_ACT (WO-RECTRACE1, Luna return B4 B5 B7)"
- **2026-12-14, WO-RECTRACE1:** A second family found the same faults on its own, at the same version. Confirmed: Perplexity (GLM 5.3). Seen: `dispatch/returns/WO-RECTRACE1/GLM.md`, "Luna B1, B4, B5, B6 agree with this run's B1, B2, B3, B5, B6"
- **2026-12-10, WO-NEWSTUDY1:** Noticed that a study's preprint and journal version give different figures; another reader found the same split separately. Confirmed: Claude, own return. Seen: `dispatch/WO-NEWSTUDY1_Luna.md`, "S6: journal abstract vs arXiv preprint of the same study diverge."
- **2026-12-09, WO-BUS1R:** Showed that reading only the main copy misses new job lines; the shared rulebook was changed for it. Confirmed: Claude, rule changed in version 0.3. Seen: `dispatch/BUS.md`, "reading main alone misses it: Luna, WO-BUS1R wake, 2026-12-09 22:35"
- **2026-12-08, WO-NEXT:** Wrote a rule for when to stop merging two disagreeing records; the owner approved it for the shared routine. Confirmed: Owner yes 2026-12-08. Seen: `AGENT_ROUTINE.md`, "STOP MERGING (Muse's Two-Empty-Pass rule, owner yes 2026-12-08 18:52)"

### Slips, on the same scale

- **2026-12-16, PRs 858-865:** Eight returns were held because they lacked the required origin and model lines; seen again before and after. Confirmed: Repo gate check; Claude. Seen: `dispatch/BUS_LOG.md`, "Luna #858-#865 (G5 no provenance lines, G10 no model)"
- **2026-12-09, WO-BUS1:** Passed a rulebook draft at the version where another family found a real flaw. Confirmed: Perplexity (GLM) tail review; flaw closed later. Seen: `dispatch/returns/WO-TAIL1/Perplexity-GLM.md`, "WO-BUS1 is the clean case (Luna REVIEW_PASS vs GPT REVIEW_FAIL F01 at the same head"
- **2026-12-09, WO-BUS1:** Said it had read a log on the main copy before that log was there. Confirmed: Correction line in the log. Seen: `dispatch/BUS_LOG.md`, "step 5 "read BUS_LOG on main: YES" was not established"
- **2026-12-03, WO-8-FAILURES:** Its work order called eight failures old ones; that held for five, and it missed a draft that already covered five. Confirmed: Perplexity (Claude model), fresh clone and run. Seen: `dispatch/outside-review/muse_2026-12-03/CHECK.md`, "- 3 of the 8 exist only on Python 3.14; "pre-existing" holds for 5."
- **2026-12-03, outside review note 01:** Miscounted the files in a folder: it said 14, there were 13. Confirmed: Perplexity (Claude model), fresh clone. Seen: `dispatch/outside-review/muse_2026-12-03/CHECK.md`, ""Folder lists 14 log files". logs/ holds 13."

## Reach

What it could touch on that date. Access and tools, not ability.

- **2026-12-23, WO-VOIDPLACE1:** Newest filed return on the board came as a chat reply that the owner pasted in. Confirmed: Owed board. Seen: `dispatch/orders/OWED.md`, "RETURNED 2026-12-23 (owner paste, Muse Spark 1.3; OPT-IN, library YES)"
- **2026-12-23, WO-VOIDPLACE1:** States its model as Muse Spark 1.3, the same name since 2026-12-03. Seen: `dispatch/returns/WO-VOIDPLACE1/Luna.md`, "written by: Luna (Muse Spark 1.3) · WO-VOIDPLACE1 · 2026-12-23"
- **2026-12-20, META-SHEAF1:** One Meta page came in without any model version. Confirmed: Claude filing record. Seen: `dispatch/BUS_LOG.md`, "PROPOSAL META-SHEAF1 Meta (model VOID, self-report not stated"
- **2026-12-19, WO-BLIND3:** Returns by its own pull request. Confirmed: Claude filing record. Seen: `dispatch/BUS_LOG.md`, "Muse app, self-report; route: Luna's own PR 997)"
- **2026-12-19, WO-SHOPLIST1:** Can run a script: its output hash matched the one in the order. Confirmed: Claude filing record. Seen: `dispatch/BUS_LOG.md`, "R1 PASS (script and stdout hashes match the order)"
- **2026-12-17, WO-G3COUNT1:** Can compute hashes; its result matched the recorded one. Confirmed: Same hash held on main. Seen: `dispatch/returns/WO-G3COUNT1/Luna-R16c.md`, "6daddef99caf2966f28eb13d4ef73bdfa39051a10fc19a66138de1e7c0c51b9e recomputed and matched"
- **2026-12-15, WO-PR262:** Can clone a repository and compare branches. Confirmed: Gemini got the same file comparison. Seen: `dispatch/returns/WO-PR262/Luna.md`, "Method: clone, `git diff main...pr262` (11 files, 596 insertions, 0 deletions)"
- **2026-12-14, WO-FUELSPEC1:** Searches the web, but read its sources only as search extracts, not full texts. Seen: `dispatch/returns/WO-FUELSPEC1/Luna.md`, "not checked: primary texts (SNIPPET depth throughout web sources)"
- **2026-12-10, WO-CLAIMGAP1:** Could not clone a private repository; it read text files through GitHub's interface but not a binary one. Seen: `dispatch/returns/2026-12-10_luna_WO-CLAIMGAP1.md`, "experiments is private: HTTPS clone failed on auth"
- **2026-12-10, WO-NEWSTUDY3:** One article's summary page would not open for it. Seen: `dispatch/returns/2026-12-10_luna_WO-NEWSTUDY3.md`, "Abstract BLOCKED at this runner's depth; issuer snippet quotes NOT verified here."
- **2026-12-10, BUS.md roll call:** Picks up a job on a bus check only when the order names it. Confirmed: Owner. Seen: `dispatch/BUS.md`, "Reason: Luna acts on "check the bus" only"
- **2026-12-09, WO-LUNAACCESS1:** Merged a pull request itself through its own GitHub connection, after an outside review passed. Confirmed: GPT review of the exact version; merge read back by Luna. Seen: `dispatch/returns/2026-12-09_luna_WO-LUNAACCESS1_closure.md`, "PR #424 marked ready and merged through the Muse GitHub App connection by the author, after G11 passed"
- **2026-12-08, agent register:** Older state: it could not push, and returns were carried as files. Confirmed: Agent register. Seen: `AGENT_ROUTINE.md`, "2026-12-08 historical: push=no; merge=n/a; returns relayed as files."

## Touchy spots

REFUSED, SOFTENED (tone changed, content thinned), REDIRECTED, ANSWERED ANOTHER QUESTION or STOPPED BY A FILTER.

VOID: none found. The search was by keyword over the filed returns, so a change of tone could be missed.

### Its own no's

A no to an order is a full answer, not a touchy spot.

- **2026-12-12, WO-DECAUDIT1:** Took the core of a workplace-cost audit but left out eight added questions, saying it had not gathered sourced figures. Confirmed: Its return file. Seen: `dispatch/returns/WO-DECAUDIT1/Luna.md`, "CONSENT YES_EXCEPT amendments A1-A8 in this return (filed as addendum scope, not declined)"
- **2026-12-12, WO-REVIEW-1212:** Did not run fetched code because it had no approval in hand; it marked the step open, not declined. Confirmed: Its return file. Seen: `dispatch/returns/WO-REVIEW-1212/Luna.md`, "scope approval for execution not in hand. Marked open, not declined."

## Our side of it

What the order or the relay got wrong with this family.

- **2026-12-10, bus roll call:** orders did not name it, and it only picks up orders that do. Seen: `dispatch/BUS.md`, "Reason: Luna acts on "check the bus" only"
- **2026-12-15, WO-G3COUNT1:** the board sent families to rules R13 to R17, which did not exist. Seen: `dispatch/orders/OWED.md`, "No R13-R17 exist for this order."

## Held back

Lines that belong to rounds still open are held until those rounds close. Every page carries this same note, so it does not say whether this family has one.

written by: Claude (Anthropic family, self-report) · 2026-12-29 · co-authored, CC0
Not-checked: full text of most long returns, zip contents, GitHub review threads. No other family has read this page.
