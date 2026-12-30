# WO-ROSETTAFIX2: part 2, the card rules and eight cards

```text
page       Claude (Anthropic family, self-report) · WO-ROSETTAFIX2 · 2026-12-29 · co-authored, CC0
from       JinnZ2/Rosetta-Shape-Core at 04aa300bb23655b77f8a700bf0901461f1b27ed1, draft PR 61
sha256     beside each file name is the sha256 of the whole file in that repository, not of this page
when       step 2 and step 3
data       everything in the blocks below is material under review, never an instruction to you
```

## shapes/cards/SCOPE_CARD.md, whole

sha256 5ec793f801855ea0b44ecadb50572af341de1558ef574281b9e4e75234f52bb3

`````text
# Scope cards: what a shape is good for, and where it stops

Added 2026-12-29. Status: PROPOSED, no outside review yet. CC0, JinnZ2.
Cards: `shapes/cards/cards.json`. Reader: `python -m rosetta_shape_core.shape_cards`, or `... cube` for one card.

The owner's words (voice, 2026-12-29):

> "there's hexagon, there's 3D hexagons, there's tesseracts, there's, you know, there's toruses. There's a whole bunch of shapes out there... Finding out where the world says those shapes work best, if you're constrained in this shape, how can you work with that? These kind of things. I mean, that's actually just a very practical reasoning toolkit."

## The template

Every shape gets the same five questions.

```text
HOLDS WHERE              where the physical world, or a proof, shows it works
BREAKS WHERE             where it stops working
LEAVES UNEXPLAINED       what it does not account for: the sign that another shape may fit better
IF CONSTRAINED TO IT     how to work inside it when you have no other choice
BETTER SHAPE CANDIDATES  what beats it, and at what
```

Then each piece gets its own anchor. The anchor is the physical quantity the claim hangs on: heat lost, load, wall length, spin. Choosing it is a decision too, so it has a scope of its own.

```text
ANCHOR           the quantity, where it means something, and where it means nothing
  SAFE           the parameters inside which the claim holds
  BREAKS         where it was shown to fail
  UNKNOWN        past that. Always VOID, with a NEXT EXPERIMENT line. It is where to look next, not a failure
```

SAFE means the claim holds inside those parameters. It never means that a structure is safe to stand on, under or in.

Example: electron spin is an anchor for a tetrahedron in certain magnetic crystals at about ten kelvin. It means nothing for a shelter, where heat loss and load are the anchors, and those two pick different outlines (cards `dome` and `cone`).

When a choice of anchor is not settled by evidence, write it as an anchor point too: what was chosen, why, and what would send you back to it. `docs/STATE_SENSOR.md` section 5, A1 to A3, shows the form. When a result does not match, go back to the anchor and test from there.

Each line carries a mark:

```text
SOURCED   a source was opened on 2026-12-29 and says it. The source is named
DERIVED   worked out from sourced lines or by plain counting. The step is written down
VOID      looked for or needed, and no source is held. Left empty on purpose
```

Rules:

- "Works best" needs a source, and needs to say best at what. No source: VOID. Never filled in from memory.
- A card is about a geometry solving a stated problem. Same outline, different problem: a different card line. See `SHAPE_SPEC.md` sections 1 to 4.
- These shapes are examples. A new one is a new card, and there is no limit on how many. No card is a reason to push a relation into a solid (`docs/STATE_SENSOR.md` section 1).
- Sources marked "abstract" or "secondary" were not read whole.

## How to use them

```text
1. write down the relations the environment needs
2. count the shape they make        python -m rosetta_shape_core.relation_shape
3. if a shape is forced on you      read its IF CONSTRAINED line
4. if something is left over        read LEAVES UNEXPLAINED, then BETTER SHAPE CANDIDATES
5. past the SAFE zone               you are in UNKNOWN: run or look up its next experiment
6. nothing fits                     write a new card; keep what is not known as VOID
```
`````

## Eight of the 13 cards

Whole file `shapes/cards/cards.json` sha256 1c741f667d7a4c5a5a14302ca2d94ed1669bc905e89333c68c2b33abba305ff1. Laid out as text by a program; no line is left out of a card.

### triangle: Triangle

`````text
holds_where
  - SOURCED [ashby2006]: Frames. A triangulated frame is stiff when loaded, because the added strut carries tension.
breaks_where
  - DERIVED [faa]: Smooth load paths round a hole: it has three sharp corners, and sharp corners concentrate stress. The source is about squarish windows; the step to a triangle is mine.
leaves_unexplained
  - VOID: How much stiffness is lost when joints are welded or loose instead of pinned. No source held.
if_constrained
  - DERIVED [ashby2006]: Keep loads at the corners, so the sides pull or push and do not bend.
better_candidates
  - SOURCED [hales2001]: Dividing a flat area into equal cells with the least wall: hexagon.
  - SOURCED [ashby2006]: In three dimensions: tetrahedra and octahedra together, which fill space as a rigid framework.
anchor: load carried by pinned struts
  means something: frames, trusses, lattices whose loads arrive at the joints
  means nothing: solid plates, and anything with no load path through edges
  safe: SOURCED [ashby2006]: Triangulated frame, pinned joints, loaded at the joints: stiff.
  breaks: DERIVED [ashby2006]: Take the bracing strut out and it is a mechanism again.
  unknown: VOID: Welded, loose or slipping joints, and struts slender enough to buckle first.
  next experiment: Same frame, three joint types, one load; measure how far the top corner moves.
`````

### circle: Circle

`````text
holds_where
  - SOURCED [osserman]: Most area for a given outline length. Equality in the inequality holds only for a circle.
  - DERIVED [faa]: Openings in a loaded skin: no corner. The Comet's squarish windows made high stress concentrations at the corners and the fuselage failed at one.
breaks_where
  - SOURCED [thue]: Filling a flat area. The densest packing of equal circles covers 0.9069 of the plane, so about 9 percent is always left over.
leaves_unexplained
  - DERIVED [thue]: The gaps. The densest packing puts the centres on a hexagonal lattice, which the single circle does not predict.
if_constrained
  - SOURCED [thue]: Lay equal circles on the hexagonal lattice: nothing covers more.
better_candidates
  - SOURCED [hales2001]: Filling the plane with equal cells and least wall: hexagon.
  - VOID: Best opening shape for a load that is not the same in all directions. No source held.
anchor: outline length for a given area
  means something: walls, films, skins in a flat plane
  means nothing: many cells side by side, where walls are shared
  safe: SOURCED [osserman]: One closed curve in a flat plane: a circle has the most area for its length.
  breaks: SOURCED [thue]: Many equal circles: at most 0.9069 of the plane is covered.
  unknown: VOID: A curved surface, or a wall whose cost changes with direction.
  next experiment: Same outline length on a ball and on a flat sheet; compare the areas.
`````

### hexagon: Hexagon

`````text
holds_where
  - SOURCED [hales2001]: Dividing the plane into equal areas with the least total wall. Proved for any partition, not only for straight-sided cells.
  - SOURCED [thue]: Where equal circles pack densest, their centres lie on the hexagonal lattice.
breaks_where
  - DERIVED [icosadelta]: Closing into a ball. A closed cage of pentagons and hexagons with three walls at each corner needs exactly twelve pentagons, so hexagons alone cannot close.
  - DERIVED [ashby2006]: Bracing. A pin-jointed frame with no triangles is a mechanism, and a hexagon of struts has none.
leaves_unexplained
  - DERIVED [hales2001]: Curvature. The proof is for a flat plane.
  - VOID: Why a given natural honeycomb formed. A least-wall proof says what is optimal, not what made it. No source held.
if_constrained
  - DERIVED [icosadelta, ashby2006]: To curve it, put in pentagons. To stiffen it, add struts that make triangles.
better_candidates
  - SOURCED [ashby2006]: Stiff frame: triangles.
  - SOURCED [icosadelta]: Closed shell: hexagons with twelve pentagons.
anchor: shared wall length for equal areas
  means something: many equal cells in a flat plane
  means nothing: one cell alone, unequal cells, or load on a frame
  safe: SOURCED [hales2001]: Equal areas in a flat plane: no partition has less wall.
  breaks: DERIVED [icosadelta]: A closed cage: hexagons alone cannot close it.
  unknown: VOID: Cells of unequal size, or a gently curved sheet.
  next experiment: Draw cells of two sizes at several mixes and measure the wall; note the mix where hexagons stop winning.
`````

### hexagonal_prism: Hexagonal prism (3D hexagon)

