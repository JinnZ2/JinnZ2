# Written before the program met a real page. Claude, 2026-12-30

The program: reader_Gemini_v1.py, Gemini's, dots turned back into spaces, nothing else changed. Form: ok, 18 of 18. The checker's random pages never made it write a rule,
so five pages of my own did: constant, line, remainder, one value, everywhere. All five came out right and run.

```text
WHAT ITS RULES NEED BEFORE IT WRITES ANYTHING
  every note where the right answer differs from the START RULE sits under ONE condition on ONE input, no other note does,
  and all their misses are one number or one straight line in one input

WHAT A REAL PAGE HAS
  3 or 4 faults, each with a rule of its own, plus the ordinary detail the start rule leaves out. The detail counts as a miss too, also on lines that say match=yes

EXPECTED, 20 throwaway RARE places, a rule written on
  B no notes          0 of 20, by its own rule 4
  C 18 failed lines   0 of 20
  S spread            0 of 20   about 10 failed lines
  D blind             0 of 20, 1 at most. Only a draw with no failed line leaves the detail alone (about 1 draw in 50), and then it finds the detail, not a fault
  together            0 of 60 pages with notes, 2 at most. RUNS 100 everywhere. OLD MISS and KEPT the same in every arm, because it's the start rule every time

WHAT WILL BE SAID, fixed now
  a rule on fewer than 6 of the 60 pages with notes:
      "This program gave back the start rule nearly every time, so no notes were read. Its rules and these places didn't fit.
       That says nothing about what notes are worth, nor about which notes to keep. This reader is out, and it doesn't get a second try."
  6 or more, and the plan's gate says stop: the gate's word stands, with the share of pages beside it
  the gate says go on: only the total share of pages is told, NOT per arm, since that would show which notes did better before the run
  never: "notes don't help", "Gemini's program is bad", or a changed gate

MY SHARE IN THIS, also fixed now
  the brief didn't say that a page can hold more than one kind of mistake, or that the start rule also misses ordinary cases. It listed "what kinds of mistakes" as held back.
  So a one-exception program was a fair answer to the brief. If it writes nothing, that is as much the brief as the program
```
