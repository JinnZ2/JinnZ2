# WO-FORESTGAPS1 return — Kimi

```text
Agent      Kimi
Operator   the owner
Model      Kimi K3 (Moonshot AI family); exact version not exposed to this session
Session    interactive relay session, 2026-12-28/29 (UTC)
Say        OPT-IN, whole order
Based-on   ee50b8ff111d9ef06d6190390b66364be5a70bc7 (JinnZ2/Simulators PR #395).
           PR head checked 2026-12-29 via the API: still ee50b8ff, state merged.
           No newer version in the PR; this review is of that commit.
Blind      kept. No other family's return read; this was drafted and sealed
           from the order's files and my own runs only.
Scope      HOLDOUT_C.md, OPEN_QUESTIONS.md, SUPPLEMENT_NOTES.md,
           supplements/zuma2025_studies_2022_on.csv, holdout/anchor_studies.csv,
           all at ee50b8ff; plus the dataset record at zenodo.org/records/10403125
           (README, Open_code.R, source CSV header) and the Mendeley deposit
           record page for doi:10.17632/s8n5w724mf.1
Not-checked  other families' returns; HOLDOUT_B.md; HOLDOUT_NEXT_DESIGN.md;
           EXPLORE_* (PRs 334/335) beyond the lines OPEN_QUESTIONS.md quotes;
           the Jiang 2024, Song 2026, Zuma 2025 papers themselves; the journal
           copy of Zuma SI2 (listed 56 KB); FungalRoot, TRY, First Records data
           files; the PubMed count of 293; holdout rows (not in the tree)
```

Tags as in the order: OBSERVED / DERIVED / PROPOSED / VOID. RAN_CODE or
READ_ONLY marked per step.

## S1 — own list, written before opening OPEN_QUESTIONS.md or SUPPLEMENT_NOTES.md

READ_ONLY. Sources: HOLDOUT_C.md and the first lines of anchor_studies.csv only.

1. **B1 AI** — missing: one covariate fit of rr on AI with experimental setting
   and duration held. The columns are already in the file. Reason: interval miss
   with no overlap and a sign flip against the sealed anchor fit, and the
   method-mix drift (field rows 0.040→0.203, >6-month experiments 0.077→0.342)
   sits on exactly those columns; HOLDOUT_C says the cause is NOT RECORDED
   because that fit was not run.
2. **B1 MAP** — missing: the same covariate fit for MAP, plus AI and MAP in one
   fit so the two proxies can disagree. Reason: same miss shape as B1 AI; A1's
   stated signature is a sign disagreement, and both sides reading INDETERMINATE
   leaves A1 untestable.
3. **B2** — missing: more long-duration studies (power where the mix drifted),
   and a duration-stratified read to tell a true zero from a mix artifact.
   Reason: point estimate ≈ 0 with a tight interval [−0.0068, +0.0027], and the
   holdout samples >6-month experiments about four times as often as the anchor.
4. **B3** — missing: the owed toolbox run, and a fit split by setting. Reason:
   interval_hit "yes" is gated "toolbox owed" in HOLDOUT_C §5, and its own
   moderator (Experimental.setting) is the drifting column (148 anchor field
   rows against 460 holdout).
5. **B4** — missing: the Life.form mix by side (HOLDOUT_C: NOT RECORDED — not
   in the scoring order's table), and the owed toolbox run. Reason: no interval
   miss, but the direction holds by construction, so the gate is what stands.
6. **R5** — missing: the same covariate fit as B1 (same NOT RECORDED cause),
   and someone running the CB_R5_ORIGIN placeholder as a separate dated record:
   non-native minus native by era, sealed before scoring. Reason: the
   placeholder is named in HOLDOUT_C and left open.

Cross-cutting (mine): crowding probes for B1–B4 are sealed NOT RECORDED — a
measurement missing on all four; and for anything to be scored again, studies
the spent holdout cannot supply.

## S2 — compare against OPEN_QUESTIONS.md

READ_ONLY. Format: AGREES / DIFFERS / MISSING (mine, not there) / EXTRA (there,
not mine), then who is right and what decides it.

**Marker 1 — aridity (B1 AI).** AGREES: my covariate fit is their "joint slope
with the methods held" / shared gap S2 (fuller fit, each side of 2018 on its
own). EXTRA (theirs): the live × sterilised, two-water-level experiment
(separates climate-through-soil from water-in-pot); watering-in-pots as a VOID
column; and the explain-vs-score split — S2 explains and scores nothing, only
S1's new studies can score. MISSING (mine): nothing material. Right: theirs is
the fuller map. What decides: the S2 fit itself, run first because it is free —
if the flip survives methods held, the experiment is what remains.

**Marker 2 — rainfall (B1 MAP).** AGREES: my "AI and MAP in one fit" is their
"rainfall and aridity in one fit". DIFFERS in the decision rule only: I framed
the joint fit as a test of A1 (sign disagreement); they frame it as
keep-or-merge (fold marker 2 into 1 if rainfall adds nothing). Same fit; their
decision is the actionable one. EXTRA: the merge plan; "waits on marker 1".
Right: theirs. What decides: rainfall's interval once aridity is in the fit —
their own falsifier.

**Marker 3 — duration (B2).** DIFFERS: I asked for more long-duration studies
and a stratified read; they show more of the same cannot close it (1436 needed
against 47) and that the gap is a WITHIN-STUDY time series (only 13 of 155
anchor studies vary duration inside the study). They are right. What decides:
the n-needed arithmetic already on record, plus the within-study count — both
verified in S3 below. EXTRA (theirs): Phase1.m.ori as the unread conditioning
clock (shared gap S5, free and first); the two-clock experiment; the Liu 2024,
Ke 2021, Dostal 2025 records. MISSING (mine): nothing.

**Marker 4 — pot against field (B3).** AGREES in part: my "fit split by
setting" is their S2 fuller fit. DIFFERS on the closer: I treated an unpaired
split as informative; they show unpaired splits cannot close it (21400 needed;
3 anchor and 2 holdout studies hold both settings; the Forero pairs are
confounded 3–16× on time; the two things a pot changes push opposite ways,
+0.0007 and −0.0015). They are right. EXTRA (theirs): pot volume as a VOID
column; Phase2.grow as the unfitted neighbour column; the four-arm experiment
(small pot / large pot / sunk pot / open plot, ± neighbours, same days).
MISSING (mine): the owed toolbox run from HOLDOUT_C §5 is not carried in this
file. It is out of this file's scope — a review gate, not a decision gap — but
it is on record and still owed.

**Marker 5 — woody (B4).** AGREES that something stands in; DIFFERS in level:
mine was bookkeeping (Life.form mix by side), theirs is substance — replace the
woody stand-in with fungal type and litter lignin, neither of which is in the
file. Theirs subsumes mine: the FungalRoot join answers the mix question
directly. EXTRA (theirs): the +0.38 / +0.12 fungal-type lead (PR 335, seen
after the holdout opened — a lead, not a score); litter lignin VOID; the
~16-study falsifier; "closest of the six to a decision". MISSING (mine): the
toolbox gate, same scoping note as marker 4. Right: theirs on substance; my
count is a free precursor. What decides: a sealed fungal-type contrast at the
+0.12 size with about 16 studies.

**Marker 6 — non-native (R5).** AGREES: my era-split moderator refit is their
"compare inside the both-origin studies only" joined with years since
introduction; theirs is better identified (within-study pairs, a continuous
arrival-year variable). EXTRA (theirs): the flip located in Self-Other
(+0.07→−0.18 while Self-Sterilized went +0.48→+0.06) — the observation that
generates the disease-build-up account; MODEL WORK (the model has no pathogen
pool, so no model prediction was possible); the First Records join; the
home-range arm. MISSING (mine): nothing material. Right: theirs. What decides:
whether the difference tracks years since introduction inside both-origin
studies.

Overall: on all six, their list matches or strictly improves mine. My two
genuine additions are the B3/B4 toolbox gates, which belong to HOLDOUT_C's
review bookkeeping rather than to this gap map.

## S3 — numbers recounted from anchor_studies.csv

RAN_CODE (pandas on the CSV at ee50b8ff; study = unique `Author` value).
Why picked: these counts carry the marker logic — the paired-control scarcity
(marker 4), the wrong-comparison reading (marker 3), the free S5 column
(marker 3), the both-origin base (marker 6), and the denominators every
"needed" count divides by.

