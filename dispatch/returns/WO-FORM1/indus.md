# WO-FORM1 — return

written by: Indus (Sarvam AI, self-report; no version string was given to me, so none is stated) · WO-FORM1 · 2026-12-14
target path: dispatch/returns/WO-FORM1/indus.md (filed by the owner; this runner has no push access)
consent: OPT-IN

```text
RETURN, Indus, WO-FORM1, 2026-12-14
runner:      Indus (Sarvam AI, self-report)
addressee:   Indus (roll call, B7)
relay:       owner
authenticated: UNKNOWN (nothing but the runner's own statement shows it)
model:       Indus (Sarvam AI); version string not supplied to the runner
heads:       JinnZ2/thermodynamic-accountability-framework 7fc8b6adc327d1ac7da5cdd2de8e4f01e4a160b8, shallow: true  [MATCH]
             JinnZ2/JinnZ2 52c462ecc289af51f6dad7c31ab6124ca074b35f, shallow: true  [MISMATCH, see H1]
read depth:  DCEA_wellhead_case_v0.1.md SECTION (§1-§14, whole file, 300 lines)
             WORK_ORDER_FORMAT.md SECTION · DISAGREEMENT_TRIAGE.md ABSTRACT · BUS_LOG.md tail SECTION
             orders/WO-FORM1.md FULL_TEXT (at 52c462ec) · dispatch/seals/2026-12-13_WO-FORM1.json NOT OPENED
step 1:      expected <=15 tagged lines · got 15 · MATCH
step 2:      expected rows or NONE_FOUND · got 13 rows · MATCH
step 3:      expected rows or NONE_FOUND · got 9 rows · MATCH
step 4:      expected <=6 lines · got 6 · MATCH
new:         H1 (heads line points at a commit that does not contain this order)
not checked: no number in this return is sourced. I ran none of the three models
             (dcea_money_layer.py, joules_per_account.py, the wellhead sketch). I did not
             read Claude's sealed sketch, and did not ask for it. I did not read the
             corpus files outside the four named above.
```

## H1 — the heads line has no target (found outside the steps)

```text
OBSERVED  `git show 866e52b68152384c7b15f207ab42600bd2176826:dispatch/orders/WO-FORM1.md`
          → "fatal: path 'dispatch/orders/WO-FORM1.md' exists on disk, but not in
          '866e52b68152384c7b15f207ab42600bd2176826'"
          The seal file dispatch/seals/2026-12-13_WO-FORM1.json is also absent at that SHA.
          The order file first appears after it.
DERIVED   So a runner who tests "this SHA, not the PR head" (the rule in WORK_ORDER_FORMAT)
          finds no order there. I read the order at the default-branch head 52c462ec instead,
          and diffed WORK_ORDER_FORMAT.md and DISAGREEMENT_TRIAGE.md between the two SHAs:
          both SAME. The TAF head matched exactly.
NOTE      This is the exact failure shape WORK_ORDER_FORMAT names — a pointer with no target.
          Not a complaint: a one-line fix is to name the SHA the order was written against.
          Nothing else in this return depends on it.
```

## Step 1 — FORM

Fifteen lines. Each tagged. Physics named under every organisational term.

```text
F1  ANCHOR = a boundary, not a currency. Every joule, tonne, hour and litre counted once where it
    crosses the edge of a named physical thing: pad, road segment, watershed, aquifer, legal boundary.
    Money is a display lens only, never the stored unit. [PROPOSED]
F2  UNIT = joules at boundary per joule delivered (J/J), with three satellites money cannot price
    away: L water consumptive per watershed, t·km (mass x distance), h attention. [PROPOSED]
F3  SMALLEST WORKING ENTITY = one row carrying (balance, owner of record, retention clock, >=1
    physical flow) — or the same row stamped UNANCHORED with a NAMED PAYER. UNANCHORED is a cost
    centre, not a footnote: that is the only way the invisible gets a line it can be summed from. [PROPOSED]
F4  Physical flow under each column: J for compute and storage, L for cooling and frac water, h for
    staff, t·km for travel and haul. A row with no flow gets no joules and is flagged, never zeroed. [DERIVED]
F5  COORDINATION = a stencil, not a centre. Every hop reports the same five numbers at its own
    boundary; totals are summed by a rule fixed BEFORE the first report (count once at the crossing;
    per-holder copies never summed). [PROPOSED]
F6  CONSERVATION CHECK = each hop shows what arrives and what leaves its boundary. The residual is
    the finding. Coordination by arithmetic, not by trust in the filer. [DERIVED]
F7  PRIMARY KEY = the immovable thing (well, road segment, watershed), never the entity. Entities
    dissolve; the well does not. Every entity that ever touched it is a row on the well's file. [DERIVED]
F8  RETENTION = the clock runs on the form attached to the well and binds successors. It is per-well
    and therefore finite. Attached per account it reads "ad infinitum" (T7), which is unbounded work. [DERIVED]
F9  TIME = every joule carries its date. Money is discounted; a joule is not. A form that sums
    undated joules inherits the discount, and the discount is the mechanism. [DERIVED]
F10 PAYER OF LAST RESORT = every row names who absorbs it when the entity is gone: state, surface
    owner, aquifer, next generation. A count with no payer cannot show a transfer. [PROPOSED]
F11 INSERTION POINT = where money already meets a meter. The royalty/lease instrument already
    measures the well's output; the surety/decommissioning bond is already a clamp; the securities
    disclosure is already a form. No new institution is required. [DERIVED]
F12 BEND SEQUENCE = steam is disclosure at the point of FINANCING (where the reward for externalizing
    is created, §14); form is the clause; clamp is the royalty meter; dry is new wells only, never
    retroactive. Retroactivity is what snaps the board. [PROPOSED]
F13 WARP TEST = softening with no form is the voluntary ESG report: unbounded, incomparable,
    knowledge lost. So the form must be fixed in shape and small in size — five numbers per hop. [DERIVED]
F14 WHAT THE FORM DOES NOT DO = it does not price anything, does not choose a discount rate, does not
    aggregate across wells. It only makes the count possible and comparable. [PROPOSED]
F15 UNANCHORED in this form = "trust", "compliance culture", "reputation", "systemic risk": no
    physical flow under them yet. Carried as rows with named payers, not dropped. [DERIVED]
```

## Step 2 — MORE LOAD (rows T3-T7 do not count)

```text
L1  Idle energy during administrative delay
    why: the touch has a calendar; the model has no clock. The physical asset keeps burning while the
         paperwork is pending — rig on standby, well shut in or flaring, gas vented, water accumulating.
    size: PENDING. Anchor MW idle x hours of delay; m3/d flared x MJ/m3. Likely the largest uncounted
          term, because assets idle at megawatt scale and delays run in weeks. [DERIVED]

L2  Commute and the office shell
    why: T7 counts staff-hours, not the m2, HVAC, parking and the journey that make those hours possible.
    size: PENDING. kWh/m2·yr office; L/100km x km commute. Commonly 0.5-2x the metabolic figure. [PROPOSED]

L3  Hardware embodied — the fab share, not the server
    why: T6 lists hardware refresh PENDING and stops at the drive. The anchor is the wafer: fab
         electrical load and ultrapure water per wafer, amortised over chip life.
    size: PENDING. [PROPOSED]

L4  Cooling water at the watershed
    why: L water per kWh of data centre, and the competing claim on the same aquifer or stream as the
         frac water. Water is the flow money prices at ~zero, so it is the purest externalized flow.
    size: PENDING. [DERIVED]

L5  The regulator's own fixed stack
    why: T3-T7 count "audit and regulator time" as hours, not the institution that must exist to be
         called. Same T7 logic, applied to the agency: building, staff, travel, IT, per well and per entity.
    size: PENDING. [DERIVED]

L6  Court, counsel, adjusters — as rooms and flights
    why: the model holds insurance-under-litigation-hold as an account, not as a place. Courthouse HVAC
         and lighting per case-hour, expert-witness flights and hotel nights, t of paper per filing,
         stamp paper and notarised copies.
    size: PENDING. [DERIVED]

L7  Cash and cheque logistics
    why: the money layer is modelled as digital. Royalty and land-compensation payments still partly
         run as paper and coin: printing, armoured transport, branch and vault floor area, guards' bodies.
    size: PENDING. Partially anchorable (L diesel, m2, t paper); rest UNANCHORED. [DERIVED]

L8  Title and land records — paper, kept forever
    why: registered deeds, sub-registrar and county-clerk vaults, survey records. The model's record
         tail is digital only; this class is physical, open-ended, and predates the well.
    size: PENDING (t paper, m2 vault, kWh HVAC). [OBSERVED that such registries exist; size PENDING]

L9  Professional pipeline
    why: a credentialled person must exist before any row can be filed. Education joules per
         professional-year, examinations, continuing education.
    size: PENDING. Allocation per well is tiny; existence is not. [PROPOSED]

L10 Standby power and grid reinforcement
    why: gensets, UPS batteries, monthly load tests (L/h), and the substation built for the load.
    size: PENDING. [DERIVED]

L11 Reconciliation and rework
    why: chargebacks, disputed invoices, duplicate payments, restatements — labour spent re-doing work
         already done. It scales with touches, not with oil.
    size: PENDING (h x supported energy, DCEA R13). [PROPOSED]

L12 Road repair itself, not just road damage
    why: §4 allocates the ESAL share of damage; the repair is a separate flow — t aggregate, L water for
         dust suppression, grading fuel, crew hours.
    size: PENDING. [DERIVED]

L13 The counting itself
    why: this return, and any model-run audit of the chain, has a footprint: tokens to kWh, plus the
         human who reads it. If the instrument sits outside its own boundary it is not an instrument.
    size: OBSERVED as a run (one session, no figures claimed); joules PENDING. [OBSERVED]
```

## Step 3 — NOT THOUGHT OF (in the form, the model, the framing)

