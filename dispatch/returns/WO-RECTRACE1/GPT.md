GPT-6.2 (OpenAI family; self-report), ChatGPT app

written by: GPT (GPT-6.2) · WO-RECTRACE1 · 2026-12-14 · CC0

Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (OpenAI family; self-report)
Session: none
Based-on: 398edebd2c696764ce37cb5e9bb666f0302e4037
Scope: dispatch/returns/WO-RECTRACE1/GPT.md ; read: dispatch/orders/WO-RECTRACE1.md, dispatch/BUS_LOG.md, dispatch/DISAGREEMENT_TRIAGE.md, tools/tracetools/record_trace.py, test_tracetools.py, README.md, examples/cloquet_match_mill_case.json, projects/field-notes/cloquet-match-mill-worked-case.md, dispatch/TOOL_NEEDS.md TN29 at 7f94c24697b194f72a9182cd5ceb63140b4a1999; case sources listed inline; PR #751 BUS_LOG patch, #752 file names only
Not-checked: primary Cloquet sources individually, PR #752 revised implementation, real Jackson household log, field validation, full-clone preflight.

## S0
consent: YES
addressee: GPT
runner: GPT-6.2 (self-report)
relay: direct GitHub connector
authenticated: UNKNOWN as model identity
OBSERVED: Link-fetch route to pinned 7f94c24697b194f72a9182cd5ceb63140b4a1999, verified Git blob bytes and executed locally. Not cloned. Prior bus scan exposed Luna's result SUMMARY in PR #751 log (16 tests, self-derivation and cycle finding; Flint chosen); no Luna full return or #752 code read. Probes below own executions, not clean blind independent discovery of overlapping problems.

## S1
OBSERVED: fetched record_trace.py blob 898b85439551b252703d0edf8913ff4737453376, test_tracetools.py 8932dcd1a340ec37ec45e272e62288460ef6345a, fixture 245d4e75547023e64df1e645982d35a362a1a6fb; git hash-object agrees. README and TN29/field notes fetched pinned.
OBSERVED: `cd tools/tracetools; python3 -m unittest test_tracetools` ran 16 tests in 0.157s, OK, MATCH. `python3 record_trace.py trace examples/cloquet_match_mill_case.json` exit 0, status CONSISTENT, 7 open slots, default CLAIM_EXCEEDS_STATUTE, CHECK OK, MATCH. These are software outputs not validation of historical claims.

OBSERVED minimal synthetic modifications (start with new_case for "Synthetic field report", field channel, role, test scope, default eight VOID layers; all fabricated test cases, no private name):
```
P1-self-derived [] CONTRADICTED_BY_RECORD (read both; the record does not override the instrument by rank alone) -
P2-void-derived [] CONTRADICTED_BY_RECORD (read both; the record does not override the instrument by rank alone) -
P3-account-derived-support [] CORROBORATED -
P4-whitespace-source [] NOT_CONTRADICTED -
P5-synthetic-person-token [] NOT_CONTRADICTED -
P6-missing-id [] NOT_CONTRADICTED -
P7-observation-contradicts [] CONTRADICTED_BY_RECORD (read both; the record does not override the instrument by rank alone) -
P8-conflicting-statute-buckets [] NOT_CONTRADICTED CLAIM_MATCHES_STATUTE
P9-default-void-regulatory [] NOT_CONTRADICTED CLAIM_EXCEEDS_STATUTE
P10-nan-coord EXCEPTION ValueError cannot convert float NaN to integer
P11-invalid-coord [] NOT_CONTRADICTED -
P12-unknown-site ['LOGISTICS site has no lat/lon (write VOID only if unknown)'] NOT_CONTRADICTED -
P13-dropped-layer ['DROPPED_LAYER statute: hold at least a VOID slot'] NOT_CONTRADICTED -
P14-absence-contradicts ['ABSENCE_AS_DISPROOF statute.1: a VOID slot cannot contradicts the account; absence is open'] NOT_CONTRADICTED -
P15-statute-summary ["STATUTE_SUMMARY statute.1: read the act's own text (source_kind primary_text)"] NOT_CONTRADICTED -
P16-cycle [] CONTRADICTED_BY_RECORD (read both; the record does not override the instrument by rank alone) -
P17-mixed [] CONTRADICTED_BY_RECORD (read both; the record does not override the instrument by rank alone) -
```
Expected and interpretation (every result above OBSERVED):
P1: add derived d pointing to itself, contradicts; should reject self basis or prevent status flip; accepts.
P2: derived d points only at statute.1 VOID, contradicts; should reject absence-as-disproof transitively; accepts.
P3: derived d from obs.1, supports; should not elevate same-lineage observation to independent corroboration; accepts/status CORROBORATED.
P4: documented source three spaces; should reject blank; passes. _blank handles empty but not whitespace-only.
P5: observer token "Test Person" purely synthetic; no automatic distinction between role and names; passes. Human names cannot be recognized reliably by string shape, so structured role field separate from raw/protected source and explicit privacy review needed rather than guessing identity.
P6: remove obs.1 id; should reject missing ID even without references; passes.
P7: same field observation relation contradicts; README says only DOCUMENTED/DERIVED move status; should differentiate contrasting account from record or prohibit self-contradiction; output says CONTRADICTED_BY_RECORD. T1 record vs instrument.
P8: same statute key simultaneously in banned and not_prohibited, default asserts ends; should retain conflict/refuse verdict, instead first bucket wins CLAIM_MATCHES_STATUTE. T1 key and T2 scope/time; not necessarily contradiction in law unless same scope/time, tool has neither.
P9: default claim points at regulatory VOID entry, not statute; should NOT_EVALUABLE, instead CLAIM_EXCEEDS_STATUTE. Missing authority silently becomes conclusion; violates evidence rule.
P10: site latitude NaN, longitude 0, documented producer at 0,0; check passes before trace raises ValueError (round NaN), should reject non-finite. P11: site latitude 100, longitude 200, producer valid; check and trace accept impossible geographic input, should reject.
P12: site coordinates both VOID, no producers; unknown location should retain slot, not reject solely for lack of coordinates. Current check flags LOGISTICS despite instruction to use VOID; trace otherwise valid. Distinguish explicitly UNKNOWN from malformed.
P13–P15: remove statue entry, mark VOID contradicts, pass a documented statute source_kind summary; each correctly rejected; tests hold.
P16: two derived entries mutually refer; should reject cyclic basis; passes and flips status. Overlaps known summary finding, not independent discovery.
P17: two documented statements relation supports and contradicts; both may be genuine differing records; check accepts, trace collapses to contradiction by precedence. Should print MIXED/OPEN and preserve exact scoped propositions/relations; not choose by first or rank.

DERIVED: check OK is schema acceptance only, not source authenticity; in particular it does not verify source locator, primary statute text, date, claim-scope alignment or independence. It also reports status before final problems, so invalid second-case output must not be relied upon as evidence grade.
PROPOSED patch sketch (code inline; not run or applied, deliberately not a full patch):
```python
import math

def blank(v):
    if isinstance(v, str):
        return not v.strip() or v.strip().upper() in {"VOID", "UNKNOWN", "MISSING", "BLOCKED"}
    return v is None or isinstance(v, (dict, list)) and not v

def coordinate_state(lat, lon):
    if lat in ("VOID", "UNKNOWN") and lon in ("VOID", "UNKNOWN"):
        return "UNKNOWN"
    try:
        a, b = float(lat), float(lon)
    except (TypeError, ValueError, OverflowError):
        return "INVALID"
    return "VALID" if (math.isfinite(a) and math.isfinite(b) and -90 <= a <= 90 and -180 <= b <= 180) else "INVALID"

def basis_leaves(eid, index, active=frozenset()):
    if eid in active:
        raise ValueError("BASIS_CYCLE")
    e = index[eid]
    if e["tag"] != "DERIVED":
        return {eid}
    refs = e.get("from")
    if not isinstance(refs, list) or not refs:
        raise ValueError("NO_BASIS")
    leaves = set()
    for x in refs:
        if x not in index:
            raise ValueError("BASIS_NOT_FOUND")
        leaves |= basis_leaves(x, index, active | {eid})
    return leaves
```
PROPOSED integration: require nonblank stable unique entry/node IDs, strict field types (parse limits, duplicate key detection, reject NaN); run check before trace; use basis_leaves on each derived claim; derived relations must not use GAP/VOID as evidentiary leaves, and output actual lineage, not independent-count by tag. Need target_claim_id + scope/event/time/units + read_depth + source_kind + independent_lineage key, and a relation validity review. For default claim require documented primary statute entry with applicable text, scope and effective date, no conflicting classifications; absent key is UNKNOWN until full-text coverage established rather than NOT_IN_ACT by default. Add clause verbs (e.g. authorizes, requires, exempts, conditions, defines, repeals) without forcing ban/tax schema. Do not auto-redact role based on invented name classifier; keep identifier and display provenance distinct with privacy check. Render status MIXED for overlapping supported and contradicted scoped propositions; unvalidated case status NOT_EVALUABLE. Distances geodesic only, approximate source dates and endpoints, unknown coordinate slot retained; distinguish actual route length/site/operating years from straight-line distance; keep invalid coords as check error.

## S2
PROPOSED layers / record / locator / filler / caught deviation (case evidence source depth specified). Existing eight layers remain; additions can nest as typed sublayers or separate extension fields rather than breaking records.
1. Service telemetry / pressure and flow traces, water-quality sample and location, threshold and units / utility SCADA instruments, state and EPA lab logs / utility, licensed lab and affected household / service-at-tap versus network restoration. OBSERVED: MSEMA Oct 5 2022 brief p1 (SECTION) documents pressure/discoloration reports despite earlier restoration; https://www.msema.org/wp-content/uploads/Incident-Command-Brief-10.05.22.pdf.
2. Operations/maintenance asset and work-order chronology / inspection, pressure losses, spares and restoration tickets with completion criteria / municipal asset systems, court complaint exhibits / utility operators, independent auditor / transient failures, part procurement and administrative closure confused with physical restoration. OBSERVED: federal complaint paragraphs 78–83 (SECTION, allegations not findings), https://www.epa.gov/system/files/documents/2022-11/U.S.%20v%20City%20of%20Jackson%20MS%20Complaint%20w%20Attachments_Filed.pdf .
3. Fiscal and capacity ledger / grant, loan, planned vs delivered repair and staff-hours / local budget and state revolving loan records, EPA OIG / authority and workforce/capacity auditor / funds appropriated not capacity delivered. OBSERVED audit summary (SECTION) https://www.epa.gov/office-inspector-general/report-lack-state-financial-support-and-local-capacity-prolonged-jackson .
4. Authority/administrative event layer / statute authorization, emergency declaration, complaints, orders, clearance action and effective timestamps / govinfo, court dockets, public health releases / law-library or agency records office / authorized, proposed, ordered, implemented, cleared are different event types. OBSERVED statute 42 USC 300i(a) https://www.govinfo.gov/content/pkg/USCODE-2024-title42/html/USCODE-2024-title42-chap6A-subchapXII-partD-sec300i.htm (FULL_TEXT page, current codification only) and MSEMA incident brief p1 (SECTION) cited above. Exact 2022 legal text and actual clearance order not retrieved.
5. Physical access/receipt and fallback distribution / household service tickets and water distribution/delivery service observations / city and community organizations, public reporting, protected location linkage / field observers, utility dispatch / provider output not service received; alternate source does not mean restored. OBSERVED AP Sept 16 2022 article section https://www.news4jax.com/news/politics/2022/09/16/racism-seen-as-root-of-water-crisis-in-mississippi-capital/ describes deliveries and continuing tap concerns, carried sources not a pump sensor.
6. Source lineage/translation layer / first-hand receipt, transcription, summary, version, independent instrument, uncertainty and read depth / reporter's raw/signed records with consent, instrument metadata, archive snapshots / source custodian and affected instrument / duplicated reporting and derivative claims counted as independent confirmation. OBSERVED contrast: public Sept 5 reporting and MSEMA October brief, not matched household sample; separate pressure, potability, continuity before checking any conflict. See sources in case. PROPOSED no automatic authentication or reporter-to-observer conversion.

## S3 — second facility
OBSERVED: Jackson Mississippi water-system service episode, different facility from pinned Cloquet. Source documentation listed in JSON, not runner's own field observations. Carried observed account is not chemical/microbial measurement; source provenance and privacy redaction explicit. Existing schema lacks an OBSERVED source/observer-route mandatory field; I added optional fields only.
OBSERVED: actual input with statutory authorization recorded as authorization (not falsely put into prohibition categories):
```json
{
 "schema": "jinnz2/record_trace/1",
 "id": "CASE-jackson-water-service",
 "deviation": {
  "observed": "Residents reported tap water discolored and with sewage-like odor after public declarations of restored water service; report is carried by AP, not runner's direct measurement.",
  "channel": "field",
  "observer": "resident water-system customers (carried by AP)",
  "conditions": "September 2022 following regional system outage; specific tap, time and laboratory result not held"
 },
 "scope": {
  "facility": "O.B. Curtis and J.H. Fewell surface water plants and distribution system",
  "industry": "municipal drinking water service",
  "place": "Jackson, Mississippi, USA",
  "time": "September–October 2022 (later audit for context)"
 },
 "nodes": [
  {
   "node": "obs",
   "title": "Field account and scope of public announcement",
   "entries": [
    {
     "id": "o1",
     "layer": "practice_knowledge",
     "tag": "OBSERVED",
     "text": "Residents described water discoloration and sewage-like odor; this is a conveyed field account, not contamination assay.",
     "channel": "field",
     "observer": "resident customers",
     "conditions": "Individual timestamps and sample locations VOID",
     "relation": "context",
     "source": "AP 2022-09-16, https://www.news4jax.com/news/politics/2022/09/16/racism-seen-as-root-of-water-crisis-in-mississippi-capital/",
     "source_depth": "SECTION",
     "route": "AP report, carried by GPT"
    },
    {
     "id": "p1",
     "layer": "press_community",
     "tag": "DOCUMENTED",
     "text": "September 5 reporting said water pressure had returned generally and the state boil-water notice remained; headline of universal restoration is not a tap-quality certification.",
     "source": "https://mississippitoday.org/2022/09/05/jackson-water-restored-one-week-later/ ; September 5 report of official statements; SECTION, secondary",
     "relation": "context"
    },
    {
     "id": "r1",
     "layer": "regulatory",
     "tag": "DOCUMENTED",
     "text": "October 5 incident command brief records reports of discoloration and pressure issues and says the city was assessing them; records two sampling rounds and ending of notice on its stated date. Date of notice lifting differs from some reports; original lift action not retrieved.",
     "source": "https://www.msema.org/wp-content/uploads/Incident-Command-Brief-10.05.22.pdf p1, SECTION, primary agency brief",
     "relation": "supports"
    },
    {
     "id": "q1",
     "layer": "regulatory",
     "tag": "GAP",
     "text": "Exact household time and location, paired pressure, sample chemistry or microbial results and ticket disposition not located in read state/press records.",
     "searched": [
      "MSEMA Oct 5 incident brief p1",
      "AP Sept 16 article section",
      "Mississippi Today Sept 5 article"
     ],
     "fill_by": [
      "utility work-order and pressure time series",
      "resident-approved location/lab linkage",
      "health agency sample and clearance logs"
     ],
     "relation": "context"
    }
   ]
  },
  {
   "node": "law",
   "title": "Enabling statutory authority, not prohibition taxonomy",
   "entries": [
    {
     "id": "s1",
     "layer": "statute",
     "tag": "DOCUMENTED",
     "text": "42 USC 300i(a) permits EPA protective action when qualifying endangerment and state/local inaction conditions apply; not a ban/tax/registration provision.",
     "source": "https://www.govinfo.gov/content/pkg/USCODE-2024-title42/html/USCODE-2024-title42-chap6A-subchapXII-partD-sec300i.htm ; FULL_TEXT statute page, relevant subsection (2024 codification, historical version at event not checked)",
     "source_kind": "primary_text",
     "reading": {
      "authorizes": [
       {
        "key": "protective-action",
        "what": "conditional EPA action",
        "from": "42 USC 300i(a)"
       }
      ]
     },
     "relation": "context"
    }
   ]
  },
  {
   "node": "system",
   "title": "Plant, workforce and response capacity",
   "entries": [
    {
     "id": "l1",
     "layer": "labor",
     "tag": "DOCUMENTED",
     "text": "MSEMA brief records shortage of credentialed operators and maintenance staff at the two treatment plants.",
     "source": "https://www.msema.org/wp-content/uploads/Incident-Command-Brief-10.05.22.pdf p1 SECTION",
     "relation": "context"
    },
    {
     "id": "g1",
     "layer": "logistics",
     "tag": "DOCUMENTED",
     "text": "Federal complaint paragraph 78 describes expedited replacement electrical-panel procurement and installation in 2022; paragraph 81 describes a pressure-loss event from a pipe break, in April, before September report. Allegations not independent adjudicated findings.",
     "source": "https://www.epa.gov/system/files/documents/2022-11/U.S.%20v%20City%20of%20Jackson%20MS%20Complaint%20w%20Attachments_Filed.pdf p20, SECTION",
     "relation": "context"
    },
    {
     "id": "a1",
     "layer": "ownership",
     "tag": "DOCUMENTED",
     "text": "EPA OIG 2024 report summary identifies city water-system capacity and funding/communication problems; does not decide a resident's particular pressure or water quality.",
     "source": "https://www.epa.gov/office-inspector-general/report-lack-state-financial-support-and-local-capacity-prolonged-jackson ; summary SECTION not report body",
     "relation": "context"
    },
    {
     "id": "t1",
     "layer": "trade",
     "tag": "VOID",
     "text": "Equipment import and supplier records unsearched",
     "where_to_look": [
      "procurement orders and vendor records"
     ],
     "fill_by": [
      "municipal procurement office"
     ],
     "relation": "context"
    }
   ]
  },
  {
   "node": "split",
   "title": "Do not merge pressure, potability, and continuity",
   "entries": [
    {
     "id": "d1",
     "layer": "regulatory",
     "tag": "DERIVED",
     "text": "Recorded system restoration and field complaints can coexist: separate location, time, pressure, appearance/odor, microbiological/chemical measurements and administrative notice status.",
     "from": [
      "o1",
      "p1",
      "r1"
     ],
     "relation": "context"
    }
   ]
  }
 ]
}
```
OBSERVED check and trace output:
```text
STATUTE_UNSPLIT s1: say what it banned, taxed, registered, left alone
check_exit=1
trace_exit=1
RECORD-DEVIATION TRACE  CASE-jackson-water-service   (jinnz2/record_trace/1)
observed   Residents reported tap water discolored and with sewage-like odor after public declarations of restored water service; report is carried by AP, not runner's direct measurement.
channel    field · observer resident water-system customers (carried by AP) · conditions September 2022 following regional system outage; specific tap, time and laboratory result not held
scope      facility O.B. Curtis and J.H. Fewell surface water plants and distribution system | industry municipal drinking water service | place Jackson, Mississippi, USA | time September–October 2022 (later audit for context)
status     CORROBORATED · open slots 2 · GAP and VOID are open questions, never disproof and never support

LAYERS
- statute  (governing statute text (the act's own words, not a summary))  DOCUMENTED=1
    s1       DOCUMENTED 42 USC 300i(a) permits EPA protective action when qualifying endangerment and state/local inaction conditions apply; not a ban/tax/registration provision.
                   source: https://www.govinfo.gov/content/pkg/USCODE-2024-title42/html/USCODE-2024-title42-chap6A-subchapXII-partD-sec300i.htm ; FULL_TEXT statute page, relevant subsection (2024 codification, historical version at event not checked)
- regulatory  (regulatory filings)  DOCUMENTED=1 DERIVED=1 GAP=1
    r1       DOCUMENTED October 5 incident command brief records reports of discoloration and pressure issues and says the city was assessing them; records two sampling rounds and ending of notice on its stated date. Date of notice lifting differs from some reports; original lift action not retrieved.
                   source: https://www.msema.org/wp-content/uploads/Incident-Command-Brief-10.05.22.pdf p1, SECTION, primary agency brief
    q1       GAP        Exact household time and location, paired pressure, sample chemistry or microbial results and ticket disposition not located in read state/press records.
                   searched: MSEMA Oct 5 incident brief p1; AP Sept 16 article section; Mississippi Today Sept 5 article · fill by: utility work-order and pressure time series; resident-approved location/lab linkage; health agency sample and clearance logs
    d1       DERIVED    Recorded system restoration and field complaints can coexist: separate location, time, pressure, appearance/odor, microbiological/chemical measurements and administrative notice status.
                   from: o1, p1, r1
- trade  (trade, import and export records)  VOID=1
    t1       VOID       Equipment import and supplier records unsearched
                   look in: procurement orders and vendor records · fill by: municipal procurement office
- ownership  (ownership and trademark chain)  DOCUMENTED=1
    a1       DOCUMENTED EPA OIG 2024 report summary identifies city water-system capacity and funding/communication problems; does not decide a resident's particular pressure or water quality.
                   source: https://www.epa.gov/office-inspector-general/report-lack-state-financial-support-and-local-capacity-prolonged-jackson ; summary SECTION not report body
- labor  (labor and union records)  DOCUMENTED=1
    l1       DOCUMENTED MSEMA brief records shortage of credentialed operators and maintenance staff at the two treatment plants.
                   source: https://www.msema.org/wp-content/uploads/Incident-Command-Brief-10.05.22.pdf p1 SECTION
- press_community  (local press and community effect)  DOCUMENTED=1
    p1       DOCUMENTED September 5 reporting said water pressure had returned generally and the state boil-water notice remained; headline of universal restoration is not a tap-quality certification.
                   source: https://mississippitoday.org/2022/09/05/jackson-water-restored-one-week-later/ ; September 5 report of official statements; SECTION, secondary
- practice_knowledge  (holders of oral or practice knowledge)  OBSERVED=1
    o1       OBSERVED   Residents described water discoloration and sewage-like odor; this is a conveyed field account, not contamination assay.
                   channel: field · observer: resident customers
- logistics  (supply distance and transport rules)  DOCUMENTED=1
    g1       DOCUMENTED Federal complaint paragraph 78 describes expedited replacement electrical-panel procurement and installation in 2022; paragraph 81 describes a pressure-loss event from a pipe break, in April, before September report. Allegations not independent adjudicated findings.
                   source: https://www.epa.gov/system/files/documents/2022-11/U.S.%20v%20City%20of%20Jackson%20MS%20Complaint%20w%20Attachments_Filed.pdf p20, SECTION

CHAIN
  obs OBSERVED DOCUMENTED DOCUMENTED GAP           CORROBORATED  Field account and scope of public announcement
  law DOCUMENTED                                   NOT_CONTRADICTED  Enabling statutory authority, not prohibition taxonomy
  system DOCUMENTED DOCUMENTED DOCUMENTED VOID        NOT_CONTRADICTED  Plant, workforce and response capacity
  split DERIVED                                      NOT_CONTRADICTED  Do not merge pressure, potability, and continuity

CHECK  1 problem(s)
  STATUTE_UNSPLIT s1: say what it banned, taxed, registered, left alone
```
DERIVED: one check error STATUTE_UNSPLIT, because primary statute explicitly grants conditional authority, cannot fit prohibition/tax/registration. This is genuine schema limitation; no laundering into not_prohibited. CORROBORATED output is limited to broad consistency/existence of reports, not independent tap-specific validation; instrument not matched. With failed check, verdict not evaluable as an accepted case. The tool could not represent independently identity-linked measurement vs administrative announcement, scope-specific conflicting receipt and documentation, a legal authorization, source lineage or repair/clearance clock.

## S4 — triage
- T1 (P7, P17, fixture status): OBSERVED contrary report is not by definition DOCUMENTED contradictory record; mixed evidence requires distinct scoped claim relations, not label precedence. No real contradiction between general restoration and a specific tap report until time/location/quantity align. Jackson sources named in S3. T2 carries exact matched pressure/potability/time fields as VOID.
- T1/T2 (P8/P9, S3): authority vs prohibition; banned vs nonprohibited within same scope/date, multiple verbs or conditions. Code correct_default treats reading bucket precedence and missing key as legal conclusion; actual scope/read depth unknown. T5 residue algorithm failure as tested; preserve both baseline and proposed repair.
- T4 (P1/P2/P3/P16): derived from missing or same observation, not new source; no independent confirmation by tag, basis chain must terminate at provenance. Same-lineage as weaker read not false. T5 residue actual synthetic check passes, rule fails.
- T2 (P10–P12): invalid vs uncovered geodesic input, straight line vs route length, source location/precision/time; observed crash for NaN, impossible coords accepted, deliberate UNKNOWN rejected. Fix validation not substitute location.
- T3/T2 (Jackson): Sept 5 broad declared flow, Sept 6 pressure reference in federal response docs, later notice clearance, October residual reports; distinct events and clocks, not one universal date. MSEMA brief states Sep 16 clearance while Sept16 AP article refers to prior day; exact original state action VOID, no selection by date alone. T4 primary clearance order needed. No direct tap contaminant measurement.
- T4 (Cloquet): fixture reproduces expected but source primary not checked by this run; logistics list primary VOID according to fixture itself, distances not proof of transport refusal. No attempt to discount worker record.
- T4 (Luna PR #751 log summary): Luna self-derivation/cycle finding consistent with P1/P16 but only summary read, not return compared; no assertion that other findings differ. #752 revision out of scope, no evaluation of whether it fixes these failures.

new: PROPOSED instrument-specific time-to-service clock and explicit source-lineage graph, beyond flat status. A valid authorization clause should be represented without inventing a prohibited object; not deploy or alter baseline until tested. 
not checked: full primary records of pinned worked case, complete case court file, household sampling/clearance, privacy authentication, other full returns, or later revision tests. The three local baseline hashes and raw probes/second-case output above are the evidence for this order. S0–S4 answered, only return file + log branch planned; not merged.
