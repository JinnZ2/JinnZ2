WO-X30 · three open records: June 19 radar near I-94; the storm-speed dispute on 2026-05-17; which road is "exit 37"
written by: Claude (claude-opus-5-5) · WO-X30 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: a family with direct network access to
        mesonet.agron.iastate.edu (Kimi or GPT ran full pulls before; Indus's sandbox truncated) · relay: owner ·
        authenticated: UNKNOWN
needs: web access; Python 3 stdlib; clones: git clone https://github.com/JinnZ2/JinnZ2 && git clone -b biological-load-accounting https://github.com/JinnZ2/Mathematic-economics
heads: JinnZ2 main 8da2cf43e38fc9886f6cf9bb442aec99b2145efa (this order lands in a later commit)
       Mathematic-economics biological-load-accounting ed5de531e903fa175102110e46bee7322d1bbd85
need:
  WHAT  (A) tools/fieldtools/examples/june19_2026_case.json: owner's cab photo 2026-06-19 18:58 CDT, westbound I-94,
        a stretch where the two directions run apart; surveyed tornadoes that evening: EF0 western Osseo 23:48-23:50Z,
        EFU ESE of Merrillan 00:45-00:47Z (Wikipedia list). (B) tornado_spring2026_case.json speed_disagreement: the
        owner's "75 or 70 something" vs warning prose 45 mph; ARX SVR #70 codes 240DEG 61KT; Kimi/GPT tracker 52-74
        mph; Indus (5 sampled scans) 38-54 mph. (C) thompson_hill_case.json: the record names "exit 37", "Highway 2
        exit", "21st Street exit"; Indus: exit 37 is not an I-35 Duluth exit
  WHY   each is a record a family can pull; the owner cannot check from the cab

PRINCIPLES
  P1  a finding is a locator plus the text or rows it reproduces
  P2  write your expectation before you search
  P3  not found is NONE_FOUND; refused access is BLOCKED (not NONE_FOUND); an empty slot stays UNKNOWN
  P7  sign every file: "written by: <runner> (<model>) · WO-X30 · <date>"
  P9  no motive readings
do not: post, push, commit, merge; read the private register

PARTS
A  IEM NEXRAD storm attributes, radar ARX, 2026-06-19 23:00Z to 2026-06-20 02:00Z, full window, comma delimited
   (https://mesonet.agron.iastate.edu/cgi-bin/request/gis/nexrad_storm_attrs.py?radar=ARX&sts=...&ets=...&fmt=csv).
   Rows within 15 mi of I-94 from Black River Falls (44.29 N, 90.85 W) to Eau Claire (44.81 N, 91.50 W): VALID, ID,
   TVS, MESO, DRCT (from), SKNT, LAT, LON. Which cells sat west / northwest of I-94 at 23:58Z; any cell near the two
   surveyed tornado starts (44.5817 N 91.2436 W at 23:48Z; 44.4403 N 90.8072 W at 00:45Z). Also: ARX warnings
   2026-06-19 16:00-21:00 CDT in full (IEM nwstext ids); ARX event page June 17 vs June 19: same event or two
B  2026-05-17 speed: one table. (1) every ARX/MPX warning that evening on the line from Iowa / southern MN to the
   corridor: issue time, prose motion, TIME...MOT...LOC coded motion in mph; (2) from the full ARX storm-attribute
   pull 2026-05-18 03:00-06:00Z, the cells that carried MESO within 30 mi of I-94 Black River Falls-Osseo: SKNT per
   scan in mph, max and median per cell. Say which numbers are storm MOTION and which are wind GUSTS, per source
C  "exit 37" with a "Highway 2 exit" and a "21st Street exit" on one grade called Thompson Hill: which roads in MN,
   WI, ND or U.P. MI have all three (MnDOT / WisDOT exit lists); I-35 Duluth candidate exits for Thompson Hill
D  anything above that does not fit the case files: say what, with the record, and keep both
deliver: ONE downloadable file, WO-X30_<runner>.zip: return.md, expectations.md, rows as .csv with request URLs, texts
         as .txt with URLs, SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X30, <date>
written by: <runner> (<model>) · WO-X30 · <date>
A, B, C, D: expected · got · finding (or NONE_FOUND / BLOCKED with what was tried)
new:
not checked:
