# RC-001 · Function before recency

```
RETURN  (read first)
  Model WITH repo access (JinnZ2/JinnZ2): post your use of this card back as a PR
    beside this file, with the gate's provenance lines in the PR body:
    Agent, Model, Session, Based-on (this card's id + version).
  Model WITHOUT repo access: return ONE self-contained file (or ONE zip) holding
    your filled output template (section 7) and anything you ran.
    Never pieces the owner has to copy one by one.
```

```
id          RC-001
version     0.8 (2026-12-13; trip-direction height term T1 replaces the flat ladder cost)
status      local draft, not posted
authorship  co-authored: owner (Kavik) states the rule and the field observations;
            Claude (Duet thread session) encodes it and adds the physics links
license     CC0
tags        OBSERVED = owner's field / life observation (channel: voice call 2026-12-13)
            DERIVED  = equation + inputs, from catalhoyuk_roof_entry.json
            SRC      = source opened 2026-12-13
            VOID     = unfilled; kept, not dropped
```

## 1 · Why the card exists

Owner, voice call 2026-12-13 (verbatim):

> "it allows an AI to look beyond the norm of recency because otherwise it is biased very heavily on this norm of recency and anything that doesn't match it is apparently flawed when it designs on the function and the design and what the purpose was of it"

```
failure mode   recency norm used as the reference design
               -> older / other design scored as deviation
               -> deviation read as flaw, primitive, ritual, or inefficiency
               -> function and conditions never asked; avoided costs never counted
fix            design is a solved constraint set: function x conditions -> form
               a form that looks abnormal is a pointer to conditions the reader is missing
```

## 2 · Centre · the replacement-cost ledger

Owner, voice call 2026-12-13: the most helpful part is "all of the comparisons to what today is needed to replace that design. All of the energy that is spent, all of the fixtures that are needed, all of the whatever that is required because that design is not carried over now."

```
method   for each function the older design served for free (by geometry, smoke, placement),
         list what the current norm installs, burns and maintains to get the same function back
         then the reverse: what the older design had to pay to get the current norm's functions
rule     a design is never cheaper than its replacement ledger says; a function "nobody needs"
         is usually a function now bought as a fixture
units    J or kWh per household-year (energy); person-hours per year (upkeep); count (fixtures)
         unsourced -> VOID
```

### 2.0 Culture cost vs culture cost (first), then fixtures vs fixtures (2.1, 2.2)

```
side           culture the design requires (training + vigilance, everyone, for life)   values   tag
ground door    predator safety                                                           VOID     OBSERVED (owner, O10)
               insect safety                                                             VOID     OBSERVED (owner, O10)
               serpent safety                                                            VOID     OBSERVED (owner, O10)
               inclusion / exclusion safety                                              VOID     OBSERVED (owner, O10)
               containment safety                                                        VOID     OBSERVED (owner, O10)
               door-lock safety                                                          VOID     OBSERVED (owner, O10)
roof hatch     none specific to a top opening found so far                               VOID     -
cancels out    fire safety training: both designs need it (O11, G8); on neither side    -        OBSERVED (owner, O11)
```

O10 (owner, OBSERVED, voice call 2026-12-13): "the costs of a door include all of the predator safety all of the insect safety all of the serpent safety all of the uh, inclusion exclusion safety the containment safety all of the door lock safety so you need an entire culture cost of that added on if you want the regular doors"

### 2.1 What a ground door has to buy back (roof hatch + smoke column served these)

```
function served             served by (old design)              replaced today by                         energy   upkeep   tag
F1 child stays in at night  raised ladder, no ground exit       baby gate, child lock, door alarm         VOID     VOID     OBSERVED (owner)
F2 insects stay out         smoke column at the only opening    screens, insect control                   VOID     VOID     OBSERVED (owner)
F3 animals stay out         fire + smoke; no ground opening     closed door, pet door for the ones let in VOID     VOID     OBSERVED (owner)
F4 people stay out          one opening, on the roof            lock, security system                     VOID     VOID     OBSERVED (owner)
F5 smoke leaves             hatch is the chimney (Düring 2001)  chimney / flue, exhaust fan               VOID     VOID     DERIVED
F7 placement height         load arrives from above, set at     floor-to-shelf lift for every item:       VOID     VOID     OBSERVED (owner, O13); DERIVED
                            height on the way down              m*g*h per item, by people
F6 heat stays in            one penetration, top of room        door seals, storm door, added heating:    see D4   VOID     DERIVED
                                                                door + hatch 3,955-11,187 W vs hatch
                                                                231-652 W (winter_mild | winter_cold)
```

