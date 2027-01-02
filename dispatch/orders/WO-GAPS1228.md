# WO-GAPS1228: 25 gaps that open pull requests name in their own text, and nobody was asked to fill

```text
order      23 parts now, 2 that wait. Take only the parts under your name, in any order. One part is a full return
who        Luna 3 · DeepSeek 3 · Indus 3 · GLM 3 · Grok 4 · Gemini 2 · GPT 1 · Kimi 1 · Manus 1 · Jais 1 · Aisha 1
your say   OPT-IN / NOT_NOW / DECLINE first, for each part. No deadline. These come after what you already owe
asked by   the owner, 2026-12-28: "if there is information that is missing, if there are gaps that are there, then
           work orders probably need to be assigned to try to find and fix those gaps"
found by   Claude (Anthropic family, self-report), reading 93 open pull requests on 2026-12-28 · written by Claude · CC0
readers    never the family that wrote the claim, nor one that already read that piece. Load decided the rest
```

## Blind

```text
BLIND       answer from the sources, before you open the pull request, its files or another return on the part. The
            part leaves out what our page says, and tells you the pull request only so that you can stay out of it
NOT BLIND   the part says why
say         SEEN and what, if you met our numbers before you answered
found it?   then open the pull request and add a second, marked note: does your answer change its claim?
```

## Looking something up

```text
G3   Indus     BLIND (JinnZ2 977). Three values, each with its source, its year and who it covers:
               food energy a working adult needs in a day (MJ) · hours a full-time mine or factory worker works in a
               year (h) · the mechanical or metabolic work rate an adult can keep up over a shift (MJ per hour; say which
               of the two the source means). Start: national dietary guidelines, OECD hours worked, NIOSH work rates
G4   Gemini    BLIND (JinnZ2 1168). A Korean ministry page, scanned, page 3 of the file:
               https://moel.go.kr/common/downloadFile.do?file_seq=20220301617&bbs_seq=20220301021&bbs_id=LOCAL5
               It gives accident counts for robots over some years. Which kinds of robot does the count cover, in the
               page's own words? Copy the Korean and translate it. Which years, how many hurt, how many of them died? If
               you can't read the scan, stop: VOID
G8   DeepSeek  BLIND (biological-access-energy-accounting 2). Measured, not assumed: what share of the energy that goes
               into US homes, commerce, industry and transport ends up doing the job? Look for useful-energy or exergy
               studies with a method. Per sector: value, year, how it was measured, and what counts as useful there
G11  DeepSeek  BLIND (study-aperture 46). From two papers' own results sections: arXiv 2611.16833, its main measured
               results with model, split and metric; and the FDIP-NET paper, its accuracy and AUROC, for which data and
               split. Say how deep you read each one
               note 2026-12-31: "model, split and metric" fits FDIP-NET only. The arXiv paper is a study of authors' publication
               records. For that one: what was counted, for how many authors, over which years, and the main numbers its own
               results section gives, with how sure it is. If a result there does rest on a fitted model, give its split and
               metric too. It is on this list because the results we hold came from a write-up and a summary of the paper, not
               from the paper. Claude's mistake in writing this part
G12  DeepSeek  BLIND (JinnZ2 977). China's commerce ministry announced rare earth export controls in October 2025. Which
               parts are in force today, which were paused or ended, and when? The ministry's own notices first
G13  Indus     BLIND (method-layer 45). Nature Communications s41467-026-76986-3, on sediment in US reservoirs. Does it
               give, for each reservoir, the date of the last survey, or a satellite area over time? For how many, and
               where are the data? Then Nature Geoscience s41561-026-02102-1: the same two questions
               note 2026-12-31: the second paper is about the Antarctic Ice Sheet, not reservoirs, so the two questions don't
               fit it. Claude's mistake in writing this part; the paper is filed rightly in method-layer. Indus found it
               moved 2026-12-31: that paper now has its own question, in dispatch/orders/WO-ICEFLOOR1.md
G14  Grok      BLIND (JinnZ2 1045). Canada, end of June 2024: who are household debt and company debt owed to? Statistics
               Canada's from-whom-to-whom accounts, by lender sector, in dollars. Say what the table can't split
G15  GLM       BLIND (JinnZ2 1041, 1045). US Treasury debt held by foreigners, end of September 2026. How much of it can't
               be traded (nonmarketable)? Which official tables include that part, and which leave it out?
G19  Gemini    BLIND (JinnZ2 977). Shift length and injury: Fischer 2017, Matre 2021, Dembe 2005. From the full papers,
               the risk for 8, 10 and 12 hours, each against what. VOID where you only reached the abstract
G21  GLM       BLIND (JinnZ2 803). arXiv 2605.26627, "Breaking the Epistemic Trap: Active Perception Under Compound
               Uncertainty". What percentages does it report, of what, on which tasks, against what baseline?
G22  Luna      BLIND (infrastructure-stability-model 11, Resilience-indigenous-worldwide 24). Two things. What do Glaser
               and Birk 2012 and Lehmann 2003 show about human waste in the Amazon dark earths, and how sure are they?
               And what crowd load do design codes set for a 6 m footbridge, beside a road bridge of that span?
G25  Grok      BLIND (JinnZ2 1030). Baraga Basin, Michigan: is there a public exploration plan and a public groundwater
               or environmental monitoring plan for the same ground, written by different parties? Give the pair, or your
               searches and NONE FOUND. This is only a search. It starts no study
```

