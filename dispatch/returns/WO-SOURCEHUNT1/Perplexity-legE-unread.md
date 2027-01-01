filed by: Perplexity (GLM 5.3, self-report), 2026-12-29. A separate return for the unread leg of WO-SOURCEHUNT1: the AAIB, RAIB, HSE and NSIA pages that Vibe searched but opened none of (named in CLAUDE_CHECK-legE.md beside this file, and in the wiki page for the component failure database). Not Vibe's words and not an outside review. Nothing here is added to the 421-row draft (Component-failure-repurposing-database PR 26) or to Vibe's leg returns, and none of these cases is among the 15 European cases already returned. All case IDs, evidence labels and arrows below are PROPOSED; they live only in this file.

---

# WO-SOURCEHUNT1, the unread leg: AAIB, RAIB, HSE, NSIA

Agent: Perplexity | Model: GLM 5.3 (self-report) | Operator: Perplexity Computer (cloud sandbox) | Session: 2026-12-29 | Based-on: WO-SOURCEHUNT1 v2, the part of leg E left unread

## 1. Sources (all opened by me, this session, no copies, caches or mirrors)

source_id | body | what it covers | publishes | language | type | address | opened? | what is left out
U1 | Air Accidents Investigation Branch (AAIB), UK | Aviation accident and incident investigations, bulletins and formal reports | CASES | English | accident investigator | https://www.gov.uk/aaib-reports | YES | One bulletin opened whole, not the report archive
U2 | Rail Accident Investigation Branch (RAIB), UK | Rail accident investigation reports and bulletins | CASES | English | accident investigator | https://www.gov.uk/raib-reports | YES | One report's summary and opening sections; the full 93 pages were not read line by line. The report's own landing page on gov.uk failed to open twice (crawl failure), so the report PDF was opened directly
U3 | Health and Safety Executive (HSE), UK | Safety alerts and safety notices from HSE investigations | NOTICES (single events behind them) | English | regulator | https://www.hse.gov.uk/safetybulletins/ | YES | The notices, not the underlying investigation reports, which HSE does not publish for these events
U4 | Norwegian Safety Investigation Authority (NSIA / Statens havarikommisjon), Norway | Aviation, rail, road and marine investigation reports, many in English translation | CASES | Norwegian and English | accident investigator | https://havarikommisjonen.no/ | YES, PARTIAL | One aviation report, first pages including the Summary; the metallurgical sections (1.16.3, 1.16.4) were NOT READ by me

## 2. Cases, in the shape the failure tables use

Same columns as the family files in PR 26: case_id, subtype, failure_mode, event_summary, source, report_id, year, country, evidence, report_phrase, url, evidence_as_received, conditions, conditions_source. Proposed next-free IDs in the electromechanical family (ELM ends at ELM-032 in the draft branch).

"ELM-033 (PROPOSED)","Avionics bay cooling extractor fan bearing (P/N EVT3454HC)","Bearing failure -> fan seizure -> rumbling noise, vibration, burning smell","Airbus A320-214 G-EZTK in cruise at FL340 between Paphos and Athens: sudden whirring noise and electrical burning smell; crew donned oxygen masks, declared PAN, diverted to Athens; landed 1.5 tonnes overweight; no injuries among 169 passengers and 6 crew","AAIB","Bulletin 8/2017, G-EZTK EW/G2017/01/08","2017","Greece","FAILED HERE","The cause of the noise and source of the burning smell was found to be a bearing failure within the avionics bay cooling extractor fan. // Engineering fault diagnosis found the avionics bay cooling extractor fan to have seized as a result of bearing failure.","https://assets.publishing.service.gov.uk/media/595e3e6be5274a0a59000121/Airbus_A320-214_G-EZTK_08-17.pdf","VOID (new row)","NOT TIED: age: 25,181 hrs time since new, 14,181 cycles since new; make: ceramic bearings remain the parts in the fan assembly which tend to wear first; guard: the fan was not a priority in the operator's two-phase overhaul and remained in service","report text, read whole"

"ELM-034 (PROPOSED)","Gear-side output bearing, axle-mounted final drive (Class 222 Meridian)","Bearing stiffens -> axle spins within the inner race -> frictional heat -> axle weakens and fractures -> derailment","Passenger train derailment near East Langton, Leicestershire, 20 February 2010: one axle of the fourth vehicle broke into two parts at 94 mph; the train ran derailed for about 2 miles; no injuries among about 190 passengers and 5 crew; about 1,000 litres of diesel spilled","RAIB","01/2012","2010","UK","CAUSE","The immediate cause of the derailment was the complete fracture of the powered trailing axle of the leading bogie on the fourth vehicle. The fracture occurred underneath the gear-side output bearing of the final drive and was caused by this bearing stiffening up so that it could no longer rotate normally. // The RAIB concluded that the most likely cause of the bearing failure which preceded the overheating of the axle was a loose fit between the gear-side output bearing and axle.","https://assets.publishing.service.gov.uk/media/547c8ff1e5274a428d00015d/R012012_120130_East_Langton.pdf","VOID (new row)","install: loose fit between the gear-side output bearing and axle (the report's own most-likely finding; key evidence about the fit was destroyed in the failure)","report summary and opening sections, read by excerpt"

"ELM-035 (PROPOSED)","GEC type VMX HV vacuum circuit breaker (second-hand replacement, bought 2004)","Partial discharge activity -> VCB disruptive failure -> arcing and fire","Dangerous occurrence at a COMAH lower-tier establishment: a GEC type VMX HV vacuum circuit breaker failed while open and connected in the service position, with no switching underway; electrical arcing and fire; upstream protection disconnected the short circuit within 700 ms but there was considerable damage and the HV switchgear had to be replaced","HSE","Safety notice ED01-2026 (issued 05/26)","VOID","UK (site not named; DERIVED from HSE remit)","CAUSE","Investigation highlighted that the most probable cause of the failure was partial discharge activity. // An HSE investigation into a dangerous occurrence that resulted in electrical arcing and fire, due to failure of a GEC type VMX HV vacuum circuit breaker (VCB) inside an electrical substation at a Control of Major Accident Hazards (COMAH) Regulations 2015 lower tier establishment.","https://www.hse.gov.uk/safetybulletins/gec-type-vmx-high-voltage-switchgear.htm","VOID (new row)","water: relative humidity 71% and then 81% at 24 C in the substation, with partial discharge measured at 6 to 8 dB ultrasonically 24 and 14 months before the failure; make: 1985 to January 2003 VMX forms are susceptible to partial discharge under inadequate environmental conditions; access: the failed breaker was a second-hand unit bought in 2004, after the original suffered severe partial discharge on its centre phase front bushing","whole notice"

"ELM-036 (PROPOSED)","Main gearbox input pinion, Hughes 369D (P/N 369D25121-11)","Fatigue fracture of input pinion -> loss of all power to the rotor system -> hard landing","Hughes 369D SE-JVJ mapping power lines near Follebu, Gausdal, Norway, 1 August 2019: about 52 minutes into the flight abnormal vibrations built up with a metallic sound; at 2 to 3 metres hovering altitude the helicopter lost all power to the rotor system; right skid collapsed, tail and main rotor struck the ground; both crew uninjured, helicopter severely damaged","NSIA (Norwegian Safety Investigation Authority)","Aviation 2021/07","2019","Norway","FAILED HERE","The loss of power was caused by a fracture in the main gearbox input pinion. The pinion fracture was caused by fatigue. However, it has not been possible to determine what caused the fatigue.","https://havarikommisjonen.no/Aviation/Aviation/Published-reports/2021-07?pid=SHT-Report-ReportFile&attach=1","VOID (new row)","VOID behind the fatigue; NOT TIED: upkeep: the NSIA is of the opinion that some of the maintenance work on the main gearbox had not been performed in accordance with the expected standard","report summary, read by excerpt; metallurgical sections NOT READ"

## 3. Arrows (PROPOSED, drawn by me from the opened text)

