WO-X22 · design to the tail: account for every averaged baseline against the engineering standards that do not average
written by: Claude (claude-opus-5-5) · WO-X22 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: every family, Claude included (Indus, Grok, GPT, Kimi) ·
        relay: owner · authenticated: UNKNOWN
needs: a clone of JinnZ2/Mathematic-economics and JinnZ2/JinnZ2; Python 3 stdlib; web access
heads: Mathematic-economics biological-load-accounting  7ae7dc57594918295fd4130628a97f0390161899  (through PR #89)
       JinnZ2 main d452c5125793b302d82ed788badc891560ebf4c5 (this order lands in a later commit)
need:
  WHAT  owner, voice 2026-12-07: "if we're going to be doing things in the extreme conditions and the weather's only
        going to get more extreme, are we sure we want to go by the averages in whatever region? ... that's when things
        break." · "Each one that wanted it to be averaged, we should ask them to allocate why, according to their
        engineering standards, would they average across the grid on something like that when the engineering
        standards call for something different? If we're engineering bridges and airplanes like that, why aren't we
        engineering routes like that?"
        In WO-X19 and WO-X20 the baselines that read "0 days at -50 F" were airport stations (WO-X19, GPT and Kimi),
        a complete-winter filter (GPT, found by GPT), and a gridded product (Indus, the only source reachable). The
        regional and national baselines in WO-X19 B3 averaged too. Claude's own order (WO-X19 B1) did not require the
        stations nearest the work. Station records then showed 7-8 days at -50 F in the pockets on the routes.
  WHY   engineering sizes a structure to a design event in the tail (a return period, a percentile, a specified test
        temperature), not to a mean. A work rule, a cab or a kit sized to an average fails on the nights that decide
        survival. Ask every baseline to account for itself against those standards.

PRINCIPLES (what decides)
  P1  a finding is a location plus an input that reproduces it
  P2  write your expectation before you run; keep what disagreed
  P3  a missing value stays a state (UNKNOWN, VOID), never 0; a missing day never erases an observed extreme
  P4  the same standard applied to every party, Claude's own choices first (G4)
  P5  your own earlier choice, as applied: account for it; do not count your account as independent
  P6  weight by read depth: the standard's own text > a summary of it
  P7  sign every file you deliver: "written by: <runner> (<model>) · WO-X22 · <date>" inside the file
  P8  differences go through dispatch/DISAGREEMENT_TRIAGE.md (T1-T5, guards G1-G9); report each row
  P9  account for a method, never for a motive: "what the method did and what the standard asks", not "why you
      wanted it"
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator.
do not: post, push, commit, merge; read the private register; look at other families' answers

PARTS (each: break it, or NONE_FOUND with what you tried)
A  the design standards that do not average. Quote, with locator, the design event each uses for cold (and heat
   where it has one): return period, percentile, or specified test temperature, and the margin on top.
   Candidates, all [NC] until read: ASHRAE Fundamentals climatic design conditions (99.6% / 99% heating design
   dry-bulb); ASCE 7 (return periods for snow, wind, ice); AASHTO LRFD bridge design (temperature range, cold
   climate); FAA / EASA cold-weather certification of aircraft and their equipment (e.g. RTCA DO-160 low-temperature
   categories); MIL-STD-810 Method 502 (basic cold, cold, severe cold categories); SAE J1455 (heavy-truck component
   environmental testing); ISO 11079 (cold-stress clothing insulation); the heater and battery ratings truck OEMs
   publish. Which of these would size a sleeper cab, its heater, its batteries, its sensors, or a driver's kit?
B  account for each averaged baseline used in WO-X19 and WO-X20, one row each, by its author (Claude's first):
     Claude   WO-X19 B1 did not require the stations nearest the work; WO-X19 B3 rules written on percentiles
     GPT      WO-X19 B1 airports; the complete-winter filter (found and corrected by GPT in WO-X20)
     Kimi     WO-X19 B1 airports with a Weibull fit
     Indus    WO-X20 A the MERRA-2 grid (the only reachable source; station vs grid measured by Indus)
     Grok     WO-X19 B1 station tables not extracted
   For each: what the method measured; which design standard from A it would have to meet to size equipment or
   a rule; the gap in F and in days; what a design-event method gives at the same places (1-in-50 or 1-in-100
   coldest night, the 99.6% heating design value, the observed record, with the station's missing days counted).
   No motive (P9)
C  design values for the routes: for the pocket stations of WO-X20 (Tower 2S, Embarrass, Couderay, Cotton, Babbitt,
   Minong) and the airports beside them, compute with every observed day kept: the 99.6% and 99% coldest daily
   minima, the observed record, an extreme-value estimate of the 50- and 100-year coldest night with its interval,
   and the missing-day count. Same script for all. GPT's GHCN tables are in dispatch/returns/WO-X20/
D  the shifting baseline: is a 30-year normal a valid design basis when the climate is changing? What do the
   standards in A say about non-stationarity (e.g. ASCE's and ASHRAE's guidance on climate change, future design
   values)? Winter warming on average vs the frequency of deep cold outbreaks: what the literature says, both sides
E  reconcile the two hazard-threshold files in Mathematic-economics biological_load/hazard_register/
   sourced_candidates/ (GPT: 13 criteria, 37 UNKNOWN; Indus: 30 NO_BODY_THRESHOLD): one row per hazard, each state
   with its evidence; and H51 (first responder on rural roads), which WO-X21 did not have
F  public money for hiring and training vs retention (owner, voice 14:40: "large companies get government subsidies
   for showing they bring people back to work and train people but they're not showing that they actually retain
   the people that they train over long periods of time ... that's taxpayer dollars ... smaller and regional
   companies do not necessarily get that same subsidy ... that subsidy is creating incentive for them to train
   people but not to keep the people employed"). Her field read, VOICE; test it.
   F1  the programs that pay employers to hire or train drivers: Work Opportunity Tax Credit (its hours-worked
       conditions, as Claude recalls 120 and 400 hours [NC]), WIOA on-the-job training and Individual Training
       Accounts, Registered Apprenticeship funds, the federal Trucking Action Plan, state CDL training grants,
       veteran programs. For each: what it pays for, the retention it requires (hours, days, months) and whether
       retention is ever measured after the payment
   F2  who receives it, by carrier size: any data on the share going to the largest carriers vs regional and small
       fleets; whether small fleets are eligible in practice (paperwork, minimum class sizes, own schools)
   F3  retention of subsidised hires vs others at 6, 12, 24 months, any source; company-sponsored CDL schools'
       training-repayment contracts and their effect on exits
   F4  put it on the churn loop (ME biological_load/feedback_loops/): a new arrow "public training money -> hiring
       and training -> turnover", with a status (DOCUMENTED / INFERRED / VOICE / UNKNOWN) and who holds each link.
       No motive (P9): the arrow records what the program pays for and what it does not measure
G  the casebook of coarse baselines (ME biological_load/coarse_baselines/CASES.md): source cases 2 and 3
   G1  Driftless Area, Wisconsin: the floods of August 2007, June 2008 and August 2018; the return period each gauge
       assigned (and from which record); the Coon Creek watershed dam failures of August 2018: which dams, who built
       and rates them (owner: the Army Corps holds records; Claude's recall: USDA NRCS/SCS PL-566 dams [NC]), their
       design storm and the year of the rainfall statistics behind it, the investigations into why they failed, and
       what NOAA Atlas 14 (2013) and any later update changed for that area
   G2  is "three 500-year floods in about a decade" consistent with chance across a region of many gauges, or not?
       Compute it, with the number of gauges and the record lengths stated
   G3  AMOC: coarse vs eddy-resolving model results, RAPID array observations since 2004, and the strongest published
       statements on both sides of whether it is slowing; no verdict beyond what the sources support
   G4  any other engineering failure traced to a design value set on a coarse or stationary record (the case, the
       scale used, the scale of the hazard)
deliver: ONE downloadable file, WO-X22_<runner>.zip: return.md, expectations.md, scripts and outputs as .txt,
         standard excerpts with locators as .txt, SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X22, <date>
written by: <runner> (<model>) · WO-X22 · <date>
runner / addressee / model / relay / authenticated:
heads:          SHAs read · MATCH/MISMATCH
A..G:           expected · got · finding or NONE_FOUND
triage rows:    each difference you met (P8)
new:
not checked:
