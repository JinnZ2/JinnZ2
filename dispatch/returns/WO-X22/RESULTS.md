Status: Indus (zip) and Grok (text, without parts F and G) filed 2026-12-07; GPT and Kimi not in. Applied in
Mathematic-economics #93.
written by: Claude (claude-opus-5-5) · WO-X22 results · 2026-12-07 · co-authored, CC0

```text
A  every standard read sizes to a tail (percentile of hours, return period, test temperature), never a mean
   (Indus, Grok); no standard sizes a sleeper cab (Indus); MIL-STD-810 Basic Cold (-32 C) is where northern Minnesota
   falls by map, 15.5 F warmer than Tower's 99.6% day; Severe Cold (-51 C) is what the pockets reach
B  the airport baseline cost 4-16 F of design value; the row that chose it was Claude's WO-X19 B1 (Indus); GPT's
   complete-winter filter erased extremes (Indus, as GPT found)
C  50-year coldest night: pockets -56 to -62 F, airports -39 to -54 F; 100-year -60 to -66 F; Babbitt 2 SE closed
   before 1996 and understates the tail
D  a 30-year normal is invalid for the mean, conditional for the tail; label return levels "assuming a stationary
   climate"; ASCE 7-28 and NOAA Atlas 15 moving to non-stationary values
E  the two threshold files differ on 40 of 50 rows by vocabulary, not evidence; five states resolve it, with
   LEGAL_NO_NUMBER for 9 rows (Indus); three rows where a file's own evidence contradicts its status. Filed as a
   candidate until a second family reads it
F, G  not answered in these two returns; open for GPT and Kimi
```
Triage: none between Indus and Grok on A-D (same direction; Grok without computation). T5: none.

## GPT and Grok (zip), filed after; Indus's second upload was byte-identical to its first
```text
A  GPT: Tower -60 F (-51 C) is 11 C below SAE J1455's -40 C electronics floor and below a catalogue heater's operating
   floor; J1455 lets the measured local temperature replace its table. "Design to the tail" right for sizing, too
   broad as a universal claim (AASHTO classifies on averages; ASHRAE's percentile leaves hours outside)
B  GPT's rows agree with Indus's; GPT names its own airport and filter rows; no Kimi/Indus/Grok numbers re-read
C  GPT return levels (cold-year blocks): 50-yr Tower -54.5 ... Babbitt -58.9; airports -37 to -51. Indus 2-6 F colder
   (T2: block and fit). Minong 0.9 F warmer than Hayward matched (dissent kept). An all-year fit inflates the tail
   (Babbitt -100 F): the opposite error to the complete-winter filter
D  GPT: cold extremes warming, faster than the winter mean since 1980 (IPCC AR6, Blackport & Fyfe 2024) vs Indus: the
   cold tail nearly unchanged. OPEN, T5 candidate; both kept. 1-in-100 in 30 years = 26%
E  GPT reconcile of 51 rows (candidate); H3 cell read corrected; H39 FMCSA 30-minute break; H51 supplier mixed
F, G  unanswered by all four returns in; the families appear to have run the order before F and G were added
```

## Kimi (zip), filed 2026-12-07; SHA256SUMS 0 bad (its first line is the signature)
```text
A  8 standards quoted with locators. None of them uses a 30-year average or a smoothed multi-station baseline:
   ASHRAE = percentile at one station; ASCE 7 = MRI by risk category; AASHTO = -30 F floor by class; DO-160G -55 C;
   MIL-STD-810H C3 -51 C; ISO 11079 heat balance with a duration limit; SAE J537 0 F crank test. SAE J1455 -40 C
   is Kimi's recall [NC]; GPT's WO-X22 read of J1455 stands as the sourced line
B  every averaged baseline sat warm of the same-place design values. GPT's complete-winter filter hid 40 of 48
   days <= -40 F and all 7 <= -50 F at Tower 2S; Kimi's own airport-Weibull ran 3.1-16.0 F warm (own earlier
   choice, not independent); Indus's MERRA-2 +1.9 to +27.5 F warm; Grok: gap UNKNOWN
C  the >=120-day completeness filter EXCLUDES the record winters themselves (Tower 1996, Embarrass 1996, Cotton
   2019); under it the bounded GEV endpoint is warmer than the observed record at Tower (-55.6 vs -59.98 F) and
   Cotton: a fit that forbids an observed event. All days kept, 100-yr: Tower -57.5 [-59.1, -55.9] ... Minong -50.0;
   the observed record sits at or beyond the fitted 100-yr value at 10 of 12 stations
D  standards already moving to AEP over service life (ASCE MOP 140, NOAA Atlas 15); the 30-year normal survives as
   reference data, not design basis. Cold-outbreak literature both sides (AR6 vs Cohen et al.)
E  second reconcile of the threshold files: 4 both-sourced, 10 adopt the fetched locator, 6 both UNKNOWN, 30
   UNKNOWN vs NO_BODY_THRESHOLD compatible (scoped "no body threshold; a regulatory number exists"), 0 divergent;
   14 of 50 net sourced body thresholds; H51 UNKNOWN on the owner's voice. This is the second family the
   hazard file waited for
F  WOTC 120/400 hours confirmed (IRS, CRS R43729); WIOA OJT 50/75%; the one same-employer retention indicator
   (Effectiveness in Serving Employers, approach 1) delayed from PY2025 assessment (DOL TEN 03-26); Trucking
   Action Plan metrics entry-side only; training-repayment agreements bill the worker on exit (CRST $7,027.50)
G  2007: 15.10 in / 24 h, 1.95x the published 100-yr depth; 2008: 21 USGS record gauges; 2018: 12 in / ~6 h, 5
   PL-566 breaches; NRCS 2024 decision to decommission all 14 Coon Creek dams. P(>=3 at T=500 in 11 yr) = 1.3e-6
   at one gauge. ERCOT 2021: 67,208 MW extreme forecast vs 76,819 MW realized (Doss-Gollin 2021)
```
Triage: Kimi C (all days kept) vs GPT C (complete winters): T2 on the block, and G7: the filter was WRONG for a tail
(it removes the record winters), not a second reading. Kimi read order text A-E plus F-G from the repo: T1 dissolved,
both hashes in its expectations.md.