### 2.2 What a roof hatch has to pay or buy back (ground door served these)

```
function served             served by (ground door)             roof design pays instead                  energy        upkeep   tag
G-a height per trip         walk in                             priced by trip direction (T1, 2.3):       2.49 kcal     VOID     DERIVED (kcal_climb)
                                                                kcal_climb is the per-climb unit, not     per climb
                                                                a flat cost per entry
G-b loads in and out        carry through, then lift each       GAIN: haul once to an anchor height,      VOID          VOID     OBSERVED (owner, O8, O13)
                            item off the floor (F7)             load comes down the travois to you;
                                                                gravity does the descent; each item is
                                                                set at its height on the way down, so
                                                                the floor-to-placement lift is avoided;
                                                                traverse lines roof to roof
G-c elders, injured         ground access                       assistance, or a second (door) house      VOID          VOID     OBSERVED (owner, O5)
G-d fire exit               the door                            if the roof is burning: out through the   VOID          VOID     OBSERVED (owner, O7)
                                                                walls, taking the house apart (axe)
G-e summer through-draft    door + hatch                        VOID                                      VOID          VOID     DERIVED
G-f CO margin, badly        leaky envelope (door, unsealed      tight envelope: a negligent fire builds   CO: VOID      VOID     OBSERVED (owner, O12)
    tended fire             gaps) dilutes CO                    CO faster; differential only (G8): both
                                                                designs carry CO risk; the door's gain
                                                                is paid as heat loss, already counted
                                                                in F6 / D4 (do not count twice)
```

O7 (owner, OBSERVED, voice call 2026-12-13): with a lot of flammable material on the house, getting out in a fire means going out through the walls, and that means taking the house apart. Costly and unpleasant, and you do have to do it, but you do not die in a house with the opening above; you have to take it apart.

O8 (owner, OBSERVED, voice call 2026-12-13): loads are not a problem. Pulley systems raise and lower loads, including into your own house, and traverse ropes run a network between roofs, so a load goes straight across instead of down, across and back up.

O13 (owner, OBSERVED, voice call 2026-12-13): "you always use the travois ... the most efficient way of you traversing and of getting any kind of loads up or down or across." Entering at ground level you still carry the load in and then have to lift it off the ground to wherever it goes. With the load coming down, you move objects from the travois to where they need to be placed. "When you get up to a certain height or if you have an angle, they just kind of float on in ... hook it up to another side of the cliff, you wrench it up to that side of the cliff, and it'll just come down the Travoy to you." Her word travois here = an inclined carrying line or frame, not only a ground drag. "people don't think about it because they think it's primitive, but it ... really isn't."

Load physics (DERIVED; numbers VOID):

```
door house   E_door = sum_i m_i * g * h_i        each item lifted from the floor to its place
             (h_i = placement height above floor), done by people, every item, every time
roof house   E_haul = M * g * H_anchor            one haul to the anchor (cliff side, roof, mast);
                                                  can be shared across loads and households
             descent along the inclined line: gravity supplies the work; friction and braking
             losses VOID; items leave the line at their placement height -> sum m_i g h_i ~ 0
             for the placement step
result       the roof design converts many human floor lifts into one shared haul plus a
             gravity descent; it is a gain, not a cost (G1), and not "primitive" (G2)
site evidence travois, inclined lines or rope at Çatalhöyük: UNCHECKED (cordage chapter not
             opened; no rope wear on beams found)
```

O9 (owner, OBSERVED, voice call 2026-12-13): fire safety is "like gun safety for anybody that grows up with firearms... comes in from training from birth... literally part of the culture." Fires are rare; when one happens, "you literally have to take your axe and cut through your own wall." (The axe line stays with G-d.)

O11 (owner, OBSERVED, voice call 2026-12-13, correction to v0.4): "a regular door they had they had to learn fire safety too, or they would be burning down more ... It's not a cost that only had the cultures at the rooftop with the rooftop openings." Fire safety training is common to both designs; it cancels and goes on neither side (G8).

### 2.3 Trip-direction term (T1)

O14 (owner, OBSERVED, voice call 2026-12-13): "if you're going down to the marshy ground to get something then ... walking through that and walking back up with whatever load it is yeah you're going to pay that but ... if the majority of your trips are up above you or si- along the sides ... that is definitely a cost you'd be willing to pay."

```
rule         the cost of height depends on where each resource trip goes, not on the height itself
equation     E_height = sum_c  n_c * [ max(0, h_entry - h_resource_c) * kcal_per_m_loaded + W_soft_c ]
(DERIVED)      loaded return leg counted; empty or level legs ~0 positive work
               kcal_per_m_loaded = (body_kg + load_kg) * g / eff_muscle / 4184
               W_soft_c = n_c * L_soft_c * (body_kg + load_kg) * g * C_soft / eff_muscle / 4184
               (C_soft, soft-ground walking coefficient: VOID)
               kcal_climb (2.49 kcal, one loaded climb of h_room) is the per-climb unit
trip class   level / sideways (roof to roof, along a slope)   ~flat
             from above (fields, cliff top, canopy)          gravity-assisted travois descent
             down to low ground (marsh)                      walk through soft ground + loaded climb back
counts       n_c for every class: VOID
Çatalhöyük   fuel: wood and dung burned in houses (Shillito et al. 2022, SRC); positions of fuel,
             fields, marsh, clay and water relative to the entry: VOID (no source read gives them)
compare      UNCHECKED, named in a call reply, not verified here: Mesa Verde (fields on the mesa
             top), Tellem / Bandiagara (cliff storage by rope), Korowai (treehouses)
             -> scenario markers M12-M14
```

O12 (owner, OBSERVED, voice call 2026-12-13): with the opening at the top, a fire that is not set or tended correctly can build up carbon monoxide and get people killed more easily. Carbon monoxide builds up in door houses as well, but they had more ventilation through the door and openings not sealed as strongly as the walls, so less propensity for carbon monoxide poisoning; the cost of that is the extra ventilation.

CO differential (DERIVED / SRC / VOID):

```
physics (DERIVED)   steady-state indoor concentration C = C_out + G / Q
                    (G = CO generation rate, Q = air exchange); same fire, lower Q -> higher C
                    Q_hatch 0.0183 | 0.026 m3/s vs Q_door_hatch 0.315 | 0.445 m3/s
                    (winter_mild | winter_cold, from the scenario) -> ~17x less dilution with
                    the hatch alone; G for a smouldering vs well-burning fire: VOID
particulates (SRC)  reconstructed house, 2-3 h mean PM2.5 10,000-45,000 ug/m3 (wood),
                    13,000-60,000 (dung) (Shillito et al. 2022) -- particulates, not CO
CO values           VOID (no measured CO for a roof-entry house opened)
site test           scenario marker M11
```

Rope network (SRC / DERIVED / VOID):

```
physics (DERIVED)   a rope over a beam end or roof edge redirects a load with no wheel;
                    friction costs force (capstan relation T_load = T_pull * e^(-mu*theta) when
                    lowering, T_pull = T_load * e^(mu*theta) when lifting; mu for fibre rope on wood
                    VOID); a sheave lowers that cost but the system does not depend on one
traverse (DERIVED)  roof to roof across a packed block: no descent, no climb, no ground crossing
                    -> load handling sits on the roofscape, the same surface people walk
fibre (SRC)         woven textiles at Çatalhöyük are made of local oak bast, not flax
                    (Rast-Eicher, Karg & Bender Jørgensen 2021, Antiquity 95; abstract opened
                    2026-12-13); a chapter titled "Textiles, cordage and basketry from
                    Çatalhöyük" (Bender Jørgensen, Rast-Eicher & Wendrich 2021) exists, contents
                    not opened -> cordage findings VOID
beam / rope wear    VOID: no report of rope wear on beams, roof edges or hatch frames found
true pulley date    not stated (no source opened)
```

Site record on fire (SRC / DERIVED):

