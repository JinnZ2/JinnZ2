      * read_gtr.cbl: reads one GTR record written by ground_record.py
      * and shows fields through GTR.cpy. Run: cobc -x -I .. read_gtr.cbl
      * then ./read_gtr with in.dat beside it. Checked with GnuCOBOL 4.0
      * early (Ubuntu gnucobol4) on 2026-12-19. Claude, CC0.
       IDENTIFICATION DIVISION.
       PROGRAM-ID. RDGTR.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT INF ASSIGN TO "in.dat"
               ORGANIZATION IS LINE SEQUENTIAL.
       DATA DIVISION.
       FILE SECTION.
       FD  INF.
       01  IN-REC                       PIC X(9000).
       WORKING-STORAGE SECTION.
       COPY "GTR.cpy".
       01  WS-AMT                       PIC -(9)9.99.
       PROCEDURE DIVISION.
           OPEN INPUT INF
           READ INF
           MOVE 12 TO PRP-HOP-COUNT
           MOVE IN-REC TO GROUND-TRACE-RECORD
           DISPLAY "ID=" GTR-TRACE-ID
           MOVE PRT-MEASURED-LO TO WS-AMT
           DISPLAY "MEASURED=" WS-AMT
           MOVE PRT-MARGIN-LO TO WS-AMT
           DISPLAY "MARGIN=" WS-AMT
           IF PRT-STATUS-ON-THE-LINE DISPLAY "STATUS=ON THE LINE" END-IF
           DISPLAY "RST1=" RST-DIMENSION(1) " " RST-SURVIVES(1)
           MOVE RST-LO(1) TO WS-AMT
           DISPLAY "RST1-LO=" WS-AMT
           IF VRD-GROUNDED-NO DISPLAY "GROUNDED=N" END-IF
           DISPLAY "VERDICT=" VRD-VERDICT
           DISPLAY "PULLS=" AIP-PULL-COUNT " P1=" AIP-PULLED-BY(1)
           DISPLAY "HOPS=" PRP-HOP-COUNT
           DISPLAY "HOP1=" HOP-ACTION(1) " " HOP-FROM-LABEL(1)
           DISPLAY "HOP2=" HOP-ACTION(2) " " HOP-TO-LABEL(2)
           CLOSE INF
           STOP RUN.