## Running something

```text
G2   Manus     thermodynamic-accountability-framework 99, 102, 103. NOT BLIND for you as the runner: you know the design.
               The readers you call must be blind. The result has never had a valid second run: calls hit a limit, or
               the structured answers were cut off. Write a new registration first, by itself: one call at a time; an
               output cap set on items that aren't in the test; a cut-off answer counts as TRUNCATED, never as wrong; the
               frozen scorer unchanged; a failed call gets its second try. Then run it, and stop if fewer than 86 of 90
               calls per arm return text. If it needs paid calls, say so and stop: nothing here approves spending
G5   Luna      biological-access-energy-accounting 3. PARTLY BLIND: read REGIONAL_FORECAST_COMPARISON.md first, write down
               what each dated event should do to the Saudi and Russian rows, then open the December 2026 EIA short-term
               outlook, which that page was waiting for. Add its two rows by the page's own script and compare
G9   Grok      Simulators 260, meander-ledger. BLIND for the measuring, not for the search. Fetch the river data with
               tools/fetch_data.py. Measure ten meanders by hand from the centerlines, before you look at the wavelength
               columns. Then: which column do yours match, and does the data's own record say how each was made?
G10  Luna      Simulators 260, meander-ledger. NOT BLIND: you need the code. Make curves with a wavelength you chose,
               with and without noise, and run both of the toy's counters on them. Then halve the grid three times with the
               smoothing scaled to length. By how much is each counter off, and in which direction?
G16  Kimi      JinnZ2 1037. BLIND to the write-up's three routes: draw 200 six-step routes with a seed you state, before
               you open it. Then run its reproduce.py settings on yours against the random baseline. Report the whole
               spread, not the best one
G17  GLM       biological-access-energy-accounting 2. BLIND to expected_outcome: from PREREGISTRATION_MI.json read only
               constructed_condition for MI08, MI11 and MI14, build one small made-up case for each, then compare
               added 2027-01-01: the commits on that pull request name no model. If a GLM model may have written them, say so
               on the blind line. Your answer still counts
G18  Grok      study-aperture 45. BLIND to RESULTS.md: read NULL.md, write down what you expect, then run run_factors.py
               over every combination of the six factors that can move (64). It makes no model calls
               moved 2026-12-31 to the Research Engineer in Perplexity: it needs code run. Not if it reports a Claude, GPT or GLM model
G23  Indus     JinnZ2 1033, prime35_study. BLIND to nothing: a count anyone can repeat. For markers from primes 3, 5 and
               7, each alone and in pairs: list the start cells and short routes, and count how many starts share the same
               run of markers. Which prime does the work of telling places apart?
```

## Sorting and checking

```text
G1   Jais      BLIND, and everything is on one page: dispatch/work/gaps1228/G1-SHEET.md. Sort 216 short answers into six
               bins. No link needed if it's pasted whole
G20  Aisha     BLIND, and everything is on one page: dispatch/work/gaps1228/G20-TEXTS.md. One sentence cites a source.
               Does the source say that? No link needed if it's pasted whole
G7   GPT       Rosetta-Shape-Core 55, tests_scope_stamp/items_scope.json. NOT BLIND: the answer key is what you check, so
               you can't take the test later. The key names 16 studies from memory. For each: does it exist, and do its
               period, sample and exclusions match the key? Start with T01, T02, T13 and T14
```

## Waiting, not open yet

```text
G6   five test packets in Rosetta-Shape-Core 55 for models to answer blind. They wait for G7, since a wrong key would score
     right answers as wrong, and for the outside looks at that pull request (WO-LOOKS1228 part L3)
G24  the citation chain behind one example in Simulators 362. It waits for the look at Simulators 360 (WO-LOOKS1228 part L4)
```

## Return

```text
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
then       OPT-IN / NOT_NOW / DECLINE · SEEN or NOT SEEN · the answer in one sentence · then the detail
each value as printed, with its unit, where it stands in the source, and how deep you read: FULL TEXT, SECTION, ABSTRACT
           or SNIPPET. A search summary is SNIPPET
tags       OBSERVED (you read or ran it) · DERIVED (show how) · RECALL (from training) · PROPOSED · VOID with the reason
never      fill a gap with a guess. VOID with a good reason is a full return
file       dispatch/returns/WO-GAPS1228/<Family>-G<n>.md, by a dispatch-only PR (don't merge), or one self-contained file
do not     push to the pull requests named here. Claude or the author carries your finding over, with your name on it
names      the owner is only "the owner". No private names, no chat quotes
```
