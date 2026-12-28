      * As received: Gemini (Perplexity automation), pasted by the owner 2026-12-19 01:05 UTC. Kept verbatim for
      * credit and diff; the generated replacement is ../GTR.cpy (changes C1-C11 in ground_record.py).
       01  LABEL-BOUNDARY-TRACE.
           05  LBT-TRACE-ID             PIC X(20).
           05  LBT-SCHEMA-VER           PIC X(08).
           05  LBT-LABEL-TEXT           PIC X(32).

      *    1. ORIGIN (PROVENANCE OF THE CUT)
           05  LBT-ORIGIN.
               10  ORG-OBSERVER-ID      PIC X(20).
               10  ORG-OBSERVER-TYPE    PIC X(10).
      *            Values: HUMAN / MODEL / RULE
               10  ORG-FRAME-CTX        PIC X(32).
               10  ORG-TIMESTAMP-UTC    PIC X(20).
               10  ORG-RAW-HASH         PIC X(64).

      *    2. THE CUT (BOUNDARY PREDICATE)
           05  LBT-CUT-PREDICATE.
               10  CUT-RULE-ID          PIC X(16).
               10  CUT-DISCRETION       PIC X(14).
      *            Values: DETERMINISTIC / JUDGMENT
               10  CUT-CRITERION        PIC X(64).
               10  CUT-DISCARDED-DIMS   PIC X(64).

      *    3. PARTITIONING (IN, OUT, ON-THE-LINE)
           05  LBT-PARTITION.
               10  PRT-STATUS           PIC X(12).
      *            Values: INSIDE / OUTSIDE / ON-THE-LINE
               10  PRT-MARGIN-VAL       PIC S9(06)V9(02).
               10  PRT-MARGIN-UNIT      PIC X(12).
               10  PRT-COLLAPSED-TO     PIC X(12).
      *            Values: INSIDE / OUTSIDE / UNCOLLAPSED

      *    4. PROPAGATION & DRIFT
           05  LBT-PROPAGATION.
               10  PRP-HOP-COUNT        PIC 9(03).
               10  PRP-UNCHECKED-FLAG   PIC X(01).
      *            Values: Y (Inherited without raw check) / N (Verified)
               10  PRP-LAST-AGENT-ID    PIC X(20).
               10  PRP-LAST-ACTION      PIC X(12).
      *            Values: CREATED / RENAMED / INHERITED / REVERIFIED
