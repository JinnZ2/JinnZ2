      *> written by: Claude (claude-opus-5-5, configured) . WO-STANDIN
      *> (sealed Claude run) . 2026-12-08 . co-authored, CC0
      *> MATH lane contract as a COBOL record. NOT COMPILED (no cobc
      *> in the run environment). Exact values carried as rationals:
      *> numerator and denominator, so 1/3 is exact (a PIC V9 field
      *> cannot hold 1/3 exactly).
       01  MATH-CHECK-REQUEST.
           05  MC-FORMULA          PIC X(120).
           05  MC-VALUE-COUNT      PIC 9(2).
           05  MC-VALUE OCCURS 1 TO 20 TIMES
                   DEPENDING ON MC-VALUE-COUNT.
               10  MC-SYMBOL       PIC X(16).
               10  MC-NUM          PIC S9(18) SIGN LEADING SEPARATE.
               10  MC-DEN          PIC 9(18).
               10  MC-UNIT         PIC X(16).
           05  MC-TOL-NUM          PIC 9(18).
           05  MC-TOL-DEN          PIC 9(18).
       01  MATH-CHECK-RESULT.
           05  MR-STATE            PIC X(13).
               88  MR-PASS             VALUE "PASS".
               88  MR-FAIL             VALUE "FAIL".
               88  MR-OUT-OF-SCOPE     VALUE "OUT_OF_SCOPE".
               88  MR-NOT-EVALUABLE    VALUE "NOT_EVALUABLE".
           05  MR-REASON           PIC X(200).
           05  MR-DIFF-LO-NUM      PIC S9(18) SIGN LEADING SEPARATE.
           05  MR-DIFF-LO-DEN      PIC 9(18).
           05  MR-DIFF-HI-NUM      PIC S9(18) SIGN LEADING SEPARATE.
           05  MR-DIFF-HI-DEN      PIC 9(18).
      *> What does not fit: (1) the formula itself has no COBOL type;
      *> it stays text and is parsed by the Python side. (2) values past
      *> 18 digits (numcheck works at up to 120) overflow; such a case
      *> must come back NOT_EVALUABLE, never truncated. (3) interval
      *> enclosures from sqrt/exp/sin are rationals with large
      *> denominators and can overflow the same way.
