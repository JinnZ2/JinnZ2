WO-X27 · radar time-stamp for the owner's storm: NEXRAD tornado-vortex and mesocyclone detections over I-94, Black River Falls to Osseo
written by: Claude (claude-opus-5-5) · WO-X27 · 2026-12-07 (part F added 18:22)
runner: whoever runs it (credit the runner) · addressee: Kimi FIRST (ran WO-X26); any family with web access and
        Python · relay: owner · authenticated: UNKNOWN
needs: web access (IEM, NCEI, OpenFEMA); Python 3 stdlib; a clone of JinnZ2/JinnZ2 for the case file
heads: JinnZ2 main 838ead6ff2a9acc568cdb7094897c06f07963b36 (this order lands in a later commit)
       Mathematic-economics biological-load-accounting a5fa7d7776d3dd7e78f5a649cdc0b6bef914a907
need:
  WHAT  tools/fieldtools/examples/tornado_spring2026_case.json, date block. Two candidates stand, each with a conflict:
        2026-05-17 11:29 PM CDT (ARX SVR #75, I-94 MM 108-113; fits the tool commits of 05-18, conflicts with "not dark
        yet") and 2026-05-27 7:46 PM CDT (ARX SVR, I-94 MM 102-119, 25 mph SE; fits daylight, conflicts with the commits).
        New from the owner (voice 2026-12-07 17:58-18:00): the alert on her phone was a severe thunderstorm warning and
        a tornado watch; she was on the WeatherWise app, and it reported a RADAR-INDICATED TORNADO at that time.
  WHY   an app's radar-indicated tornado may come from the radar's own detection algorithms (tornado vortex signature,
        mesocyclone), which are archived with time, place, and storm motion. That would date the event and give the
        storm's speed from the radar, independent of any warning text [PROPOSED; how WeatherWise labels a storm: UNKNOWN]

PRINCIPLES
  P1  a finding is a locator plus the text or rows it reproduces
  P2  write your expectation before you search
  P3  not found is NONE_FOUND; refused access is BLOCKED (not NONE_FOUND); an empty slot stays UNKNOWN
  P7  sign every file: "written by: <runner> (<model>) · WO-X27 · <date>"
  P9  no motive readings
do not: post, push, commit, merge; read the private register

PARTS
A  IEM Archived NEXRAD Storm Attributes (https://mesonet.agron.iastate.edu/request/gis/nexrad_storm_attrs.php; backend
   help at /cgi-bin/request/gis/nexrad_storm_attrs.py?help), radar ARX (also MPX, DLH if ARX is empty), comma delimited.
   Windows (UTC): 2026-05-17 18:00 to 2026-05-18 07:00; 2026-05-27 18:00 to 2026-05-28 04:00. Keep every row whose LAT/LON
   falls within 15 miles of I-94 between Black River Falls (44.29 N, 90.85 W) and Osseo (44.57 N, 91.23 W). For each: VALID,
   STORM_ID, TVS, MESO, MAX_SIZE, DRCT, SKNT (and SKNT in mph), LAT, LON. Mark the first row with TVS or MESO set
B  the same for every day 2026-05-10 .. 2026-05-31 if neither window has a TVS or MESO row near the corridor: list the
   dates that do, with times (sunset at Black River Falls in May: about 8:15-8:40 PM CDT)
C  FEMA IPAWS Archived Alerts (OpenFEMA API https://www.fema.gov/api/open/v1/IpawsArchivedAlerts; field 'sent'): every
   alert for Jackson / Trempealeau / Clark / Monroe / Eau Claire WI, both candidate evenings, with sent time, event, and
   whether it carries BLOCKCHANNEL=CMAS (= not sent to phones). Any tornado watch whose area includes those counties
D  local radio or newspaper (Black River Falls, Tomah, Eau Claire, La Crosse) reporting a tornado touchdown near Black River
   Falls / Hixton the day after either candidate; the owner heard it on the radio driving back to Tomah the next day
F  second case (tools/fieldtools/examples/june19_2026_case.json): owner's cab photo 2026-06-19 18:58 CDT, westbound I-94,
   a stretch where the two directions run apart, between Black River Falls and Eau Claire [place PROPOSED; owner: "around
   the same place"]. Radar rows (as A) 2026-06-19 23:00 to 2026-06-20 02:00 UTC within 15 mi of I-94 from Black River Falls
   to Eau Claire; which cell lay west / northwest of I-94 at 23:58Z (ARX warnings: 6:25 PM Clark Co moving E; 7:42 PM
   Strum moving SE, I-94 MM 88-91; 7:57 PM Arcadia, tornado possible). Also: ARX's 2026 event page lists June 17, not 19:
   separate event or page gap
E  anything above that does not fit the owner's account: say what, with the record, and keep both
deliver: ONE downloadable file, WO-X27_<runner>.zip: return.md, expectations.md, the rows as .csv with the request URL,
         alert and news texts as .txt with their URLs, SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X27, <date>
written by: <runner> (<model>) · WO-X27 · <date>
A, B, C, D, E: expected · got · finding (or NONE_FOUND / BLOCKED with what was tried)
new:
not checked:
