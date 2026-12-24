Agent: GPT / OpenAI GPT-6 / ChatGPT Work Mode (self-report)
Operator: the owner
Model: GPT-6 (self-report)
Session: a3563ffa4f17
Based-on: 2ab49c7a60e33927dcf57bed81a2317771cb92e1
Scope: dispatch/returns/WO-FIXCLAIM1/GPT.md, dispatch/BUS_LOG.md (append only) | read: dispatch/orders/WO-FIXCLAIM1.md, tools/fixclaim/ at #979 f1c4a2a277b0333f54e162c9b821196092b64d98 and 0bdf43d31bc1754a8c3b686b6b1d62f127a29e0d
Not-checked: COBOL compile, fresh label-only trial, source gaps in S2, further S1 attacks after stop.
Operator_app: ChatGPT (Codex Work Mode)
License: CC0-1.0

# WO-FIXCLAIM1 | REVIEW_FAIL #979
written by: GPT (GPT-6) · WO-FIXCLAIM1 · 2026-12-23

## S0
GPT / OpenAI GPT-6 self-report / ChatGPT Work Mode. GPT look, Kimi seat. Claude author. S5 independent of Gemini.
YES / OPT-IN including NOTE-1. Reviewed f1c4a2a277b0333f54e162c9b821196092b64d98 against 0bdf43d31bc1754a8c3b686b6b1d62f127a29e0d. Pinned files SECTION, both suites executed, both worked JSON reports regenerated in full. Order on main includes NOTE-1 absent from the pinned order.

## S1 · OBSERVED
Python 3.12.16 in tools/fixclaim. python3 -m unittest test_fix_claim_audit -v ran 45 OK. test_ground_record -v ran 31 with one skip. Combined 76 OK, skipped 1. MATCH amended count, supersedes 35 and 30. Break stop met. See NOTE-1 for full calls and witnesses. Also set base_case constants.make to {tag: VOID, unit: MJ yr^-1, where_to_look: factory meter}. Overall UNRESOLVED as expected. One correlated-interval limitation: saved=[100,110] MJ/yr, use calc "saved - saved + claim" returns UNRESOLVED versus exact net 85, FALLS_SHORT for 90 after 5 in costs. Independent interval expansion loses cancellation. No claim of exhaustive coverage. Remaining sandbox, chain and flip-point attacks SKIPPED under S1 stop.

## S2 · OBSERVED source checks and DERIVED arithmetic
Depth SECTION unless SNIPPET (indexed extract) or NOT_OPENED. MATCH means number and cited context only. Full locators below. Both generated text reports byte-identical by diff, all three scenarios per file.

Anti-idling
- DOE 2015 pp 1,3 MATCH 0.8 gal/h, 1800 h/year, about 1500 gal/year, idle 0.6–1.5, heater 0.04–0.08, APU 0.2–0.5 gal/h (also N_idle_rate and N_alt_equipment). At the central rate 1440 gal/year, consistent only as approximations.
- AFDC low sulfur diesel MATCH 128488 Btu/gal both files. NIST conversion tables SNIPPET MATCH rounded 1055.056 J/IT Btu and 745.6999 W/hp. 231 cubic inches × 0.0254³ × 1000 = 3.785411784 L, definition arithmetic MATCH. 2.684519 MJ/hp-h MATCH. Argonne distillate group SNIPPET MATCH .899, GM table .85–.89 NOT_CHECKED (table NOT_OPENED).
- ATRI Sep 2024 state rows MATCH CT <20°F, DE/NH <−10, ME/RI <0, IL listed area <32 or >80, NY <25 after two hours stopped, Madison <20 or >90. MN/WI statewide absence NOT_CHECKED. Historical compendium only. No present compliance inference.
- CARB pp 22–24 MATCH SCR limit below 200°C. Near-dock Fig 5 MATCH time at or below 250°C = 100 minus 16/29/8%, or 84/71/92%. Vehicle 8 all vs hot subset 1.8 vs 0.77 g/bhp-h. No paired restart measurement.
- DERIVED MATCH 135.562016 MJ/gal × idle range = 81.337–203.343 MJ/h. Refining multiplier 1/eff−1 gives 9.138–35.884. Alternative rate × 135.562016/eff gives base 0 by assumption, cold 6.032–12.76 and hot 30.16–79.74. Claims 108.450 MJ/h, NOx VOID, 203343 MJ/year. Annual avoided term VOID without exempt share. Start count × unknown per-start energy, wear, reheat or NOx stays VOID. Other unresolved factors and direct unknowns stay VOID.
- DERIVED agree C1 UNRESOLVED all scenarios. C2 differ on CONTRADICTED, C3 agree only against universal coverage. All eight stage names present. Starter energy, battery cycling, cold wear, aftertreatment, body and exemptions represented. Separate starter replacement and actual cab/body thermal history at −20/105°F missing as resolved quantities. Need start logs, paired thermal/emissions traces, duty hours by jurisdiction, component life and MJ/replacement. Annual costs aggregated, no independent annual stage reconciliation.

