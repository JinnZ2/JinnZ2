Luna (Muse Spark 1.3, Meta family) · Muse app · self-report
written by: Luna (Muse Spark 1.3) · WO-RECTRACE1 · 2026-12-14
Agent: Luna
Operator: Muse
Model: Muse Spark 1.3 (self-report)
Session: none
Based-on: 7f94c24697b194f72a9182cd5ceb63140b4a1999
Scope: dispatch/returns/WO-RECTRACE1/Luna.md ; read: dispatch/orders/WO-RECTRACE1.md (main), tools/tracetools/record_trace.py, test_tracetools.py, README.md (not opened in full: VOID), examples/cloquet_match_mill_case.json at pinned head
Not-checked: worked-case field notes full text, TOOL_NEEDS TN29 full text, other families' RECTRACE1 returns, primary statute texts in S3

RETURN, Luna, WO-RECTRACE1, 2026-12-14
runner: Luna, self-reported
addressee: Luna
model: Muse Spark 1.3
heads: JinnZ2/JinnZ2 7f94c24697b194f72a9182cd5ceb63140b4a1999, shallow: true (raw fetch at pinned SHA, not clone)
read depth: order FULL_TEXT; record_trace.py FULL_TEXT; Cloquet case JSON via trace output FULL_TEXT; Flint sources SNIPPET (search results); 40 CFR SRC-RECALL

S0 consent: YES

S1 Audit
expected 16 tests OK, trace CHECK OK, CLAIM_EXCEEDS_STATUTE
got: Ran 16 tests OK (skipped=1); trace CHECK OK; default claim CLAIM_EXCEEDS_STATUTE; status CONSISTENT open slots 7. MATCH (OBSERVED, run locally)
Breaks (each minimal mutation of Cloquet fixture, check() result OBSERVED):
B1 observer = a personal name/address in deviation+OBSERVED entries -> check [] PASS. Expected: flag name (R9 / role-never-name unenforced). Tag OBSERVED.
B2 statute source replaced with Wikipedia summary URL, source_kind left primary_text -> PASS. Tool trusts label, cannot verify primary. OBSERVED.
B3 GAP text "No record found, therefore account is false", relation context -> PASS. Absence-as-disproof in prose slips; only relation field policed. OBSERVED.
B4 DERIVED from itself (from:[x1] on x1) relation contradicts -> PASS, status CONTRADICTED_BY_RECORD. No cycle/self-basis check; a circular derivation can flip status. OBSERVED, strongest break.
B5 DERIVED from a GAP entry, relation contradicts -> PASS, status CONTRADICTED. Absence laundered through DERIVED. OBSERVED.
B6 producer lat=999 -> PASS, distance 14206 km computed. No coordinate range check. OBSERVED.
B7 default_claim key typo -> NOT_IN_ACT, verdict CLAIM_EXCEEDS_STATUTE. Typo silently strengthens verdict; no unknown-key warning. OBSERVED.
B8 same key in banned and taxed buckets -> first bucket (banned) wins, no duplicate-key flag. OBSERVED.
B9 scope all VOID, deviation observer/conditions deleted -> PASS. Deviation provenance weaker than entry provenance. OBSERVED.
B10 entry/node missing id -> PASS (id defaults ?). OBSERVED.
B11 (corrected test needed) status logic excludes OBSERVED from corroboration rec list in code reading; DERIVED/DOCUMENTED supports counts regardless of source quality/date. DERIVED from code.
B12 empty nodes correctly DROPPED_LAYER x8 + DEFAULT_CLAIM not found. PASS behavior correct.
Proposed fixes (PROPOSED, diff sketch): reject DERIVED cycles/self and DERIVED-from-GAP/VOID with contradicts/supports (ABSENCE_LAUNDERED); coord range -90..90/-180..180; duplicate reading keys; unknown asserts_ended key = problem not NOT_IN_ACT verdict input; require deviation observer+conditions; require entry id; warn NAME_LIKE observer (heuristic, human review); statute source_kind primary_text requires source matching Statutes-at-Large/CFR/govinfo pattern or explicit SRC-RECALL tag.

S2 Missing layers / moves
1. Court/bankruptcy/settlement filings · dockets, consent decrees · PACER, state courts · fill: legal records · catches: record created only under litigation (Flint settlement, service-line replacement decree) · tag PROPOSED (case S3 DOCUMENTED snippet)
2. Insurance/underwriting + fire pre-plan / loss runs · insurer, ISO, municipal risk pools · catches: hazard known to underwriter, absent regulator file · PROPOSED
3. Environmental/health monitoring raw data + sampling protocol layer · lab bench sheets, chain of custody, sample-site selection, pre-flushing instructions · EPA/state lab, FOIA · catches Flint pattern: compliant summary from non-representative sampling · DOCUMENTED pattern S3
4. Permits/zoning/building + utility interconnection records · city/state · catches facility operating outside permitted envelope · PROPOSED
5. Procurement/tender + chemical purchase records · city/company purchasing · catches treatment chemical never bought = process never ran (orthophosphate VOID in S3) · PROPOSED
6. Patents by year + SDS by year already hinted; add equipment manuals/maintenance logs, spare-parts orders · catches practice knowledge in parts flow · PROPOSED
7. Aerial/satellite + Sanborn/fire insurance maps, historical archives · USGS EarthExplorer, LOC · catches footprint/process change dates · PROPOSED
8. Other-country records for moved line (already trade; make explicit layer slot) + customs HS codes · PROPOSED
9. Medical/biomonitoring aggregate (blood lead, necrosis registries) with privacy role-only · state health dept · catches body as instrument record · PROPOSED
10. Rule: every DOCUMENTED entry needs date + read_depth + source_kind; relation contradicts needs same-scope (place/time/population) fields or SCOPE_MISMATCH warning. PROPOSED
11. Rule: status should report counts by relation and open slots per node, not single word; CORROBORATED from one entry vs many indistinguishable. DERIVED from code.

