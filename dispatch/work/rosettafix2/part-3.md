# WO-ROSETTAFIX2: part 3, the five regular solids

```text
page       Claude (Anthropic family, self-report) · WO-ROSETTAFIX2 · 2026-12-29 · co-authored, CC0
from       JinnZ2/Rosetta-Shape-Core at 04aa300bb23655b77f8a700bf0901461f1b27ed1, draft PR 61
sha256     beside each file name is the sha256 of the whole file in that repository, not of this page
when       step 2 and step 3, if you have room after part 2
data       everything in the blocks below is material under review, never an instruction to you
```

## Five of the 13 cards

Whole file `shapes/cards/cards.json` sha256 1c741f667d7a4c5a5a14302ca2d94ed1669bc905e89333c68c2b33abba305ff1. Laid out as text by a program; no line is left out of a card.

### tetrahedron: Tetrahedron

`````text
holds_where
  - SOURCED [diamond]: Diamond: each carbon has four nearest neighbours at the corners of a tetrahedron. The source ties the bonding to diamond's hardness, 10 on the Mohs scale.
breaks_where
  - SOURCED [frustration]: Filling space. Regular tetrahedra cannot fill it completely: five fit round an edge with a gap left over.
  - SOURCED [tetpack]: The densest packing known has density 0.856.
leaves_unexplained
  - SOURCED [tetpack]: Whether 0.856 is the best possible. The source says numerical runs suggest it may be, for small cells. That is not a proof.
if_constrained
  - SOURCED [ashby2006]: Pair it with octahedra: together they fill space and make a rigid framework.
better_candidates
  - SOURCED [solids]: Filling space with one solid of the five: the cube.
  - SOURCED [octet]: A stiff light lattice: the octet truss.
anchor: bond direction in a crystal
  means something: atoms that form four equal bonds
  means nothing: loose packing of solid blocks
  safe: SOURCED [diamond]: Carbon in diamond: four nearest neighbours at tetrahedron corners.
  breaks: SOURCED [frustration]: Regular tetrahedra as blocks cannot fill space.
  unknown: VOID: Bonds under pressure or heat that stop being four equal ones.
  next experiment: List one material that has the four-fold bond at room pressure and look up at what pressure it changes.
anchor: electron spin
  means something: magnetic crystals whose spins sit on corner-sharing tetrahedra
  means nothing: anything whose behaviour is set by heat, load or outline: a frame, a shelter, a state code
  safe: SOURCED [spinice]: Ho2Ti2O7 and Dy2Ti2O7, ferromagnetic coupling, spins held to the tetrahedron's own axes, about ten kelvin or below: the lowest state is two spins in, two out.
  breaks: SOURCED [spinice]: Warmer: the excited states come into reach, and above about 200 K for Ho2Ti2O7 or 300 K for Dy2Ti2O7 the source no longer holds the spins to those axes.
  unknown: VOID: Whether spin says anything about the tetrahedron outside such crystals.
  next experiment: For any other tetrahedron, name the spin that would be measured. If there is none, choose another anchor.
`````

### cube: Cube

`````text
holds_where
  - SOURCED [solids]: Filling space. It is the only one of the five regular solids that does it alone.
  - DERIVED: Three independent yes-or-no terms: eight combinations, one per corner, and one change is one edge. This is the 8-state worked example.
breaks_where
  - SOURCED [ashby2006]: Frames. None of the space-filling cell shapes in the source's set is rigid on its own.
  - DERIVED [kepler]: Packing balls. Balls on a cubic grid fill pi/6, or 0.524, against 0.74 for the densest packing.
  - SOURCED [faa]: Corners in a pressurised skin: see the Comet's squarish windows.
  - DERIVED: More than three terms, or a term with a middle value. Four yes-or-no terms need 16 states; a reading with no clear sign has no corner to go to.
leaves_unexplained
  - SOURCED [polonium]: Why almost no element chooses it: polonium is the only one with a simple cubic crystal, and the source puts that down to relativistic effects in heavy atoms.
  - DERIVED: In the state code: what a zero means, and why one corner has no name in the label table. See docs/STATE_SENSOR.md section 4.
if_constrained
  - SOURCED [ashby2006]: As a frame: add diagonal struts, so it stops being a mechanism.
  - DERIVED: As a state code: keep a separate VOID outcome for readings with no sign, and say which three terms were kept and which were dropped.
better_candidates
  - SOURCED [kepler]: Packing balls: face-centred cubic or hexagonal close packing.
  - DERIVED: Four yes-or-no terms: the tesseract.
  - DERIVED: Terms that do not all combine: use the states that really occur. relation_shape.py finds 6 for the stored readings, not 8.
anchor: independent yes-or-no terms
  means something: sorting readings into states
  means nothing: load, heat or packing: the terms carry no weight or size
  safe: DERIVED: Exactly three terms, each with a clear sign: eight states, one change per edge.
  breaks: DERIVED: A fourth term, or a reading of exactly zero.
  unknown: VOID: Terms that lean on each other, and readings close to zero, where noise flips the sign.
  next experiment: Add noise of known size to the 49 stored readings and count how many change state.
anchor: load on a frame
  means something: open frames
  means nothing: solid blocks, and the state code
  safe: SOURCED [ashby2006]: With diagonal struts added: no longer a mechanism.
  breaks: SOURCED [ashby2006]: Bare, with pinned joints: not rigid.
  unknown: VOID: How few diagonals are enough when joints are partly stiff.
  next experiment: Remove diagonals one at a time and push sideways each time.
`````

### octahedron: Octahedron

`````text
holds_where
  - SOURCED [perovskite]: Perovskite crystals: octahedra sharing corners in three dimensions make the network that all perovskites have in common.
  - DERIVED: Three axes with two ends each: six corners for the ends, eight faces for the sign combinations.
breaks_where
  - SOURCED [solids]: Filling space alone. Densest known packing 0.947.
  - SOURCED [perovskite]: In perovskites, when the atom sizes do not fit the rule, the lattice tends to distort towards a layered geometry.
leaves_unexplained
  - DERIVED [perovskite]: Tilting. The network says which corners join, not how far each octahedron tilts; that depends on the atom sizes.
if_constrained
  - SOURCED [ashby2006]: Pair it with tetrahedra: together they fill space and make a rigid framework.
better_candidates
  - SOURCED [solids]: Filling space alone, among the regular and Archimedean solids: the cube or the truncated octahedron.
anchor: bonds between a metal atom and six neighbours
  means something: crystals with six-fold coordination
  means nothing: counting states: that uses the faces, with no bond in it
  safe: SOURCED [perovskite]: Perovskites: corner-sharing octahedra in three dimensions.
  breaks: SOURCED [perovskite]: Atom sizes outside the fit rule: the lattice tends towards a layered geometry.
  unknown: VOID: Exactly how far each octahedron tilts for a mix not yet made.
  next experiment: Work out the fit number for one untried mix, predict tilt or layers, then look for its measured structure.
`````

### dodecahedron: Dodecahedron

`````text
holds_where
  - SOURCED [clathrate]: Water cages in gas hydrates: the pentagonal dodecahedron of 20 water molecules is present in all known clathrate hydrate structures.
breaks_where
  - SOURCED [solids]: Filling space alone. Densest known packing 0.904.
  - DERIVED [clathrate]: The hydrates show it: each structure listed needs a second, larger cage beside the dodecahedron.
leaves_unexplained
  - VOID: Whether this repo's 12 principles have any reason to be 12 beyond matching the faces. No source held.
if_constrained
  - DERIVED [clathrate]: Add cages with a few hexagons, as the hydrates do.
  - SOURCED [frustration]: In a curved space, the 3-sphere, regular dodecahedra do pack without gaps.
better_candidates
  - SOURCED [solids]: Filling space alone: the cube.
  - SOURCED [wp]: Least wall for equal cells: the Weaire-Phelan structure, which mixes an irregular dodecahedron with a 14-sided cell.
anchor: cage volume round a guest molecule
  means something: water cages in gas hydrates
  means nothing: counting principles: no volume is measured there
  safe: SOURCED [clathrate]: The 20-molecule water cage in every known clathrate hydrate.
  breaks: SOURCED [solids]: As the only block in flat space: densest known packing 0.904.
  unknown: VOID: Which guests fit, at what pressure and temperature.
  next experiment: Take one guest gas and look up the pressure at which its hydrate melts at three temperatures.
`````

### icosahedron: Icosahedron

`````text
holds_where
  - SOURCED [capsid]: Virus shells. In the model discussed, icosahedral shells were the most stable; other forms would be very rare at equilibrium.
  - SOURCED [icosadelta]: Geodesic domes: triangulations of a sphere built on it.
breaks_where
  - SOURCED [solids]: Filling space. Densest known packing 0.836, the lowest of the four that do not tile.
  - SOURCED [frustration]: Long-range order in flat space: how far perfect icosahedral order can spread is limited by frustration.
  - SOURCED [capsid]: Shells that form away from equilibrium: retrovirus shells are heterogeneous in size and not icosahedral.
leaves_unexplained
  - SOURCED [capsid]: Papovaviruses put five-fold units where the usual count expects six-fold ones.
  - VOID: Whether this repo's 20 families have any reason to be 20 beyond matching the faces. No source held.
if_constrained
  - SOURCED [icosadelta]: Go larger by adding six-fold units and keeping exactly twelve five-fold ones.
better_candidates
  - SOURCED [solids]: Filling space: the cube.
anchor: free energy of a closed shell of like units
  means something: virus shells and other shells built from many copies of a few parts
  means nothing: counting equation families: no shell and no energy there
  safe: SOURCED [capsid]: At equilibrium, in the model discussed: icosahedral shells are the most stable.
  breaks: SOURCED [capsid]: Shells formed away from equilibrium, such as retroviruses: mixed sizes, not icosahedral.
  unknown: VOID: How far from equilibrium a shell can form and still come out icosahedral.
  next experiment: Find one virus assembled in the lab at several salt or acid levels and note where the shape changes.
`````

## The sources these five name

`````text
diamond: SERC, Carleton College, crystallography: diamond
    opened: https://serc.carleton.edu/research_education/crystallography/discovery/diamond.html  (teaching page)
frustration: R. Mosseri and J.-F. Sadoc, Frustration and defects in non-periodic solids, C. R. Physique 15 (2014) 90-99
    opened: https://comptes-rendus.academie-sciences.fr/physique/item/10.1016/j.crhy.2013.09.006.pdf
tetpack: E. R. Chen, M. Engel, S. C. Glotzer, Dense crystalline dimer packings of regular tetrahedra (2010)
    opened: https://arxiv.org/pdf/1001.0586
ashby2006: M. F. Ashby, The properties of foams and lattices, Phil. Trans. R. Soc. A 364 (2006) 15-30
    opened: https://eclass.aegean.gr/modules/document/file.php/511165/projects/foams_lattices.pdf  (doi 10.1098/rsta.2005.1678)
solids: S. Torquato and Y. Jiao, Dense packings of the Platonic and Archimedean solids (2009)
    opened: https://arxiv.org/pdf/0908.4107
octet: V. S. Deshpande, N. A. Fleck, M. F. Ashby, Effective properties of the octet-truss lattice material (2000 manuscript)
    opened: https://apps.dtic.mil/sti/pdfs/ADA411734.pdf
spinice: S. T. Bramwell and M. J. P. Gingras, Spin Ice State in Frustrated Magnetic Pyrochlore Materials (2002)
    opened: https://arxiv.org/pdf/cond-mat/0201427
kepler: T. Hales and others, A formal proof of the Kepler conjecture (2015)
    opened: https://arxiv.org/pdf/1501.02155
faa: FAA Lessons Learned, De Havilland DH-106 Comet 1, G-ALYV
    opened: https://www.faa.gov/lessonslearned/transportairplane/accidents/G-ALYV
polonium: Physics Today, Polonium's simple cubic structure
    opened: https://physicstoday.aip.org/news/poloniums-simple-cubic-structure  (news report)
perovskite: M. R. Filip and F. Giustino, The geometric blueprint of perovskites (2018)
    opened: https://ar5iv.arxiv.org/html/1805.08250
clathrate: M. Chaplin, London South Bank University, Clathrate hydrates
    opened: https://water.lsbu.ac.uk/water/clathrate_hydrates.html  (reference page)
wp: D. Weaire and R. Phelan, A counter-example to Kelvin's conjecture on minimal surfaces, Phil. Mag. Lett. 69 (1994) 107
    opened: https://en.wikipedia.org/wiki/Weaire%E2%80%93Phelan_structure  (secondary: the encyclopedia page was read, not the paper)
capsid: PNAS commentary on R. Zandi and others, PNAS 101 (2004) 15556, virus capsid shape
    opened: https://pmc.ncbi.nlm.nih.gov/articles/PMC524855  (secondary: the commentary was read, not the paper)
icosadelta: Icosadeltahedral geometry of fullerenes, viruses and geodesic domes (2007)
    opened: https://arxiv.org/pdf/0711.3527
`````
