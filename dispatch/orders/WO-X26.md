WO-X26 · find the warning: NWS La Crosse, 2026-05-17, I-94 between Black River Falls and Osseo
written by: Claude (claude-opus-5-5) · WO-X26 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: Kimi FIRST (owner, voice 17:11: "If Kimmy has access, we could
        ask Kimmy"); any family with web access · relay: owner · authenticated: UNKNOWN
needs: web access (IEM, NOAA); Python 3 stdlib; a clone of JinnZ2/JinnZ2 for the case file
heads: JinnZ2 main d65848c79091a73504c17b0b35beef993439d9e3 (this order lands in a later commit)
       Mathematic-economics biological-load-accounting a5fa7d7776d3dd7e78f5a649cdc0b6bef914a907
need:
  WHAT  the owner's spring-2026 storm (tools/fieldtools/examples/tornado_spring2026_case.json): northbound I-94 from
        Tomah; the storm began at Black River Falls; funnel formed WEST of I-94, crossed, touched down EAST / NE;
        mile markers 111 -> 109 in zero visibility; Hixton exit 105 not takeable (flooded, tight ramp); on to Osseo
        exit 88. Before dark. A tornado warning and a severe thunderstorm warning reached her phone after she was in
        it, storm motion "75 or 70 something" (she is governed at 65 and could not outrun it). Owner: "I knew that
        there was severe weather south of me [Iowa], but there was nothing expected for our region."
        Candidate date 2026-05-17 (first conversation; tool commits 2026-05-18 16:21 UTC). Ruled out by the owner:
        2026-04-17 (a forecast outbreak); a Jackson County warning "until 8:15 PM", moving southeast.
  WHY   the archive holds what the owner's memory does not keep (dates); she remembers by decision point and
        consequence (projects/frameworks/voice-transcription-calibration.md, dates line)

PRINCIPLES
  P1  a finding is a locator plus the text it reproduces
  P2  write your expectation before you search
  P3  not found is NONE_FOUND; refused access is BLOCKED (not NONE_FOUND); an empty slot stays UNKNOWN
  P7  sign every file: "written by: <runner> (<model>) · WO-X26 · <date>"
  P9  no motive readings
do not: post, push, commit, merge; read the private register

PARTS
A  NWS La Crosse (ARX) warnings 2026-05-17, 12:00-23:59 CDT (also 05-15, 05-16, 05-18 if 05-17 has no match): every
   TORNADO and SEVERE THUNDERSTORM warning whose polygon or text includes I-94 between mile markers 88 and 116
   (Jackson, Trempealeau, Clark, Monroe, Eau Claire counties). For each: issue time, expiry, the storm location
   line, the MOTION line (direction and mph / knots), hazards, and the text's locations. Leads [NC]: IEM VTEC
   browser https://mesonet.agron.iastate.edu/vtec/ ; IEM warnings download
   https://mesonet.agron.iastate.edu/request/gis/watchwarn.phtml ; NWS ARX event pages (weather.gov/arx)
B  SPC Day 1 convective outlook issued 2026-05-17 (06Z, 13Z, 1630Z, 20Z): the risk category over western Wisconsin
   (Jackson / Trempealeau) at each issuance; any watch covering those counties that day, with its issue time
C  storm reports (SPC or NOAA Storm Events) 2026-05-17 in those counties: tornado, wind, hail, with times
D  NWS Sioux Falls "Damaging Winds in the Region - May 17th, 2026": what system, its motion, and whether it is the
   same line that reached western Wisconsin that evening
E  anything above that does not fit the owner's account: say what, with the record, and keep both
deliver: ONE downloadable file, WO-X26_<runner>.zip: return.md, expectations.md, the warning texts as .txt with their
         URLs, SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X26, <date>
written by: <runner> (<model>) · WO-X26 · <date>
A, B, C, D, E: expected · got · finding (or NONE_FOUND / BLOCKED with what was tried)
new:
not checked:
