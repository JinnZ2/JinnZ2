WO-X21 · one list of human hazards, asked of the cab and the desk; source every threshold; the float driver's draw
written by: Claude (claude-opus-5-5) · WO-X21 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Grok, GPT, Kimi) ·
        relay: owner · authenticated: UNKNOWN
needs: a clone of JinnZ2/Mathematic-economics and JinnZ2/JinnZ2; Python 3 stdlib; web access
heads: Mathematic-economics biological-load-accounting  c2d48069b420e826d22890e0affdd994eae020ff  (through PR #85)
       JinnZ2 main 8704d996e477866d37cc302810fccc91aa906f14 (this order lands in a later commit)
need:
  WHAT  owner, voice 2026-12-07: "what is considered hazardous for any human being. That needs to be just a this is
        hazardous. So, exposure to temperatures beyond this range is considered hazardous." · "apples to apples. So,
        what is an office worker exposed to? What is somebody out in the field ... exposed to? And let's classify the
        hazards." · "I just want to take personal feelings or whatever else out of it ... just put physics down." ·
        On tolerance: "to say that being sheltered is the default and that anything outside of that is just taken
        for granted, then that part of the flexibility of those other human beings is not being accounted for as its
        skill." Aisha answered first (dispatch/returns/WO-X21/aisha_WO-X21-AISHA.txt): 28 more hazards, eight classes,
        a basis field, control supplier, a sensitivity table that adapts and never screens.
        The register: ME labor_thermodynamics/biological_load/hazard_register/ (hazards.json, hazards.py). 50 hazards;
        0 of 50 thresholds sourced; every cab and desk cell needs a check.
  WHY   a body threshold does not depend on the region or the job; until each is sourced, the list is a shape

PRINCIPLES (what decides)
  P1  a finding is a location plus an input that reproduces it
  P2  write your expectation before you run; keep what disagreed
  P3  a missing value stays a state (UNKNOWN), never 0; NO needs as much evidence as YES (Aisha)
  P4  same list, same evidence rule, for every workplace
  P5  your own earlier finding, as applied: confirm or correct it; do not count it as independent
  P6  weight by read depth: PRIMARY_TEXT > CARRIED > NC; a standard's own text beats a summary of it
  P7  sign every file you deliver: "written by: <runner> (<model>) · WO-X21 · <date>" inside the file
  P8  differences go through dispatch/DISAGREEMENT_TRIAGE.md (T1-T5, guards G1-G9); report each row
  P9  no score and no single total, ever; a count per class with dose and duration beside it
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator.
do not: post, push, commit, merge; read the private register; look at other families' answers

PARTS (each: break it, or NONE_FOUND with what you tried)
A  source the thresholds. For each of H1-H50: the body threshold from the primary standard or study (ACGIH cold-
   stress TLV and work/warm-up schedule; NWS wind chill frostbite times; NIOSH heat REL/RAL; clinical definitions of
   hypothermia and heat stroke; dehydration; IARC classifications for diesel exhaust and mineral oils; product SDS
   for road salt brines, coolant, DEF, battery acid; NIOSH and OSHA limits for CO, noise and CO2; ISO 2631 for
   vibration; the revised NIOSH lifting equation; NIOSH on shift work and sedentary time; WHO or CDC on infectious
   exposure). Mark each SOURCED with its locator, or keep UNKNOWN with what you tried. Where the standard is a range
   or a band rather than a line, record the band (owner, Claude: limits vary by person)
B  check every cell. For the cab (a float driver's record; the owner's own words are the source for the YES cells
   she named) and for the desk (Claude's and Aisha's same-scale rows, PROPOSED): is each presence right? Is anything
   marked YES without a recorded presence, or NO without evidence? Who supplies the control, line by line?
C  run hazards.py; break the checker (a line answered for one workplace and not the other; a NO with nothing behind
   it; a total sneaking in)
D  the classes and the basis field: is any line in the wrong class (e.g. sun UV under THERMAL; indoor air under
   SUPPLY)? Is any hazard counted twice under two lines?
E  the tolerance band: any published measure of individual variation in cold or heat tolerance (acclimatization,
   body composition, metabolic rate) and any way a workplace record counts hours spent beyond a sheltered band
F  the float driver's draw (queued, voice 13:38): call-off or absence rates by weather in trucking or any shift
   work; who fills the vacated work; any study of exposure by assignment type (float, relief, extra board, on-call)
deliver: ONE downloadable file, WO-X21_<runner>.zip: return.md, expectations.md, a hazards.json with your filled
         thresholds and cell checks (as a separate file, not overwriting), excerpts with locators as .txt, run
         outputs, SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X21, <date>
written by: <runner> (<model>) · WO-X21 · <date>
runner / addressee / model / relay / authenticated:
heads:          SHAs read · MATCH/MISMATCH
A..F:           expected · got · finding or NONE_FOUND
triage rows:    each difference you met (P8)
new:
not checked:
