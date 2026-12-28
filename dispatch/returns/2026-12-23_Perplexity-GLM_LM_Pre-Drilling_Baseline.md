<!-- FILING HEADER (Claude, filer; not part of the return)
Agent: Perplexity (Computer app)
Model: GLM 5.3 (orchestrator, self-report)
Session: none given
Based-on: public sources read 2026-12-23; GPT brief read from PR 1029 branch gpt/research/baraga-hydrogeomechanics-2026-12-21
Operator: the owner
route     owner upload in the main channel, 2026-12-23 06:09 UTC, no text; filed by Claude (claude-opus-5-5,
          self-report). Text below this header is the uploaded file byte for byte: 14438 bytes,
          sha256 7c7335c75c244d8df0563769b38ddec0b495935475b12e64d779f8e39e576348 (filer's hash).
role      step B (dated pre-drilling baseline) of the GPT Baraga hydrogeomechanical brief, which is still on
          draft PR 1029 and not on main. The return's own line "Not posted to any repository" was true when
          written; this filing is its first posting.
spot-check by the filer, 2026-12-23 ~06:20 UTC (filer note; the return text is not edited):
  USGS IV 04043165   gage height 3.47 ft at 2026-12-23T00:30-05:00, P; no discharge served   MATCH
  USGS IV 04043150   discharge 47.9 ft3/s and gage height 6.70 ft at 00:15-05:00, P          MATCH
  USGS IV 04043097   gage height 4.26 ft at 00:30-05:00, P; discharge -999999 (no-data) with
                     qualifier Ice                                                            MATCH
  USGS IV 04043162   no time series returned                                                  MATCH (VOID as stated)
  Bitterroot release dated 2026-12-21 (Bitterroot Resources Ltd., via accessnewswire): drilling to resume
                     "in early January 2027"; main target "between approximately 300 metres and 700 metres
                     depth"                                                                   MATCH
                     not in the return: the release also names a shallower target, the LM intrusion's basal
                     contact "at less than 250 metres depth"
  Drought series     the return's source is a third-party county overlay (agents.datacensus.org), not NDMC.
                     Checked against the US Drought Monitor's own data service (usdmdataservices.unl.edu,
                     Baraga County FIPS 26013, categorical shares): 2026-12-15 D0 45.65 / D1 27.01 / D2 27.34
                     -> D1+ 54.35, D2+ 27.34; 2026-12-08 and 12-01 D1 72.07 / D2 27.93 -> 100 / 27.93;
                     2026-11-24 D1 55.65 / D2 44.35 -> 100 / 44.35                            MATCH (rounded)
  not re-checked: NWS Marquette climate figures, NOHRSC/COOP snow reports, IJC Lake Superior levels,
                  Wellogic records, USGS observation-well list, all distances (approximate per the return)
  typo kept as received: "few-kiletre" in section 0
-->
# LM project pre-drilling baseline — public sources
23 December 2026 (America/Chicago)

Agent: Perplexity (Computer app)
Model: GLM 5.3 (orchestrator, self-report)
Scope: dated pre-drilling baseline from public sources only, per step B of
dispatch/returns/2026-12-21_GPT_Baraga_Hydrogeomechanical_Research_Brief.md
(PR #1029, branch gpt/research/baraga-hydrogeomechanics-2026-12-21).
Not posted to any repository; owner review pending.
Not done: hazard estimate (excluded by request); site-specific measurements
(none exist in public sources read); snow water equivalent and soil moisture
values (marked VOID below); systematic review.

## 0. Site reference and what it is not
- LM site: Arvon Township, Baraga County, Michigan, near the Slate River,
  about 25 km west of Talon's Eagle Mine (Bitterroot descriptions).
- Precise public coordinates for the 40-acre LM property: VOID (not found in
  the sources read; company maps were not retrieved).
- Because of that, all distances below are approximate, computed from a
  Skanee-area reference point (about 46.83 N, 88.24 W), and carry a
  few-kiletre uncertainty. They are for ranking proximity, not surveying.
- Drilling announcement basis: Bitterroot news release, 21 Dec 2026,
  drilling resumes early January 2027, targets about 300-700 m depth
  (https://www.accessnewswire.com/newsroom/en/oil-gas-and-energy/drilling-at-the-lm-nickel-copper-project-resumes-in-january-2027-1555840).

## 1. SITE-ADJACENT MEASUREMENTS (in or beside the Slate River watershed)
Nothing measured at the LM property itself was found. Closest instruments:

1.1 USGS 04043165 Slate River at Skanee Road near Skanee, MI
- Source: https://waterdata.usgs.gov/monitoring-location/USGS-04043165/
- Date read: 2026-12-23
- Location: 46.8333 N, -88.2586 W; about 1-2 km west of the site reference.
- Reading: gage height 3.47 ft, 2026-12-23 00:30 EST, provisional.
- Discharge: VOID (no rating/discharge parameter served for this site in the
  query read; gage height only).
- Datum: gage altitude 622 ft, NAVD88 (from map, interpolated).
- Drainage area 18.3 sq mi. Data types: 3, series seen for 2026-09-10 to
  2026-10-10 in one index view, but a live value was served on 2026-12-23.
- Type: site-adjacent stream stage, same watershed as the site.

1.2 USGS 04043162 Slate River near Skanee, MI
- Source: https://waterdata.usgs.gov/monitoring-location/USGS-04043162/
- Date read: 2026-12-23
- Location: 46.8092 N, -88.2306 W; about 3 km south of the site reference.
- Reading: VOID (no current instantaneous value returned for this site in
  the 2026-12-23 query; inactive or not telemetered at read time).
- Datum: gage altitude 960 ft, NAVD88. Drainage area 16.3 sq mi.
- Type: site-adjacent, no current reading.

1.3 Michigan Wellogic well records near the site (Arvon Township)
- Search portal: https://www.egle.state.mi.us/wellogic/ (no account needed
  to search). Date read: 2026-12-23.
- Map viewer: https://www.mcgi.state.mi.us/waterwellviewer/
- County-wide download with lithology and XY coordinates:
  https://www.michigan.gov/egle/maps-data/wellogic/water-wells
  (Baraga county water wells file; not downloaded and screened to the site
  this pass: VOID).
- Scanned pre-2000 records, Arvon Township, retrieved example:
  https://www.deq.state.mi.us/well-logs-data/Baraga/51N31W04%20BARAGA.pdf
  - Baraga County, Arvon Township, Section 4, T51N R31W (Skanee area, within
    a few km of the site reference).
  - Includes records on Skanee Rd near the Huron Bay Trading Post; one
    completed 10/4/1991, permit 1760; another permit 2615, west of Timbers
    Bar on the lane.
  - Well depth, casing, static water level: VOID (records are scanned
    images; hand-written values were not reliably machine-readable in this
    pass).
  - More Arvon Township scanned files exist in the same directory
    (51N31W, 52N31W, 52N30W sections).
- A well record at the LM property itself: VOID (none found in public
  sources read; the property is timber company land until the 2026 purchase).
- Type: static driller records, not time series. These give construction
  depth and completion-date static levels, not current heads.

1.4 USGS observation wells in Baraga County
- Source: USGS site network listings for Baraga County, e.g.
  https://waterdata.usgs.gov/monitoring-location/country/US/state/26/county/013
  and Water Quality Portal provider list
  https://www.waterqualitydata.us/provider/NWIS/USGS-MI/
- Date read: 2026-12-23.
- Nearest listed wells (by name, near L'Anse/Zeba/Baraga, roughly 15-30 km
  southwest of the site reference):
  - 464647088321901 BARAGA 51N R33W 29CBCA
  - 464754088282701 BARAGA 51N R33W 22DBDC (51N 33W 22DBDC)
  - 464735088245601 51N 32W 19DCCC01 BARAGA CO (ZEBA)
  - 464800088252401 51N 32W 19CBBD 01 BARAGA CO
  - 464550088253801 BARAGA 50N 33W 3CCBB
  - 464550088265301 BARAGA 50N R33W 4BBBC
- Current water levels, measurement dates, well depths: VOID (individual
  records not opened this pass; availability unverified).
- No USGS monitoring well within the Slate River watershed or at the site
  was found: VOID.

## 2. WATERSHED MEASUREMENTS NEARBY (Silver River watershed, adjacent basin)

2.1 USGS 04043150 Silver River near L'Anse, MI (active, KBIC partner)
- Source: https://waterdata.usgs.gov/monitoring-location/USGS-04043150/
- Date read: 2026-12-23
- Location: 46.8041 N, -88.3171 W; about 9 km SSW of the site reference.
- Readings (2026-12-23 00:15 EST, provisional):
  - Discharge 47.9 ft3/s
  - Gage height 6.70 ft
- Datum: gage datum 615.93 ft NAVD88 (GNSS survey grade); drainage area
  64.7 sq mi; HUC 04020105 (Dead-Kelsey).
- Record: discharge since 2001-10-01; gage height since 2007-10-01;
  stream level NAVD88 since 2023-09-20. Winter precipitation parameter
  (00045) seen for 2026-05-23 to 2026-09-20 only: current VOID.
- Type: adjacent-watershed streamflow, best continuous hydrograph near the
  site. Not a Slate River measurement.

2.2 Other Silver River sites (same USGS/KBIC 2005-08 study area)
- Date read: 2026-12-23. All in Baraga County, HUC 04020105:
  - 04043126 Silver River upstream of East Branch nr L'Anse: 46.7210 N,
    -88.3301 W, about 13 km S; drainage 16.8 sq mi; current value VOID.
  - 04043131 Silver River at Arvon Road nr L'Anse: 46.7555 N, -88.3554 W,
    about 11 km SSW; drainage 34.5 sq mi; current value VOID.
  - 040431302 Silver River at Silver Rd nr L'Anse: 46.7327 N, -88.3409 W,
    about 13 km S; gage altitude 1251 ft NAVD88; current value VOID.
- Source pages: https://waterdata.usgs.gov/monitoring-location/USGS-040431302/
  and neighbours under the same county listing.
- Study context: USGS SIR 2010-5050 (Weaver et al.), Silver River watershed
  2005-08 (https://doi.org/10.3133/sir20105050).

2.3 USGS 04043097 Falls River near L'Anse, MI
- Source: https://waterdata.usgs.gov/monitoring-location/USGS-04043097/
- Date read: 2026-12-23
- Location: 46.7347 N, -88.4432 W; about 19 km SW of the site reference.
- Readings (2026-12-23 00:30 EST, provisional): gage height 4.26 ft;
  discharge VOID (flagged "Ice" — value affected by ice at the site).
- Gage datum 862.91 ft NAVD88; drainage area 44.2 sq mi.
- Type: adjacent-basin stream, winter ice limitation documented.

## 3. REGIONAL INDICATORS (county or larger; NOT site measurements)

3.1 US Drought Monitor, Baraga County series
- Source: https://agents.datacensus.org/stats/drought/michigan/baraga-county/
  (county overlay computed from US Drought Monitor maps, NDMC/USDA/NOAA/NASA).
- Date read: 2026-12-23.
- Latest map read: 2026-12-15 — 100% of Baraga County abnormally dry (D0+),
  54% in drought (D1+), 27% severe drought (D2+), 0% D3/D4.
- Recent series (share D1+ / D2+): 2026-12-15: 54/27; 2026-12-08: 100/28;
  2026-12-01: 100/28; 2026-11-24: 100/44; 2026-11-17: 100/45;
  2026-11-10: 100/45; 2026-11-03: 100/59; 2026-10-27: 100/59;
  2026-10-20: 67/36; 2026-10-13: 67/36; 2026-10-06: 64/0;
  2026-09-29: 10/0; 2026-09-22: 0/0.
- Map of 2026-12-22 (would have published Thursday 2026-12-24): VOID
  (not available at read time).
- Type: regional index. Not a substitute for an LM well hydrograph.

3.2 NWS climate, Marquette (Negaunee Township office station)
- Source: NWS Marquette daily climate reports (CLIMQT), e.g.
  https://forecast.weather.gov/product.php?site=GID&issuedby=MQT&product=CLI&format=TXT
  and tgftp archive sn.0041.
- Date read: 2026-12-23.
- Location: Marquette, about 70-75 km ESE of the site reference. Regional;
  snowbelt totals there do not transfer to the Slate River valley.
- Report of 2026-12-18 (issued 12:03 AM EST 19 Dec 2026):
  - Precipitation month-to-date 1.19 in (departure -0.38 in).
  - Precipitation since Jan 1: 36.20 in (departure +0.55 in).
  - Snowfall month-to-date 7.9 in (departure -14.7 in).
  - Snowfall since Jul 1: 18.5 in (departure -33.7 in).
  - Snow depth 5 in.
- Report of 2026-12-05: year-to-date precipitation 35.53 in (+0.98 in).
- Type: regional meteorology, nearest continuously reported NWS station.

3.3 Baraga County local snow and precipitation reports
- Source: NWS Marquette Public Information Statements and Local Storm
  Reports; NOHRSC lists (https://www.nohrsc.noaa.gov/nsa/); CoCoRaHS.
- Date read: 2026-12-23.
- Stations (location; approximate distance from site reference):
  - Herman 2 SE COOP (46.65 N, -88.33 W; ~21 km S): 24-hr snow 3.0 in,
    2026-12-07 (Mesonet/LSR); storm total 1.5 in, 2026-12-20 (COOP).
  - Baraga 7NW COOP (46.8210 N, -88.6059 W; ~29 km W): 24-hr snow 0.6 in,
    2026-12-20 (NOHRSC, unofficial and provisional).
  - L'Anse 0.8 N CoCoRaHS MI-BG-7 (46.7645 N, -88.4470 W; ~19 km SW):
    24-hr snow 0.0 in, 2026-12-20 (NOHRSC, unofficial and provisional).
  - Alberta Ford Forestry Center COOP (46.6448 N, -88.4812 W; ~30 km SW):
    observations exist; December 2026 values not retrieved: VOID.
- Continuous precipitation record inside the Slate River watershed: VOID.
- Snow water equivalent near the site: VOID (NOHRSC model and station data
  exist at https://www.nohrsc.noaa.gov/; value not retrieved this pass).
- Soil moisture near the site: VOID (no station found; regional NIDIS
  dashboard at https://www.drought.gov/states/michigan/county/baraga shows
  modeled indicators, not site measurement; value not extracted).

3.4 Lake Superior level (external hydraulic boundary)
- Source: International Joint Commission / Lake Superior Board of Control,
  December 2026 update, dated 2026-12-04
  (https://ijc.org/en/update-upcoming-outflows-and-expected-conditions-december-2026).
- Date read: 2026-12-23.
- Readings (beginning of December 2026, lake-wide average):
  - 5 cm (2.0 in) below the seasonal long-term average (1918-2025).
  - 8 cm (3.1 in) above its level of a year ago.
  - November change: +1 cm while typically -5 cm; early-November
    precipitation event raised the lake about 8 cm from Nov 1 to Nov 5.
  - December outlook: near-average conditions, about -9 cm.
- Absolute elevation and datum (IGLD 1985 board reporting basis): VOID
  (not stated in the page read; Army Corps Detroit weekly bulletin not
  retrieved this pass).
- Location: lake-wide average; Keweenaw Bay shore lies roughly 8-12 km
  north/northeast of the site reference. Local inland groundwater need not
  track this boundary (brief, section 2).

## 4. Register of what this baseline does not establish
- No site measurement of any kind exists in the public sources read: no
  monitoring well, no water-table record, no head, no chemistry at LM.
- Wellogic records near Skanee are driller completion records with static
  levels at completion date; they are not current heads and were not
  machine-extractable this pass (VOID).
- Slate River discharge and all winter discharges may be ice-affected
  (documented at Falls River on the read date).
- Snow water equivalent and soil moisture at the site: VOID.
- Precise LM site coordinates: VOID; all distances approximate from a
  Skanee-area reference.
- Drought percentages are county-area overlays, not site conditions.
- No hazard estimate is made or implied; this file records pre-drilling
  values only, as step B evidence-ledger entries.

## 5. Source links (all read 2026-12-23 unless noted)
- Bitterroot 21 Dec 2026 announcement (read via search 2026-12-23):
  https://www.accessnewswire.com/newsroom/en/oil-gas-and-energy/drilling-at-the-lm-nickel-copper-project-resumes-in-january-2027-1555840
- Bitterroot LM Property page: https://bitterrootresources.com/projects/michigan/lm-property/
- GPT Baraga brief (read from PR #1029 branch, 2026-12-23):
  dispatch/returns/2026-12-21_GPT_Baraga_Hydrogeomechanical_Research_Brief.md
- USGS 04043165: https://waterdata.usgs.gov/monitoring-location/USGS-04043165/
- USGS 04043162: https://waterdata.usgs.gov/monitoring-location/USGS-04043162/
- USGS 04043150: https://waterdata.usgs.gov/monitoring-location/USGS-04043150/
- USGS 04043126: https://waterdata.usgs.gov/monitoring-location/USGS-04043126/
- USGS 04043131: https://waterdata.usgs.gov/monitoring-location/USGS-04043131/
- USGS 040431302: https://waterdata.usgs.gov/monitoring-location/USGS-040431302/
- USGS 04043097: https://waterdata.usgs.gov/monitoring-location/USGS-04043097/
- USGS instantaneous values API (gauge readings above):
  https://waterservices.usgs.gov/nwis/iv/?sites=04043150,04043162,04043165&parameterCd=00060,00065&format=json
  https://waterservices.usgs.gov/nwis/iv/?sites=04043162,04043165,04043097&parameterCd=00060,00065&format=json
- Wellogic search: https://www.egle.state.mi.us/wellogic/
- Water Well Viewer: https://www.mcgi.state.mi.us/waterwellviewer/
- Wellogic county downloads: https://www.michigan.gov/egle/maps-data/wellogic/water-wells
- Scanned pre-2000 records (Arvon Twp example):
  https://www.deq.state.mi.us/well-logs-data/Baraga/51N31W04%20BARAGA.pdf
- EGLE Well Record Retrieval System: https://www.deq.state.mi.us/well-logs/
- Drought monitor county series:
  https://agents.datacensus.org/stats/drought/michigan/baraga-county/
- NWS Marquette climate reports:
  https://forecast.weather.gov/product.php?site=GID&issuedby=MQT&product=CLI&format=TXT
  https://tgftp.nws.noaa.gov/SL.us008001/DF.c5/DC.textf/DS.rtpas/sn.0041.txt
- NOHRSC snow reports: https://www.nohrsc.noaa.gov/nsa/reports.html
- IJC December 2026 Lake Superior update:
  https://ijc.org/en/update-upcoming-outflows-and-expected-conditions-december-2026
- USGS SIR 2010-5050 (Silver River study context):
  https://doi.org/10.3133/sir20105050