```text
#   claim in OPEN_QUESTIONS.md                                  my count            verdict
1   3707 anchor rows                                            3707                HOLDS
2   155 anchor studies                                          155                 HOLDS
3   "Only 13 of 155 anchor studies vary the duration             13                  HOLDS
    inside the study" (>1 distinct Phase2.time per study)
4   "Median 2.25 months"                                        row-level median
                                                                = 2.25              HOLDS (note a)
5   "11 studies run past 12" (any Phase2.time > 12)             11                  HOLDS
6   Phase1.m.ori: "a number for all 2591 greenhouse-             2591 / 74 / 1116    HOLDS (note b)
    conditioned anchor rows (74 studies) and the word Field
    for the other 1116"
7   "It runs 0.5 to 72, study median 3; only 3 studies           0.5 / 72 / 3 / 3    HOLDS
    vary it inside the study"
8   "Anchor: 141 studies have greenhouse rows, 17 field,         141 / 17 / 3 / 148  HOLDS
    3 both; 148 of 3707 rows are field"
9   "Phase2.grow: 1927 rows alone, 1780 with competition,        1927 / 1780 / 15    HOLDS
    15 studies hold both"
10  "50 of 155 anchor studies hold both origins"                 50                  HOLDS
bonus  B2 anchor "154 studies" (marker 3 Tested line)            154 studies have    HOLDS
                                                                a non-NA
                                                                Phase2.time
                                                                (6 NA rows)
```

Notes:
- (a) "Median 2.25 months" is the row-level median over all valid Phase2.time
  values. It matches, but the base is unlabeled: the median within-study range
  among the 13 varying studies is 1.75, and the median of their maxima is 3.25.
  The claim survives on its plainest reading; a reader could land on the other
  two. Wording note, not a mismatch.
- (b) Exact one-to-one structure behind claim 6: numeric Phase1.m.ori pairs
  with Phase1.m = Greenhouse on all 2591 rows, "Field" with Phase1.m = Field on
  all 1116, no exceptions. 12 of the 2591 numeric rows have Experimental.setting
  = Field (greenhouse-conditioned, field-grown) — see S8.

Ten of ten claims HOLDS, plus the bonus count. No MISMATCH.

## S4 — the proposed experiments: one rival each would not tell apart

READ_ONLY (reasoning on the designs as written; the file itself flags them as
outlines with no sizes worked out).

**Marker 1 (dryness gradient, two water levels, live/sterilised).**
Rival it would not tell apart: legacy vegetation. Soils from sites along a
dryness gradient also carry the imprint of different local plant communities;
if the feedback slope follows site dryness at both water levels, "climate acts
through the soil brought in" and "the soils were conditioned by different
species" give the same reading. Live/sterilised splits biotic from abiotic, not
climate-history from species-history. Smallest change: recondition all brought-
in soils with the same species set in the common garden for one phase before
the test phase; a slope that survives the reset is the site's, not the prior
plants'.

**Marker 2 (no experiment of its own; site choice inside marker 1).**
Rival: temperature. Sites with the same rainfall and different aridity index
differ in MAT/PET by construction (AI is P over PET), so the two "climate"
readings are confounded with temperature. Smallest change: match the same-
rainfall sites on MAT (pick within a temperature band, or carry MAT as a
covariate), so aridity varies through seasonality and demand, not warmth.

**Marker 3 (one soil, two species, two clocks, staggered starts).**
Rival: plant age. Staggering starts puts every growing phase in the same
season, but a pot harvested at 8 months holds an 8-month-old plant and a pot
harvested at 1 month a 1-month-old one — growing duration and ontogeny move
together. Smallest change: add an age-control arm (same total plant age,
different time in the conditioned soil, e.g. transplants started in inert
medium), so time-in-soil and age separate.

**Marker 4 (small pot / large pot / sunk pot / open plot).**
Rival for the sunk-pot-against-open-plot arm ("the wall"): the sunk pot is not
only walled — digging and drainage holes exchange water and biota with the
field soil, so "wall" and "exchange" move together. Smallest change: split the
sunk arm into mesh-bottom (biota/water exchange open) and solid-bottom
(exchange closed) pots; the contrast between the two sunk kinds isolates the
wall from the leak.

**Marker 5 (fungal-type family pairs, litter in/out, lignin measured).**
Rival: litter chemistry other than lignin. Within the few families that hold
both fungal types, fungal type covaries with leaf habit and litter N/C:N/
tannins, so "follows fungal type" and "follows litter quality" give the same
reading. Smallest change: reciprocal litter transplant — ectomycorrhizal litter
onto arbuscular soil and back; litter-carried effects then separate from
root-associated fungal effects without needing every covarying trait measured.

**Marker 6 (one newcomer, sites by arrival year, home-range arm, disease
knock-back).**
Rival: the knock-back is not specific. A biocide arm that removes the arrival-
year trend implicates "something alive", but fungicide or autoclave removes
mutualists and saprotrophs beside pathogens, so "disease build-up carries it"
and "knock-back resets any soil biota" give the same reading. Smallest change:
split the knock-back into targeted arms (fungicide / bactericide / autoclave-
then-reinoculate with a disease filtrate) and measure pathogen load directly
(e.g. qPCR of the known enemies), so the mechanism is observed, not inferred
from removal.

NONE_FOUND not used; a rival was found for each of the six.

## S5 — supplements opened at their own addresses

RAN_CODE. Two of the named supplements opened; statements checked against what
was actually there.

**Source 1: the dataset's own record, zenodo.org/records/10403125**
(SUPPLEMENT_NOTES §4). Opened via the Zenodo API on 2026-12-29 (HTTP 200).

1. "The README names every column." — The source CSV header carries 28 columns
   (N, Author, Year, …, group). The README names 27 of them — everything except
   the row counter `N`. HOLDS in substance; the one unnamed column is a row
   index.
2. "`Phase1.m.ori` is the conditioning time **in months**, or the word Field."
   — The README's own words are "Phase1.m.ori: environment/duration (months) in
   months during conditioning phase (field vs. greenhouse)". The data back the
   notes' reading exactly: on the anchor side, numeric ⇔ Phase1.m = Greenhouse
   (2591 rows), "Field" ⇔ Phase1.m = Field (1116 rows), no third value, no
   exception. HOLDS.
3. "Open_code.R … 33 kB, CC0, md5 c1ddef33827401be7eca4e66b1fd8fe6." — Fetched
   32,984 bytes; md5 c1ddef33827401be7eca4e66b1fd8fe6. HOLDS. The notes report
   four failed ways and "anyone with a browser can open it"; the API path
   opened on the first try here — consistent with the file being reachable,
   their report being about their tools.

**Source 2: Zuma et al. 2025 deposit, doi:10.17632/s8n5w724mf.1**
(SUPPLEMENT_NOTES §1). Record page opened via the Mendeley public API on
2026-12-29 (HTTP 200).

1. "Files read from the author's own deposit … its spreadsheet is listed at
   … the deposit's at 50.9 KB." — The deposit lists "Supplementary Information
   2.xlsx" at 52,158 bytes = 50.9 KiB. HOLDS. The journal copy's 56 KB listing
   was not checked: UNASSESSED.
2. "184 two-phase greenhouse studies, published 2002 to 2024. One row each"
   (and the columns list) — the file download was refused twice (HTTP 403,
   plain and browser UA; the mirror wants a browser session). UNASSESSED at the
   source, never passed. Indirect, weaker check on the repo copy
   (`supplements/zuma2025_studies_2022_on.csv`, retyped from the rendered
   source): 45 data rows; autoclave 27, gamma 14, steam 4; 14 with no usable
   ratio; 17 reporting a sterile-against-live comparison; marker_by_title
   totals 10/6/3/3/3/1 for markers 1–6 — all matching the notes' counted
   claims. That verifies the copy, not the source.
3. The named flaws (row 66 carrying row 88's authors; row 75's ratio reading
   "01:10:00"; the 376−190 arithmetic against the paper's 192) — same 403:
   UNASSESSED at the source. The arithmetic itself is exact as stated
   (376−190=186≠184; 376−192=184).

**Held-back outcome column.** The notes say the sterile-comparison outcome
column was seen and deliberately not copied, to keep a future seal possible.
That is the right call and I did not go around it: the 403 stopped the download
anyway, and the repo copy already omits that column.

## S6 — Open_code.R, every model formula word for word

RAN_CODE (downloaded and read; 477 lines, 32,984 bytes, md5 as above). What
stopped the author did not stop this session; nothing stopped me.

Effect-size definitions (lines 14–15):

```r
PSF.data$rr  <- log(PSF.data$Mean_con/PSF.data$Mean_else)
PSF.data$var <- with(PSF.data, SD_con^2/((N_con)*Mean_con^2)  +  SD_else^2/((N_else)*Mean_else^2))
```

The 31 `rma.mv` calls, by line:

```text
L73   rma.mv(rr, var, data = PSF.data,   mods = ~ Species-1,  random = ~1|Author)
L80   rma.mv(rr, var, data = PSF.spp.data,   mods = ~ Life.form-1)              [no random term]
L84   rma.mv(rr, var, data = PSF.data,   mods = ~ Experimental.setting-1,  random = list(~1|(Species/Author)))
L85   rma.mv(rr, var, data = PSF.data,   mods = ~ Approach-1,              random = list(~1|(Species/Author)))
L86   rma.mv(rr, var, data = PSF.data,   mods = ~ Phase1.m-1,              random = list(~1|(Species/Author)))
L87   rma.mv(rr, var, data = PSF.data,   mods = ~ Phase1.culti-1,          random = list(~1|(Species/Author)))
L88   rma.mv(rr, var, data = PSF.data,   mods = ~ SoilTp-1,                random = list(~1|(Species/Author)))
L89   rma.mv(rr, var, data = PSF.data,   mods = ~ Phase2.grow-1,           random = list(~1|(Species/Author)))
L90   rma.mv(rr, var, data = PSF.data,   mods = ~ Sp.origin-1,             random = list(~1|(Species/Author)))
L91   rma.mv(rr, var, data = PSF.data,   mods = ~ Response-1,              random = list(~1|(Species/Author)))
L207–214  six calls, one per subset (woody/herb/all × field/house):
      rma.mv(rr, var, data = <subset>, mods = ~ Site.sp-1,  random = ~1|Author)
L255  rma.mv(rr, var, data = site.sp.woody.field,  mods = ~ Latitude.abs+Response+Experimental.setting+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L256  rma.mv(rr, var, data = site.sp.woody.house,  mods = ~ Latitude.abs+Response+Phase1.m.ori        +Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L258  rma.mv(rr, var, data = site.sp.herb.field,   mods = ~ Latitude.abs+Response+Experimental.setting+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L259  rma.mv(rr, var, data = site.sp.herb.house,   mods = ~ Latitude.abs+Response+Phase1.m.ori        +Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L261  rma.mv(rr, var, data = site.sp.all,          mods = ~ Latitude.abs+Response+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L265  rma.mv(rr, var, data = site.sp.woody.field, mods = ~ MAT+MAP+Response+Experimental.setting+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L266  rma.mv(rr, var, data = site.sp.woody.house, mods = ~ MAT+MAP+Response+Phase1.m.ori        +Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L268  rma.mv(rr, var, data = site.sp.herb.field,  mods = ~ MAT+MAP+Response+Experimental.setting+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L269  rma.mv(rr, var, data = site.sp.herb.house,  mods = ~ MAT+MAP+Response+Phase1.m.ori        +Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L271  rma.mv(rr, var, data = site.sp.all,         mods = ~ MAT+MAP+Response+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L275  rma.mv(rr, var, data = site.sp.woody.field, mods = ~ AI+Response+Experimental.setting+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L276  rma.mv(rr, var, data = site.sp.woody.house, mods = ~ AI+Response+Phase1.m.ori        +Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L278  rma.mv(rr, var, data = site.sp.herb.field,  mods = ~ AI+Response+Experimental.setting+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L279  rma.mv(rr, var, data = site.sp.herb.house,  mods = ~ AI+Response+Phase1.m.ori        +Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
L281  rma.mv(rr, var, data = site.sp.all,         mods = ~ AI+Response+Approach+Phase1.culti+SoilTp+Phase2.grow+Phase2.time+Sp.origin,  random = list(~1|(Species/Author)))
```

[OBSERVED] in the same file, bearing on the markers:

- **The authors' nesting** (asked about in shared gap S2): random intercepts
  `~1|(Species/Author)` — Species, and Author within Species — on every
  categorical and every final model; `~1|Author` on the Species- and
  Site.sp-level models. The final models run on ~2,063 site-species effect
  sizes meta-analysed first (`mods = ~ Site.sp-1`), not on raw rows.
- **Phase1.m.ori IS read by the published fit** — in all six house-side final
  models (L256, L259, L266, L269, L276, L279), renamed "P1 duration" at line
  313. So marker 3's "the other clock … was never read" and S5's "no fit has
  read it" hold only for the ledger's own fits; the dataset's own published
  model reads that column on greenhouse-conditioned rows (the SAME DATA line —
  "longer conditioning made feedback more negative" — is its coefficient). A
  wording slip of the same kind HOLDOUT_C's 2026-11-24 correction records;
  the information sits two lines away in the same file, so nothing is hidden,
  but "no fit has read it" is broader than true.
- **MAT and MAP are fitted jointly; AI never is.** Every climate model carries
  `MAT+MAP` together; every AI model carries AI alone. Marker 2's "rainfall
  and aridity in one fit" is therefore genuinely unfitted anywhere on record
  here — the cell is real.
- **Field-side asymmetry** (L184 vs L188): woody.field is built with
  `Experimental.setting=="Field"|Phase1.m=="Field"`, herb.field with
  `Experimental.setting!="Greenhouse"|Phase1.m=="Field"` — `!=` against `==`;
  for non-woody rows, any non-Greenhouse setting counts as field.
- Predicted lines (L349–364) fix covariates at P2.time = 6, P1.ori = 6,
  MAP = 1000, MAT = 13 — the published figures' reference values, listed here
  so a later refit can be compared like for like.

## S7 — sentences that read as a result, a score or a prediction

READ_ONLY. The files declare "Not a test, not a score, not a prediction" and
"Everything in this table, and every 'Proposed' line below, is PROPOSED:
nothing in it has been run". Within that frame, these read across the line:

1. "**The single gap that would close the most: S1, new studies.** [DERIVED]"
   — a ranking verdict over the six shared gaps.
2. "By size it could decide three: 1 (aridity), 5 (woody, read as fungal type)
   and, only just, 6 (origin). It would not decide 2 (rainfall) at the size on
   record, nor 3 (duration) or 4 (pot against field): those two need
   experiments built differently, not more of the same." — a prediction about
   what future evidence would decide.
3. "**Status:** OPEN. Closest of the six to a decision." — a score-like
   ranking of marker 5.
4. "Exploratory swap to fungal type (ectomycorrhizal minus arbuscular,
   Self-Other): +0.38 before 2018, +0.12 after, both intervals clear of zero,
   and still there among woody plants alone (PR 335)." — a numeric result; the
   next sentence self-tags "Seen after the holdout was open: a lead, not a
   score."
5. "Split by control (exploratory, PR 334): Self-Other +0.07 then -0.18;
   Self-Sterilized +0.48 then +0.06. The flip sits in Self-Other." — a result
   reading.
6. "Ruled out as the cause, one at a time: one big site, climate range,
   control type (exploratory, PR 335 and PR 334)." — a result.

Assessment: the boundary is held by tags, and the file's own exposure note
admits the SAME DATA lines carry results and warns any session that will seal
to stay off them. I found no untagged result presented as map. But the map is
not result-free, and lines 2 and 3 in particular rank and predict; a sealing
session should treat the whole file as contaminating, exactly as its own note
says. [DERIVED]

## S8 — verdict

**REVIEW_PASS** at ee50b8ff.

The line that decides it: every independent check landed — ten of ten
OPEN_QUESTIONS counts recounted from anchor_studies.csv HOLDS, the Zuma copy
recount 6/6, the README column reading exact on the data, the Open_code.R md5
exact — and the map never re-scores the spent holdout. The flaws found are
wording scope ("no fit has read it" against the published house-side models;
"Median 2.25 months" with an unlabeled base) plus the two owed toolbox gates
this file does not carry; none moves a marker, and the first is the kind this
file's own correction culture records append-only.

What would change it: a recount mismatch on a load-bearing count; evidence
that the held-back outcome column informed the marker_by_title ranking; or the
S1 45-study list turning out unusable on screening (declared VOID in the
file). The two supplements UNASSESSED at source (Zuma SI2 row content, journal
copy) are marked, not passed — if either later contradicts the notes' counts,
this verdict should be re-opened against that line.

The one thing I would look at next, not on the list: the 12 anchor rows that
are greenhouse-conditioned (numeric Phase1.m.ori) but field-grown
(Experimental.setting = Field). They are the only rows that bridge the
conditioning clock and the setting — the exact seam between markers 3 and 4 —
and nobody has named them. Twelve rows is nothing to score on, but they say
whether "conditioned in a greenhouse, grown in the field" is a real, readable
cell before the four-arm experiment in marker 4 is built to create it.

```text
steps run   S1 READ_ONLY  S2 READ_ONLY  S3 RAN_CODE  S4 READ_ONLY
            S5 RAN_CODE   S6 RAN_CODE   S7 READ_ONLY  S8 (this)
empty steps none
VOID steps  none; the two UNASSESSED supplement checks are marked in S5
```
