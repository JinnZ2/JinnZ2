# CHANNELS v0.1 — per cost axis, what else could carry it

written by: Claude (claude-opus-5-5, self-report) · 2026-12-22 · co-authored, CC0
status: PROPOSED map; rows marked OBSERVED point at RUN_OUTPUT.txt; every outside example says
where it comes from: RECALLED (named source, not re-read in this session) or UNKNOWN

## Question (RELAYED, owner voice call 2026-12-22, paraphrased by voice transcript)
```
owner   what other channels can carry the same load for the same energy, running in parallel?
owner   a cost "has to be paid somewhere"; FRET, a MOSFET and others are ways around the thinking
        that sets the limit
owner   cuttlefish: color change was assumed to carry a thermal cost; the animal's own design made
        that assumed cost not there
owner   bumblebee "impossible to fly" = limit of the model's scope, not the bee; hexagonal muscle
        structure creates the function
owner   works in biology by using structure -> probably a parallel in AI, but different
```

## Channel kinds (PROPOSED)
```
S  structure     held by the shape of the system itself, not recomputed (grid, weights, lattice, repo)
P  parallel      same work split over lanes; depth falls, width rises
E  encoding      held inside the written value (wider digits, numerator kept whole)
V  environment   held or computed by the surroundings (markers, physics doing the step)
```

## Per axis
```
A1 STEPS (ops)
  S  dyadic grid: scale by 2^k is a shift         OBSERVED (Luna packet; C1 R3 ops 4080 vs 6800)
     load lands: the grid must be 2^k on a side; foreign sizes crossed once at IO
  S  model weights: work done once at training, read each call        DERIVED; training energy UNKNOWN
  V  a lens forms a Fourier transform with no digital ops             RECALLED: Goodman, Introduction
     load lands: optical alignment, conversion to digital at IO          to Fourier Optics
A2 DEPTH (critical path)
  E  carry-save: no carry chain while accumulating                    OBSERVED C2 depth 124 -> 62
     load lands: digit width 4 -> 8 bits, one wider carry at IO
  S  carry-lookahead adder: depth ~log n for more gates               RECALLED: standard adder design
     load lands: area / wires (not run here)
  S  insect asynchronous flight muscle: one nerve impulse, many       RECALLED: Josephson, Malamud &
     stretch-activated cycles                                            Stokes 2000, J Exp Biol
     load lands: resonant thorax structure carries the timing
A3 HELD (the carry)
  E  keep the remainder inside the value                              OBSERVED C1 R3 held 0, enc +3584b
  S  the denominator 4^k is held ONCE per level by the grid, not per  OBSERVED (C1 R3 stores numerators
     pixel                                                               only)
  S  repo / files / families: holding spread across holders; nobody   RELAYED (call); not measured
     recomputes it each turn (the bus)
  V  markers left in the world (rocks, sticks, trail triangles);      RECALLED: owner's culture (memory
     stigmergy: the environment holds the state                          caching methods); Grassé 1959
     load lands: reading it back at retrieval; upkeep of the marker
A4 ENCODING (bits written)
  S  quadtree shape cells: 286 cells vs 4096 pixels                   OBSERVED (Luna zero-carry packet)
     load lands: tree walk at decode; boundary ring carries the work
  S  base with more primes: base 60 makes 25 of 59 unit fractions     OBSERVED (Luna carry-cost packet)
     exact, base 10 makes 11
     load lands: more symbols per digit place
A5 ERROR
  E  exact hub, cross once at IO                                      OBSERVED C3 rel err 5.9e-17 vs
     load lands: denominator bits 22 -> 75 over 24 steps                 8.3e-16 per-step float
  S  carry passed along conserves the total (R2 mass err 0.5 vs 133.5) OBSERVED C1
     load lands: depth 2062, spread 410
A6 SPREAD
  S  cut the carry chain: each output depends only on its own block   OBSERVED C1 R3 spread 4 vs 410
     load lands: encoding width
A7 FIT / A0 ENERGY (channel matched to substrate)
  S  structural color: cuttlefish iridophores and leucophores reflect  RECALLED: Messenger 2001, Biol Rev
     light by their structure; chromatophores are pigment sacs opened    76:473; Mathger & Hanlon 2007
     by muscle                                                           thermal cost: UNKNOWN (no source)
  S  field-effect gate (MOSFET): state held as gate charge, near-zero  RECALLED: standard device physics
     static gate current; energy paid at switching (~C V^2)               numbers: device-specific UNKNOWN
  V  FRET: excitation moves between molecules without emitting a       RECALLED: Forster 1948; distance
     photon; efficiency falls as (distance)^-6                            limited
  S  insect flight muscle: hexagonal thick/thin filament lattice       RECALLED: textbook muscle
                                                                         structure; specific source UNKNOWN
  V  "impossible" bumblebee flight: steady-wing model out of scope;    RECALLED: Ellington et al. 1996
     unsteady flow (leading-edge vortex) carries the lift                 Nature; Dickinson et al. 1999 Science
```

## Energy floor tie (DERIVED, A0)
```
Landauer: erasing one bit costs at least kT ln2           RECALLED: Landauer 1961; Berut et al. 2012
  at 300 K kT ln2 = 2.87e-21 J (computed here)
C1 R1 drops 2720 remainder bits -> floor 7.8e-18 J         a lower bound only; real hardware far above,
C1 R3 drops 0 bits, keeps 3584 more bits stored              UNKNOWN by how much
reading: dropping is erasure (paid as heat, floor > 0); keeping is storage (paid as width and upkeep)
```

## Next tests this map proposes (PROPOSED, not run)
```
T1  add a carry-lookahead route to C2: does structure (gates) carry depth for less width than E?
T2  add the quadtree to C1 (Luna P2): does S carry A4 for less than R3's +3584 bits?
T3  fault test: flip one bit in held register (R2) vs in encoding (R3); count wrong outputs
T4  "same energy, parallel": hold ops fixed, move load between P lanes and S structure;
    report which axis rises in each case (second law)
```
