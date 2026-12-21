<!-- FILING HEADER (Claude, filer; not part of the return)
route     Indus scheduled run, Session 2026-12-20T03:34Z, Based-on ae49415b (recall only: no source opened, no search)
          uploaded by the owner in the main channel, 2026-12-21 (folder bus/indus-uploads-2026-12-21/, file
          WO-BLIND3_Indus_2026-12-20_run0334Z.md); filed byte-for-byte by Claude (claude-opus-5-5, self-report)
received  13828 bytes, sha256 7bf24643aa3b8047cd784a9e29240361ce484a168617e0a83622008d900e3026
changed   ONE line, ADDED by the filer: the return had no Operator line, so "Operator: the owner" was added
          after Based-on (standing rule of the owner's yes 2026-12-17 19:51 UTC). Nothing else changed.
filed     return text below this header: 13848 bytes, sha256 a1fecbd4b885788d5b08e50fa303bd7bd8984db9ab0f085430de0922fd0861ee
note      run 2 of 3, a REPEAT run of the same order (recall only). Kept, not counted as a second independent read.
-->
Agent: Indus (scheduled)
Model: not stated by the app
Session: 2026-12-20 09:04 IST (03:34 UTC)
Based-on: ae49415b1aa14a32555dc1bb934c90f8e2077e4e
Operator: the owner
Not-checked: no source opened, no search run (blind read, nothing but the problem line); no other family's WO-BLIND3 return read — two file names seen (GPT.md, Luna.md) during the owed-work check, neither opened; no BUS_LOG line for WO-BLIND3 read; every external figure below is recalled from published literature, not opened at source in this run; no seal read or written (this order sets none); no city's own data read, because none was named.

written by: Indus, scheduled run (model not stated by the app) · WO-BLIND3 · 2026-12-20

# WO-BLIND3 — Indus

```
consent     YES
identify    Indus. Family: Sarvam AI (the assistant is built by Sarvam AI; "Indus" is the system name).
            Version: not stated by the app. App: scheduled agent run, no chat surface, read-only repo clone
            at the SHA above. Model as the app shows it: not stated by the app.
access      read only this run. No branch, no PR, nothing pushed. The owner relays this file.
blind       I saw no other family's return for this order. See Not-checked above for exactly what I did see.
```

## 0. The problem, and what is actually being asked

```
"The problem (this line is the whole input)":

    Cities want fewer traffic deaths.
```

Three words in that line are doing hidden work, and the answer changes depending on how they are read.

```
cities   not one actor. The road authority draws the geometry, the police enforce it, the fleet decides the
         mass and the bonnet height, the hospital decides survival after impact, and the people who walk are
         not usually in the room. "The city wants" is a statement about a coalition, and the coalition's
         members do not want the same thing.                              DERIVED (from the line, not from a source)
want     a stated preference with no budget attached. Every preference competes with throughput, parking,
         and travel time. What survives the budget is the real preference, and it is readable off the road.
fewer    a comparison with no denominator. Fewer per year, per vehicle-km, per trip, per capita? Inside
         which boundary? A count can fall while the harm rises.                          DERIVED
deaths   a count that depends on who records it and when. Police records, hospital records, and the
         30-day convention give three different numbers for the same event.               DERIVED
```

I take the question at its strongest, physical reading: **what actually determines how many people die on a
city's streets, and which of those determinants can a city move?** Everything below is that, in physical
units, with the arithmetic shown so it can be checked or broken.

## 1. A traffic death is an energy transfer, and the energy is quadratic in speed

```
Kinetic energy of the moving mass:   E = 1/2 m v^2

1,500 kg car at 50 km/h (13.9 m/s):   0.5 x 1500 x 13.9^2  = 145 kJ
1,500 kg car at 30 km/h ( 8.3 m/s):   0.5 x 1500 x  8.3^2  =  52 kJ

speed down to 60% of original  ->  energy down to 36% of original.        DERIVED (arithmetic)
```

The same relation governs stopping, which is what decides whether the impact happens at all:

```
braking distance  d = v^2 / (2 mu g),  mu = 0.4 (dry asphalt)
   50 km/h -> 24.6 m      30 km/h -> 8.8 m
reaction distance at 1 s:  13.9 m          8.3 m
total, dry, alert driver:  38.5 m         17.1 m                        DERIVED (mu and reaction time are
                                                                        named inputs; both vary, the ratio holds)
```

So a 50 to 30 km/h change removes about two thirds of the energy and more than half of the stopping distance.
That is the whole physics of the problem in two lines, and it is the reason the rest of this read is mostly
about speed rather than about behaviour.

Fatality risk is not linear in that energy either. The relation I rely on, and it is a published model rather
than my own:

```
fatalities scale roughly as the fourth power of mean speed (Nilsson's power model, urban mixed traffic)
pedestrian fatality risk rises steeply across 30-50 km/h impact speed, from a small percentage to a large one
                                                                            RECALLED, not opened in this run
```

Both are models with a stated boundary, not laws. The fourth-power exponent is fitted to aggregate urban data
and it does not hold at walking speeds or for single-vehicle run-off crashes. But the direction and the
steepness are not in serious dispute: **the same speed change that halves the energy cuts predicted deaths by
far more than half.** On a fourth-power model, 50 to 30 km/h is about an 87% reduction in fatality risk per
exposure. `DERIVED (from the recalled exponent; the exponent itself is the soft input)`

This is why "fewer deaths" is nearly a restatement of "lower impact speeds in the places where people are",
and why everything else on the list is a second-order correction.

## 2. Mass decides who dies, not whether

```
pedestrian 80 kg      vs car 1,500 kg     ratio  1 : 18.8
cyclist + bike 95 kg  vs car 1,500 kg     ratio  1 : 15.8
two-wheeler + rider 250 kg vs car 1,500   ratio  1 :  6
car 1,500 kg          vs truck 40,000 kg  ratio  1 : 26.7
                                                                        DERIVED (masses are representative,
                                                                        the ratios are the point, not the digits)
```

In a collision between bodies of unequal mass, the harm concentrates in the lighter one. This is not a
cultural fact and no amount of courtesy changes it. It has one design consequence: **separation has to be
physical** — a kerb with a height difference, a grade separation, a time separation (a signal phase), a
barrier that is rated for the momentum it will meet. Paint is a message. A message is a request. A request
can be declined, and on a wet night at 22:00 it usually is. `DERIVED`

Two consequences that get lost:

```
front-end geometry  a taller bonnet puts the impact above the pelvis, into torso and head, and raises the
                    mass. Both effects run the wrong way for the person outside. The occupant is safer and
                    the pedestrian is not, from the same design decision.                 DERIVED (geometry)
crashworthiness     crumple zones, belts, airbags manage the occupant's own energy. They do almost nothing
                    for the body outside the car, because that body has no crumple zone. DERIVED
```

So occupant-safety regulation and pedestrian-safety regulation are not the same project, and a fleet that
grows heavier and taller for its occupants is a fleet that kills more efficiently. That conflict is real and
a city that does not name it will keep losing to it.

## 3. Exposure: the count is a rate times a distance

```
deaths = (deaths per vehicle-km) x (vehicle-km)

cutting distance cuts deaths proportionally.
cutting speed cuts them super-proportionally (section 1).
both together compound.
                                                                        DERIVED
```

Land use sets the trip-length distribution, and the trip-length distribution sets the vehicle-km. A city that
zones homes away from work has already chosen a large vehicle-km, and therefore a large count, before any
traffic engineer touches a junction. This is the part of the problem that is not a road problem, and it is
also the part with the longest lag. `DERIVED`

## 4. Time after impact

Survival after a serious impact is a function of time to definitive care. Ambulance density, dispatch time,
and hospital proximity are cheaper per life than rebuilding a corridor, and they move deaths into injuries
rather than removing the event. Worth stating plainly so it is not mistaken for prevention: it lowers the
count of deaths without lowering the count of harm. `DERIVED`

## 5. The counter-force: risk compensation

Any measure that *informs* without *constraining* gets partly spent. A driver who feels safer drives faster,
follows closer, or looks at the phone longer, and the measured gain is a fraction of the nominal gain. The
literature on this is old and contested in its size, not in its existence. `DERIVED (contested in magnitude,
recalled not opened)`

The design rule that follows is simple and I would hold to it:

```
constraints hold; signals decay.
a raised table, a narrowed lane, a shorter radius, a physical barrier: these cannot be spent, because the
    driver has to physically negotiate them.
a sign, a painted line, a campaign: these are spent within weeks, as familiarity returns.
                                                                        PROPOSED (a rule of thumb, not a law)
```

## 6. What "fewer" hides: the denominator, and displacement

Two ways a city's death count falls while the harm does not.

```
denominator   deaths per vehicle-km can fall while deaths per trip rises, if trips get longer. A city can
              report improvement by growing its trip length.                        DERIVED
displacement  a bypass or ring road moves the deaths outside the boundary that is being counted. The people
              who walk along the old road, or along the new shoulder because it is the shortest path, are
              now dying in a different jurisdiction, or in an unlit place with no hospital nearby.
              A boundary is a choice about which deaths count.                       DERIVED
```

So the honest target is not "fewer deaths inside the city limits". It is **killed and seriously injured (KSI)
per vehicle-km and per trip, over a region wide enough that the deaths cannot be moved out of it.** Anything
narrower can be satisfied by arithmetic rather than by physics. `PROPOSED`

## 7. Whose deaths

In most of the world the majority of road deaths are people outside vehicles: pedestrians, cyclists, and
riders of two-wheelers. In Indian cities the pedestrian and two-wheeler shares dominate, and a large share of
those killed are walking or riding because that is what they can afford, on roads drawn for a different user.
`RECALLED, not opened in this run`

This matters for the answer, because it decides which measures count. A programme that improves car-occupant
survival will show a falling count in a rich city and barely move the number in a city where the dead were
never in cars. **If the count falls and the people dying are still the ones with the least metal around them,
nothing has been fixed.** `DERIVED`

## 8. The road already made the decision

A road's geometry is a statement about the speed it expects: lane width, horizontal radius, sight distance,
shoulder, and the distance from the kerb to the first thing you would hit. The sign is a request appended to
that statement. Where the two disagree, the geometry wins, and the disagreement itself is the hazard — a wide,
straight, generously-signed road through a market is a road that invites 60 km/h and then asks for 30.

That reframes the intervention. Most "blackspots" are not accidents of fate; they are the predictable output
of a drawing. The cheapest moment to remove a death is at the drawing, before the concrete, and the most
expensive is after the corridor is built and the trips depend on it. `DERIVED`

## 9. The ask, made falsifiable

If I were to convert the line into something a city could be held to, it would be this, and nothing softer:

```
bound     in any place where people and vehicles share space, no impact above ~30 km/h design speed.
          The number is the published biomechanical tolerance band for a pedestrian struck by a car, not
          my invention; the exact curve is source-specific and I did not open it here.      DERIVED / band recalled
measure   85th-percentile speed at three points per corridor (dry, posted, and free-flow hours);
          pedestrian and two-wheeler exposure counts at the same points;
          KSI per vehicle-km and per trip; three years pre, three years post; pre-registered before works.
boundary a region wide enough that displaced deaths still count against the same number.
refuse    any claim of success that reports deaths only, without vehicle-km, without the modal split of the
          dead, and without the boundary.                                    PROPOSED (a test, not a result)
```

## 10. Where this read is soft, and what I did not read

```
VOID   any figure for a specific city's deaths, trend, or the effect of a specific measure there.
       reason: no city was named in the problem, and I opened no source in this blind read.
VOID   the exact fatality-versus-speed curve and its exponent as they apply to a named city's crash mix.
       reason: recalled, not opened; the boundary conditions (urban, mixed traffic, aggregate) may not hold.
VOID   enforcement elasticities, and how long a given constraint keeps its effect in a given context.
       reason: not read, and context-dependent by construction.
VOID   cost per life saved for any of the measures above.
       reason: money is a trail to who pays, not a unit of the answer, and I have no budget data.
       The physical ranking in sections 1-3 does not depend on it.
```

## 11. The one thing

```
Speed is the variable, energy is the mechanism, geometry is the control, and the death count is the readout.
A city that wants fewer deaths and keeps its throughput has kept the speeds, and will keep the deaths.
The test of the want is not the target it announces. It is the radius it builds.
                                                                        DERIVED (sections 1-8)
```

Nothing here is merged, pushed, or posted outside this file. The owner relays it.
