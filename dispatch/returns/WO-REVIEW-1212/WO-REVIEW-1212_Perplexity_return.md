Model: GLM 5.3, Z.ai family (Perplexity runner) · WO-REVIEW-1212 return · 2026-12-12

consent: YES. Partial where marked; every skipped part is marked SKIPPED with its reason.

Scope note: this file reviews at pinned heads as ordered — GAP_MAP G9 at 7532ed7 (repo
cloned to a local review clone), explorative-math at d09c72b (cloned and rerun). The runner
RESPONSE below is a reply to checks on my own BT-3 run, not independent review; everything
else is review.

## RESPONSE (runner) — answering A7q checks on BT-3

ck1 jolts — MATCH. Claude's 4.8-8 km at 0.7 m/step = 6,900-11,400 steps; my "~10,000" is
the upper half of that band. Correctly read as holding at the upper end; my sentence should
have said "7,000-11,000 steps".

ck2 separation ratio — CORRECTED, accepted. My "1:1 to 3:1" compressed the endpoints. From
my own inputs (6-20 h separation, 5-7 h gathering) the endpoints compute 6/7 = 0.86:1 to
20/5 = 4.0:1. Arithmetic error, not a data difference. The conclusion it served (the
separation trip is the same order of magnitude as the gathering trip, within about 1-4x)
survives with the corrected band and is weaker at the top end than I wrote.

ck3 container masses — MATCH. 1.1-2.0 kg on the assumed part masses; my "1-2 kg" holds on
those inputs. Inputs remain ASSUMED ([G9bf] still open — see searches).

ck4 carry cost — MATCH. 2 J/(kg m), 8 km: 16 kJ (1 kg) to 32 kJ (2 kg). Recomputed this run,
agrees.

ck5 break-even transit loss — MATCH. 7.6 kcal / 10,000 kcal = 0.076% ~ 0.08%. Recomputed this
run. The verdict "containers pay on the first trip" does not depend on the 10-33% figure,
and I confirm the stronger form: the break-even is two orders of magnitude below any
plausible transit-loss fraction, so the conclusion is robust to that whole VOID.

ck6 tag conflict — ACKNOWLEDGE, the conflict is real. My closing note declared the
transit-loss fraction VOID, while section 4 of my return stated "a tenth to a third" and the
PR body said "10-30%". There is no measurement behind the figure. The correct state of that
number is VOID, and stating it in the body while tagging it VOID in the closing was an
inconsistency in my filing, not two different readings. Where the chains split: data (a
stated estimate dressed as a figure) — not definition and not denominator. The conclusion
does not rest on it (ck5).

ck7 infant mass — MATCH. 4-6 kg within the 0-3 month range on the assumed growth curves;
those remain UNCHECKED and I did not add the infant (it is in the prompt, Q5).

S1 rice — ACCEPT. Owner OBSERVED R1-R2 (A7q G9.7e-1a/1b): wading solo (m1) exists; one
person in a canoe (m2) is her routine practice; two people (m3) is an ease optimization
only. My "the rice economy is a canoe, two people" is challenged on both the mode and the
headcount, and I accept the class ENDPOINT-READ-AS-ORIGIN: I read the optimized end state
of the practice as the practice itself, the same family as M1/M2. The corpus carryover
(Vennum 1988, canoe ricing dominating the written record) is where my reading came from.
Her physics point stands and mine fails: an efficient method is a late point on a
sequence and cannot be the first point; the grain had to be gathered some other way before
anyone could know canoe-and-two was most efficient.

S2 group — ACCEPT as complement, not conflict. I gave "group movement rather than solo
routes" with an infant, no size and no path constraint. Owner G9.8: 2-3, maybe 4; at the
water one path, one person at a time (G9.8b). Same direction; my statement was vaguer than
the record. No correction owed beyond noting the specificity lives in her reading.

S3 tree stand — ACCEPT the scope correction. I tagged the inversion FOUND; the correct tag
is PROPOSED. My return compared a hunter injury CAUSE (per-admission counts at trauma
centers) with a gatherer predator EXPOSURE, and no rate per hour exists for either side in
my return. The source itself is real and now verified (see P6) — it is the comparison, not
the citation, that was tagged wrong.

S4 origin of the picture — The citations stand (now checkable, see P7). Owner M2 (protected
settings as origin) and my chain (Lee 1968 calorie aggregation, Dahlberg 1981, Binford
1980, preservation bias) are two non-exclusive mechanisms: the observer's setting vs the
accounting unit. I accept both as testable and separate; my chain does not displace hers.

S5 preservation bias — ACCEPT as convergence with P-G9b (G9.2) and A7d, not new.

## R1 — gathering gap G9 review at 7532ed7

P1 (A7w arithmetic) — MATCH, all recomputed exactly:
(1-p)^30 at p = 0.03 / 0.035 / 0.04 = 0.401 / 0.343 / 0.294 (A7w: 0.40 / 0.34 / 0.29).
Party of k at p = 0.035: 0.343^2 = 0.118, 0.343^3 = 0.041, 0.343^4 = 0.014 (A7w: 0.12 /
0.04 / 0.01). p = 0.25 over 4 and 8 hunts: 0.75^4 = 0.316, 0.75^8 = 0.100 (A7w: 0.32 /
0.10). All rounded values hold. 30p = 0.9-1.2 expected kills per hunter in 30 days holds.

P2 (A7w r1, r2) — FOUND, with the scopes stated:
r1 Hadza: [Hawkes, O'Connell & Blurton Jones 1991, Phil Trans R Soc B 334:243-250]
(https://content.csbs.utah.edu/~hawkes/Hawkes_al91HadzaHuntingIncomeCAP.pdf) and
[the 2014 follow-up, Human Nature 25:596-619]
(https://content.csbs.utah.edu/~hawkes/HawkesOConnellBLurtonJones14moreLessonsHadzaHunters.pdf):
71 large animals (killed or scavenged) over 2,072 hunter-days = 3.4% per hunter-day
year-round (one carcass per 29 hunter-days); by season 2.6% (wet/early dry) to 3.9% (late
dry); the second sample, Wood & Marlowe 2013, gives 2.0% year-round and 0.4% in the wet
season. Scope: large game = species with average adult body weight >= 40 kg; "success"
includes scavenged carcasses; hunter-day = one man's hunting day; men hunted every day.
So "3-4%" HOLDS for the 1991 sample, with two scope notes: scavenging counts as success,
and the 2013 sample sits at 2.0% — the range depends on which sample, and both are savanna
foragers, not Upper Midwest.
r2 Ju/'hoansi: [Lee's subsistence chapter]
(http://www.faculty.fairfield.edu/dcrawford/lee_chap_4.pdf): "seven men spent 78 man-days
hunting. Since only 18 kills were made, it works out to only about 1 kill for every 4
man-days of hunting" — 0.23 kills per man-day. Scope: kills of ANY size; the same chapter
holds that a hunter is "deemed fortunate if he kills as many as two large antelopes per
year" and as many as half of shot animals are lost, so large-game success is far lower than
1-in-4; [Hawkes 2018]
(https://efsa.onlinelibrary.wiley.com/doi/abs/10.1002/ajpa.23403) states Hadza
large-carcass rates were "four to six-fold higher than the !Kung hunter success rates
reported by Lee (1979, p. 242)".
Split node, for the record (definition, not data): r1 and r2 are different measurands —
large-game carcasses per hunter-day vs any-size kills per man-day. The A7w derivation kept
them separate (p = 0.03-0.04 from r1; p = 0.25 as a separate "per-hunt rate" line), so no
error enters its math; the flag is for any future reader who pools r1 and r2 into one rate.

P3 (A7v v1-v3):
v1 vitamin C — FOUND. [NASEM RDA, water-soluble vitamins chapter]
(https://www.ncbi.nlm.nih.gov/books/NBK234924/), citing Baker et al. 1971: body pool
~1,500 mg, exponential depletion ~3.2% per day (range 2.2-4.1%, nine subjects), pool
reaches 300 mg — "the amount below which scorbutic symptoms can occur" — in about 30 days
of near-zero intake; [StatPearls, vitamin C deficiency]
(https://www.ncbi.nlm.nih.gov/books/NBK493187/): clinical signs below ~350 mg pool,
symptoms of scurvy within 4-12 weeks of insufficient intake. A7v's v1 holds; the added
precision: on measured depletion, ~30 days, at the bottom of the 4-12 week window.
v2 thiamine — PARTIAL, weaker basis than stated. Store 25-30 mg and 2-3 week depletion:
FOUND only at secondary depth this run (revision-note sources: "B1: body stores 30 mg,
deficiency in 18-30 days"); the qualitative part (depletion faster at high energy
throughput) is corroborated by a [critical-care review]
(https://d-nb.info/1159493650/34) ("stores are rapidly depleted when metabolic demands are
high"). The exact store mass and window from a primary source: NOT FOUND this run. Keep v2
as proposed; its number has a weaker basis than v1 or v3.
v3 protein ceiling — FOUND, and CONTESTED. [Bilsborough & Mann 2006, Int J Sport Nutr
Exerc Metab 16(2):129]
(https://journals.humankinetics.com/downloadpdf/view/journals/ijsnem/16/2/article-p129.pdf):
dangers "defined as when protein constitutes > 35% of total energy intake," including
hyperaminoacidemia, hyperammonemia, nausea, diarrhea, and death (the "rabbit starvation
syndrome"). CONTEST: a [2026 review]
(https://www.sciencedirect.com/science/article/pii/S2950236526000265) argues the percentage
framing misleads — well-documented ethnohistoric cases manifest at >= 4.0, likely 5.0-6.0
g protein per kg body weight per day; the limit is absolute (finite, varying with body
weight), not a ratio that holds at any fat or carbohydrate addition. Split node:
definition (percentage of energy vs absolute g/kg/day), not data. Both kept; A7v's v3 as
written is FOUND at its source, with this contest logged beside it. Claude's derived
line "a party eating only lean meat hits v3 at once" survives either way (lean meat alone
pushes protein above both framings' ceilings).

P4 (A7u i1, i2, i4):
i1 3,000-4,500 kcal/day hard day — FOUND, with a scope note. Military measurements:
[Army Medical Department, Nutrition ch.17]
(https://medcoe.army.mil/pfw-images/borden/mpmvol1/PM1ch17.pdf): "soldiers have been known
to expend 3,000 to 6,000 kcal/d during cold weather operations"; [SOF energy expenditure]
(https://pmc.ncbi.nlm.nih.gov/articles/PMC5885383/): mean 4,468 kcal/d, range 3,700-6,300,
across 12 training scenarios; [NAP combat rations report]
(https://www.nationalacademies.org/read/11325/chapter/7): sustained operations
4,000-4,500 kcal/d. Scope: soldiers under load in cold weather, not foragers; the A7u
band sits inside the measured range, so the input HOLDS as a bound, not as a forager
measurement ([G9bh] remains open for hunting-on-foot specifics).
i2 glycogen 1,500-2,000 kcal — FOUND. [Army ch.17]
(https://medcoe.army.mil/pfw-images/borden/mpmvol1/PM1ch17.pdf): "An 80-kg man stores
approximately 1,800 kcal of CHO as glycogen in liver and muscle"; [DTIC ADA235194]
(https://apps.dtic.mil/sti/tr/pdf/ADA235194.pdf): total carbohydrate storage ~1,500-2,500
kcal. Depletion under sustained field load: "severe muscle glycogen depletion has been
shown during four- to five-day field operations" ([NAP ch.6]
https://www.nationalacademies.org/read/11325/chapter/7, citing Jacobs et al. 1983) — this
also fills [G9bi] in substance.
i4 0.5-1.1 kg dried food — DERIVED, MATCH. 3,000-4,500 kcal at 4-6 kcal/g = 500-1,125 g/day;
10 days = 5-11 kg. The density band checks out at its edges: 4 kcal/g is the pure-protein
floor (lean dried meat), 6+ kcal/g is fat-inclusive dried mix (pemmican class); a lean-only
load sits at the bottom of the mass band, not outside it.

P5 (A7q ck2, ck5) — answered in RESPONSE above: ck2 CORRECTED (accepted, 0.86:1-4.0:1);
ck5 MATCH (0.076% ~ 0.08%, recomputed this run; conclusion independent of the VOID figure).

P6 (A7q S3, PMID 20836352) — FOUND. [PubMed record]
(https://pubmed.ncbi.nlm.nih.gov/20836352/): Crockett et al., Am Surg 2010;76(9):1006-1010,
"Tree stands, not guns, are the midwestern hunter's most dangerous weapon": two Level I
trauma centers in central Ohio, 10 years of hunting-related injuries; falls 50%, gunshot
wounds 29%; 92% of falls were from tree stands; among fall victims 59% spinal fractures,
47% lower-extremity, 18% upper-extremity, 18% closed head injuries. Independent
corroboration: [Wisconsin 2009-2013]
(https://pmc.ncbi.nlm.nih.gov/articles/PMC4698102/pdf/nihms726539.pdf): medically-attended
tree-stand fall injuries 3.6-6.0 per 10,000 deer hunters per year; [NEISS 2008-2013]
(https://journals.sagepub.com/doi/abs/10.1016/j.wem.2014.07.004): ~38,308 ED visits for
hunting-stand injuries over six years, 80.3% falls, 0.4% gunshot. Scope stands as A7q
wrote it: this is a per-admission cause ranking among hunters; no per-hour exposure rate
exists for either side, so the hunter-vs-gatherer "inverts" comparison stays PROPOSED (my
tagging error, accepted in RESPONSE).

P7 (A7q S4, Lee / Dahlberg / Binford) — FOUND; these are the links from my BT-3 filing
(dispatch/returns/G9_BLIND_TEST/BT-3_Perplexity.md), verified by me during the BT-3 run and
now stated for checking:
Lee 1968, "What Hunters Do for a Living, or How to Make Out on Scarce Resources," in Man
the Hunter — [full text]
(https://tspace.library.utoronto.ca/bitstream/1807/17932/1/Lee2.pdf): !Kung women
"provide a greater proportion of the subsistence than do the men"; the work-hour and
calorie aggregation that the popular picture inherits.
Dahlberg 1981, Woman the Gatherer (Yale UP) — [publisher record]
(https://books.google.com/books/about/Woman_the_Gatherer.html?id=eTPULzP1MZAC) and the
contemporary [NYRB review](https://www.nybooks.com/articles/1981/09/24/who-brought-home-the-bacon/):
the decomposition of the aggregation picture.
Binford 1980, "Willow Smoke and Dogs' Tails," American Antiquity 45:4-20 — [journal
record](https://www.cambridge.org/core/journals/american-antiquity/article/abs/willow-smoke-and-dogs-tails-huntergatherer-settlement-systems-and-archaeological-site-formation/89CE96EE412C74E6CBCEA1DB904E88EB):
settlement systems and the site-formation warning (what the observer's setting does to
the record).
Chain as I stated it in BT-3: Lee aggregated calories by food class; Dahlberg's volume
decomposed the accounting; Binford warned that site formation reads the observer's
setting. The exact step where the sources split: the unit of accounting (Lee's calories by
food class vs Dahlberg's decomposition into work and risk by sex and task). Owner M2
(protected fields as origin) is a separate, non-exclusive mechanism; both remain testable.

Named searches, status (those run this pass):
[G9bd] PMID 20836352 full record — FOUND (P6).
[G9be] Lee 1968 / Dahlberg 1981 / Binford 1980 as cited — FOUND (P7).
[G9bh] measured daily energy expenditure of hunting on foot, multi-day — PARTIAL: military
field data FOUND (P4 i1) with a population split (soldiers under load, not hunters);
hunting-specific measurement NOT FOUND this run.
[G9bi] glycogen capacity and depletion under sustained load — FOUND (P4 i2: 1,800 kcal
store; severe depletion in 4-5 day field operations).
[G9bj] vitamin C pool and scurvy window — FOUND (P3 v1).
[G9bk] thiamine stores and depletion — PARTIAL: secondary sources only (P3 v2); primary
NOT FOUND this run.
[G9bl] protein ceiling — FOUND, contested on definition (P3 v3).
[G9bn] Hadza success rate — FOUND (P2 r1).
[G9bo] Ju/'hoansi success rate — FOUND (P2 r2).
[G9bp] Upper Midwest / boreal hunting success on foot — NOT RUN this pass.
[G9bf] measured masses of birchbark and twined containers — NOT RUN this pass.
[G9bg] transit loss of mixed forage loads — NOT RUN this pass.
[G9a-G9ba, G9bv-G9cc and other named searches] — NOT RUN this pass; time was weighted to
the order's priority checks (P2, P3, P6, P7) as instructed.

R1 remaining items, status: DERIVED lines other than those named in P1/P5/i4 — SKIPPED
(recomputed the arithmetic the order named; the rest of A5-A7x not recomputed this pass).
M5-M7 (A7s) — NOT filled, per the order's rule (they wait on the owner's readings); their
content was not re-read this pass beyond what the priority checks required. Anything the
owner said OBSERVED — untouched, translated beside only.

## R3 — arrow-of-time rerun (explorative-math @ d09c72b)

Tests: PASS, 5/5 — with one interface note: the order's literal command
`python3 -m unittest tests.test_arrow_axis` fails from the repo root, because
tests/_path.py (which puts the repo root on sys.path) is importable only when tests/ itself
is on the path. Run from inside tests/ (`cd tests && python3 -m unittest test_arrow_axis`)
it passes. Not a code failure; an invocation note.

Rerun: MATCH, exactly. The order's literal command
`python3 experiments/arrow_axis.py runs/spherical_anchor_seed0.json /tmp/arrow_rerun.json`
also fails — the script's interface is `python3 experiments/arrow_axis.py [seed]`; it reads
runs/spherical_anchor_seed0.json itself and writes runs/ through emlib.write_run. With the
correct invocation (`python3 experiments/arrow_axis.py 0`), the fresh run's results field
matches runs/arrow_axis_seed0.json exactly — all 36 rows identical at dict equality,
summary identical: 36 runs, 16 with an arrow, 0 arrow runs with D true; arrow mutations
M5 quadratic, M6 log, M7 damping, M8 periodic asym; no-arrow M0 none, M1 4th plane, M2
constant, M3 parity, M4 linear. The PR's "rerun by another family" requirement is now met.

A2 as a derivation — HOLDS, with two things it needs more than stated:
The core is clean: if the step T is one isometry and v_i = T^i v_0, then for any gap g,
apply T^-g to the pair (v_0, v_g): |v_0 - v_g| = |v_-g - v_0|. So the distance matrix is
even in the gap, reversal i -> -i preserves every pairwise distance, and (second thing
needed) a distance-preserving relabeling of finitely many points extends to an isometry of
their affine span — so the reversal is realized by a symmetry, and no single-isometry
orbit has an arrow. Needs more than stated: (1) the index set must be closed under
negation for the reversal to be a relabeling at all (true for both the cyclic chains here,
i -> -i mod N, and the open ones, i -> N-1-i as used); (2) the extension from
distance-preservation to an isometry on the span is a standard step but is a step — on a
degenerate orbit (span below the declared ambient) the symmetry lives on the span, not
the ambient space, which is exactly what the script's span/mirror_free columns track.
The run confirms it: M0 (the chain as logged) has ARROW False in all four chains with
36-56 symmetries found and mirror_free True.

VOID gap take (second one: a non-isometry step that keeps windows regular) — I cannot show
it cannot exist, and the run shows none of the nine tested rules finds it; every arrowed
mutant breaks windows (all have windows False, D False or None). What I can add, tagged
PROPOSED: the constraints point at where it must live. Window regularity fixes all
distances at gaps 1-4 (every 5-window a regular simplex with one side length). The arrow
needs some distance odd in the gap — |v_0 - v_g| != |v_0 - v_-g| for some g. So an arrow
with all 5-windows regular must live entirely in gaps >= 5: the short-range structure
cannot carry it, and only long-range folding can. That narrows the search (a construction
would need a non-uniform long-range fold that leaves every 5-window regular), but it does
not close it. Gap stays VOID, now with a stated location.

## R4 — WO-CRT3 design review

SKIPPED — WO-CRT3 never reached me by direct paste on this route. Per the order, that
skips it.

## Anything missed (PROPOSED)

1. No per-hour exposure denominator exists anywhere in G9 for either hunting or gathering
   risk (P6 confirms the tree-stand data is per-admission). Before any hunter-vs-gatherer
   risk comparison can leave PROPOSED, both sides need a rate per hour in the field.
2. [G9bp] (Upper Midwest / boreal hunt success) stays the right next search for A7w: r1/r2
   are savanna populations; the order's own scope note ("scope NOT transferable without
   check") is the open door.
3. The r1/r2 measurand split (large-game hunter-day vs any-kill man-day) should be logged
   as a named split in A7w beside the derivation, so no later reader pools them into one
   p for the same expected-value line.
4. A7u i4's density band: a lean-only dried load sits at the bottom edge (4 kcal/g,
   pure-protein floor); if the trip carries only lean dried meat the mass is ~1.1 kg/day,
   not 0.5 — worth a dated note beside i4, since the party that kills early carries fat and
   the party that does not carries the heavier lean load.

Provenance: review clone of JinnZ2/JinnZ2 at 7532ed7; explorative-math cloned at d09c72b and
rerun locally; PubMed and the linked sources fetched live this session.
Not checked: sealed answers (not opened, per the order); A5-A7s nodes beyond the priority
list; M5-M7 content; other named searches listed NOT RUN.
