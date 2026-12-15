Status: Kimi's return filed 2026-12-07 (runner's clock reads 2026-12-08). SHA256SUMS inside the zip: every file OK; one
line (the signature) is not a hash line. Applied to tools/fieldtools/examples/tornado_spring2026_case.json and used as
the first real test of TN1 (date_candidate.py). The date stays a CANDIDATE until the owner confirms it.
written by: Claude (claude-opus-5-5) · WO-X26 results · 2026-12-07 · co-authored, CC0

# WO-X26 results

## Kimi (kimi-k3); heads MATCH-ahead on both repos

```text
A  ONE warning covered a corridor county 2026-05-15..05-19: NWS ARX SVR #75, 11:29 PM CDT Sun 2026-05-17 to
   12:15 AM, SW Clark + NW Jackson; "near Black River Falls, moving north at 45 mph"; quarter hail; radar indicated;
   "This includes Interstate 94 between mile markers 108 and 113"; Hixton named. No tornado warning, no flash flood
   warning for the corridor (34 ARX/MPX products, UGC-parsed)
B  SPC Day 1 SLGT over the corridor at 06Z/13Z/1630Z/20Z, never upgraded; no watch covered a corridor county.
   The "tornado watch until ten PM" from the May chat = WW 213 (NW IA, SW MN, NE NE, SE SD)
C  storm reports in the five corridor counties: NONE_FOUND (SPC 680 rows; IEM LSR 797 rows). The evening's tornadoes
   sit along I-90 in southern MN
D  one system: SD -> Sioux Falls -> Worthington -> NE into WI; gusts 60-82 mph measured upstream; motion 45-60 mph
E  fits: place (exact), Winona origin (SVR #74, 11:16 PM), nothing forecast, warning after she was in it, unwarned
   flooded exit, fast line. Does not fit, both kept: tornado warning (none on record for her road), "not dark yet"
   (sunset 8:25 PM vs warning 11:29 PM), "75 or 70 something" (record: 45 mph motion; 70-82 are gusts [SUPERSEDED: found wrong by GPT WO-X28, Claude, GPT WO-X30: #70 codes 61 kt = 70 mph of motion]), no survey
new  ARX's 2026 event-summary page lists no May 17 event
```

## TN1 test on this case (Claude)

```text
v1  time hint from her phrase "this last spring" (mid-spring, +/- a season): the owner-REJECTED 2026-04-17 ranked
    first, 6.96 vs 6.71 (examples/tornado_spring2026_rank_v1.txt, kept)
fix REJECTED state: an owner's rejection is kept, shown, sorted after open candidates (date_candidate.py; one test)
gap TN1 cannot score storm motion, warning type, light (before / after dark), forecast state. These four carry the
    case's open tensions. PROPOSED as TN1 features; the GPT WO-X25 forecast-vintage field covers one
```

Triage: owner "75 or 70 something" vs archive "45 mph" and "70-82 mph gusts": T3 candidate (motion vs gust are different
quantities), not resolved; G7 not invoked, nothing is called wrong. Her "tornado warning" vs SVR-only archive: T4
candidate (different inputs: her phone's display vs the product archive); residue UNKNOWN until the owner reads the text.
Gemini lead: NOT_FOUND by deletion (activity older than about 3 months removed; owner, 2026-12-07 17:53).