```
burned buildings     Building 52: occupation "ended with a high-temperature fire"; intent studied,
                     not settled (Oxford, 'Arson or accident? The burning of a Neolithic house at
                     Çatalhöyük', abstract opened 2026-12-13)
                     Building 45: severe fire in side room Space 238 "had baked the surrounding
                     mudbricks"; main room Space 228 largely spared; charred timber fallen on the
                     floor (Çatalhöyük 2004 Archive Report ar04_11, opened 2026-12-13)
wall breach to exit  VOID: neither source reports a breach cut to get out; infant skeletons in
                     B45 are graves, not linked to the fire in the report
geometry (DERIVED)   packed blocks have separate abutting walls (1999 Archive Report); a breach
                     through a party wall opens into the neighbour's house, not outside;
                     crawl-holes already join rooms inside a house (B45 gap 1.49 m)
```

## 3 · Trigger

```
fire when      a structure, tool, layout or practice looks abnormal, awkward,
               inefficient or "wrong" against today's norm
               (example: no door at ground level; entry through the roof)
also fire      when the reader's own default design is about to be used as the baseline
```

## 4 · Steps (in order; step 4 is locked until 1-3 are filled or marked VOID)

```
S1  NAME THE CURRENT NORM
      what the reader treats as normal; where; since when (source, else VOID)
      is the history of the norm monotone? (old -> new) or does it come and go?
S2  FUNCTION AND CONDITIONS OF THE OTHER DESIGN
      what it does; under which conditions (climate, hazards, neighbours, who lives
      there, fuel, materials, labour); who uses it (age, ability)
S3  REPLACEMENT-COST LEDGER, BOTH DESIGNS  (the centre; section 2)
      for each function the other design served: what the current norm installs,
      burns and maintains to get it back; then the reverse direction
      for EACH design: costs paid, costs avoided, gains
      units for every number; unsourced number -> VOID
      the reader's own norm gets the same ledger (its costs are not zero)
S4  COMPARE
      only now; same boundary for both (same household, same season, same hazards)
      output: under which conditions each design wins; where the boundary sits
```

## 5 · Guards

```
G1  SYMMETRY      count gains as well as costs for both designs.
                  Worked miss (this scenario, PH2/PH8): the physics priced a door's
                  winter heat cost and none of its gains; reports then showed doors
                  wherever a wall faced open space. The ledger was one-sided.
                  Second miss (v0.2 of this card): "loads up and down the ladder" was
                  entered as a cost without checking whether the culture had already
                  engineered it away. It had: rope lifts and roof-to-roof traverses (O8).
                  Before entering a cost, ask whether a practice already solves it.
                  Third miss (v0.3-v0.6): loads were then booked as "solved, neutral". They
                  are a gain: the travois brings each item down to its placement height,
                  while the door house still lifts every item off the floor (O13, F7, G-b).
G2  NO RESIDUAL BIN  "ritual", "primitive", "symbolic", "status" are not answers
                  until S2-S3 are filled; they are what is left when function is unasked.
                  Owner on the travois: "people don't think about it because they think it's
                  primitive, but it ... really isn't" (O13).
G3  NON-MONOTONE HISTORY  do not assume old -> new = worse -> better.
G4  PACKAGES      two designs can coexist for different users (see 6.4).
G5  CONDITIONS TRAVEL WITH THE FORM  a design compared outside its conditions
                  is a different design.
G6  NORM IS DATA  the current norm is one solution to current conditions,
                  not the reference all others deviate from.
G7  CULTURE COST  count culture-level costs (training, vigilance, habits everyone
                  must carry) on BOTH designs, not just hardware: door-side safety
                  culture (O10) against whatever is specific to the top opening; then fixtures.
G8  CANCELS OUT   a cost both designs pay goes on neither side. Before assigning a
                  cost, check whether the other design pays it too.
                  Worked instance (v0.4 of this card): fire-safety training was booked as
                  a roof-entry cost; door cultures need it too or they burn down more (O11).
                  Same family as the G1 misses: PH2/PH8 (door gains uncounted) and v0.2
                  (load cost already engineered away by rope networks, O8).
                  Partial cancel (v0.6): carbon monoxide risk is on both sides; only the
                  margin goes on the roof side (G-f), and the door's matching cost is the
                  heat loss already in F6, not a new line.
```

## 6 · Worked case · roof entry vs ground door

### 6.1 S1 · current norm

```
norm            ground-level hinged door, locked; in the training corpus it is the default house
history (SRC)   not monotone at this place:
                  Boncuklu Höyük (9 km, 8300-7800 cal BC)  ground doorways
                  Çatalhöyük level VIII                     open settlement, doors (Düring 2001)
                  Çatalhöyük VII-VIA (packed)               roof entry, ladder; doors only on free faces
                  Çatalhöyük V-II / late TP (B.61, B.62)    streets, ground doors (Düring 2001; Marciniak 2019)
                sequence = door -> roof -> door, set by spacing and conditions, not by date
```

### 6.2 S2 · function and conditions of roof entry (owner, OBSERVED)

```
O1  placement-led building: a cliff dwelling near a spring that draws cougars and bears
    is entered from the cliff top, not the ground
O2  a sturdy wigwam can be entered through the top
O3  child containment: raise the ladder and toddlers cannot get out or wander at night;
    the fire is the one hazard left, and children learn fast to stay away from it
O4  no wild animal wants to come in where there is fire or smoke; insects do not either
O5  two designs may have coexisted: a ground-door house for people who need assistance
    (elders, injured), which costs more energy in guarding; roof entry for the rest;
    young children would not be raised in the ground-door house
O7  fire: with flammable material on the house, the way out is through the walls,
    taking the house apart; costly, not deadly (see 2.2, G-d)
```

DERIVED links (Claude, from the scenario file):

```
D1  roof hatch = smoke exit = entrance (single penetration);
    Düring 2001 (SRC): "the ladder entrance would simultaneously act as a chimney"
D2  with the ladder raised, exits for a non-climber = 0; room height h_room 2.8 m (ASM)
D3  the oven/hearth sits under the hatch (south side, Düring 2001), so the one remaining
    hazard is at the exit path
D4  heat: hatch alone vs door + hatch, winter_mild | winter_cold
      P_vent_hatch    231 | 652 W
      P_vent_door   3,955 | 11,187 W     (17.2x)
      curtained door  867 | 2,453 W      (3.76x)
```

### 6.3 S3 · energy ledger

```
                          GROUND DOOR (norm)                     ROOF HATCH + SMOKE COLUMN
costs paid                containment + exclusion stack (O6)     ladder climb per entry (2.49 kcal, DERIVED)
                                                                 fire exit through the walls (O7)
                          winter air exchange (D4)               loads: GAIN, travois descent (O13)
                                                                 access for elders/injured: high (O5)
costs avoided             climb                                  O6 stack (below), most of D4
gains                     ground access for loads, elders,       containment by geometry (O3, D2)
                          injured; summer through-draft          smoke barrier to insects/animals (O4)
                          (G1: these were missed in PH2/PH8)     one opening to guard
conditions favouring      free wall face; open space; mobility   packed blocks (no free face); cold season;
                          needs                                  ground hazards; young children
```

O6 · containment and exclusion stack paid because of the ground door (owner, OBSERVED; each value VOID):

```
item                 does                      energy / labour / material   source
baby gate            keep child in             VOID                          OBSERVED (owner)
child lock           keep child in             VOID                          OBSERVED (owner)
door alarm           detect exit at night      VOID                          OBSERVED (owner)
screen               keep insects out          VOID                          OBSERVED (owner)
pet door             let animal in/out          VOID                          OBSERVED (owner)
lock                 keep people out           VOID                          OBSERVED (owner)
security system      detect people             VOID                          OBSERVED (owner)
insect control       kill / repel insects      VOID                          OBSERVED (owner)
```

### 6.4 S4 · compare

```
packed block, winter, young children      roof hatch wins: one opening, containment and
                                          exclusion paid by geometry and smoke
free wall face, open space, elders/injured ground door wins; the guarding cost is paid
                                          for access (O5)
evidence fit (SRC)                        doors appear wherever a free face existed (PH2, PH8
                                          failed); the choice tracks conditions, not era
open (VOID)                               does the two-design package (O5) show in burials?
                                          -> scenario marker M8; avoided-cost marker M9
```

## 7 · Output template for a reader applying RC-001

```json
{
  "card": "RC-001",
  "structure": "VOID",
  "S1_norm": {"norm": "VOID", "normal_since": "VOID", "source": "VOID", "monotone": "VOID"},
  "S2_other_design": {"function": "VOID", "conditions": ["VOID"], "users": ["VOID"]},
  "S3_replacement_ledger": [
    {"function": "VOID", "served_by_other_design": "VOID", "replaced_today_by": ["VOID"],
     "energy_J_per_household_year": "VOID", "upkeep_person_hours_per_year": "VOID", "tag": "VOID"}
  ],
  "S3_ledger": {
    "design_A": {"costs_paid": ["VOID"], "costs_avoided": ["VOID"], "gains": ["VOID"]},
    "design_B": {"costs_paid": ["VOID"], "costs_avoided": ["VOID"], "gains": ["VOID"]},
    "units_and_tags": "every value carries units and one of OBSERVED / SRC / DERIVED / ASM / VOID"
  },
  "S4_compare": {"boundary": "VOID", "A_wins_when": "VOID", "B_wins_when": "VOID"},
  "guards_checked": {"G1": "VOID", "G2": "VOID", "G3": "VOID", "G4": "VOID", "G5": "VOID", "G6": "VOID", "G7": "VOID", "G8": "VOID"},
  "S3_culture_cost": {"design_A": ["VOID"], "design_B": ["VOID"]}
}
```

## 8 · Machine block (referenced by scenarios as reasoning_cards[].id)

```json
{
  "id": "RC-001",
  "name": "function before recency",
  "version": "0.8",
  "date": "2026-12-13",
  "origin": "owner (Kavik), voice call 2026-12-13; encoded by Claude, co-authored",
  "trigger": [
    "structure, tool, layout or practice looks abnormal against today's norm",
    "the reader's own default design is about to be used as the baseline"
  ],
  "steps": [
    {"id": "S1", "do": "name the current norm, where, since when (source or VOID); test whether its history is monotone"},
    {"id": "S2", "do": "list the function and conditions of the other design, and who uses it"},
    {"id": "S3", "do": "replacement-cost ledger, both directions: for each function the other design served, the fixtures, energy and upkeep the current norm spends to get it back; then costs paid, avoided and gains for each design; units on every value; unsourced -> VOID", "centre": true},
    {"id": "S4", "do": "compare on an equal boundary; output the conditions under which each design wins", "locked_until": ["S1", "S2", "S3"]}
  ],
  "guards": {
    "G1": "symmetry: gains and costs for both designs",
    "G2": "no residual bin (ritual, primitive, symbolic, status) before S2-S3",
    "G3": "history may be non-monotone",
    "G4": "designs can coexist as a package for different users",
    "G5": "conditions travel with the form",
    "G6": "the current norm is data, not the reference",
    "G7": "count culture-level costs (training, vigilance) on both designs, not just hardware",
    "G8": "a cost both designs pay cancels and goes on neither side; check the other design before assigning"
  },
  "terms": {
    "T1": "height cost weighed by trip direction: sum over trip classes of trips x loaded vertical gain x kcal_per_m_loaded, plus soft-ground walking; level ~flat, from above gravity-assisted, down to low ground pays"
  },
  "centre": "replacement-cost ledger (section 2): functions F1-F6 bought back by the ground door; G-a to G-e paid by the roof hatch, incl. fire exit through the walls (O7); loads are a roof-side gain: travois / inclined line, gravity-fed placement (O8, O13); door-side culture cost (O10); fire-safety training cancels (O11, G8)",
  "worked_case": "scenarios/catalhoyuk_roof_entry.json (FR-002), markers M8-M14; term T1",
  "tags": ["OBSERVED", "DERIVED", "SRC", "ASM", "VOID"]
}
```

## 9 · Sources opened 2026-12-13

```
Düring, B.S. 2001. Social dimensions in the architecture of Neolithic Çatalhöyük.
  Anatolian Studies 51: 1-18.
Marciniak, A. 2019. A history of the house at Late Neolithic Çatalhöyük (TP Area).
Oxford School of Archaeology: 'Arson or accident? The burning of a Neolithic house at
  Çatalhöyük, Turkey' (Building 52), abstract page.
Çatalhöyük 2004 Archive Report, ar04_11 (Building 45).
Rast-Eicher, A., Karg, S. & Bender Jørgensen, L. 2021. The use of local fibres for textiles
  at Neolithic Çatalhöyük. Antiquity 95 (abstract).
Çatalhöyük 1999 Archive Report (abutting walls, crawl-holes).
Boncuklu Höyük ground doorways: as recorded in catalhoyuk_roof_entry.json readings.
```