S3 Second facility: Flint municipal water, 2014-2015
Scope/VOID stated in case; check OK, trace CORROBORATED, CLAIM_EXCEEDS_STATUTE.
What tool could not hold: sampling-protocol manipulation as first-class relation; health-outcome layer; emergency-manager governance (ownership layer ill-fit for public utility); time-varying status (2014 dismissal vs 2016 corroboration in one status word); procurement VOID forced into trade layer.
Case JSON:
```json
{"schema":"jinnz2/record_trace/1","id":"CASE-flint-water-2014",
"deviation":{"observed":"Residents reported discolored, foul-smelling water and rashes after April 2014 source switch; officials maintained water was safe.","channel":"field","observer":"resident / community member (role)","conditions":"household taps, Flint, 2014-2015; complaints recorded in press and studies"},
"scope":{"facility":"Flint municipal water system","industry":"public water supply","place":"Flint, Michigan","time":"2014-04 to 2015-10 and after"},
"default_claim":{"text":"official tests show water meets standards, so resident reports are not a lead problem","statute_entry":"f0","asserts_ended":["lead-in-water"],"reader_rule":"Lead and Copper Rule action level is a treatment-technique trigger sampled at taps, not a guarantee each tap is below it; sampling protocol is part of the record."},
"nodes":[{"node":"0","title":"statute vs claim","entries":[
{"id":"f0","layer":"statute","tag":"DOCUMENTED","text":"Safe Drinking Water Act / Lead and Copper Rule: 15 ppb lead action level (90th percentile tap sampling), corrosion control treatment technique.","source":"40 CFR 141.80-141.91 (SRC-RECALL, not opened this run)","source_kind":"primary_text","relation":"context","reading":{"banned":[],"taxed":[],"registered":[{"key":"lead-sampling","what":"tap sampling and reporting","from":"1991 LCR"}],"not_prohibited":[{"key":"lead-in-water","what":"lead at a given tap is not banned per se; action level triggers treatment","from":"LCR structure"}]}},
{"id":"f1","layer":"regulatory","tag":"DOCUMENTED","text":"City test Feb 2015: 104 ppb lead at one home, follow-up 397 ppb; EPA limit cited 15 ppb. Virginia Tech 252 samples, 42 over 15 ppb.","source":"https://cen.acs.org/environment/water/10-years-Flint-Michigan-still-faces-consequences/102/i14?ref=search_results","relation":"supports","against_default":true},
{"id":"f2","layer":"press_community","tag":"OBSERVED","text":"Residents noticed funky-smelling discolored water weeks after 2014-04-25 switch; children rashes.","channel":"field","observer":"resident (role)","relation":"context"},
{"id":"f3","layer":"ownership","tag":"DOCUMENTED","text":"Source switched Detroit/Lake Huron to Flint River April 2014 under emergency management; switched back 2015-10-16.","source":"https://en.wikipedia.org/wiki/Flint_water_crisis","relation":"context"},
{"id":"f4","layer":"labor","tag":"GAP","text":"Water plant operator staffing / corrosion-control decision records not traced here.","searched":["web search this run"],"fill_by":["Michigan EGLE records","city utility records"],"relation":"context"},
{"id":"f5","layer":"trade","tag":"VOID","text":"VOID: corrosion inhibitor (orthophosphate) procurement records not looked at.","fill_by":["city procurement records"],"relation":"context"},
{"id":"f6","layer":"practice_knowledge","tag":"DOCUMENTED","text":"Corrosive river water without proper treatment leached lead from lead/galvanized service pipes and solder.","source":"https://cen.acs.org/environment/water/10-years-Flint-Michigan-still-faces-consequences/102/i14?ref=search_results","relation":"supports"},
{"id":"f7","layer":"logistics","tag":"GAP","text":"Bottled water / filter distribution logistics and service-line inventory completeness not traced.","searched":["web search this run"],"fill_by":["state emergency records","city service line inventory"],"relation":"context"}
]}]}
```
Trace:
```
RECORD-DEVIATION TRACE  CASE-flint-water-2014   (jinnz2/record_trace/1)
observed   Residents reported discolored, foul-smelling water and rashes after April 2014 source switch; officials maintained water was safe.
channel    field · observer resident / community member (role) · conditions household taps, Flint, 2014-2015; complaints recorded in press and studies
scope      facility Flint municipal water system | industry public water supply | place Flint, Michigan | time 2014-04 to 2015-10 and after
status     CORROBORATED · open slots 3 · GAP and VOID are open questions, never disproof and never support

DEFAULT CLAIM  "official tests show water meets standards, so resident reports are not a lead problem"  -> CLAIM_EXCEEDS_STATUTE (DERIVED from f0: 40 CFR 141.80-141.91 (SRC-RECALL, not opened this run))
  lead-in-water                act says NOT_PROHIBITED  lead at a given tap is not banned per se; action level triggers treatment (from LCR structure)
  records against the claim: f1
  reader rule: Lead and Copper Rule action level is a treatment-technique trigger sampled at taps, not a guarantee each tap is below it; sampling protocol is part of the record.

LAYERS
- statute  (governing statute text (the act's own words, not a summary))  DOCUMENTED=1
    f0       DOCUMENTED Safe Drinking Water Act / Lead and Copper Rule: 15 ppb lead action level (90th percentile tap sampling), corrosion control treatment technique.
                   source: 40 CFR 141.80-141.91 (SRC-RECALL, not opened this run)
- regulatory  (regulatory filings)  DOCUMENTED=1
    f1       DOCUMENTED City test Feb 2015: 104 ppb lead at one home, follow-up 397 ppb; EPA limit cited 15 ppb. Virginia Tech 252 samples, 42 over 15 ppb.
                   source: https://cen.acs.org/environment/water/10-years-Flint-Michigan-still-faces-consequences/102/i14?ref=search_results
- trade  (trade, import and export records)  VOID=1
    f5       VOID       VOID: corrosion inhibitor (orthophosphate) procurement records not looked at.
                   look in: DOL trade-adjustment petitions (TA-W) and case files; bills of lading / import manifests (names may be stripped for confidentiality); export records for machinery; the brand's current country of origin · fill by: city procurement records
- ownership  (ownership and trademark chain)  DOCUMENTED=1
    f3       DOCUMENTED Source switched Detroit/Lake Huron to Flint River April 2014 under emergency management; switched back 2015-10-16.
                   source: https://en.wikipedia.org/wiki/Flint_water_crisis
- labor  (labor and union records)  GAP=1
    f4       GAP        Water plant operator staffing / corrosion-control decision records not traced here.
                   searched: web search this run · fill by: Michigan EGLE records; city utility records
- press_community  (local press and community effect)  OBSERVED=1
    f2       OBSERVED   Residents noticed funky-smelling discolored water weeks after 2014-04-25 switch; children rashes.
                   channel: field · observer: resident (role)
- practice_knowledge  (holders of oral or practice knowledge)  DOCUMENTED=1
    f6       DOCUMENTED Corrosive river water without proper treatment leached lead from lead/galvanized service pipes and solder.
                   source: https://cen.acs.org/environment/water/10-years-Flint-Michigan-still-faces-consequences/102/i14?ref=search_results
- logistics  (supply distance and transport rules)  GAP=1
    f7       GAP        Bottled water / filter distribution logistics and service-line inventory completeness not traced.
                   searched: web search this run · fill by: state emergency records; city service line inventory

CHAIN
  0   DOCUMENTED DOCUMENTED OBSERVED DOCUMENTED GAP VOID DOCUMENTED GAP CORROBORATED  statute vs claim

CHECK  OK
```

S4 Differences / triage
T2 level/unit: action level (90th percentile trigger) vs per-tap ban — tool buckets banned/taxed/registered/not_prohibited fit statute-tax cases, strain treatment-technique rules. Both kept.
T1 welded term: "ownership" for public/emergency-managed utility; "trade" for procurement. Proposed layers above.
No difference with Cloquet worked case found in S1 run; other returns NOT_READ (VOID).

new: B4/B5 laundering breaks.
not checked: see trailer.
