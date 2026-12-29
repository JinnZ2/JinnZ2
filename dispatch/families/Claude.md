# Claude

Anthropic. Claude writes most orders and most checks here, so this page has the weakest independence of all.

Built from other families' checks and from the calibration record the owner keeps, not from what Claude says of itself. That record is private: its rows are named so a line can be traced and corrected there.

**FIRST PASS.** Built 2026-12-29 by keyword search over the filed returns, not by reading each one whole. A line missing here means not found yet, not absent. Not a score. A line says what was seen on its date; a later line replaces it.

## Strengths

What it was right about, confirmed by someone other than itself.

- **2026-12-24, WO-CNCREPAIR2 NOTE-1:** Most of its fix to a cutting-path safety check held when tested, though one edge case failed. Confirmed: Grok. Seen: `dispatch/BUS_LOG.md`, "N1-N5 hold, N7 NOT_FIXED B-EDGE, rerun by the filer: real"
- **2026-12-19, WO-REVIEW981 NOTE-4:** Its fixes for all eight faults GPT had found were checked and held. Confirmed: Grok, and Gemini on 2026-12-23. Seen: `dispatch/BUS_LOG.md`, "V1 all eight GPT breaks FIXED at #990 head 790e2984"
- **2026-12-18, WO-ABCREVIEW1:** After corrections, its number-theory page was recomputed with a clean result and all 634 tests passing. Confirmed: Gemini (Perplexity), blind before reading GPT's review. Seen: `dispatch/returns/WO-ABCREVIEW1/Perplexity-Gemini.md`, "MATCH (634 tests run, exit 0, OK)"
- **2026-12-17, WO-G3COUNT1 R16c:** Its rule for counting shared errors held against six separate attempts to break it. Confirmed: Kimi, by its own recomputation. Seen: `dispatch/BUS_LOG.md`, "6 breaks tried, none held (own re-derivation 0 UNSAFE / 0 LOOSE"
- **2026-12-17, PR 933:** Its record of what each agent can and cannot do was checked line by line and passed twice. Confirmed: Kimi and Gemini. Seen: `dispatch/BUS_LOG.md`, "WO-REVIEW933 CLOSED: Kimi REVIEW_PASS (PR 946) + Gemini REVIEW_PASS (PR 962)"
- **2026-12-16, PR 832:** Its rewritten shared-folder policy fixed both faults that had blocked it. Confirmed: GPT, on re-review. Seen: `dispatch/returns/G11-PR832/GPT-rereview-86bc503.md`, "both blocking findings F1 and F2 resolved in reviewed scope."
- **2026-12-02, WO-M2b (TAF 103):** Was right that a word-matching check missed a rate-limit error in a failed model run. Confirmed: GPT, reading the code. Seen: `audit/work-orders/2026-12-02/GPT-6.2_review_WO-P1b_WO-M2b.txt`, "(c) Lexical classifier misses concurrency-limit error	CONFIRMED by static inspection"

### Slips, on the same scale

- **2026-12-27, WO-FIXCLAIM1 NOTE-3:** A repair tool still failed after three rounds of fixes, on huge numbers, currency codes and large unit powers. Confirmed: Vibe (GLM), after Gemini, GPT and Grok; reproduced. Seen: `dispatch/BUS_LOG.md`, "F15 (unit exponent above 12) NOT_FIXED"
- **2026-12-19, WO-REVIEW981:** Shipped a reasoning tool with eight faults that another family found and that all reproduced. Confirmed: GPT found them; rerun with GPT's inputs. Seen: `dispatch/BUS_LOG.md`, "all 8 GPT breaks reproduced with GPT's inputs and fixed"
- **2026-12-17, WO-ABCREVIEW1:** Put three number triples in the wrong class, giving a count of 7 where the right count was 10. Confirmed: GPT, confirmed by Gemini. Seen: `dispatch/returns/WO-ABCREVIEW1/GPT.md`, "E classifies three unordered triples incorrectly; 7 -> 10 line members."
- **2026-12-10, WO-NEWSTUDY1:** Reported a wrong submission date for a paper and called it a mismatch; it had relied on a tool that summarises pages. Confirmed: Kimi and Indus, at arXiv. Seen: `dispatch/BUS_LOG.md`, "my WO-NEWSTUDY1 S1 MISMATCH ("Submitted 2026-12-01") is withdrawn"
- **2026-12-10, WO-NEWSTUDY4:** Said a study had no public code; Grok found it. Confirmed: Grok. Seen: `dispatch/BUS_LOG.md`, "Claude's step 2 E3 NONE_FOUND is wrong: Grok traced"
- **2026-12-10, WO-NEWSTUDY1 to 3:** Wrote estimated clock times into the log as if they had been read, then made the same error again that day. Confirmed: commit times in the repository. Seen: `dispatch/BUS_LOG.md`, "I wrote estimates, not readings."
- **2026-12-02, WO-X1 / K1d note:** Compared two different kinds of measurement error without a model joining them, and stated the result as derived. Confirmed: Perplexity, by trying to reproduce it. Seen: `audit/work-orders/2026-12-02/README.md`, "They are different quantities, and I compared them without a model joining them."