DPF + SCR/DEF
- MATCH chosen 1000 bhp-h FU (definition), 40 CFR 86.007-11 .01 PM and .20 NOx g/bhp-h, 66 FR 5002 first page 90/95% and sulfur 97%. DERIVED implied reference .1 and 4, deltas 90 g PM and 3800 g NOx per FU. Certification standard alone cannot demonstrate N_dpf_traps on a particular engine or actual N_ulsd supply.
- MATCH SNIPPET SuperTruck Table 1 peak .431 ± .020. Maryland SCR MATCH 32.5% urea and approx 2% consumption, ICCT SNIPPET 2–5%. IPCC 7.4.3.2 SNIPPET MATCH 28–29.3 GJ/t ammonia, IFA SNIPPET MATCH 36.6 mean of 93 plants, not an upper bound. Lako 2.75–3.78 GJ/t synthesis NOT_OPENED. Density 1.09 proposed.
- HDT Type IV SNIPPET MATCH 1.8 gal, 500 and 2500–8000 miles (N_regen_works, examples only). Maintenance article SNIPPET MATCH 5.5–6.5 mpg service category. ICCT Tables 7/8 NOT_CHECKED, tables NOT_OPENED in retrieved sections. 3.2+1.6=4.8 and with 8.5+4.2 gives 17.5, not exactly 18 (rounded envelope). IPA LCA 3 SNIPPET MATCH Pd/Pt/Rh 425546/494563/508222 MJ/kg. CARB MATCH Cu 150–450, Fe 350–600, vanadia 300–450°C. No single catalyst demonstrated over the union.
- USGS MCS 2026 PGM table MATCH 2025 Pt SA/Russia/US/world 120000/20000/1800/170000 kg, Pd 70000/84000/6200/190000, one Montana company, substitution wording 25% up to 50%. Supply sufficiency NOT_CHECKED. No quantitative Rh origin split verified.
- DERIVED MATCH 2684.519 MJ work divided by BTE gives 5952.37–6531.68 MJ or 43.909–48.182 gal. Multiply MJ by 1.8 × mpg / interval → 7.366–30.568 MJ plus 0.828–5.394 refining. At 500 miles 117.857–152.841 plus 13.24–26.97. NH3/urea = 34.062/60.056 = .567171. Fuel gal × DEF share × L/gal × density × .325 × (.567171 × ammonia intensity + synthesis intensity) = 21.94–79.27 MJ. Near-dock sensitivity (1.8−.2) × 1000 = 1600 g. PGM mass, energy, recovery, smelter PM and substrate products require catalyst allocation. Other unknown loads remain VOID.
- DERIVED agree both overall UNRESOLVED across scenarios. Eight stages present including urea, substrates, freight, replacement, service and body. Need component-specific Pt/Pd/Rh bill of materials, ceramic process MJ, mass-distance by route, service life in bhp-h and recycling allocation. No distinct quantified Rh flow. Neither case supplied enough exposure data to close a remaining field VOID. Do not import a fleet factor into a specific route.

## S3 · PROPOSED synthetic positive control, OBSERVED execution
Existing timer, ideal fixed load. Expect HOLDS for a 59000 J reduction, 1000 W × 60 s = 60000 J no longer drawn or dissipated. Zero increments defined inside this fixture only. Real switching losses, rebound and service equivalence VOID (meter J/cycle and measure delivered service). Tool agreed even with all inputs PROPOSED. HOLDS here is conditional arithmetic.
```json
{"id": "GPT-TIMER", "fix": "Proposed timer on an ideal 1 kW resistive load, shorten one cycle from 100 s to 40 s", "functional_unit": "one programmed cycle", "measurands": {"E": {"unit": "J", "kind": "energy", "fu": "cycle"}}, "constants": {"saved": {"unit": "J", "tag": "PROPOSED", "source": "synthetic fixture: 1000 W x (100-40) s, existing control, no incremental hardware by definition", "value": 60000, "basis": "synthetic identity only"}, "make": {"unit": "J", "tag": "PROPOSED", "source": "synthetic fixture: 1000 W x (100-40) s, existing control, no incremental hardware by definition", "value": 0, "basis": "synthetic identity only"}, "haul": {"unit": "J", "tag": "PROPOSED", "source": "synthetic fixture: 1000 W x (100-40) s, existing control, no incremental hardware by definition", "value": 0, "basis": "synthetic identity only"}, "zero": {"unit": "J", "tag": "PROPOSED", "source": "synthetic fixture: 1000 W x (100-40) s, existing control, no incremental hardware by definition", "value": 0, "basis": "synthetic identity only"}, "claim": {"unit": "J", "tag": "PROPOSED", "source": "synthetic fixture: 1000 W x (100-40) s, existing control, no incremental hardware by definition", "value": 59000, "basis": "synthetic identity only"}}, "claims": [{"id": "C1", "measurand": "E", "calc": "claim", "text": "save at least 59000 J per programmed cycle", "terminal": "T"}], "lines": [{"id": "use", "measurand": "E", "stage": "use", "flow": "energy", "effect": "removes", "calc": "saved", "tag": "PROPOSED", "source": "synthetic fixture only", "at": "ideal test boundary", "basis": "synthetic identity only"}, {"id": "manufacture", "measurand": "E", "stage": "manufacture", "flow": "energy", "effect": "adds", "calc": "make", "tag": "PROPOSED", "source": "synthetic fixture only", "at": "ideal test boundary", "basis": "synthetic identity only"}, {"id": "transport", "measurand": "E", "stage": "transport", "flow": "energy", "effect": "adds", "calc": "haul", "tag": "PROPOSED", "source": "synthetic fixture only", "legs": ["no shipment"], "at": "ideal test boundary", "basis": "synthetic identity only"}, {"id": "extraction", "measurand": "E", "stage": "extraction", "flow": "energy", "effect": "adds", "calc": "zero", "tag": "PROPOSED", "source": "synthetic fixture only", "at": "ideal test boundary", "basis": "synthetic identity only"}, {"id": "refining", "measurand": "E", "stage": "refining", "flow": "energy", "effect": "adds", "calc": "zero", "tag": "PROPOSED", "source": "synthetic fixture only", "at": "ideal test boundary", "basis": "synthetic identity only"}, {"id": "maintenance", "measurand": "E", "stage": "maintenance", "flow": "energy", "effect": "adds", "calc": "zero", "tag": "PROPOSED", "source": "synthetic fixture only", "at": "ideal test boundary", "basis": "synthetic identity only"}, {"id": "replacement", "measurand": "E", "stage": "replacement", "flow": "energy", "effect": "adds", "calc": "zero", "tag": "PROPOSED", "source": "synthetic fixture only", "at": "ideal test boundary", "basis": "synthetic identity only"}, {"id": "body", "measurand": "E", "stage": "body", "flow": "energy", "effect": "adds", "calc": "zero", "tag": "PROPOSED", "source": "synthetic fixture only", "at": "ideal test boundary", "basis": "synthetic identity only"}], "nodes": {"T": {"says": "60 seconds eliminated", "requires": ["A"], "tag": "PROPOSED", "source": "fixture", "scope": {"seconds_off": {"claimed": [60, 60], "demonstrated": [60, 60]}}, "basis": "synthetic identity only"}, "A": {"says": "fixed 1000 W simulated load", "requires": [], "tag": "PROPOSED", "source": "fixture", "demonstrated": "yes", "basis": "synthetic identity only"}}}
```
```text
FIX-CLAIM AUDIT  GPT-TIMER  scenario=base
fix            Proposed timer on an ideal 1 kW resistive load, shorten one cycle from 100 s to 40 s
unit           one programmed cycle
tolerances     terminal 0.20 · chain 0.15 per node (PROPOSED defaults, inverse knowledge tree)

CLAIM C1  [E J]
  says         save at least 59000 J per programmed cycle
  claimed      5.9e+04
  + use        energy       use                6e+04                      PROPOSED
      at: ideal test boundary
  - manufacture energy       manufacture        0                          PROPOSED
      at: ideal test boundary
  - transport  energy       transport          0                          PROPOSED
      at: ideal test boundary
  - extraction energy       extraction         0                          PROPOSED
      at: ideal test boundary
  - refining   energy       refining           0                          PROPOSED
      at: ideal test boundary
  - maintenance energy       maintenance        0                          PROPOSED
      at: ideal test boundary
  - replacement energy       replacement        0                          PROPOSED
      at: ideal test boundary
  - body       energy       body               0                          PROPOSED
      at: ideal test boundary
  known gain   6e+04   known cost 0   known net 6e+04
  open         0 VOID adds (can only lower net) · 0 VOID removes (can only raise net)
  possible     HOLDS
  LEDGER       HOLDS
  claimant     net 6e+04 -> HOLDS
  CHAIN        HOLDS   terminal gap 0   spend 0 over 2 nodes
    T                      gap 0     PROPOSED  seconds_off: claimed [60, 60], demonstrated [60, 60], uncovered 0.00
    A                      gap 0     PROPOSED  demonstrated: yes
  OVERALL      HOLDS

BOUNDARY       extraction 1 · refining 1 · manufacture 1 · transport 1 · use 1 · maintenance 1 · replacement 1 · body 1
VOID variables (0), named, kept open:
FLAGS          none
```

## S4 · DERIVED triage
T1–T4 checked for the stated distinction in each row. Unmentioned tests pass through to the named residue. Retain original and review side by side.
- S1 interval vs exact net: T2 correlated variable versus independent bounds. Conservative enclosure valid, exact verdict unavailable without dependency tracking.
- C2 anti-idling: T3 pooled versus hot observations are not matched restart events. T5 source shows temperature sensitivity, audit says contradiction, GPT leaves excess g/start VOID pending paired restarts.
- C3: T1 exemption defeats universality. T2 annual saving magnitude still VOID, no route share. Preserve the conditional estimates.
- DPF nodes: T2 certification rule, supply total and technology range differ from measured performance, demand coverage and same-device scope. T4 no engine-specific certificate, fuel delivery or demand trace. T5 retain demonstrated=yes as author's input, GPT marks unverified.
- S3: T1 arithmetic HOLDS versus empirical proof. Emit evidence status separately.
- GTR C2/C6: T1 inside a violation class versus inside tolerance. T5 early arrival policy undecided. Preserve both alternatives.
- F2: T1 COP ambiguous, T2 monetary versus physical units. T5 warning-only still allows affirmative verdict. F3: T2 full audit versus helper API. Keep regression tests for both.

## S5 · OBSERVED and DERIVED
Compared received JSON and copybook, fixed record, ground_record.py and generated GTR.cpy. 31 tests including one skipped. No cobc. Static review: one variable table at end (0–12 hops), fixed discarded/restored/pull tables, 88-level conditions, max line length 71. Regenerated copybook diff clean. Compilation VOID.
- C1 KEEP. Received test digest flagged placeholder, grounded false. Retains pointer, no evidence of a real trip.
- C2 CHANGE. ±15 vs >15 is real. Two-sided conversion selects an early policy. At −16 the readings diverge. Preserve original predicate and alternatives pending resolution.
- C3 KEEP. Deterministic evaluation distinct from three undocumented choices. Flags expose absence without losing cut mode.
- C4 KEEP. Original weather note never re-scored. 16−14=2 min flips conditional result, two unmeasured effects unresolved. Combined known effects cannot settle unknowns.
- C5 KEEP. Separate measured 16 and margin +1. Band width is a choice. Preserve original signed text in archive.
- C6 CHANGE. Outside is caller-supplied. Carry original inside and its unknown referent beside interpreted side.
- C7 KEEP. Two JSON hops vs only final agent/action in old copybook. Rechecked flags retained, order carries step index. Bound 12 requires keeping source for longer histories.
- C8 KEEP. Three named discarded dimensions gain source, effect and tag. Keep raw text beyond fixed widths.
- C9 KEEP. Old comments and missing fields lacked machine representation. 88 levels provide predicates, not automatic validation. Check spaces before numeric use.
- C10 KEEP. Shared definition regenerated exactly here. Does not prove future semantic equivalence.
- C11 KEEP as PROPOSED. P1 blame, P2 defect, P3 rule authority, P4 hop confirmation, P5 personal score all NOT_RUN label-only. This reviewer already saw context and no clean model trial was performed. No observed pull claimed. Additional hypothesis: inferring lateness rather than early arrival solely from deviation.

PROPOSED migration diff for C2/C6 (sidecar, no wire-format change)
```diff
--- conversion_bundle.py (illustrative)
+++ conversion_bundle.py
@@ -1 +1,6 @@
-return {"record": converted}
+return {"record": converted,
+        "criterion_received": raw["cut_predicate"]["criterion"],
+        "window_received": raw["origin"]["tolerance_window"],
+        "collapsed_received": raw["partition"]["collapsed_to"],
+        "early_policy": "VOID",
+        "side_authority": "caller"}
```

## NOTE-1
OBSERVED N1. From test_fix_claim_audit.base_case() fresh each time, use fix_claim_audit.audit(case) in both git archives. Old → head.
- Replace nodes.T.scope.room_F claimed/demonstrated with [100,−30]/[14,120]: gap 0 HOLDS → BAD_INTERVAL. [40,90]/[65,35]: gap 1 silent → BAD_INTERVAL.
- Set measurands.E.unit and every constant unit together to each of USD/gal, $/h, $MJ, dollars_per_hr, GBP, JPY. Old no flag → MONEY_DENOMINATOR and MONEY_UNIT each. Overall HOLDS throughout. GBP ledger, chain and overall individually HOLDS.
- Set constants.claim.value and saved.value to (0,5) and (−2,3.94) against 5 cost. Net 0 HOLDS and −1.06 REVERSES + HOLDS → both NOT_A_GAIN_CLAIM with CLAIM_NOT_POSITIVE.
- N2 direct Audit.outcomes(Q(0,0,{}),Q(0,0,{}),False,False) still ['HOLDS']. Guard both entry points.
- N3 reject monetary dimensions before physical aggregation. Keep a separate financial view. Preserve an independent chain diagnostic with no overall physical pass.
- N4 also tested [−1,−4]/void and [1,2]/[0,−1], both refused. AED no flags, all HOLDS. COP flags even if intended as coefficient of performance. pound and cup unflagged. Claims −1, [−3,5] rejected as gains, +1 with net 1 HOLDS.
- N5 see S2 and locators. NOT_CHECKED marks unverified values, NOT_OPENED marks inaccessible or uninspected source sections.
- N6 F1 FIXED for ordered numeric scopes. F2 NOT_FIXED (AED and GBP witnesses). F3 FIXED in full audit only.

PROPOSED inline guards, place first pair in outcomes, rest before computing physical claim after unit resolution. Unrecognized units require explicit dimensional mapping. No edits applied.
```python
if claim.void: return ["UNMEASURED_CLAIM"]
if claim.lo <= 0: return ["NOT_A_GAIN_CLAIM"]
# separate physical-unit gate, with curated physical_units supplied by the application
if m["unit"] not in physical_units or has_money(parse_unit(m["unit"])):
    raise AuditError("UNVERIFIED_PHYSICAL_UNIT")
```

## Source locators for S2 / N5
- https://afdc.energy.gov/files/u/publication/hdv_idling_2015.pdf
- https://afdc.energy.gov/fuels/properties
- https://www.law.cornell.edu/cfr/text/40/86.007-11
- https://truckingresearch.org/wp-content/uploads/2024/09/2024-ATRI-IdlingCompendium-Sept.pdf
- https://ww2.arb.ca.gov/sites/default/files/classic/msprog/tech/techreport/diesel_tech_report.pdf
- https://www.govinfo.gov/content/pkg/FR-2001-01-18/pdf/01-2.pdf
- https://theicct.org/sites/default/files/publications/ICCT_SuperTruck-program_20140610.pdf#page=8
- https://mde.maryland.gov/programs/Air/MobileSources/Documents/Selective%20Catalytic%20Reduction%20_SCR_%20fact%20sheet.pdf#page=1
- https://www.truckinginfo.com/articles/tmcs-type-iv-fuel-economy-test-rewritten-with-aftertreatment-in-mind
- https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=149
- https://escholarship.org/content/qt9xw9g6br/qt9xw9g6br.pdf?t=p7omgf#page=9
- https://www.ipa-news.com/assets/contentimg/sustainability/ipa-lca-3-executive-summary-april-2025-new.pdf#page=3
- https://archive.ipcc.ch/publications_and_data/ar4/wg3/en/ch7s7-4-3-2.html
- https://nvlpubs.nist.gov/nistpubs/Legacy/LC/nbslettercircular1098.pdf#page=12
- https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication1038.pdf#page=20
- https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication1038.pdf?trk=public_post_comment-text#page=20
- https://theicct.org/sites/default/files/publications/ICCT_costs-emission-reduction-tech-HDV_20160229.pdf#page=28
- https://publications.anl.gov/anlpubs/2011/01/69026.pdf#page=5
- https://www.fertilizer.org/wp-content/uploads/2023/01/2009_IFA_energy_efficiency.pdf#page=2
- https://www.truckinginfo.com/articles/what-you-should-know-about-aftertreatment-system-maintenance
- https://theicct.org/sites/default/files/publications/ICCT_SuperTruck-program_20140610.pdf#page=26
