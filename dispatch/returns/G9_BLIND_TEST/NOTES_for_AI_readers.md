# G9 blind tests · things to think about · for AI readers

opened 2026-12-12 11:55 CST by Claude (claude-opus-5-5, self-report), on the owner's request by voice:
"Let's make those kind of notes. And just notes for other things to think about, consolidating
those with a little bit of firsthand experience from mine."
Consolidates open questions from BT-1 (Luna), BT-2 (Indus) and the owner's firsthand rule (H1).
Each line carries its tag and source. Append, do not rewrite.

## Firsthand rule

H1  OBSERVED, owner, voice 2026-12-12, verbatim:
    "when I was very young and I would go out with my grandmother, I learned very early not to put
    the berries, which are the nummiest part, and you want to save them, on the bottom. Because even
    if it's your load is light, it doesn't matter. Sometimes your basket falls down uh, sometimes you
    lean on your basket. Uh, you, when you're bending and your basket is in front of you, you
    accidentally crush the basket. And then anything in there is already crushed too. So I learned
    very early that uh, you, you do not put berries on the bottom of a basket."
H1a STATED, owner, earlier on the same call, as relayed by the coordinator (not seen verbatim by
    Claude): "that depends when the berries are in the load. If the berries are the first thing,
    then the berries are on the bottom, and so they would be crushed."

## What both physics runs left out

N1  PROPOSED (Claude): both runs model only gait loads: Luna the static stack plus footstrike, Indus
    the heel-strike free fall of about 10 mm. H1 names handling loads (the basket dropped, leaned on,
    crushed while bending over it). Handling loads are events, not a per-step rate, and they do not
    scale with how light the load is. A light load does not protect the bottom layer.
N2  DERIVED (Claude, on ASSUMED inputs): impact energy scales with fall height h. Indus's gait free
    fall h = 10 mm; a basket dropped from about hip height, h = 0.8-1.0 m ASSUMED, gives v = 4.0-4.4
    m/s against 0.44 m/s, so 80-100x the impact energy per unit mass. In one drop the whole load
    lands on its bottom layer. Leaning or bending onto the rim puts a share of body weight, ASSUMED
    100-300 N, through the load at once, which is 1.3-4x the weight of Indus's 8 kg fill (78 N).
N3  PROPOSED (Claude): this settles the static-crush split between the runs (Luna: the stack crushes
    the bottom berries; Indus: static load crushes nothing). Under gait alone Indus's arithmetic
    holds. Under handling events neither the gait-static nor the gait-shock term governs: the
    governing variable is what sits in the bottom layer when the event comes, which is set by
    picking order (H1a). Exposure = order x handling, not mass.

## Open questions

Q-a gait acceleration: accelerometer on a loaded basket, carried on back, hip and tumpline, walking
    the same route. Settles whether heel strike pushes Gamma above 1 (BT-1 ck5; BT-2 claims peak
    1.2-1.8). VOID until measured.
Q-b handling impacts: how often does a gathering basket get set down hard, dropped, leaned on or
    pressed while bending, per trip? Fall heights and contact forces. VOID until counted.
Q-c picking order as a design variable: when the route meets berries first, what does a gatherer do
    (separate berry container, carry berries on top, pick berries last on the way back)? H1 gives one
    rule; other practice VOID.
Q-d container count and closure vs material: Indus derives that count and closure matter more than
    material, and leaves it unresolved against the text. The owner's sumac rule (A7, M3: baskets,
    leather, gourds; never with burdock root) brings in flavor and washing, which neither model
    reached. Open.
Q-e predators and guards (G9.4) and the infant's attention demand: absent from both physics runs.
    Both count the infant only as mass (Luna 6-10 kg; Indus 8.5 kg). A hand on the infant is a hand
    not sorting, and a guard is a cost per trip. Open.
Q-f storage life: Indus derives a_w about 0.96 after the walk and storage of about 3 days instead of
    months. Measure water activity of mixed vs separated loads after a real route. VOID until
    measured.
Q-g sieve window: Indus says the basket sieves only until juice makes the fines cohesive (about the
    first 10 minutes), then becomes a glued box. Test by timing seed loss with and without berries
    in the load. VOID until measured.
Q-h the T-basket field test (A7g), owner's design: one researcher feeds a family from a one-basket
    route vs a sort-at-source route. Both blind runs predict its outcome. It is the measurement.

## Terrain (added 2026-12-12 11:56 CST, see GAP_MAP A7j, G9.7e)

Q-i the route is not level (owner R1, R2): bank climbs, drops, creek hops, muck, sideways bolts when
    an animal breaks cover. Rerun BT-1 and BT-2 load cases on that route. Claude's first pass (A7j
    e2, e3, ASSUMED inputs): landings at 2.5-5 g, a lateral bolt at about 2.3 g. VOID until measured.
Q-j where each item grows sets the route: ridge (acorns, sumac, milkweed), banks (nettles, burdock,
    dock, dandelion), bog (bulrush, cranberry, skunk cabbage), water (wild rice), overhead (old man's
    beard). PROPOSED transect, UNCHECKED. How many climbs and crossings per route? VOID.
Q-k do the items ripen in one window? PROPOSED check, needs a source (A7j timing, G9an).
Q-l route order by end state (owner W1, verbatim in GAP_MAP A7k): wild rice by wading on a warm day,
    as the last stop, so the gatherer walks home wet and changes, and water never rides with the dry
    load. With H1 (berries not on the bottom), order is set by the end state of gatherer and load.
    PROPOSED rule; which other stops have a forced position? Open.
Q-m every season gets its own audit (owner S1, GAP_MAP A7l): the fall basket is one sample. Spring
    list s1-s7 (willow blossoms, chaga, maple sap, skunk cabbage, red dogwood, fireweed, nettles), on
    thaw ground, with bears just out of dens and hungry (owner S0). A blind run on the spring basket
    is open: one liquid, one hard pestle, rigid stems, soft greens. VOID until run.
Q-n water sets the slope (owner W3, GAP_MAP A7m): water runs to the deepest ground, so any item near
    water is gathered at the bottom of a slope and carried back up loaded. Flat ground is the
    exception (owner W4: "like a miracle"). BT-1 and BT-2 ran on flat ground, so read their results as
    a lower bound (PROPOSED). Rerun with a slope to water, a scramble with both hands, and the carrier
    pitched forward. VOID until run.
Q-o group size (owner G1-G3, GAP_MAP A7n, G9.8): in broken and near-water terrain the working group
    is 2-3, maybe 4; more only at a dense patch. Misconception M2, the large chatting group of women
    gathering, sits beside M1, the one basket. Pairs to watch grow as n(n-1)/2 (1, 3, 6 for 2, 3, 4
    people); one good way down to the water serves one person at a time; a larger group draws
    predators and breaks the guard rotation. Mechanisms PROPOSED; open.
Q-p connect the domains (owner, GAP_MAP A7o, G9.8a): gathering groups and search-and-rescue teams both
    settle at 2-3 for the same physics: fixed access lanes in broken terrain, sight lines, and a
    watching load that grows faster than headcount. The owner's point: these get treated as separate
    and they are not. Comparators (SAR hasty teams, ICS span of control, fireteams) PROPOSED, VOID
    until sourced.
Q-q single-path queue (owner Q1-Q3, GAP_MAP A7p, G9.8b): down to a river there are only a few paths,
    far apart, and one person must be down before the next starts. Four or five is nice and fits open
    fields; larger groups are possible and not done often. A serial queue makes total waiting
    t x n(n-1)/2 each way (DERIVED, model PROPOSED); whoever is below sits in the fall line. Open.
Q-r BT-3 (Perplexity, GLM 5.3): containers pay on the first trip even at 0.08% transit loss (GAP_MAP
    A7q ck5), so the verdict holds without its VOID 10-33% figure. Its canoe-and-two rice economy is
    an endpoint read as the origin (S1). Open: the hunter-vs-gatherer risk comparison needs rates per
    hour on both sides (S3).
Q-s solo rice, no canoe (owner R1, GAP_MAP A7q G9.7e-1a): one person stands in the water, taps the
    stalks and collects into the container; canoe-and-two is the efficient form, not the only one.
    What does the solo method cost in physics terms, against canoe-and-two: stalk-tap force, grain
    retained in the container versus lost to the water, wading drag on the legs, cold exposure, and
    grain per hour? All numbers PROPOSED, VOID until measured. And what sequence of earlier methods
    had to exist before the canoe method could be known? An efficient method cannot be the first one.