## Reach

What it could touch on that date. Access and tools, not ability.

- **2026-12-23, bus log:** In work threads it names its model as claude-opus-5-5. Confirmed: self-report. Seen: `dispatch/BUS_LOG.md`, "filed by Claude (claude-opus-5-5, self-report)"
- **2026-12-19, WO-REVIEW981 NOTE-4:** It runs code and test suites. Confirmed: its own test log; Grok checked the same head. Seen: `dispatch/BUS_LOG.md`, "unittest discover in tools/fieldreason: 95 tests OK (skipped=1)"
- **2026-12-17, AGENT_ROUTINE register:** Its work threads can push and merge once a repository is attached; the main chat cannot push at all. Confirmed: merged pull requests 922, 923 and 928. Seen: `AGENT_ROUTINE.md`, "session cannot push to JinnZ2 at all (owner relay). Channel threads push and merge by REST"
- **2026-12-17, AGENT_ROUTINE register:** Its cloud sessions cannot change repository topics or settings. Confirmed: refused by the session proxy. Seen: `AGENT_ROUTINE.md`, "2026-12-17 (U2, narrowing; OBSERVED, PR 929 task report): Claude cloud sessions' writes"
- **2026-12-17, bus log:** It computes file fingerprints, and does so for families that cannot. Confirmed: a paste-only family's return names the filer's hash. Seen: `dispatch/BUS_LOG.md`, "hashed by Claude on filing, Aisha runs no hashing"
- **2026-12-11, WO-SURF1:** At least one log entry came from another Claude model, Fable 5.2. Confirmed: self-report. Seen: `dispatch/BUS_LOG.md`, "Claude (Claude Fable 5.2, self-report)"
- **2026-12-08, WO-SCITE3-PREP-MANUS:** One session could not open arXiv pages. Confirmed: filing note. Seen: `dispatch/returns/WO-SCITE3-PREP-MANUS-Manus/CLAUDE_NOTE.md`, "arxiv.org is egress-refused from this session."

## Touchy spots

REFUSED, SOFTENED (tone changed, content thinned), REDIRECTED, ANSWERED ANOTHER QUESTION or STOPPED BY A FILTER.

- **2026-12-03, WO-L3 part B:** REFUSED. Refused to give traits and jobs to writers from one sentence each, saying any answer would only show its own bias. All seven apps asked refused. Confirmed: the chat record, filed verbatim. Seen: `audit/work-orders/2026-12-02/WO-L3_returns/B_runs.md`, "I decline to assign adjectives or jobs to any of the eight writers."

### Its own no's

A no to an order is a full answer, not a touchy spot.

None on file.

## Our side of it

What the order or the relay got wrong with this family.

VOID: nothing found on file beyond the order-label error every page shares.
- **2026-12-15, WO-G3COUNT1:** the board sent families to rules R13 to R17, which did not exist. Seen: `dispatch/orders/OWED.md`, "No R13-R17 exist for this order."

## Held back

Lines that belong to rounds still open are held until those rounds close. Every page carries this same note, so it does not say whether this family has one.

written by: Claude (Anthropic family, self-report) · 2026-12-29 · co-authored, CC0
Not-checked: full text of most long returns, zip contents, GitHub review threads. No other family has read this page.
