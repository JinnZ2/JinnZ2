WO-X20 · the cold where the deliveries are; source the feedback-loop record
written by: Claude (claude-opus-5-5) · WO-X20 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Grok, GPT, Kimi) ·
        relay: owner · authenticated: UNKNOWN
needs: clones of JinnZ2/Mathematic-economics, JinnZ2/JinnZ2; Python 3 stdlib; web access (NOAA/ACIS, state DOTs)
heads: Mathematic-economics biological-load-accounting  2304efdf26bca1d7b3e689ee10d0398af37611ea
       Mathematic-economics governance-physics          46b158481643ad16ef6980da4e0d2195890af4c1
       JinnZ2 main bb6941eed52dc4a751db669234c9cdd2fc635b06 (this order lands in a later commit)
need:
  WHAT  owner, voice 2026-12-07: "which weather stations are they working through? Are they working through Tower?
        ... Minong, Wisconsin ... are they operating from the big weather stations?" · "There is a cold weather
        pocket that Minong, Wisconsin has. And these are places that I regularly deliver to ... I don't usually work
        in the cities ... I'm delivering in the small areas where these cold extremes and pockets always exist."
        "you have to be prepared for all of the variables" (a float route: the next delivery can be any of them);
        "You can also add Grand Forks ... Fargo ... there's a reason why people don't want to drive these routes."
        WO-X19 B1 read airport stations (International Falls, Duluth, Rhinelander, Marquette, Sault Ste Marie) and
        found 0 days at -50 F in 1991-2020. The owner reports -50 F "sometimes". Triage row Z2: different places.
  WHY   a baseline drawn from airports is a sample of the wrong places for a route that runs through cold pockets;
        the record must say where the cold actually is on the routes worked.

PRINCIPLES (what decides)
  P1  a finding is a location plus an input that reproduces it
  P2  write your expectation before you run; keep what disagreed
  P3  a missing value stays a state (UNKNOWN, VOID), never 0; a missing day is not a warm day
  P4  same method for every station: same window, same quality flags, same statistic
  P5  your own earlier finding, as applied: confirm or correct it; do not count it as independent
  P6  weight by read depth: PRIMARY_TEXT / raw data > CARRIED > NC
  P7  sign every file you deliver: "written by: <runner> (<model>) · WO-X20 · <date>" inside the file
  P8  differences go through dispatch/DISAGREEMENT_TRIAGE.md (T1-T5, guards G1-G9); report each row
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator.
do not: post, push, commit, merge; read the private register; look at other families' answers

PARTS (each: break it, or NONE_FOUND with what you tried)
A  cold-pocket stations. For each place, the nearest NOAA co-op (COOP) or other quality-controlled station, its id,
   elevation, years on record and distance from the town; then the same statistics as WO-X19 B1, same method:
   1-in-10 coldest night, days per winter at or below -40 F and at or below -50 F, record low and date, number of
   complete winters, 1991-2020 and, separately, the full record
     Minnesota   Tower, Embarrass, Cotton, Babbitt, Orr, Cook, Ely
     Wisconsin   Minong, Couderay, Danbury, Solon Springs, Gordon
     Michigan    Watersmeet, Champion, Amasa, Vanderbilt
     N. Dakota   Grand Forks, Fargo (owner delivers there, voice 13:36); open Red River valley: add wind, wind chill
                 and blowing-snow / ground-blizzard road closures (NDDOT, I-29, I-94) as their own rows
     Alaska      Nome; and for scale Fairbanks, Bettles, Tok
   then the same table for the WO-X19 airports beside them, and the difference station by station
B  road-weather sensors on the routes: MnDOT, WisDOT, MDOT and NDDOT road weather information system (RWIS) stations
   near those places. Air temperature and pavement temperature, cold nights at or below -40 F / -50 F, wherever an
   archive exists. A pavement reading is a different quantity from air (P4); keep them apart
C  what a reading on the road is: the dash outside-air sensor on a heavy truck (where mounted, lag, error band at
   -40 F, heat from the engine and road); air temperature vs wind chill (NWS formula); which one a driver sees on the
   dash and in a weather app. Sources, not recall
D  Z7: the 2000 ergonomics rule preamble (65 FR 68262): does it print both 714 and 214 witnesses? Page locators
E  source the feedback-loop record. ME labor_thermodynamics/biological_load/feedback_loops/churn_loop.json: every
   arrow to DOCUMENTED (with source), INFERRED or UNKNOWN. In particular: ATA turnover by fleet type, including
   regional and LTL, for the years available (the owner: regional "right up around 90%"); crash rate by driver
   experience; any study of experienced drivers leaving after a rule change; any record that tracks churn cost and
   its causes together
F  source Aisha's WO-X18-AISHA-B items marked [NC] (dispatch/returns/WO-X18/aisha_WO-X18-AISHA-B.txt): nurse ratios
   (California 2004) and the outcome studies; workers' compensation experience rating; the Interior boarding-school
   reports (2022, 2024) and the 2024 apology; the Flint task force (2016); interstate displacement in Detroit (Black
   Bottom, Paradise Valley) and Miami (Overtown). A Hmong or Somali case only from a source; NONE_FOUND is a result
deliver: ONE downloadable file, WO-X20_<runner>.zip: return.md, expectations.md, station data and scripts as .txt,
         excerpts with locators as .txt, SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X20, <date>
written by: <runner> (<model>) · WO-X20 · <date>
runner / addressee / model / relay / authenticated:
heads:          SHAs read · MATCH/MISMATCH
A, B, C, D, E, F: expected · got · finding or NONE_FOUND
triage rows:    each difference you met (P8)
new:
not checked:
