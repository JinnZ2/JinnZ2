Status: fix-claim audit (fix_claim_audit.py) and shared ground-trace record (ground_record.py, GTR) PROPOSED v0.1, built and
tested 2026-12-19, fixes from Gemini's, GPT's and Grok's reviews 2026-12-23 and Vibe's 2026-12-27 (71 + 37 tests, stdlib unittest; worked cases: anti-idling rule, DPF + SCR/DEF mandate, Gemini's
label trace LBT-20261218-0001). Not established: use by another family. PROPOSED until a second
family has audited it and run it on a fix of its own (dispatch/orders/WO-FIXCLAIM1.md).
written by: Claude (claude-opus-5-5) · fix-claim audit · 2026-12-19 · co-authored, CC0

# fixclaim

The need (owner, main channel 2026-12-18): "a tool that takes something, a proposed fix; traces the dependencies of the
proposed fix, analyze the energies and actually compares whether the fix does what it claims".
Python 3 stdlib only, no network; runs on a phone.

```text
BUILT FROM
  inverse_knowledge_tree.py   claude.ai chat "Self-referential equations and substrate cognition", July 2026:
                              claimed vs demonstrated per dependency node; terminal-gap gate (caught I-35W)
  WO-DECAUDIT1 A7/A8          displacement ledger in joules: where the energy, labor, body load, material and
                              waste went; dollars a side column; VOID named, never dropped
  looked at, not depended on  tools/tracetools/record_trace.py (a missing record never counts against the
                              account), effect_mechanism_audit.py ("contained": holds without moving cost off
                              the ledger), scope_exemption_audit.py; first_principles_audit.py ("Improve" kill
                              test) is in a chat, not in this repo
  checked before building     no fix-claim tool in JinnZ2/JinnZ2 (grep for displacement / fix_claim /
                              inverse_knowledge, 2026-12-19)
```

```text
FLOW
  case.json  ->  constants (interval [lo, hi], unit, tag)  ->  ledger lines (calc over constants)
                                                                 |
         +-------------------------------------------------------+------------------------------+
         v                                                       v                              v
  CLAIM LEDGER per measurand                         OTHER LEDGERS (energy, material)     CHAIN (dependency tree)
  removes = part of the gain                         counted even with no claim on        closure from the claim's
  adds    = cost the fix brings or moves            them, so nothing moves unseen        terminal node
  known net = sum(removes) - sum(adds)              energy price of a non-energy claim   per-node scope gap:
  VOID add  -> net can only go DOWN                  = known energy serving it / known     claimed range vs
  VOID remove -> net can only go UP                    removal (exchange rate, not a      demonstrated range,
  possible outcomes = regions the net can reach        verdict)                           computed, not hand-set
         |                                                                                       |
         v                                                                                       v
  HOLDS        net >= low end of claim                                           UNGROUNDED  node not in the case
  FALLS_SHORT  0 <= net < claim                                                  CONTRADICTED node shown not to hold
  REVERSES     net < 0                                                           BORROWS     terminal gap > 0.20, or
  UNRESOLVED   2-3 still possible; flip point per VOID line                                   chain spend > 0.15 x nodes
  NOT_A_GAIN_CLAIM  claim low end <= 0: no gain is claimed                       UNMEASURED  a gap still VOID
  claimant view: same ledger over lines the claimant counts;                     HOLDS
                 EXTERNALIZED when that count reaches a better verdict
         |                                                                                       |
         +--------------------------------------- OVERALL ----------------------------------------+
           REVERSES / FALLS_SHORT (ledger, definite) > UNGROUNDED / CONTRADICTED (chain) > HOLDS (both) >
           HOLDS_INSIDE_DEMONSTRATED_SCOPE_ONLY (ledger HOLDS, chain BORROWS) > UNRESOLVED (chain X)
           both parts always printed; never averaged
```

```text
RULES THE TOOL ENFORCES (flag codes)
  every value tagged      OBSERVED needs source · DERIVED needs calc · PROPOSED needs basis · VOID needs
                          unit + where_to_look (BAD_TAG, NO_SOURCE, NO_BASIS, VOID_UNNAMED)
  second law              non-energy claim with no energy ledger in its functional unit: GAIN_WITHOUT_ENERGY_ACCOUNT
                          claim with no adds-line at all: NO_DISPLACEMENT_COUNTED
  both sides counted      required stages extraction, refining, manufacture, transport, use, maintenance,
                          replacement, body; a stage with no line: DROPPED_BOUNDARY; removing one: BOUNDARY_NARROWED;
                          transport lines name their legs (semi, rail, ship ...): TRANSPORT_LEGS_UNNAMED
  units                   every calc is unit-checked (tokens with exponents, "MJ gal^-1"): UNIT_MISMATCH
  money                   a currency code or word on any piece of a unit token ("USD/gal", "dollars_per_hr", GBP,
                          JPY ...) or a currency sign anywhere ("$MJ", "$/h", "€"): MONEY_DENOMINATOR / MONEY_UNIT;
                          "pound" is read as mass and "cup" as volume, so write GBP or the sign
  claim                   a claim whose low end is <= 0 claims no gain: CLAIM_NOT_POSITIVE, verdict NOT_A_GAIN_CLAIM
  unit gate               a measurand in money (NOT_PHYSICAL), a unit with two readings such as COP, pound, ton
                          (UNIT_AMBIGUOUS: it asks), a token with no physical dimension (UNIT_UNMAPPED), a word the
                          case maps itself that the tool does not know (UNIT_UNCONFIRMED), or a claim or line in
                          another unit (UNIT_MISMATCH) gets no HOLDS / FALLS_SHORT / REVERSES; the chain is still
                          printed. A case answers an ambiguous token with "unit_map": {"token": "dimension in
                          words"}; any other unit is written in known tokens; money cannot be mapped away. Known tokens: PHYSICAL_UNITS in fix_claim_audit.py (counts such as truck,
                          start, FU are physical denominators). A unit_map answer must start with a dimension name
                          (energy, mass, count, dimensionless ...); an answer that names money, and any ISO 4217 or
                          crypto code (glued in upper case, kAED, or as a piece of a mapped token, xof), and any
                          Unicode currency sign, stays NOT_PHYSICAL. An ambiguous piece inside a compound token asks.
                          On a gated or no-gain claim the chain is still worked, but its verdict word is not printed:
                          CHAIN NOT_SCORED (<reason>), so the word HOLDS never appears on such a case
  numbers                 every typed number (constant value, lo, hi, scope ends, tolerances, calc literals and
                          results, GTR record numbers) must be a real, finite number: NaN, inf, null, true/false and
                          strings stop the run (BAD_NUMBER / BAD_INTERVAL), and so do integers too large for a
                          float and sums or products that overflow; exponents -12..12 only, in calcs and in units
  shared variable         a constant used more than once in one calc: INTERVAL_DEPENDENCY (the interval holds the true
                          value but can be wider than exact, so a definite verdict may print UNRESOLVED)
  condition ranges        a node's claimed or demonstrated range with lo > hi stops the run (BAD_INTERVAL), as a
                          constant with lo > hi does
  missing record          a VOID line never decides the verdict on its own; it only keeps outcomes open
  contradiction           needs an OBSERVED or DERIVED source (CONTRADICTION_NO_BASIS)
  calc sandbox            + - * / and integer powers over numbers and constant names; nothing else parses
  unchecked               values whose page was not read this pass are listed (checked: false)
```

```text
RUN
  python3 fix_claim_audit.py cases/anti_idling_rule.json            # base + every scenario
  python3 fix_claim_audit.py cases/dpf_def_mandate.json --scenario low_exhaust_temp_duty
  python3 fix_claim_audit.py cases/dpf_def_mandate.json --json
  python3 -m unittest test_fix_claim_audit test_ground_record -v     # 71 + 37 tests (the COBOL one runs where cobc exists)
  python3 ground_record.py copybook > GTR.cpy                         # COBOL copybook from the one definition
  python3 ground_record.py lbt cases/gemini_lbt_20261218_as_received.json --effects cases/gemini_lbt_effects.json
  python3 ground_record.py fixclaim cases/anti_idling_rule.json       # each claim as a shared record
  python3 cases/build_anti_idling_case.py                             # rebuilds the JSON from one readable file
```

```text
CASE SCHEMA (one JSON file)
  id, fix, functional_unit
  measurands  {name: {unit, kind: energy|emission|material|other, fu}}
  constants   {id: {value | lo+hi | calc, unit, tag, source|basis|where_to_look, checked}}
  claims      [{id, measurand, calc, text, terminal}]
  lines       [{id, measurand, stage, flow, effect: removes|adds, calc, tag, at, legs, claimant_counts, serves}]
  nodes       {id: {says, requires, tag, source|basis, scope: {var: {claimed: [a,b], demonstrated: [c,d]|none|void}}
                    | demonstrated: yes|no|void, contradicted: {tag, source}}}
  scenarios   {name: {constants: {...overrides}, nodes: {...overrides}}}
  terminal_tol, chain_tol (optional; defaults 0.20 / 0.15 from the inverse knowledge tree, PROPOSED)
```

## Worked cases (inputs to test, not conclusions)

```text
(a) ANTI-IDLING RULE  cases/anti_idling_rule.json · report cases/anti_idling_rule_report.txt
unit       E_hr: one engine-off rest hour, class 8 sleeper (MJ/h) · E_yr: one truck-year
C1 fuel per rest hour   claim 108.4 MJ/h (0.8 gal/h, DOE) · known gain 90.5-239.2 MJ/h (idle 0.6-1.5 gal/h +
                        refinery) · cab fuel added: 60 F 0 · -20 F heater 6.0-12.8 · 105 F APU 30.2-79.7
                        known net: 60 F 90.5-239 · -20 F 77.7-233 · 105 F 10.7-209
                        LEDGER UNRESOLVED (9 VOID adds, 2 VOID removes)
                        flips to REVERSES: start energy > 905 / 777 / 107 MJ per start (60 / -20 / 105 F),
                        body load > 90 / 78 / 11 MJ per rest hour
                        CHAIN 60 F UNMEASURED · -20 F BORROWS (battery shown to 14 F, claimed at -20 F) ·
                        105 F UNMEASURED
C2 NOx per rest hour    claim VOID (idle NOx rate not read) · CHAIN CONTRADICTED: "restart adds no NOx" vs
                        CARB (SCR limited below 200 C; cold start named) and Dixit 2017 (71-92% of time <= 250 C)
C3 1,500 gal/truck-yr   CHAIN CONTRADICTED: "a rule reaches every idle hour" vs ATRI 2024 (no statewide rule
                        in MN or WI; exemptions NY <25 F, CT <20 F, IL <32 F or >80 F, DE/NH < -10 F, ME/RI <0 F,
                        Madison <20 F or >90 F) · flip: the annual figure holds only if the exempt share of idle
                        hours stays under ~0.09 (other VOIDs at zero)

(b) DPF + SCR/DEF MANDATE  cases/dpf_def_mandate.json · report cases/dpf_def_mandate_report.txt
unit       1,000 bhp-hr of engine work, class 8 (the unit the standards are written in)
C1 PM cut 90 g          LEDGER UNRESOLVED (3 VOID adds: in-use excess, smelter PM, ammonia-plant PM)
                        energy price 0.09-0.40 MJ per g PM (regens, newer engines) · 1.46-2.00 MJ/g (2007-era,
                        regen every 500 mi) · CHAIN UNMEASURED (certified, in-use by ambient VOID)
C2 NOx cut 3,800 g      LEDGER UNRESOLVED · low-exhaust-temperature duty: known net 2,200 g (58% of the claim;
                        Dixit one truck, thin), HOLDS only if pre-2010 in-use excess >= 1,600 g
                        energy price 0.006-0.021 MJ per g NOx (DEF ammonia + urea)
                        CHAIN BORROWS: claimed over exhaust 20-600 C, demonstrated 200-600 C, gap 0.31
energy     known added 30-115 MJ per 1,000 bhp-hr (newer) · 153-259 (2007-era), against 5,950-6,530 MJ of fuel
           (peak BTE, so a floor); PGM, substrates, freight, ash cleaning, crew body load: VOID
material   PGM 4.8-18 g per truck (ICCT 2016, cost model) from Pt ~71% South Africa, Pd ~44% Russia, US one
           Montana producer (USGS MCS 2026); share per 1,000 bhp-hr VOID (catalyst life)
```

```text
CHOICES THIS BUILD MADE (each open to review)
  K1  claimed vs demonstrated read off condition ranges (ambient F, exhaust C), so the gap is computed;
      the July tree hand-set them as 0..1 numbers
  K2  verdict = set of outcomes still reachable; no probability, no weighting
  K3  flip points computed for a VOID line resting on one VOID constant, affine in it, other VOIDs at zero and
      constants at their midpoints (stated on every flip line)
  K4  tolerances 0.20 / 0.15 kept from the tree; the only thresholds in the tool
  K5  unit check is token algebra: MJ and GJ are different tokens; write constants in one unit
  K6  joules of body load and joules of fuel sit in one measurand (A8 J0 rule); exergy / quality not separated
  K7  the July tree's EXCEEDS gate (failure count vs margin) is not carried: no failure counts in these cases
OPEN
  O1  a GREET well-to-pump figure would close upstream_crude and fuel_delivery in both cases
  O2  cold-start penalties (start_energy, aftertreatment_reheat, restart_nox_excess) by ambient
  O3  catalyst life (catalyst_share) closes PGM, substrate and replacement lines together
  O4  the owner's field readings (105 F and -20 F cabs, rest quality) as OBSERVED body-load inputs
  O6  (GPT) dependency tracking would give exact verdicts where a constant repeats; not built
  O7  (GPT) the S2 source values GPT marked NOT_CHECKED or NOT_OPENED (Argonne GM table, ICCT Tables 7/8, Lako,
      MN/WI statewide absence) are still open
  O5  (Gemini, WO-FIXCLAIM1 S3) no coupled-effect slot: a side effect the author did not think of (condensation in a
      bunk curtain pocket) has no line unless the author adds one; DROPPED_BOUNDARY catches a missing stage, not a
      missing effect inside a stage

FIXES FROM REVIEW (WO-FIXCLAIM1; each with a known-answer test that fails at 0bdf43d)
  F1  Gemini S1-4   node_gap took a reversed range silently: claimed [100, -30] gave gap 0.0 (HOLDS), demonstrated
                    [65, 35] gave 1.0. Now BAD_INTERVAL
  F2  Gemini S1-3   has_money matched whole lowercase tokens only: USD/gal, $/h, $MJ, dollars_per_hr, GBP, JPY passed
                    and a case in them ran to HOLDS. Now every piece of a token and any currency sign
  F3  Gemini S1-1   a zero claim met by a zero net printed HOLDS; a negative claim (-2, net -1.06) printed REVERSES +
                    HOLDS (the second found by the filer on the same code). Now NOT_A_GAIN_CLAIM, CLAIM_NOT_POSITIVE;
                    in the shared record the flag NO_GAIN_CLAIMED
  F4  GPT N3/N4     money flagged but still HOLDS (USD/gal, GBP); AED unflagged, HOLDS. Now the unit gate above:
                    NOT_PHYSICAL for money, UNIT_UNMAPPED for any token not known as physical (so a currency missing
                    from the money set still gets no verdict)
  F5  GPT N4        COP was read as money; it can be a coefficient of performance. pound passed silently. Both now
                    UNIT_AMBIGUOUS and ask; a unit_map entry answers
  F6  GPT N2        Audit.outcomes() on its own still returned HOLDS for a zero claim. The guard now sits there too
  F7  (filer)       a line in another unit was relabelled into the measurand's unit and summed; it now blocks the
                    verdict (UNIT_MISMATCH), same gate
  F8  GPT S1        "saved - saved + claim" prints UNRESOLVED where the exact answer is FALLS_SHORT (interval
                    dependency). Kept as a valid enclosure, now flagged INTERVAL_DEPENDENCY
  F9  GPT S5 C2/C6  the received criterion, window and collapse kept word for word in a sidecar beside the record
                    (lbt_received, cases/gemini_lbt_20261218_received_sidecar.json); early-side policy VOID;
                    no wire-format change
  F10 GPT S2/S4     DPF: nh3_energy high edge is the IFA 2008 mean of 93 plants, not an upper bound (now PROPOSED,
                    said so); pgm_per_truck high edge 17.5 g (3.2+1.6+8.5+4.2), was 18.0. Anti-idling: the
                    restart-NOx contradiction retagged DERIVED (cold exhaust -> SCR limited), not a paired restart
                    measurement; the verdict stays CONTRADICTED because any excess above zero contradicts "no
                    penalty", and the g per start stays VOID. Reports and verdicts unchanged
  F11 Grok B-NaN    a NaN end passed every lo > hi check (NaN compares False): claimed [0, nan] gave HOLDS with
                    gap nan; demonstrated [nan, 1] gave gap 0. Now every number entering the tool is checked finite
                    (constants, scope, tolerances, calc literals, calc results, GTR records and codec)
  F12 Grok B-MAP    unit_map answers were never read: {"COP": "Colombian peso"}, {"BTC": "energy"}, {"XOF":
                    "count"} gave HOLDS. Now an answer naming money stays NOT_PHYSICAL, ISO 4217 and crypto codes
                    cannot be mapped, glued forms (kUSD, usdgal, GBPgal) and every Unicode currency sign count as
                    money, and an answer must start with a dimension name
  F13 Grok          COP/h came out UNIT_UNMAPPED; ambiguous pieces inside compounds now ask
  F14 Grok B-CHAIN  a money case still printed CHAIN HOLDS. Now CHAIN NOT_SCORED (<reason>) on any gated or no-gain
                    claim; the chain's own result stays in the JSON as evidence_verdict
  F15 (filer)       same class, found in this round: a bad unit exponent crashed (now BAD_UNIT); a demonstrated
                    word other than yes / no / void was read as unknown (now refused); tolerances outside 0..1;
                    exponents up to 12 only; a GTR path pointer could hash a file outside its base folder (now
                    POINTER_OUTSIDE_BASE, not grounded); GTR rule.sides outside its list
  F16 Vibe F11      huge integers (10**400) in a node range, a tolerance or a GTR number raised a raw OverflowError;
                    two finite 1e308 lines summed to inf and printed HOLDS; a node range [-1e308, 1e308] gave a NaN gap
                    and HOLDS; GTR hop steps True, NaN, 100 or huge went in (wrong record length or raw ValueError).
                    Now every number is converted with an overflow check, every interval result must stay finite
                    (BAD_NUMBER), a range too wide to compute is BAD_INTERVAL, and a hop step is a whole number 1-99
                    (BAD_COUNT), checked in check() and in the codec
  F17 Vibe F12      lowercase codes (xof, btc) and codes glued in upper case (kAED, AEDgal, BTCgal) mapped to energy
                    gave HOLDS; 18 Unicode currency signs were missing (U+00A4, U+058F, U+FDFC, U+FFE6, U+1E2FF ...).
                    Now every character Unicode puts in the currency-symbol category (Sc) is money, a code glued in
                    upper case is money, and a code as a piece of a token the case maps is money (NOT_PHYSICAL)
  F18 Vibe F15      the written limit "exponents up to 12" held in calcs but not units: MJ yr^999 scored. Units now
                    keep the same -12..12 limit (BAD_UNIT)
  F19 Vibe V4       closes the known limit put to Vibe: a word the tool does not know, mapped by the case ("loonie":
                    "energy", "widget": "count"), now gives UNIT_UNCONFIRMED, no verdict, CHAIN NOT_SCORED (the
                    chain's own result stays as evidence_verdict). A unit_map entry still answers a token the tool
                    asked about (COP, pound, ton, cal), and that verdict prints "unit map ..." with
                    UNIT_MAPPED_BY_CASE. To score, a case writes the unit in known units
  worked case       Gemini's S3 bunk curtain (cases/gemini_curtain_case_as_received.json): net 1.54 MJ/h vs claim 1.2,
                    HOLDS / HOLDS / HOLDS, no flags, as Gemini hand-traced it; a second family's fix that holds
```

## Shared record: claim against ground, label against ground (GTR)

Owner, 2026-12-19: Gemini's label trace record goes in, "Yes, but it needs to be fixed." Schema origin credited to Gemini
(Google, Gemini family; Perplexity automation route), LBT 1.0.0, JSON and COBOL copybook as pasted; both kept verbatim
in cases/ (gemini_lbt_20261218_as_received.json, gemini_lbt_copybook_as_received.cpy). Changes are Claude's, C1-C11.

```text
SAME MOVE, TWO WAYS
  fix claim   claimant's count (measured)  vs the claim (tolerance, lower_only)  ; discarded = lines left out of the
              claimant's count ; restored = put each back, re-score
  label       measured value               vs the rule (tolerance, two_sided)   ; discarded = dimensions the rule
              throws away ; restored = put each back, re-score

ONE DEFINITION (ground_record.FIELDS) -> JSON shape · COBOL copybook GTR.cpy · fixed-width codec (round trip tested;
  cobol/read_gtr.cbl compiled with GnuCOBOL 4.0 early and read the Python-written record field for field, 2026-12-19)

CHANGES TO LBT 1.0.0 (each with a test in test_ground_record.py)
  C1  raw pointer must resolve: path opened + sha256 compared; placeholder hashes rejected (as received: sha256("test"))
  C2  tolerance + criterion one structure: sides two_sided | upper_only | lower_only (as received: "±15" vs "> 15m")
  C3  discretion located: set_by, set_at, dims_chosen_by (as received: "deterministic", no rule-setter)
  C4  restored re-score per discarded dimension and all known together (as received: weather 14 m noted, not re-scored)
  C5  measured value and margin separate (as received: margin_value "+16m" was the measured value; margin is +1 m)
  C6  label_side replaces collapsed_to ("inside" of what was not stated)
  C7  every hop kept (COBOL as received kept only the last; the hop-1 rename was lost)
  C8  discarded dimensions as a table with effect, tag, source
  C9  COBOL: 88-levels, tolerance / boundary assumption / collision notes added, hops OCCURS DEPENDING ON at the
      record's end (standard COBOL: one variable table, last), other tables fixed OCCURS + count, SPACES = VOID
  C10 one definition writes all three forms
  C11 AI_PULLS (owner's addition): readings a model is likely to slide into near the label; PROPOSED until a run
      shows a model taking it

WORKED: LBT-20261218-0001 "non_compliant_deviation" (cases/gemini_lbt_20261218_fixed.json, .dat)
  measured 16 m late · tolerance ±15 m · band 1 m (PROPOSED) · status ON_THE_LINE, label collapses it to OUTSIDE
  restored weather (14 m, as the record's own note says) -> 2 m -> INSIDE -> label does not survive -> FLIPS
  road closure, cell dead zone: VOID (not in the record)
  grounded N (placeholder hash) · discretion unrecorded x3 · hop 1 renamed with no recheck · inheritance unchecked
  AI pulls  P1 blame (moral register) · P2 defect (quality-control register) · P3 rule applied so correct (authority)
            P4 two hops agreed (consensus) · P5 driver score (nearest populated bucket)
  pull types come from dispatch/orders/WO-REVIEWPLACE2_items/J1_calibration-patterns.md (nearest bucket; E5 noun
  frozen where a verb runs; Pass 1 unfreeze) and dispatch/orders/WO-TAIL1.md (category demotion)
```