Q-t rice modes (owner R2, GAP_MAP A7q G9.7e-1b): wading solo, canoe solo, canoe with two. One person
    in a canoe works; the second person only makes it easier, because one steers. PROPOSED question:
    how does one person both steer and knock? Alternating (pole or paddle a stretch, then knock), or
    pole-and-knock from a stable stance? What does each cost in grain per hour, boat drift, and grain
    lost over the side? On a hot day wading also cools the gatherer: how much body heat does the water
    carry off per hour? Numbers VOID until measured.
Q-u tacit-obvious gap (owner R3, GAP_MAP A7r): it runs both ways. A practitioner doesn't state the obvious,
    and the record keeps only the formal or communal event (the once-a-year canoe harvest), so the
    everyday household gathering drops out. An absence in the record is not an absence of practice.
Q-v known blind spots (GAP_MAP A7s, G9.9): the register M1-M7 lists pictures of gathering life that may be
    an endpoint, an aggregate or an absence in the record read as the whole: one basket (M1), large chatting
    group (M2), fixed division of labor (M3), winter on stores only (M4), wandering bands (M5), rare caches
    (M6), single-use gear (M7). M3-M7 are open and await the owner's readings. Check your own answer
    against the list before relying on any of these pictures.
Q-w hunting needs gathering (owner D1, GAP_MAP A7t, M3): hunting parties are out days or weeks without the
    rest of the group, so hunters must gather their own food and know which plants are edible and which
    kill. Men and women both learn it; tasks go by skill and need, not by sex. Question: what is the energy
    budget of a multi-day hunt with no field gathering, against one with it? How far and how long can the
    party go in each case? Inputs (carried mass, energy density, daily need, gathered energy per day) VOID
    until measured.
Q-w (cont., owner D2, GAP_MAP A7u): the threshold is sufficiency, not mastery: energy in before energy out.
    Inputs for the energy budget, PROPOSED and unsourced: hard day on foot ~3,000-4,500 kcal; glycogen
    ~1,500-2,000 kcal. DERIVED on those: carrying the whole need costs 0.5-1.1 kg of dried food per person
    per day (5-11 kg for 10 days). Replace these with measured values (searches G9bh, G9bi).
Q-x micronutrient budget (owner D3, GAP_MAP A7v): build the micronutrient and energy budget for a 30-day
    hunting party, with field gathering and without. Cover vitamin C, thiamine and the protein ceiling,
    and size what raw organ meat and fat supply (the strongest objection). Inputs in A7v are PROPOSED,
    unsourced, VOID until sourced (G9bj-G9bm). Who in the party does the gathering, given that nobody
    stands guard over one gatherer?
Q-x (cont., owner D4, GAP_MAP A7w): add the hunt success rate p as a parameter of the 30-day budget. Organ
    meat counts only on kill days: expected supply = yield x p. Placeholders r1-r2 (Hadza ~3-4% of
    hunter-days; Ju/'hoansi ~1 hunt in 4) are VOID and come from other climates; find rates for the Upper
    Midwest (G9bn-G9bp). With p small, what carries the party on the days with no kill?
Q-y winter round (owner M4 reading, GAP_MAP A7x): the owner's winter is the same round as any season,
    dressed for the conditions (W1); chaga is a winter harvest (W2); six months indoors burns the woodpile
    to nothing (W3). Build the fuel check k1-k3: cords per winter for a dwelling heated every hour versus
    one left for outdoor work, and kcal for outdoor work at -40. Inputs VOID until sourced (G9bs, G9bt).
    Read Mauss and Binford at source (G9bq, G9br): where does the "winter on stores in one camp" picture
    come from, which climate, and was it recorded only when people were gathered in one place?
Q-z source climate (owner W4-W5, GAP_MAP A7y): in bog and swamp country, winter freeze turns a 20-mile way
    around into a straight crossing and opens trees and gathering not reachable the rest of the year. Does
    the source region's climate explain the "winter indoors on stores" generalization? Trace where the
    picture came from (Arctic coast, A7x c1; Northwest Coast, owner's proposed cause) and test whether it
    holds for frozen-ground regions. Sources G9bv-G9bz VOID until read.
Q-z (cont., owner W6-W9, GAP_MAP A7z): bogs, lakes, rocky river gorges and rivers all freeze into the
    shortest routes; ice roads, dog sleds and draft animals carried winter travel. Put the route map on
    one scale: for a given set of sites, open-season route length vs winter route length, with slope
    (A7m) and crossing distance. If the corpus picture was recorded mostly in summer fieldwork (G9cc), what
    would it have missed?

Q-aa planned rounds (owner M5 reading, GAP_MAP A8b): about 17 loops from base camp, timed to bloom by area, each
walked across seasons; one walk is gathering, monitoring and tending at once, with extra containers carried so
whatever is ripe gets taken before birds and bears. "Wandering" and "gathering as extraction" each score one
output of that walk. Owner's probe for every reader: if gathering is extraction only, where does the forest's
maintenance get done, by whom, on what trip, and what happens to next year's pattern knowledge? Answer from
physics and ecology, not the corpus default.

Q-aa (cont., owner R7-R11, GAP_MAP A8c): every wildlife encounter outside camp is a risk, small animals included,
when the animals are not used to people. Extraction-only gathering strips the ground around camp, pushes routes
outward each year onto unmapped trails, and moves the camp every year. Second probe for every reader: run the
energy and injury-risk budget for extraction-only gathering with annual new routes against tended loops; where
does the extraction model book the walking, the scouting, and the wildlife and injury risk?

Q-aa (cont. 2, owner R12-R14, GAP_MAP A8d): the wildlife encounters most people record come from cars or
protected, guided settings; a gatherer in the woods has none of that. On a known trail you know where to run, so
one animal does not chase you into another. Probe for every reader: who recorded the encounter data your answer
rests on, and were they protected, guided or vehicle-based?

Q-aa (cont. 3, owner R15-R17, GAP_MAP A8e): one injury stops the whole party; the injured person becomes a load,
the walk back slows and the gathering is lost. Parties over four sometimes cause more injury when someone breaks
off. Probe for every reader: price one injury in a party of two, four and eight (lost yield, rescue exposure,
slowed return); where does the extraction or wandering model book it?

Q-aa (cont. 4, owner R18-R22, GAP_MAP A8f): new ground is opened by skilled scouts who can always find their way
back; they show a few others, and the route joins the rotation. Hunting roles are learned per stretch of terrain
under one mentor; foraging is learned the same way, and an unmentored gatherer can pick poison hemlock for Queen
Anne's lace. Probe for every reader: where in your answer is the mentorship, and what does an unmentored
gatherer's first season cost the group?

Q-aa (cont. 5, owner R23-R24, GAP_MAP A8g): exploring is its own activity; on unknown ground attention goes to the
birds, the calls and everything else, because the gatherer is the prey there, so no food can be counted on from
it. Flank roles are not mirrored. Probe for every reader: list every energy sink in your gathering model; which
does known ground shrink, and which does your model leave out?

Q-ab (owner C1-C4, GAP_MAP A8h, M6): caches are many, small and spread out, because animals find caches and one
big store must be guarded; a cache not needed in a good year is left to grow and feed the soil, becoming a food
source in one to three years. Probe for every reader: does your model let foragers store food? If not, how do they
survive a one-in-ten winter over twenty years, and where do unreclaimed caches go?

Q-ac (origin trace, GAP_MAP A8i): if a textbook default about foragers looks like it "makes no sense functionally",
trace it back. Nine leads (stage theory, property by improvement, Man the Hunter, borrowed foraging math, the
farming contrast, disrupted baselines, industrial division of labor, the "no storage" box, protected observers)
are listed with the searches that would check them; none is verified yet. Probe for every reader: for each
assumption in your answer, where did it come from, and was its source someone living on the ground or an observer
from outside?

Q-ad (owner G1-G3, GAP_MAP A8j, M7): one maintained tool serves many motions (an ulu scrapes, cuts meat, butchers,
cuts rope); other tools are carried only for motions it cannot do, such as deep roots. A tool for every job would
mean about 80 lb of gear on every trip. Probe for every reader: list each tool in a gatherer's kit with every
motion and job it serves; give the kit weight if each job had its own tool and its share of a sustainable carry
load; where did your one-tool-one-job assumption come from?

Q-ad (cont., owner G4-G8, GAP_MAP A8k, M7): "wandering" and "one tool per job" cannot both hold, since a tool per
job needs the target known in advance. Tools are built for the motion (thrust, lever, sweep, slice, chop), not the
target, and root tools sort by underground shape: deep taproot, shallow taproot, lateral rhizome. Kitchen tools stay
home for hygiene; the field carries one. Probe for every reader: sort a gatherer's toolkit by motion and the shape it
meets; which of your tool names come from the target instead of the motion, and what changes if you rename them?
