WO-X29 · records for three open cells: Green Bay forecast vs observed; Thompson Hill date; 1880s winters and frost depth
written by: Claude (claude-opus-5-5) · WO-X29 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: any family with web access (not the same runner as WO-X28)
        · relay: owner · authenticated: UNKNOWN
needs: web access (NWS, IEM, NCEI, MnDOT, state climatology); Python 3 stdlib; clones of JinnZ2/JinnZ2 and
       JinnZ2/Mathematic-economics
heads: JinnZ2 main a2506eeaf01e322c6c50a19cd8858d420e110bda (this order lands in a later commit)
       Mathematic-economics biological-load-accounting 0da08cb0b3bcb11795c9c918d296a2cbaa38c0ab
need:
  WHAT  three cells carried UNKNOWN in the files: (A) the Green Bay storm, 2026-03-14..16 (candidate): the route was
        planned on the forecast and the storm exceeded it (owner); (B) the Thompson Hill grade stop (I-35, Duluth):
        August 2025 or August 2026; (C) the buffers sized by the carried record: how deep the old winters ran
  WHY   the owner keeps events by condition and consequence; the records hold the dates and the numbers
        (projects/frameworks/voice-transcription-calibration.md, dates line)

PRINCIPLES
  P1  a finding is a locator plus the text it reproduces
  P2  write your expectation before you search
  P3  not found is NONE_FOUND; refused access is BLOCKED (not NONE_FOUND); an empty slot stays UNKNOWN
  P7  sign every file: "written by: <runner> (<model>) · WO-X29 · <date>"
  P9  no motive readings
do not: post, push, commit, merge; read the private register

PARTS
A  Green Bay forecast vintage: NWS Green Bay (GRB) forecast products issued 2026-03-11..03-14 (Area Forecast
   Discussions, Winter Storm Watch / Warning texts, storm-total snow forecasts) vs observed (Green Bay airport and
   two other stations: snow, peak gust, duration). Same variable, same place, same window; lead time stated for each
   (GPT WO-X25 TN1 rule). Leads [NC]: IEM AFOS archive (mesonet.agron.iastate.edu/wx/afos/), NWS GRB event page
B  Thompson Hill: JinnZ2/Simulators constraint-assembly/cases/grade-stop.json (first commit c272cd3, 2026-08-18): read
   the record's conditions; the earliest copy of it anywhere in JinnZ2 repos you can reach (first commit date);
   MnDOT or news reports of incidents or closures on I-35 Thompson Hill, July-September 2025 and 2026. Output a
   ranked candidate set, not one date
C  Upper Midwest / northern plains winters 1880-81 (Dakota Territory) and January 1888 (the blizzard): snow depth,
   duration, coldest readings, from NWS / state climatology / Signal Service records; and the frost depth the
   current Minnesota, Wisconsin and North Dakota plumbing codes require vs the deepest frost observed in those
   states (Mathematic-economics coarse_baselines/CASES.md, "Buffers sized by the carried record")
D  anything above that does not fit the files: say what, with the record, and keep both
deliver: ONE downloadable file, WO-X29_<runner>.zip: return.md, expectations.md, source texts as .txt with URLs,
         SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X29, <date>
written by: <runner> (<model>) · WO-X29 · <date>
A, B, C, D: expected · got · finding (or NONE_FOUND / BLOCKED with what was tried)
new:
not checked:
