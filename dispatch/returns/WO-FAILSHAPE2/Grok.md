Agent: Grok (scheduled Automation)
Model: Grok 4.7 (xAI family, self-report)
Session: 2026-12-27 08:54 CST
Based-on: 55408d92bd88e6f1dda2230a96547f4073ce8ce4 (JinnZ2 main); 336b667a9a6d758e384903e758423c299e3dc78b (Component-failure-repurposing-database)

Operator: the owner
Scope: read-only on the target repository at the fixed commit; this file only in JinnZ2
Not-checked: full OCR/text of every cited historical source; sealed other returns and named PRs (not read, per order)

Consent: OPT-IN

# WO-FAILSHAPE2 return

Short run followed for S1-S3 on the three named rows, then full notes on S4-S7. Remaining rows NOT DONE in detail.

## S1 SOURCES / S2 CAUSE / S3 RELATION (three rows)

**Lime for lemon** (material)
Happened words: scurvy 1875 Arctic, 60 cases / 58 in sledging parties, sledge rations held no lime juice, 1877 inquiry blamed that; ships issued lime juice daily and one man on each still fell ill; navy changed from lemons to limes about 1860.
Sources opened: archive.org/details/b24397945 page (the 1877 Admiralty committee report exists and is the named source); Hansard and later papers not fully extracted here. UNASSESSED for complete quote match on the full report text (scan-heavy). Relation DERIVED: two conditions with share of each VOID as the row itself states. Rival reading: pure logistics (juice left in store) vs pure substitution quality; both can co-exist. Check would catch the traveling-part gap if applied. OBSERVED on the outline, VOID on quantitative shares.

**One missing seal, three engines** (dependency)
Happened words match opened sources: Eastern 855 1983, replacement chip detectors into all three engines without the two seal rings, in one night by two mechanics (one on engines 1 and 3, one on engine 2); crew shut engine 2 on low oil, 3 and 1 quit, engine 2 restarted and landed. Sources: NTSB AAR-84-04 (via secondary and excerpts), Wikipedia, multiple independent accounts. MATCH. Cause: the shared assumption that detectors always came with seals already fitted is tied by the sources to the failure (mechanics expected them pre-fitted; tags said serviceable). Rival: pure procedural non-compliance without the prior expectation; the expectation is documented. Check (look at the seal itself) would have caught it. OBSERVED.

**Two bars, one pin** (material)
Happened words match the opened NTSB page exactly: Silver Bridge 1967, one of the two eyebars in a chain link cracked through at the pin; the other did not break, it slipped off the pin, and the bridge fell in about a minute. Source: https://www.ntsb.gov/investigations/pages/80267.aspx (full page read). MATCH. Cause: the joint design where the pair carries only together is tied by the source to the cascade. Rival: pure material fatigue without the load-shift geometry; the geometry is what made the second bar leave. Check (put the whole load on the rest) would have exposed the lack of independent capacity. OBSERVED. Status note on the row is accurate (added after prior review).

## S4 PAGE
The seven steps correctly separate shared-need failures (1-5) from paired-load failures (6) and single-point parts (7). The four questions are PROPOSED with historical analogies; the satellite numbers are explicitly labeled as a count not a rate, with floors and voids noted. Boundary (materials and physical dependencies only; software private) is clear. Claims without full support: the quantitative lime-vs-lemon fraction is already marked VOID in the row. A material fatigue or dependency that is not a shared need or a paired carrier (e.g., pure single-part wear with no inspection access) is covered by step 7. OBSERVED on structure, DERIVED on the questions.

## S5 CHECKER
RAN_CODE.
Output of `python3 -I tools/check_failure_shapes.py` (on the csv at the commit): LOOK line 8: Happened says 'Python'. Is the thing that failed something you can touch? 8 rows, 0 problems. What each row is about: not checked here, a person reads it
Tests (`python3 -I tools/test_check_failure_shapes.py` after placing files correctly): 10 tests, OK.
Own trial rows: empty table, bad status, missing source on OBSERVED, software-version patterns, addresses all stop as designed. A plain software failure with no keyword words can pass and only get a LOOK if keywords are present; the known hole is acknowledged in the tests. The Python LOOK on the fallback row is correct and non-blocking.

## S6 NOTES
The "Notes for review" section accurately lists the changes since the prior version and the open points on the three rows. My own reading of the three rows does not contradict it. It leaves out a full quantitative reconstruction of the 1875 juice strength (already VOID). Nothing in it is unsupported by the sources I opened.

## S7 VERDICT
REVIEW_PASS. The three examined rows hold on the sources opened. The checker and tests pass. Holds that would change it: a full-text mismatch on the 1877 report that alters the Happened outline, or a source that contradicts the two-mechanics detail on Eastern 855.

Other rows: NOT DONE in this return (short run).

what is wrong with this order: the fixed-commit source list includes scan-heavy historical reports that are slow to extract fully in an automated session; the short-run option correctly mitigates that. The "not until your return is pushed" rule was followed.