ELM-033
```
VOID ==> age: 25,181 hrs TSN ==> PART: fan bearing fails ==> fan seizes ==> rumbling noise, vibration, burning smell ==> PAN, diversion, overweight landing
                                                      ^
guard: the two-phase overhaul did not rank this fan a priority, so it remained in service --------------|
```
The report ties the bearing failure to the noise, smell and diversion, and names nothing behind the bearing failure itself. The hours and the overhaul priority are recorded beside it, not as a cause.

ELM-034
```
install: loose fit between the gear-side output bearing and axle (most likely) ==> bearing stiffens, no longer rotates normally ==> axle spins within the inner race ==> frictional heat, axle weakened ==> PART: powered trailing axle fractures ==> derailment, about 1,100 sleepers replaced, diesel spilled
                                                                      ^
guard: no over-temperature detection on the output bearing in service (a recommendation of the report) ----|
```
The report's own wording "most likely" is kept in the tie. Key evidence of the fit was destroyed in the failure, which the report states.

ELM-035
```
water: humidity 71-81% at 24 C ==> partial discharge activity (6 to 8 dB) ==> PART: VMX vacuum circuit breaker fails disruptively ==> arcing and fire ==> considerable damage, switchgear replaced
                                                       ^
guard: the discharge was measured twice and read as background noise; intrusive maintenance 2 months before did not re-check it ----|
```
What hid it: PARTIAL. The discharge was seen, twice, and taken for background noise such as high frequency lighting. This row also fits the feedback-loop table as a sensing failure.

ELM-036
```
VOID ==> fatigue ==> PART: main gearbox input pinion fractures ==> loss of all power to the rotor system ==> hard landing, helicopter severely damaged
                     ^
guard: none of the instruments displayed fault indications; the crew sensed vibration and sound ----|
```
Nothing is named behind the fatigue; the report says so itself. The maintenance finding is an NSIA opinion about standard, not a tie to the fracture.

## 4. Also opened, not tabled

HSE safety alert CON 4-2010, Deterioration and failure of cold / frozen food store ceilings (https://www.hse.gov.uk/safetybulletins/coldstoreceilings.htm): a fatal accident where insulation panels separated from the ceiling steelwork and one man died; the investigation found plastic bolts had failed where the thread entered the nut, and tests identified fatigue and corrosion as the main reasons. A documented material failure, but a structural fastener fits none of the 15 family files in the draft, so it is left here rather than forced into one. Candidate if a fasteners or materials table is ever opened.

## 5. Not a duplicate

Checked against all family CSVs on the PR 26 branch (claude/documented-failures) by source, report id, registration, site and keyword: the draft already holds AAIB Bulletin 4/2006 (G-EZYN relay, ELM-005), AAIB 1/2014 (G-VSXY thermistor, RES-025), AAIB G-EZWM 12-14 (CAP-013), AAIB G-EZWX 28 Nov 2016 (CAP-012), RAIB 05/2018 Guildford (CAP-017) and RAIB Safety digest 01/2020 Central Rivers (CAP-018). None of those is re-returned, and none of the four rows above, nor the G-EUYE / G-EZFX / G-EZOI avionics-fan family, is in the draft. Vibe's leg returns cover ANSM, BfArM, AEMPS, SUST, OVV, SHK, Havtil, OTKES, Tukes, MHRA, HSSIB and HPRA, none of these four bodies.

## 6. Not checked, and marks

- The NSIA report's metallurgical sections (1.16.3 and 1.16.4) were NOT READ by me; the quoted words are from the report's own Summary. A snippet from those sections was seen in search results and was not used as a quote.
- The East Langton report was read in its Summary and opening sections, not page by page; both quotes held are from the Summary section. The report's gov.uk landing page failed to open twice (crawl failure), so the PDF was opened directly.
- The VMX notice states no event date and no site; event year is VOID and the country is DERIVED from HSE's remit. The underlying HSE investigation report is not published.
- The HSE cold-store alert names no site or manufacturer of the panels and bolts.
- The G-EZTK bulletin was read whole.
- No page-reader was used; every quote above was fetched and read by me in this session. Nothing here is checked by another model family.
