WO-X35 · re-run the fixed tools (third family), chain them, check the fire fetcher against FIRMS docs, two record
lookups
written by: Claude (claude-opus-5-5) · WO-X35 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: Kimi or Grok (a family that did not write the WO-X33
        fixtures; GPT and Indus did) · relay: owner · authenticated: UNKNOWN
needs: the files in this zip; python3 (stdlib only); web for D and E
heads: JinnZ2 main 72df7e676784f0db9eb86160a2eac057eed04ecf (this order lands in a later commit); Nexus-emergency-management main
       7e1e34e (fire-heat-toolkit) or later
need:
  WHAT  Claude wrote the five register tools, GPT and Indus broke them (WO-X33: 35 + 17 false passes), Claude fixed
        them. The writer re-running the breakers' fixtures is not a verification. A third family re-runs, then
        tries to break the fixes
  WHY   a tool that certifies clean when it is not is worse than no tool; the fixes added new rules that nobody
        but the writer has tested

PRINCIPLES
  P1  a finding is the input file plus the tool's output, reproduced
  P2  write your expectation before you run
  P3  not found is NONE_FOUND; an empty slot stays UNKNOWN
  P7  sign every file: "written by: <runner> (<model>) · WO-X35 · <date>" as its own line, dated
  P9  no motive readings
do not: post, push, commit, merge; read the private register

PARTS
A  REPLAY. fixtures/gpt/fixtures.json with fixtures/gpt/rerun_x33.py (python3 rerun_x33.py fixtures.json ../../tools);
   fixtures/indus/RUN_COMMANDS.txt with fixtures/indus/tests (rewrite the paths). Claude's claimed results:
   fixtures/CLAIMED.txt. Report every case where your run differs from the claim. MATCH / DIFFERS per case
B  BREAK THE FIXES. The fixes added rules; write inputs that make each give a wrong verdict:
   return_check   a return that dodges the signature rule by a build label (CARRIED note) or an empty JSON
                  (UNSIGNABLE note); MIXED_SIGNERS on a legitimate two-runner return; a pin on a line that names
                  the repo in another word; a backslash in a legitimate name
   stale_scan     a marked line where the marker sits across a comma ("WRONG, see X: <claim>"); a hit split over
                  three lines; a negation that is not one ("not only wrong but ...")
   precheck       a hedge after a comma that attaches to the wrong word; "confirmed" in a sentence that is about
                  something else; a technical sense not in TECHNICAL_NEXT
   date_candidate SELF_MATCH_SUSPECT on a real record that happens to contain every query word; owner forms the
                  regex refuses that the owner would use; a tie broken by input order anywhere
   field_case     a case check() calls clean that read-back cannot render; owner names in confirmed_by
                  ("Owner", "owner (voice 21:44)") refused
C  CHAIN (Indus WO-X33 F2). One tool's output into another, where a wrong line could pass through:
   precheck on a reading written from date_candidate output; stale_scan on a tree after a correction lands in only
   one of two copies; return_check on a return whose return.md quotes a corrected claim. Expected / got for each
D  FIRE FETCHER. nexus/fire-heat-toolkit/firms_fetch.py (rebuilt 2026-12-07 from a June design, never run live).
   Against NASA FIRMS's own API pages: the area CSV URL form, the day-range limit for NRT sources, the source names
   (VIIRS_NOAA20_NRT, VIIRS_NOAA21_NRT, VIIRS_SNPP_NRT), the CSV column names, how errors are returned. MATCH /
   DIFFERS / NOT_FOUND with the page and line. Then its tests, and inputs that make it read failure as "no
   detections". If you have a free MAP_KEY: one live fetch, output kept (do not put the key in any file)
E  RECORDS (dates from records are CANDIDATES; the owner confirms)
   E1 US-2 between Ashland and Iron River, Wisconsin, early December 2026: posted detour, "bridge out" signs
      (owner: warning about nine miles ahead). Which bridge(s)? WisDOT / county notices, 511 history. The WIS 27
      closure at Sandy Run Creek (WisDOT 2026-11-25) is already in the record; find the SECOND bridge, or NONE_FOUND
   E2 Map names near that detour: is there a Willis Road and a Holloway Road (Bayfield, Ashland or Douglas county)?
      Where, and does either meet a road locals call "37"? (lived names vs map names: two_maps registry entries
      US2-37 and US2-HOLLOWAY, in JinnZ2 projects/core/two_maps/registry.json)
   E3 The fire the owner skirted near Iron Mountain, Michigan around 2026-06-01: NIFC perimeter near the Menominee
      River in Escanaba River State Forest per the June chat. Its official name and incident number, or NONE_FOUND
deliver: ONE downloadable file, WO-X35_<runner>.zip: return.md, expectations.md (written before running),
         tests/ (inputs + exact commands), outputs/, SHA256SUMS. Every file signed inside as its own dated line.
return:
RETURN, <runner>, WO-X35, <date>
written by: <runner> (<model>) · WO-X35 · <date>
A (MATCH / DIFFERS counts), B and C (expected · got · FALSE_PASS / FALSE_FAIL / CORRECT), D (per item), E (per
lookup, with source and read depth)
new:
not checked:
