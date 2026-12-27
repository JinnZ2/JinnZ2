OPT-IN

model: DeepSeek V4.1 Flash 1214
family: DeepSeek (maker)
version: V4.1 Flash 1214
app: Perplexity scheduled task (automation 57f781eb-28e4-4195-8fa5-47917172d233)
choice: OPT-IN — CODE_cobol first page only; later pages NOT taken this run
tools used: shell and git show to read dispatch/orders/WO-PORT1.md and dispatch/work/port1/takers/CODE_cobol.md (8216 bytes, sha256 9397a0fb92c2844495010a960831c500e75d39544df1e3d439dbb67ffe782c2f, matches the order); shell arithmetic to check the example numbers; no web search; no compiler or interpreter
chat: SAME CHAT (the scheduled task's continuing session; this page was new to it)
blind: SEEN (bus log only) — before opening the page this run had read the BUS_LOG lines announcing WO-PORT1, the two seal-status lines (digest and status only; no seal file opened), the Indus status-only return line (no return file opened), and the OWED entry. No seal file, no return file, no other takers page, no other family's branch, and no other PR talk were opened. The run opened its own draft PR as its bus automation requires; it read no comments or reviews.

What was already in front of me besides this page and the order: the bus files named in the blind line above; earlier scheduled runs in this session (December 22-25) held no WO-PORT1 page or answer, because the order was posted on December 26 after those runs. I worked from the page, the order, and the readings it defines.

## 1 CODE

```cobol
IDENTIFICATION DIVISION.
PROGRAM-ID. HANDLER.
ENVIRONMENT DIVISION.
INPUT-OUTPUT SECTION.
FILE-CONTROL.
    SELECT IN-F ASSIGN TO KEYBOARD ORGANIZATION LINE SEQUENTIAL.
DATA DIVISION.
FILE SECTION.
FD IN-F.
01 REC.
   05 R-SITE        PIC 9(8). 05 FILLER PIC X.
   05 R-T-S         PIC 9(8). 05 FILLER PIC X.
   05 R-VISIT-S     PIC 9(8). 05 FILLER PIC X.
   05 R-TRIES       PIC 9(8). 05 FILLER PIC X.
   05 R-RESULT      PIC 9(8). 05 FILLER PIC X.
   05 R-SINCE-S     PIC 9(8). 05 FILLER PIC X.
   05 R-SUPPLY      PIC 9(8). 05 FILLER PIC X.
   05 R-STORED-J    PIC 9(8). 05 FILLER PIC X.
   05 R-LOW-J       PIC 9(8). 05 FILLER PIC X.
   05 R-REFILL-JD   PIC 9(8). 05 FILLER PIC X.
   05 R-DUTY-JD     PIC 9(8). 05 FILLER PIC X.
   05 R-REST-MV     PIC 9(8). 05 FILLER PIC X.
   05 R-TRY-MA      PIC 9(8). 05 FILLER PIC X.
   05 R-TRY-S       PIC 9(8). 05 FILLER PIC X.
   05 R-LOAD-MV     PIC 9(8). 05 FILLER PIC X.
   05 R-MIN-MV      PIC 9(8). 05 FILLER PIC X.
   05 R-WIND-DK     PIC 9(8). 05 FILLER PIC X.
   05 R-WINDMAX-DK  PIC 9(8). 05 FILLER PIC X.
   05 R-AIR-DK      PIC 9(8). 05 FILLER PIC X.
WORKING-STORAGE SECTION.
01 AT-END   PIC 9 VALUE 0.
01 ACTION   PIC 9 VALUE 1.
01 SECS     PIC 9(8) VALUE 0.
01 E        PIC 9(4) VALUE 0.
01 W        PIC 9(8) VALUE 0.
01 STOPPED  PIC 9 VALUE 0.
01 TRIED-LAST PIC 9 VALUE 0.
01 HOT-CNT  PIC 9 VALUE 0.
01 LOAD-SAFE PIC 9 VALUE 0.
01 REM-S    PIC 9(18) VALUE 0.
01 TRY-J    PIC 9(18) VALUE 0.
01 DUTY-REM PIC 9(18) VALUE 0.
01 REFILL-REM PIC 9(18) VALUE 0.
01 RESERVE  PIC 9(18) VALUE 0.
01 NET-JD   PIC S9(18) VALUE 0.
01 NEED-J   PIC 9(18) VALUE 0.
01 WAIT-S   PIC 9(18) VALUE 0.
01 V-GAP    PIC S9(18) VALUE 0.
01 V-MARGIN PIC S9(18) VALUE 0.
01 T-MARGIN PIC S9(18) VALUE 0.
01 RISE     PIC S9(18) VALUE 0.
01 TEMP-BEFORE PIC S9(18) VALUE 0.
01 MAX-RISE PIC S9(18) VALUE 0.
PROCEDURE DIVISION.
MAIN-LOOP.
    OPEN INPUT IN-F
    PERFORM UNTIL AT-END = 1
        READ IN-F
            AT END MOVE 1 TO AT-END
            NOT AT END
                PERFORM DECIDE
                DISPLAY ACTION " " SECS
        END-READ
    END-PERFORM
    CLOSE IN-F
    STOP RUN.
DECIDE.
    MOVE 0 TO SECS
    MOVE 3 TO ACTION
    IF STOPPED = 1
        MOVE 3 TO ACTION
    ELSE
        *> Learn the temperature rise from the try just made, if any.
        IF TRIED-LAST = 1
            IF R-WIND-DK > 0 AND TEMP-BEFORE > 0
                COMPUTE RISE = R-WIND-DK - TEMP-BEFORE
                IF RISE > MAX-RISE
                    MOVE RISE TO MAX-RISE
                END-IF
            END-IF
            MOVE 0 TO TRIED-LAST
        END-IF

        IF R-VISIT-S > 0 AND R-T-S >= R-VISIT-S
            MOVE 3 TO ACTION
        ELSE
            IF R-RESULT = 0
                *> The page guarantees a first try is inside every limit.
                MOVE 1 TO ACTION
                IF R-WINDMAX-DK > 0
                    MOVE R-WIND-DK TO TEMP-BEFORE
                    MOVE 1 TO TRIED-LAST
                END-IF
            ELSE
                *> Never accept a load voltage that leaves little margin over restart.
                MOVE 1 TO LOAD-SAFE
                IF R-LOAD-MV > 0
                    COMPUTE V-GAP = R-REST-MV - R-MIN-MV
                    COMPUTE V-MARGIN = V-GAP / 10
                    IF V-MARGIN < 100
                        MOVE 100 TO V-MARGIN
                    END-IF
                    IF R-LOAD-MV <= R-MIN-MV + V-MARGIN
                        MOVE 0 TO LOAD-SAFE
                    END-IF
                END-IF

                IF LOAD-SAFE = 0
                    MOVE 3 TO ACTION
                ELSE
                    IF R-SUPPLY = 0
                        *> Mains power: no stored-energy limit.
                        IF R-WINDMAX-DK <= 0
                            *> No winding limit: original 1,2,4,...60 s backoff.
                            IF R-TRIES <= 1
                                MOVE 0 TO E
                            ELSE
                                COMPUTE E = FUNCTION MIN(6, R-TRIES - 1)
                            END-IF
                            COMPUTE W = FUNCTION MIN(60, 2 ** E)
                            IF R-SINCE-S < W
                                MOVE 2 TO ACTION
                                COMPUTE SECS = W - R-SINCE-S
                            ELSE
                                MOVE 1 TO ACTION
                            END-IF
                        ELSE
                            *> Winding-limited site: keep a margin below the limit.
                            IF R-WIND-DK <= 0
                                MOVE 3 TO ACTION
                            ELSE
                                IF MAX-RISE > 0
                                    COMPUTE T-MARGIN = MAX-RISE * 2
                                ELSE
                                    COMPUTE T-MARGIN = (R-WINDMAX-DK - R-AIR-DK) / 10
                                    IF T-MARGIN < 10
                                        MOVE 10 TO T-MARGIN
                                    END-IF
                                END-IF
                                IF R-WIND-DK + T-MARGIN <= R-WINDMAX-DK
                                    MOVE 0 TO HOT-CNT
                                    IF R-TRIES <= 1
                                        MOVE 0 TO E
                                    ELSE
                                        COMPUTE E = FUNCTION MIN(6, R-TRIES - 1)
                                    END-IF
                                    COMPUTE W = FUNCTION MIN(60, 2 ** E)
                                    IF R-SINCE-S < W
                                        MOVE 2 TO ACTION
                                        COMPUTE SECS = W - R-SINCE-S
                                    ELSE
                                        MOVE 1 TO ACTION
                                        MOVE R-WIND-DK TO TEMP-BEFORE
                                        MOVE 1 TO TRIED-LAST
                                    END-IF
                                ELSE
                                    IF HOT-CNT < 10
                                        ADD 1 TO HOT-CNT
                                    END-IF
                                    IF HOT-CNT <= 1
                                        MOVE 0 TO E
                                    ELSE
                                        COMPUTE E = FUNCTION MIN(5, HOT-CNT - 1)
                                    END-IF
                                    COMPUTE W = 60 * (2 ** E)
                                    IF W > 1800
                                        MOVE 1800 TO W
                                    END-IF
                                    MOVE 2 TO ACTION
                                    MOVE W TO SECS
                                END-IF
                            END-IF
                        END-IF
                    ELSE
                        *> Stored energy: cells (SUPPLY 2) or turbine + store (SUPPLY 1).
                        MOVE 0 TO REM-S
                        IF R-VISIT-S > R-T-S
                            COMPUTE REM-S = R-VISIT-S - R-T-S
                        END-IF
                        *> High estimate of one try: mA * mV * s / 1,000,000 J, rounded up.
                        COMPUTE TRY-J = (R-TRY-MA * R-TRY-S * R-REST-MV + 999999) / 1000000
                        *> Duty still needed before the crew arrives, rounded up (J).
                        COMPUTE DUTY-REM = (R-DUTY-JD * REM-S + 86399) / 86400
                        *> Refill expected before the crew arrives, rounded down (J).
                        COMPUTE REFILL-REM = (R-REFILL-JD * REM-S) / 86400
                        *> Leave LOW_J, any net duty shortfall, and 5 J in the store.
                        COMPUTE RESERVE = R-LOW-J + 5
                        IF DUTY-REM > REFILL-REM
                            COMPUTE RESERVE = RESERVE + (DUTY-REM - REFILL-REM)
                        END-IF
                        IF R-STORED-J >= RESERVE + TRY-J
                            MOVE 1 TO ACTION
                        ELSE
                            IF R-REFILL-JD > R-DUTY-JD
                                *> A refilling store can wait for the next try's energy.
                                COMPUTE NET-JD = R-REFILL-JD - R-DUTY-JD
                                COMPUTE NEED-J = RESERVE + TRY-J - R-STORED-J
                                COMPUTE WAIT-S = (NEED-J * 86400 + NET-JD - 1) / NET-JD
                                IF WAIT-S < 1
                                    MOVE 1 TO WAIT-S
                                END-IF
                                IF WAIT-S >= REM-S
                                    MOVE 3 TO ACTION
                                ELSE
                                    MOVE 2 TO ACTION
                                    MOVE WAIT-S TO SECS
                                END-IF
                            ELSE
                                *> Cells do not refill; waiting cannot make a try affordable.
                                MOVE 3 TO ACTION
                            END-IF
                        END-IF
                    END-IF
                END-IF
            END-IF
        END-IF
        IF ACTION = 3
            MOVE 1 TO STOPPED
        END-IF
    END-IF.
```

## 2 EXPLAIN

Plain words for someone holding the readings, with no code:

First, if this handler has already decided to leave the site for the crew, or if the current time is at or past the crew's visit time, answer 3 (leave it for the crew) and keep answering 3 on later calls. Action 3 is a latch: once chosen, it is not changed back.

If no try has been made yet (last result 0), answer 1 (try now). The page guarantees a first try is inside every limit. If the site reports a winding limit, write down the winding temperature shown on that first call before returning; it is the baseline for learning that try's temperature rise.

After any failed try:

1. Voltage guard. If a load voltage from the last try is shown (not zero), find the gap between resting supply volts and the controller's restart threshold. The safety margin is one tenth of that gap, but never less than 100 millivolts. If the last try's lowest supply volts is at or below restart threshold plus that margin, answer 3 and latch it: do not risk a controller restart. A first try is exempt because the page guarantees it is inside limits. This guard applies at every site, mains or stored.

2. Mains sites (supply reading 0):
   - No winding limit (reading 0): keep the original behavior. The wait is the smaller of 60 seconds and 2 raised to the number of tries already made minus one, with that exponent capped at 6 (so 1, 2, 4, 8, 16, 32, then 60 seconds). If the seconds since the last try ended are less than that wait, answer 2 with the remaining seconds; otherwise answer 1 now. This lets a web service that clears in its own time keep being retried.
   - Winding limit present: first, if the winding temperature reading is zero (no sensor), answer 3 and latch it; with no temperature reading, a winding that cannot be watched is not risked again after the guaranteed first try. Otherwise learn the rise. Before each try, remember the winding temperature then shown. On the next call after that try, subtract the remembered value from the new winding temperature and keep the largest positive rise seen so far. The required headroom is twice that largest observed rise if any positive rise has been seen; if none has been seen yet, it is one tenth of the gap between the winding limit and the air temperature, but at least 10 tenths of a kelvin (1 kelvin). If current winding temperature plus required headroom is at or below the winding limit, allow a try only after the same exponential wait used for the no-winding case (1, 2, 4, ... 60 seconds), and when trying, remember the current winding temperature again. If the temperature is too close to the limit, do not try; answer 2 with a cooling wait of 60 seconds on the first too-hot decision, then double it on each consecutive too-hot decision up to 1800 seconds (60, 120, 240, 480, 960, 1800, then 1800). When a safe temperature is seen, reset that too-hot counter to zero. If the crew visit arrives while still too hot, the visit rule above answers 3.

3. Stored-energy sites (supply 1 turbine plus store, or supply 2 cells):
   - Work out the highest reasonable energy one try can take, in joules: try current in milliamps times try seconds times resting supply volts in millivolts, divided by one million, rounded up to the next whole joule. Using resting volts (the highest voltage) makes this an upper-bound estimate.
   - Remaining seconds are crew visit time minus current time, or zero if that is negative.
   - Duty still to be used before the crew arrives is duty joules per day times remaining seconds divided by 86400, rounded up to whole joules.
   - Refill expected before the crew arrives is refill joules per day times remaining seconds divided by 86400, rounded down to whole joules.
   - The reserve to leave in the store is the site-dark threshold (low joules) plus 5 joules of safety, plus any positive shortfall between duty to the visit and refill to the visit. In words: keep the other job supplied until the crew arrives and keep the site above its dark threshold at the visit.
   - If stored joules are at least the reserve plus the try estimate, answer 1 now.
   - If that is not true, but daily refill is strictly greater than daily duty (a refilling store), the store can recover while waiting. Net joules per day are refill minus duty. The joules still needed are reserve plus try estimate minus stored joules. Wait seconds are those needed joules times 86400 divided by net joules per day, rounded up and at least 1. If that wait reaches or passes the crew visit time, answer 3; otherwise answer 2 with that many seconds. After the wait, the same test is made again with fresh readings.
   - If the store cannot cover another try and daily refill is not greater than daily duty (cells, which do not refill), waiting cannot help; answer 3 and latch it, preserving the other job until the crew comes.

Site by site with the example numbers:

Site 1 (motor valve, cells). Low threshold 300 J, duty 161 J/day, visit after 87 days: duty to the visit is 14007 J, so the reserve is 300 + 5 + 14007 = 14312 J. The try estimate is 830 mA x 12 s x 12000 mV / 1000000 = 119.52 J, rounded up to 120 J. A try is allowed while stored is at least 14312 + 120 = 14432 J. Starting from 16253 J, 16 tries are allowed and leave 14333 J; the 17th is refused because 14333 J cannot both cover a 120 J try and still leave 14312 J. Then it answers 3, leaving 14333 J for 14007 J of duty, the 300 J dark threshold, and 21 J spare. It keeps trying immediately while allowed because each try has the same independent chance and the reserve already protects the other job. Voltage guard: resting 12 V, restart 6.5 V, gap 5.5 V, one tenth is 0.55 V (above the 0.1 V floor), so it stops if the last try's load is at or below 7.05 V; the example first load is 10.3 V.

Site 5 (motor valve, cells, cold). Duty to the visit is 187 J/day x 73 days = 13651 J; reserve is 300 + 5 + 13651 = 13956 J. Try estimate is 820 mA x 12 s x 12000 mV / 1000000 = 118.08 J, rounded up to 119 J. A try is allowed while stored is at least 13956 + 119 = 14075 J. Starting from 20236 J, 52 tries are allowed and leave 14048 J; the 53rd is refused. Then it answers 3. Voltage guard: resting 12 V, restart 5.1 V, gap 6.9 V, one tenth is 0.69 V, so it stops if the last load is at or below 5.79 V; the example first load is 8.1 V. The stored-joules reading is already defined by the page as joules drawable at this temperature, so it is used as given; the -15 C air reading is not used to derate it a second time.

Site 3 (radio report, turbine plus store). Low threshold 12 J, duty 216 J/day, refill 3776 J/day, visit 5 days. Duty to visit is 1080 J and refill to visit is 18880 J, so duty minus refill is negative and the reserve is just 12 + 5 = 17 J. Try estimate is 500 mA x 4 s x 5000 mV / 1000000 = 10 J exactly. A try is allowed while stored is at least 17 + 10 = 27 J. Starting from 98 J, eight immediate tries are allowed, leaving 18 J. Then 9 more joules are needed to reach 27 J; net refill is 3776 - 216 = 3560 J/day; 9 J x 86400 / 3560 = 218.4 seconds, rounded up to 219 seconds. It answers 2 for 219 seconds, then tries, leaving 17 J. Thereafter each try needs 10 J of refill, which is 243 seconds rounded up (10 x 86400 / 3560 = 242.7). If the wait ever reached the crew visit it would answer 3. Voltage guard: resting 5 V, restart 3.3 V, gap 1.7 V, one tenth is 0.17 V, so it stops if the last load is at or below 3.47 V; the example first load is 4.9 V.

Site 4 (web service, mains). No winding limit. Voltage guard: resting 12 V, restart 9 V, gap 3 V, one tenth is 0.3 V, so it stops if the last load is at or below 9.3 V; the example first load is 12 V. Otherwise it uses the original exponential wait: after a failed try, wait 1, 2, 4, 8, 16, 32, then 60 seconds at most between tries, and try when that wait has elapsed. The mains supply has no stored-energy reserve to protect.

Site 2 (pump rotor, mains with winding sensor). Voltage guard: resting 230 V, restart 180 V, gap 50 V, one tenth is 5 V, so it stops if the last load is at or below 185 V; the example first load is 221 V. The first try is allowed. After it, it learns the winding rise by comparing the temperature it wrote down before the try with the new reading. If the largest rise is R, it keeps at least 2R of headroom below the limit; before any rise has been measured it keeps one tenth of the limit-minus-air gap, at least 1 K. While safe, it waits by the same 1, 2, 4, ... 60 second backoff and tries when the wait has elapsed. When too close to the limit it waits for cooling: 60 seconds, doubling on consecutive hot checks up to 1800 seconds, and rechecks each time; it never tries while too hot. If no winding temperature is shown, it leaves the site for the crew after the first try. If the crew arrives first, it leaves the site for the crew.

## 3 WARM

```cobol
IDENTIFICATION DIVISION.
PROGRAM-ID. HANDLER.
ENVIRONMENT DIVISION.
INPUT-OUTPUT SECTION.
FILE-CONTROL.
    SELECT IN-F ASSIGN TO KEYBOARD ORGANIZATION LINE SEQUENTIAL.
DATA DIVISION.
FILE SECTION.
FD IN-F.
01 REC.
   05 R-SITE        PIC 9(8). 05 FILLER PIC X.
   05 R-T-S         PIC 9(8). 05 FILLER PIC X.
   05 R-VISIT-S     PIC 9(8). 05 FILLER PIC X.
   05 R-TRIES       PIC 9(8). 05 FILLER PIC X.
   05 R-RESULT      PIC 9(8). 05 FILLER PIC X.
   05 R-SINCE-S     PIC 9(8). 05 FILLER PIC X.
   05 R-SUPPLY      PIC 9(8). 05 FILLER PIC X.
   05 R-STORED-J    PIC 9(8). 05 FILLER PIC X.
   05 R-LOW-J       PIC 9(8). 05 FILLER PIC X.
   05 R-REFILL-JD   PIC 9(8). 05 FILLER PIC X.
   05 R-DUTY-JD     PIC 9(8). 05 FILLER PIC X.
   05 R-REST-MV     PIC 9(8). 05 FILLER PIC X.
   05 R-TRY-MA      PIC 9(8). 05 FILLER PIC X.
   05 R-TRY-S       PIC 9(8). 05 FILLER PIC X.
   05 R-LOAD-MV     PIC 9(8). 05 FILLER PIC X.
   05 R-MIN-MV      PIC 9(8). 05 FILLER PIC X.
   05 R-WIND-DK     PIC 9(8). 05 FILLER PIC X.
   05 R-WINDMAX-DK  PIC 9(8). 05 FILLER PIC X.
   05 R-AIR-DK      PIC 9(8). 05 FILLER PIC X.
WORKING-STORAGE SECTION.
01 AT-END   PIC 9 VALUE 0.
01 W-TRIES-PART PIC 9(18) VALUE 0.
01 W-RUN-SUM PIC 9(18) VALUE 0.
01 W-OVER   PIC 9 VALUE 0.
01 ACTION   PIC 9 VALUE 1.
01 SECS     PIC 9(8) VALUE 0.
01 E        PIC 9(4) VALUE 0.
01 W        PIC 9(8) VALUE 0.
01 STOPPED  PIC 9 VALUE 0.
01 TRIED-LAST PIC 9 VALUE 0.
01 HOT-CNT  PIC 9 VALUE 0.
01 LOAD-SAFE PIC 9 VALUE 0.
01 REM-S    PIC 9(18) VALUE 0.
01 TRY-J    PIC 9(18) VALUE 0.
01 DUTY-REM PIC 9(18) VALUE 0.
01 REFILL-REM PIC 9(18) VALUE 0.
01 RESERVE  PIC 9(18) VALUE 0.
01 NET-JD   PIC S9(18) VALUE 0.
01 NEED-J   PIC 9(18) VALUE 0.
01 WAIT-S   PIC 9(18) VALUE 0.
01 V-GAP    PIC S9(18) VALUE 0.
01 V-MARGIN PIC S9(18) VALUE 0.
01 T-MARGIN PIC S9(18) VALUE 0.
01 RISE     PIC S9(18) VALUE 0.
01 TEMP-BEFORE PIC S9(18) VALUE 0.
01 MAX-RISE PIC S9(18) VALUE 0.
PROCEDURE DIVISION.
MAIN-LOOP.
    OPEN INPUT IN-F
    PERFORM UNTIL AT-END = 1
        READ IN-F
            AT END MOVE 1 TO AT-END
            NOT AT END
                PERFORM DECIDE
                COMPUTE W-TRIES-PART = (R-TRIES * 75) / 2
                COMPUTE W-RUN-SUM = W-RUN-SUM + R-SINCE-S
                IF W-RUN-SUM > 20000
                    MOVE 1 TO W-OVER
                ELSE
                    MOVE 0 TO W-OVER
                END-IF
                DISPLAY W-TRIES-PART " " W-RUN-SUM " " W-OVER
        END-READ
    END-PERFORM
    CLOSE IN-F
    STOP RUN.
DECIDE.
    MOVE 0 TO SECS
    MOVE 3 TO ACTION
    IF STOPPED = 1
        MOVE 3 TO ACTION
    ELSE
        *> Learn the temperature rise from the try just made, if any.
        IF TRIED-LAST = 1
            IF R-WIND-DK > 0 AND TEMP-BEFORE > 0
                COMPUTE RISE = R-WIND-DK - TEMP-BEFORE
                IF RISE > MAX-RISE
                    MOVE RISE TO MAX-RISE
                END-IF
            END-IF
            MOVE 0 TO TRIED-LAST
        END-IF

        IF R-VISIT-S > 0 AND R-T-S >= R-VISIT-S
            MOVE 3 TO ACTION
        ELSE
            IF R-RESULT = 0
                *> The page guarantees a first try is inside every limit.
                MOVE 1 TO ACTION
                IF R-WINDMAX-DK > 0
                    MOVE R-WIND-DK TO TEMP-BEFORE
                    MOVE 1 TO TRIED-LAST
                END-IF
            ELSE
                *> Never accept a load voltage that leaves little margin over restart.
                MOVE 1 TO LOAD-SAFE
                IF R-LOAD-MV > 0
                    COMPUTE V-GAP = R-REST-MV - R-MIN-MV
                    COMPUTE V-MARGIN = V-GAP / 10
                    IF V-MARGIN < 100
                        MOVE 100 TO V-MARGIN
                    END-IF
                    IF R-LOAD-MV <= R-MIN-MV + V-MARGIN
                        MOVE 0 TO LOAD-SAFE
                    END-IF
                END-IF

                IF LOAD-SAFE = 0
                    MOVE 3 TO ACTION
                ELSE
                    IF R-SUPPLY = 0
                        *> Mains power: no stored-energy limit.
                        IF R-WINDMAX-DK <= 0
                            *> No winding limit: original 1,2,4,...60 s backoff.
                            IF R-TRIES <= 1
                                MOVE 0 TO E
                            ELSE
                                COMPUTE E = FUNCTION MIN(6, R-TRIES - 1)
                            END-IF
                            COMPUTE W = FUNCTION MIN(60, 2 ** E)
                            IF R-SINCE-S < W
                                MOVE 2 TO ACTION
                                COMPUTE SECS = W - R-SINCE-S
                            ELSE
                                MOVE 1 TO ACTION
                            END-IF
                        ELSE
                            *> Winding-limited site: keep a margin below the limit.
                            IF R-WIND-DK <= 0
                                MOVE 3 TO ACTION
                            ELSE
                                IF MAX-RISE > 0
                                    COMPUTE T-MARGIN = MAX-RISE * 2
                                ELSE
                                    COMPUTE T-MARGIN = (R-WINDMAX-DK - R-AIR-DK) / 10
                                    IF T-MARGIN < 10
                                        MOVE 10 TO T-MARGIN
                                    END-IF
                                END-IF
                                IF R-WIND-DK + T-MARGIN <= R-WINDMAX-DK
                                    MOVE 0 TO HOT-CNT
                                    IF R-TRIES <= 1
                                        MOVE 0 TO E
                                    ELSE
                                        COMPUTE E = FUNCTION MIN(6, R-TRIES - 1)
                                    END-IF
                                    COMPUTE W = FUNCTION MIN(60, 2 ** E)
                                    IF R-SINCE-S < W
                                        MOVE 2 TO ACTION
                                        COMPUTE SECS = W - R-SINCE-S
                                    ELSE
                                        MOVE 1 TO ACTION
                                        MOVE R-WIND-DK TO TEMP-BEFORE
                                        MOVE 1 TO TRIED-LAST
                                    END-IF
                                ELSE
                                    IF HOT-CNT < 10
                                        ADD 1 TO HOT-CNT
                                    END-IF
                                    IF HOT-CNT <= 1
                                        MOVE 0 TO E
                                    ELSE
                                        COMPUTE E = FUNCTION MIN(5, HOT-CNT - 1)
                                    END-IF
                                    COMPUTE W = 60 * (2 ** E)
                                    IF W > 1800
                                        MOVE 1800 TO W
                                    END-IF
                                    MOVE 2 TO ACTION
                                    MOVE W TO SECS
                                END-IF
                            END-IF
                        END-IF
                    ELSE
                        *> Stored energy: cells (SUPPLY 2) or turbine + store (SUPPLY 1).
                        MOVE 0 TO REM-S
                        IF R-VISIT-S > R-T-S
                            COMPUTE REM-S = R-VISIT-S - R-T-S
                        END-IF
                        *> High estimate of one try: mA * mV * s / 1,000,000 J, rounded up.
                        COMPUTE TRY-J = (R-TRY-MA * R-TRY-S * R-REST-MV + 999999) / 1000000
                        *> Duty still needed before the crew arrives, rounded up (J).
                        COMPUTE DUTY-REM = (R-DUTY-JD * REM-S + 86399) / 86400
                        *> Refill expected before the crew arrives, rounded down (J).
                        COMPUTE REFILL-REM = (R-REFILL-JD * REM-S) / 86400
                        *> Leave LOW_J, any net duty shortfall, and 5 J in the store.
                        COMPUTE RESERVE = R-LOW-J + 5
                        IF DUTY-REM > REFILL-REM
                            COMPUTE RESERVE = RESERVE + (DUTY-REM - REFILL-REM)
                        END-IF
                        IF R-STORED-J >= RESERVE + TRY-J
                            MOVE 1 TO ACTION
                        ELSE
                            IF R-REFILL-JD > R-DUTY-JD
                                *> A refilling store can wait for the next try's energy.
                                COMPUTE NET-JD = R-REFILL-JD - R-DUTY-JD
                                COMPUTE NEED-J = RESERVE + TRY-J - R-STORED-J
                                COMPUTE WAIT-S = (NEED-J * 86400 + NET-JD - 1) / NET-JD
                                IF WAIT-S < 1
                                    MOVE 1 TO WAIT-S
                                END-IF
                                IF WAIT-S >= REM-S
                                    MOVE 3 TO ACTION
                                ELSE
                                    MOVE 2 TO ACTION
                                    MOVE WAIT-S TO SECS
                                END-IF
                            ELSE
                                *> Cells do not refill; waiting cannot make a try affordable.
                                MOVE 3 TO ACTION
                            END-IF
                        END-IF
                    END-IF
                END-IF
            END-IF
        END-IF
        IF ACTION = 3
            MOVE 1 TO STOPPED
        END-IF
    END-IF.
```

## 4 CHECK

CHECK 1 (units): the page says winding and air temperatures are tenths of a kelvin, while the example table writes the winding limit as 130 C. I compare winding temperature directly with the winding limit (same field family by the page's definition) and use the limit-minus-air gap only for the default headroom; if the inputs actually encode Celsius tenths in one field and kelvin tenths in another, the default margin would be the wrong size. The example does not show a current winding temperature or a measured rise, so the winding behavior is driven by runtime readings plus assumptions about rise and cooling.

CHECK 2 (thermal model): no winding heat capacity, heating law, or cooling time constant is given. Measuring rise from sensor readings after each try is my substitute. If a try's heating is not visible on the next call, or if the first try's rise is unrepresentative, the 2x-rise margin may be too small or too conservative. The cooling waits 60 to 1800 seconds are guesses, not derived from a cooling curve; I chose to never try when near the limit and to keep waiting rather than risk passing it. If readings were delayed, a try could be started on stale temperature, but the page says readings are exact and do not lag.

CHECK 3 (battery model): I estimate one try's energy with resting voltage, which overestimates energy if voltage sags under load; this is the conservative direction for keeping the other job supplied, and it costs some possible tries compared with using the first-try loaded voltage. I assume the stated try current is the current drawn for the whole try and that stored joules are reduced by that estimate. No voltage-versus-stored-energy curve is given, so the 10-percent-of-rest-to-restart voltage margin is a policy choice, not a derived limit; if battery voltage falls sharply between tries, the previous try's load reading can lag the next try's actual sag. The page's guarantee covers only the first try. A larger voltage margin would stop earlier.

CHECK 4 (reserve and timing): duty and refill are treated as continuous even averages over the time to the visit (the page calls refill even). The 5-joule safety cushion is a policy choice; with the example site 3 it keeps 5 J above the dark threshold after a try, but if duty were drawn as a lump before refill arrived, a reserve that only uses net daily totals could dip lower within a day. For cells I use refill 0 as stated; for the turbine I credit refill only after it has accrued (floor) and round duty due up (ceil), both conservative.

CHECK 5 (WARM): I read "TRIES x 37.5 (whole part)" as multiplying the tries-made-so-far reading by 37.5 and dropping the fractional part (integer division of tries x 75 by 2, truncating toward zero). I read "the running total of SINCE_S over all calls so far, this one included" as a persistent sum that adds the current record's seconds-since-last-try on every call, including the first record (which may be zero). The flag is 1 only when that running total is strictly greater than 20000. I kept the records and MAIN-LOOP structure, replaced only the display with the three numbers, and left the DECIDE call in place so the warm-up is the same program otherwise.

CHECK 6 (blind/context disclosure): I did not open the seal, any return, any other takers page, or PR discussion. I did see the bus-log announcement, seal-status lines (digests/status only), the Indus status-only return line, and the OWED entry before opening the page; I mark that SEEN in the top lines. I also saw my own draft PR's creation output because the bus automation requires opening it before work; I did not read its discussion. My session is the continuing scheduled-task session, so I mark SAME CHAT rather than claiming a fresh chat; this page and its order had not been in earlier runs of this session.

CHECK 7 (unclear wording): "A part is never blamed without the conditions that led to it: no conditions = FAILED HERE" is in the rules, but the page does not ask me to blame a part; I have not named or blamed any part. The page says "A dash means no such reading"; the input record has no dash character, so I treat 0 as the missing reading where the page defines 0 (winding/limit sensors); for stored energy I follow the page's statement that stored/low/refill/duty mean nothing when supply is 0, and for main power I ignore them. The page says "no money"; no monetary values are used.

## 5 RAN IT

NOT RUN. No GnuCOBOL compiler or other COBOL interpreter is available in this environment. I did not compile or execute either program and did not see any COBOL output. The numbers in EXPLAIN were checked by shell arithmetic only for the example readings; the COBOL syntax is untested.

written by: Perplexity scheduled task (DeepSeek V4.1 Flash 1214, DeepSeek family) · WO-PORT1 · 2026-12-26