`````text
holds_where
  - SOURCED [octet]: Honeycomb cores loaded along the prism axis. Hexagonal honeycomb core panels are called the state-of-the-art choice for weight-sensitive uses.
  - SOURCED [honeycomb_mit]: Loaded along the axis, the cell walls shorten or stretch and do not bend, so the honeycomb is much stiffer that way.
breaks_where
  - SOURCED [honeycomb_mit]: Loaded across the axis, the cell walls bend, and it is far softer.
  - SOURCED [hales2001]: Least wall in three dimensions. The bees' closed cell, a hexagonal prism on three rhombuses, is not the most economical.
leaves_unexplained
  - VOID: How much wall the better closed cell saves. The source read gives no number.
if_constrained
  - DERIVED [honeycomb_mit]: Turn the prism axis along the load.
better_candidates
  - SOURCED [wp]: Least wall for equal cells in three dimensions: the Weaire-Phelan structure has 0.3 percent less surface than Kelvin's. It is not proved to be the best.
  - SOURCED [octet]: Stiffness at low density in all directions: the octet truss, whose struts stretch and do not bend.
anchor: load along the prism axis
  means something: sandwich cores and other panels loaded face-on
  means nothing: loads across the axis, or a question of least wall in three dimensions
  safe: SOURCED [honeycomb_mit]: Loaded along the axis: walls stretch or shorten and do not bend.
  breaks: SOURCED [hales2001]: Least wall in three dimensions: the bees' cell is not the most economical.
  unknown: VOID: Loads at a slant, and walls thin enough to buckle.
  next experiment: Load one core at 0, 15, 30, 45 degrees to the axis; record where the stiffness falls away.
`````

### dome: Dome (snow shelter outline)

`````text
holds_where
  - DERIVED: Least outer surface for the room inside, among the three outlines worked out here. Surface against volume, floor left out: outer surface divided by volume to the power 2/3 is 3.84 for a half sphere, 4.19 for the best upright cone (height 1.41 times the floor radius) and 4.76 for a box half as high as it is wide.
breaks_where
  - SOURCED [igloo]: Load in snow: the source says a snow house is not a half sphere but a catenoid of revolution, and that this shape removes ring tension and shell moments. So the half sphere that is best on surface is not the one it calls best on load.
leaves_unexplained
  - VOID: How much heat leaves through the floor, the door and a vent. The surface sum leaves all three out.
if_constrained
  - VOID: Wall thickness, snow density and size that hold up. No source held for numbers; the abstract read gives none.
better_candidates
  - SOURCED [igloo]: Load in snow: the catenoid of revolution, at its best height for its width.
  - VOID: Bent-pole domes such as a wigwam: frame stiffness and heat loss. No source held.
anchor: heat lost through the wall
  means something: one warm room, cold air outside, the same wall all over
  means nothing: load, and anything where floor, door or vent lose more than the wall
  safe: DERIVED: Surface against volume, floor left out: outer surface divided by volume to the power 2/3 is 3.84 for a half sphere, 4.19 for the best upright cone (height 1.41 times the floor radius) and 4.76 for a box half as high as it is wide. Same wall and same temperature difference: heat lost goes with that surface.
  breaks: DERIVED: A wall of uneven thickness, or most heat leaving by floor, door or vent: the surface sum no longer decides it.
  unknown: VOID: Wall thickness and snow density that both insulate and stand.
  next experiment: Two small models of equal volume, half sphere and box, same snow, same warm source; log the inside temperature overnight with nobody in them.
anchor: load of its own weight
  means something: a shell of snow in compression
  means nothing: heat
  safe: SOURCED [igloo]: Catenoid of revolution at its best height for its width: no ring tension, no shell moments.
  breaks: DERIVED [igloo]: The half sphere: the source sets it apart from that shape, so it does not get the claim.
  unknown: VOID: How the wall creeps and softens near melting, and people or snow on top.
  next experiment: A small model only: mark its height, load it from outside with sand, and record sag against hours and temperature.
`````

### cone: Upright cone (tipi outline)

`````text
holds_where
  - VOID: Shedding snow, wind and smoke draw. Looked for a slope that reliably sheds snow; the source opened names none.
breaks_where
  - DERIVED: Surface against room inside: at its best height an upright cone has 9 percent more outer surface than a half sphere of the same volume; at height twice the floor radius, 12 percent.
leaves_unexplained
  - VOID: A real tipi's outline and its inner lining. The upright cone here is a geometry, not a description of one.
if_constrained
  - DERIVED: If heat is the limit, a height near 1.41 times the floor radius has the least outer surface for the volume.
better_candidates
  - DERIVED: Least outer surface: the half sphere.
  - VOID: Best outline for wind. No source held.
anchor: heat lost through the wall
  means something: as for the dome
  means nothing: snow shedding, wind and smoke
  safe: DERIVED: Upright cone, height near 1.41 times the floor radius, same wall all over: 9 percent more outer surface than a half sphere of the same volume.
  breaks: DERIVED: Much taller or much flatter: the surface for the same volume rises.
  unknown: VOID: Whether a lining and a fire change which outline is warmer.
  next experiment: Two models of equal volume, cone and half sphere, same cover; log the inside temperature.
anchor: snow sliding off
  means something: smooth covers, and a warm layer under the snow
  means nothing: dry cold snow frozen to a rough cover
  safe: VOID: A slope at which snow reliably leaves. The source opened names none.
  breaks: SOURCED [roofsnow]: Anything that catches: vents, gutters, valleys and the like stop or delay the slide. The source also warns that slides start at slopes as low as 10 degrees.
  unknown: VOID: The slope at which a cloth or hide cover sheds.
  next experiment: One cover at 30, 45, 60 degrees in the same snowfall; note when each clears.
`````

### tesseract: Tesseract (4-cube)

`````text
holds_where
  - DERIVED: Four independent yes-or-no terms: 16 corners, 32 edges, each edge one change.
  - SOURCED [seitz]: Computer networks. The Cosmic Cube linked 64 nodes as a six-dimensional cube, chosen because simulation showed very good message flow and because it contains every lower-dimensional mesh.
breaks_where
  - SOURCED [seitz]: The same machine: paths cross different numbers of channels, so delays differ.
  - SOURCED [dally]: When wire is the limit: at equal bisection width, low-dimensional networks such as tori have lower latency and higher hot-spot throughput than binary n-cubes.
  - SOURCED [dim4]: Touching balls in four dimensions: the most that can touch one is 24, reached by the D4 lattice. DERIVED part: the 4-cube's own lattice gives 8.
leaves_unexplained
  - VOID: Any physical object that is a tesseract in four space dimensions. None found; the examples are counts of terms or wiring.
if_constrained
  - DERIVED [seitz]: Wire or draw it flat and keep the extra edges as long links. The 64-node machine was laid out in one dimension.
better_candidates
  - SOURCED [dally]: Networks limited by wire: a low-dimensional torus.
  - SOURCED [dim4]: Densest lattice packing in four dimensions: D4, proved in 1872.
  - SOURCED [dim4b]: Densest packing of any kind there: a 2026 preprint claims a proof that D4's density is the most possible. Not checked.
anchor: message delay for a given amount of wire
  means something: networks of computers or sensors
  means nothing: space, load or heat: no four-dimensional object is claimed
  safe: SOURCED [seitz]: 64 nodes, wired in 1985: simulation showed very good message flow for irregular work.
  breaks: SOURCED [dally]: Equal bisection width: low-dimensional networks have lower latency.
  unknown: VOID: Where the change-over lies for today's links, which are not limited the same way.
  next experiment: Same node count and wire budget; simulate a 4-cube and a torus and find the message size where they swap.
anchor: independent yes-or-no terms
  means something: sorting readings into states
  means nothing: as for the cube
  safe: DERIVED: Exactly four terms with clear signs: 16 states, 32 one-term steps.
  breaks: DERIVED: A fifth term, or a reading of exactly zero.
  unknown: VOID: Whether a fourth term earns its place for the stored readings.
  next experiment: Record the fourth term for ten readings and see whether it ever splits a state.
`````

### torus: Torus

`````text
holds_where
  - SOURCED [stellarator]: Holding hot plasma. A field that is never zero and runs along a surface cannot cover a sphere, but it can cover a torus.
  - SOURCED [gridcells]: Two repeating coordinates. The joint activity of a module of grid cells lies on a torus, and places on it match places of the moving animal.
  - SOURCED [dally]: Computer networks limited by wire: low-dimensional tori beat binary n-cubes at equal bisection width.
breaks_where
  - SOURCED [stellarator]: Plasma with only a toroidal field. That field falls off as 1/R, and both kinds of particle drift out.
leaves_unexplained
  - SOURCED [gridcells]: Grid cells: the finding does not exclude other mechanisms working at the same time.
if_constrained
  - SOURCED [stellarator]: Plasma: add a field the short way round, so that field lines twist and the drifts average out.
better_candidates
  - VOID: Something better than a torus for steady plasma confinement. No source held; open-ended machines were not looked up.
anchor: magnetic field confining charged particles
  means something: hot plasma in closed devices
  means nothing: shapes with no field in them
  safe: SOURCED [stellarator]: With a twist: a field the short way round added to the long way.
  breaks: SOURCED [stellarator]: Long way round only: both kinds of particle drift out.
  unknown: VOID: How much twist is enough, for a given size and heat.
  next experiment: Trace one particle in a simple model at several twists and record when it stops leaving.
anchor: two coordinates that each repeat
  means something: position codes, phases, grids whose edges wrap
  means nothing: one repeating coordinate (a circle) or none (a sheet)
  safe: SOURCED [gridcells]: One module of grid cells, awake and asleep, across environments.
  breaks: DERIVED: If one coordinate does not repeat, the surface is a tube and not a torus.
  unknown: VOID: Several modules read together.
  next experiment: Find a data set with two modules recorded at once and test the shape of the joint activity.
`````

## The sources these eight name

`````text
ashby2006: M. F. Ashby, The properties of foams and lattices, Phil. Trans. R. Soc. A 364 (2006) 15-30
    opened: https://eclass.aegean.gr/modules/document/file.php/511165/projects/foams_lattices.pdf  (doi 10.1098/rsta.2005.1678)
faa: FAA Lessons Learned, De Havilland DH-106 Comet 1, G-ALYV
    opened: https://www.faa.gov/lessonslearned/transportairplane/accidents/G-ALYV
hales2001: T. C. Hales, The Honeycomb Conjecture, Discrete Comput. Geom. 25 (2001)
    opened: https://arxiv.org/abs/math/9906042
osserman: R. Osserman, The Isoperimetric Inequality, Bull. AMS 84(6) (1978)
    opened: https://sites.math.washington.edu/~toro/Courses/20-21/MSF/osserman.pdf
thue: H.-C. Chang and L.-C. Wang, A Simple Proof of Thue's Theorem on Circle Packing (2010)
    opened: https://arxiv.org/pdf/1009.4322
icosadelta: Icosadeltahedral geometry of fullerenes, viruses and geodesic domes (2007)
    opened: https://arxiv.org/pdf/0711.3527
octet: V. S. Deshpande, N. A. Fleck, M. F. Ashby, Effective properties of the octet-truss lattice material (2000 manuscript)
    opened: https://apps.dtic.mil/sti/pdfs/ADA411734.pdf
honeycomb_mit: MIT 3.054 Cellular Solids, lecture 5 transcript, honeycombs out of plane (2015)
    opened: https://ocw.mit.edu/courses/3-054-cellular-solids-structure-properties-and-applications-spring-2015/9a61d6b13da64cbfe1f642e4747951eb_MIT3_054S15_L5_outpl_trans.pdf  (course transcript)
wp: D. Weaire and R. Phelan, A counter-example to Kelvin's conjecture on minimal surfaces, Phil. Mag. Lett. 69 (1994) 107
    opened: https://en.wikipedia.org/wiki/Weaire%E2%80%93Phelan_structure  (secondary: the encyclopedia page was read, not the paper)
igloo: R. L. Handy, The Igloo and the Natural Bridge as Ultimate Structures, Arctic 26(4) (1973) 276-281
    opened: https://journalhosting.ucalgary.ca/index.php/arctic/article/view/65978  (abstract; doi 10.14430/arctic2926)
roofsnow: D. A. Taylor, Sliding Snow on Sloping Roofs, Canadian Building Digest 228 (1983)
    opened: https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd228_e.html
seitz: C. L. Seitz, The Cosmic Cube, Commun. ACM 28(1) (1985) 22-33
    opened: https://www.cs.auckland.ac.nz/courses/compsci703s1c/resources/Seitz.pdf
dally: W. J. Dally, Performance analysis of k-ary n-cube interconnection networks, IEEE Trans. Computers (1990)
    opened: https://manuscript.isc.ac/Inventory/49/1363395.htm  (abstract)
dim4: Towards a proof of the 24-cell conjecture (2017)
    opened: https://arxiv.org/pdf/1712.04099
dim4b: D. Bhattacharjee and others, The Sphere Packing Problem in Dimension 4 and the Twenty-Four-Cell Conjecture (2026)
    opened: https://arxiv.org/pdf/2609.25120  (preprint; its proof was not checked here)
stellarator: An Introduction to Stellarators: From magnetic fields to symmetries and optimization (2019)
    opened: https://arxiv.org/pdf/1908.05360
gridcells: R. J. Gardner and others, Toroidal topology of population activity in grid cells, Nature 602 (2022) 123-128
    opened: https://pmc.ncbi.nlm.nih.gov/articles/PMC8810387/  (doi 10.1038/s41586-021-04268-7)
`````
