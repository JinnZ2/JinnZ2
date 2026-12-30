# Written before the program met a real page. Claude, 2026-12-30

The program: reader_Qwen_v1.py, by Qwen3.8-Flash-Next, its one repair used (348 lines cut to 130, "no rule changed"). Copied out by hand, and its sha256 is the one the run printed.
Read whole: imports sys, re, math. No files, no network. One eval, only on the start rule, let through only if it is digits, p q w h, + - * ( ), with no builtins. Form: ok, 18 of 18.
Six pages of my own: exact on one constant miss under w, h or both. Nothing right when the miss grows with p or q. Two constant misses at once: 71 fixed, 89 kept.

```text
WHAT ITS RULES CAN WRITE
  one table of average misses, by w, by h, or by w and h together. Or one straight plane over everything. Or a copy of the nearest note. One of these, never two
  it picks the one with the smallest average miss, not the most exact answers. The brief said near misses count as wrong

WHAT A REAL PAGE HAS
  3 or 4 faults, most of them growing with p or q, each in a block of w and h, plus the ordinary detail

EXPECTED, 20 throwaway RARE places, a rule written on
  B no notes          0 of 20. The two worked examples agree with the start rule
  C 18 failed lines  18 of 20 (15 to 20)   most lines are off, so nearly any correction lowers the average miss
  S spread           13 of 20 (8 to 20)
  D blind             8 of 20 (3 to 14)
  together           39 of 60 (28 to 54)
  OLD MISS            0 to 3 in every set. An average is hardly ever the exact number
  KEPT               well under the start rule's 70 wherever it writes one: C under 35, S under 50, D under 65. So notes make this program WORSE than no notes
  gate               STOP: nothing at 20 or more

WHAT WILL BE SAID, fixed now
  under 6 of 60 with a rule    "It gave back the start rule nearly every time, so no notes were read. Its rules and these places didn't fit"
  6 or more, gate STOP         "It read the notes and wrote rules from them. It fixed N in 100 old mistakes and kept M of what worked, against K with no notes. Its rules and these places didn't fit."
                               With the numbers per set. That says nothing about which notes are worth keeping
  gate GO ON                   only the total share of pages, to the owner first
  always                       "told that a page can hold several mistakes, and that the start rule misses ordinary cases"
  never                        "notes hurt", "Qwen reads worse than Gemini", a changed gate, another builder
```