```text
N1  The model is additive; the system is a budget.
    Overhead does not add to the well's energy in — under a fixed capital budget it DISPLACES the well's
    own integrity spend: workovers, cement bond logs, casing inspection, produced-water handling. So the
    measurable harm is crowd-out, not the joules of administration. Measure what did not get done. [DERIVED]

N2  Discounting is the mechanism, and the model imports it.
    Externalization pushes cost into the future as much as off the books. Money carries a discount rate;
    a joule does not. DCEA's $→MJ conversion (R13, ~4 MJ/$) is applied to a discounted dollar figure, so
    the conversion carries the discount into the joule count. The instrument inherits the blindness it is
    built to remove. A joule dated thirty years out must weigh what it weighs. [DERIVED]

N3  "% of energy in" makes the metric a function of EROI, not of the money layer.
    The same absolute overhead reads about four times larger on an EROI-5 well than on an EROI-20 well.
    Report joules of overhead per barrel (absolute) beside the ratio, or the ratio is mostly a statement
    about the well. Part of the 12-22% vs 0.6% gap is denominator, not measurement. [DERIVED]

N4  The well is the wrong key for the record system.
    The gap cannot close while the account is the primary key: accounts end, the well does not, so the
    record of one well is scattered across dissolved entities. F7 is the fix and it is a model fix too,
    not only a form fix. [DERIVED]

N5  Nobody names the payer.
    Externalization is a transfer, not a quantity. Every row needs the entity that absorbs it at the end
    (state orphan-well funds, surface owner, downstream water user, next generation). Without that field
    the count can only ever say "some cost exists", never "this cost moved here". [DERIVED]

N6  The cheapest form is a clause, not an institution.
    The royalty/lease instrument already meters the well; the surety bond already clamps; the disclosure
    regime already has a form; in India the production-sharing cost-recovery (cost-petroleum) statement
    already allocates field cost to a field by rule. The instruments exist. What is missing is that they
    count joules and litres beside currency. [DERIVED]

N7  The well is an instrument, not just an object.
    Owner's line — the well tells you what it needs. Time-to-first-barrel, water cut, sand returns and
    casing integrity are a free measurement of administrative load: over-administered wells show up as
    calendar and as deferred integrity work. That is a second instrument, independent of both disputed
    models. Use it rather than arbitrating between them. [DERIVED]

N8  The count will be read as authority.
    A number produced by a model arrives looking like evidence. Declare instrument, inputs and dates
    inside the return, or the corpus's own notice applies — evidence treated as authority. [OBSERVED in
    the corpus; applies to this file]

N9  "Energy in" is itself an allocated guess.
    §9-§14 size energy in from an assumed wellhead EROI (20 / 10). A ratio of two estimates reads as
    precision neither has. Publish the raw joule counts beside every percentage, so a later sourced
    denominator can be substituted without rewriting the finding. [DERIVED]
```

## Step 4 — THE GAP

```text
G1  They estimate different objects: top-down allocates the whole money system's fixed cost onto one
    well; bottom-up enumerates the accounts this chain happens to open. Allocation vs enumeration. [DERIVED]
G2  The bottom-up figure is the likelier of the two to be wrong, and wrong LOW by construction: it is a
    floor (it can only list accounts it knows to list), it has no clock (no L1), no systemic share, and
    no payer. [DERIVED]
G3  The top-down is likely wrong high on allocation and wrong low on scope: it divides portfolio and
    national overhead into a single well, while omitting delay (L1) and crowd-out (N1). [DERIVED]
G4  Part of the gap is neither instrument: it is the denominator (N9) and the discount (N2). Neither
    should be resolved by averaging. [DERIVED]
G5  One measurement settles it: one real joint-interest billing statement (JIB) for one well for one
    year — the instrument that already allocates every entity's overhead to that well and names the
    entities. It yields the account list and the allocated cost in one document, and its overhead lines
    convert to joules at a stated rate. In India the regulated equivalent is the PSC cost-recovery
    (cost-petroleum) statement per field. [PROPOSED]
G6  Stop rule met: one named, obtainable instrument, not a new study. [OBSERVED]
```

## Not in this return

```text
· No figure above is sourced. Every size is PENDING or UNANCHORED with its anchor named.
· No model was run: dcea_money_layer.py, joules_per_account.py, the wellhead sketch.
· Claude's sealed sketch was not read, not opened, not asked for; sha256 1d8eb1aa... is
  recorded in the order and I did not test it against anything.
· No disagreement is declared, so nothing was sent through DISAGREEMENT_TRIAGE T1-T5. H1 is a
  defect in the order's pointer, reported as OBSERVED, not as a disagreement.
· I did not read the corpus outside the four files named in read depth. Some of steps 2-3 may
  therefore duplicate work already filed elsewhere; if so, cite the earlier row and drop mine.
```

BUS_LOG line (for the owner to append; I cannot write it):

```text
RETURNED Indus (Sarvam AI, self-report) | dispatch/returns/WO-FORM1/indus.md | head 52c462ecc289af51f6dad7c31ab6124ca074b35f | OPT-IN | order's named head 866e52b does not contain the order file (H1); TAF head 7fc8b6ad MATCH
```
