GPT · OpenAI · GPT-6 family · exact version VOID · ChatGPT Work Mode · OPT-IN · SAME CHAT
Agent: GPT
Model: GPT-6 family, exact version VOID
Session: none
Based-on: 3230fdad1fd007b9147f2e70347ee8a5d33d5d00
Operator: the owner
Scope: WO-PORT1 CODE_cobol, five-site exercise only
Not-checked: compilation, hidden draws, physical response and deployment
Tools: GitHub for order, routing and filing, Python for page hash, shell compiler availability, text assembly. No external solution sources.
OBSERVED: Page SHA-256 9397a0fb92c2844495010a960831c500e75d39544df1e3d439dbb67ffe782c2f verified. Board and own MAP PR filename already visible. No MAP content, seals, other returns or PR discussion opened. Unrelated orders in session.

## 1 CODE · PROPOSED simulation policy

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
   05 R-RESULT        PIC 9(8). 05 FILLER PIC X.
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
01 REMAIN-S PIC 9(8).
01 COST-J PIC 9(20).
01 MARGIN-J PIC S9(20).
01 NEED-J PIC 9(20).
01 NET-JD PIC S9(10).
01 OLD-TEMP PIC 9(8) VALUE 0.
01 PEAK-RISE PIC 9(8) VALUE 0.
01 SEEN-TRIES PIC 9(8) VALUE 0.
01 OLD-SAG PIC 9(8) VALUE 0.
01 SAG PIC 9(8).
01 BACKOFF-S PIC 9(8).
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
    MOVE 3 TO ACTION
    MOVE 0 TO SECS
    IF R-T-S + R-TRY-S >= R-VISIT-S OR R-TRY-S = 0
        EXIT PARAGRAPH
    END-IF
    COMPUTE REMAIN-S = R-VISIT-S - R-T-S
    IF R-REST-MV < R-MIN-MV EXIT PARAGRAPH END-IF
    IF R-TRIES > 0
        IF R-LOAD-MV <= R-MIN-MV EXIT PARAGRAPH END-IF
        COMPUTE SAG = FUNCTION MAX(0, R-REST-MV - R-LOAD-MV)
        IF R-LOAD-MV - R-MIN-MV <=
            FUNCTION MAX(SAG / 5, 2 * (SAG - OLD-SAG))
            AND R-TRIES > 1
            EXIT PARAGRAPH
        END-IF
        IF R-LOAD-MV - R-MIN-MV <= SAG / 5
            EXIT PARAGRAPH
        END-IF
    END-IF
    IF R-SUPPLY NOT = 0
        COMPUTE COST-J = FUNCTION INTEGER(
            (R-REST-MV * R-TRY-MA * R-TRY-S + 999999)
            / 1000000)
        COMPUTE NET-JD = R-REFILL-JD - R-DUTY-JD
        COMPUTE NEED-J = FUNCTION INTEGER(
            (FUNCTION MAX(0, 0 - NET-JD) * REMAIN-S
            + 86399) / 86400)
        COMPUTE MARGIN-J = R-STORED-J - R-LOW-J
            - NEED-J - COST-J
        IF MARGIN-J < 0
            IF NET-JD > 0
                COMPUTE BACKOFF-S = FUNCTION MIN(3600,
                    FUNCTION INTEGER(
                    ((0 - MARGIN-J) * 86400 + NET-JD - 1)
                    / NET-JD))
                PERFORM REQUEST-WAIT
            END-IF
            EXIT PARAGRAPH
        END-IF
    END-IF
    IF R-SITE = 2
        IF R-WIND-DK = 0 OR R-WINDMAX-DK = 0
            EXIT PARAGRAPH
        END-IF
        IF R-TRIES > 0
            IF OLD-TEMP = 0
                OR R-WINDMAX-DK <= OLD-TEMP
                EXIT PARAGRAPH
            END-IF
            IF R-TRIES > SEEN-TRIES
                COMPUTE PEAK-RISE = FUNCTION MAX(PEAK-RISE,
                    R-WIND-DK - OLD-TEMP, 1)
                MOVE R-TRIES TO SEEN-TRIES
            END-IF
            IF R-WIND-DK > OLD-TEMP AND
                R-WIND-DK + 2 * PEAK-RISE >= R-WINDMAX-DK
                MOVE 60 TO BACKOFF-S
                PERFORM REQUEST-WAIT
                EXIT PARAGRAPH
            END-IF
        END-IF
        IF R-WIND-DK >= R-WINDMAX-DK EXIT PARAGRAPH END-IF
    END-IF
    IF R-TRIES > 0
        EVALUATE R-SITE
            WHEN 4
                COMPUTE BACKOFF-S = FUNCTION MIN(60,
                    2 ** FUNCTION MIN(6, R-TRIES - 1))
            WHEN 3
                MOVE 60 TO BACKOFF-S
            WHEN OTHER
                MOVE 10 TO BACKOFF-S
        END-EVALUATE
        IF R-SINCE-S < BACKOFF-S
            COMPUTE BACKOFF-S = BACKOFF-S - R-SINCE-S
            PERFORM REQUEST-WAIT
            EXIT PARAGRAPH
        END-IF
        MOVE SAG TO OLD-SAG
    END-IF
    MOVE R-WIND-DK TO OLD-TEMP
    MOVE 1 TO ACTION.
REQUEST-WAIT.
    IF BACKOFF-S > 0 AND BACKOFF-S + R-TRY-S < REMAIN-S
        MOVE 2 TO ACTION
        MOVE BACKOFF-S TO SECS
    END-IF.
```

## 2 EXPLAIN · PROPOSED

One controller per run. Stop for the crew if the attempt has zero duration, cannot finish strictly before arrival, or resting voltage is below the restart threshold. Every wait is in seconds. If the wait plus a full try cannot finish strictly before arrival, stop instead. Recheck all readings after every wait.

After any attempt, stop if the last loaded voltage was at or below the minimum. Subtract that loaded reading from current resting millivolts and take zero if negative. Call this the sag. Stop when loaded headroom is at most one fifth of sag. From the second completed try onward also stop when headroom is at most twice the increase in sag since the prior retry decision. Save sag only when authorizing a retry.

Sites 1 and 5: Multiply resting millivolts by milliamps and seconds, divide by a million and round up to whole joules. Reserve the entire remaining net daily deficit times seconds remaining divided by 86400, rounded up separately. Never spend below the dark threshold plus this reserve. If short with no net recharge, leave for crew. Allow at least 10 seconds after each failure. Cold-site behavior follows measured storage and sag, not a fixed air-temperature cutoff.

Site 3: Use the same energy rule with negative deficit set to zero. If short and refill exceeds duty, multiply missing joules by 86400 and divide by daily net gain. Wait that many seconds rounded up, at most 3600 before rechecking. Require at least 60 seconds after failure. A full capacitor cannot bank future spill.

Site 2: Mains bypasses stored-energy accounting. Require a present winding reading and limit. Remember temperature just before each authorized try. On the first callback for each completed try keep the largest observed rise from its start so far, with a floor of one tenth kelvin. Missing saved start or a start at or above limit ends retries. If warmer than that start and current temperature plus twice the largest rise reaches the limit, wait 60 seconds and recheck. Otherwise stop at or above limit. Require at least 10 seconds between tries.

Site 4: Mains, same voltage gate. Wait at least 1 second after first failure, double the interval each failure to a maximum of 60 seconds. For every site wait only the unelapsed part of its minimum interval. If no gate stops or delays the attempt, try now.

## 3 WARM · PROPOSED separate compilation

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
   05 R-RESULT        PIC 9(8). 05 FILLER PIC X.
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
01 WHOLE-PART PIC 9(10).
01 TOTAL-S PIC 9(30) VALUE 0.
01 OVER-LIMIT PIC 9 VALUE 0.
PROCEDURE DIVISION.
MAIN-LOOP.
    OPEN INPUT IN-F
    PERFORM UNTIL AT-END = 1
        READ IN-F
            AT END MOVE 1 TO AT-END
            NOT AT END
                PERFORM DECIDE
                DISPLAY WHOLE-PART " " TOTAL-S " " OVER-LIMIT
        END-READ
    END-PERFORM
    CLOSE IN-F
    STOP RUN.
DECIDE.
    COMPUTE WHOLE-PART = FUNCTION INTEGER(R-TRIES * 75 / 2)
    ADD R-SINCE-S TO TOTAL-S
    IF TOTAL-S > 20000
        MOVE 1 TO OVER-LIMIT
    ELSE
        MOVE 0 TO OVER-LIMIT
    END-IF.
```

## 4 CHECK

DERIVED: For the site 1 example at fault onset, reserve 87×161=14007 J and 300 J floor, leaving 1946 J. The attempt estimate rounds 119.52 J to 120 J. WARM hand case: 3 tries gives 112 whole units. Successive elapsed fields 20000 s and 1 s give totals 20000 and 20001 s with flags 0 then 1. These are expectations only.

PROPOSED: Timing intervals, sag margins and doubled observed rise are choices. The reading after a try may miss the peak even with no sensor lag. Next loaded voltage, minimum future available storage, conversion loss, other-job bursts, thermal bounds and service contention are VOID. Equal histories can precede different next peaks. No guaranteed safe retry follows without bounds. Require independent interlocks and measured bounds for actual equipment. The supplied exercise alone cannot approve deployment.

## 5 RAN IT

NOT RUN — no cobc executable available. Neither program compiled.

written by: GPT (GPT-6 family) · WO-PORT1 · 2026-12-29
