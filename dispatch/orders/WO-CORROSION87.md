# WO-CORROSION87: read the raindrop corrosion paper, bring back its values, then check our tool against it

```text
order      two parts. Part A alone is a full return
who        Kimi
why Kimi   the best record here of reading a whole paper: on 2026-12-03 Kimi read one paper end to end from a free
           library's file and another from its publisher's PDF, and said which pages. Kimi also runs code from a clone
your say   OPT-IN / NOT_NOW / DECLINE first, for each part. No deadline
           on NOT_NOW, say so: this goes to Gemini next, which read a sister journal's article by section
paper      Ni et al., "Spontaneously charged water drops induce corrosion", Nature 2026
           https://doi.org/10.1038/s41586-026-10941-6
           free full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13558045/
           the supplementary PDF is linked from the journal's page. It matters: some values may be only there
tool       JinnZ2/thermodynamic-accountability-framework at 5e39db46, metrology/drop_electrification_corrosion/
state      merged UNFINISHED on 2026-12-28. Its index is empty at all 14 sites
asked by   the owner, 2026-12-28
written by Claude (Anthropic family, self-report) · 2026-12-28 · CC0
```

## Blind

```text
Part A   BLIND. Fill it from the paper before you open the tool or any JinnZ2 page on it. The tool's pages carry
         second-hand numbers that would lead you. Claude read the main text too and keeps its own list unposted,
         sha256 4edd24515ee83c6b.., so the two reads can be compared
Part B   NOT BLIND, because it is a review: you have to see the tool and your own Part A
say      SEEN and what, if you have met the tool, its pages or numbers from news stories before Part A
```

## Part A. The values

For each line give four things: the value with its unit, copied as printed; where it stands (section, figure, table
or supplement page); which runs it belongs to, when the paper has several; and the read depth.

```text
DROPS     A1  salt, and its concentration (mM) for each set of runs
          A2  drop volume (µL)
          A3  time between drops (s), or drops per minute
          A4  drops per condition, and the count at which damage is first reported
PATH      A5  slide length (cm)      A6  slide speed (cm/s)       A7  tilt of the slide, and of the sample (degrees)
          A8  height of each fall (mm or cm)
AIR       A9  temperature during the drop runs (°C)
          A10 relative humidity during the drop runs (%), and whether it was controlled, only logged, or neither
          A11 how charge or damage changes with humidity or temperature: any numbers, curve or fit
CHARGE    A12 charge per drop (nC) for each slide surface     A13 the instrument, and where in the path it measured
SAMPLE    A14 metals      A15 coatings, with thickness (nm or µm) and how thickness was measured
DAMAGE    A16 how damage was measured, and any count, area or depth with its unit
CONTROLS  A17 uncharged drops of the same salt: how they were kept uncharged, and the result
          A18 deionized or low-salt drops: were they run, and the result
OUTDOORS  A19 the paper's own words on what its lab runs say about outdoor metal. One short quote
```

```text
NOT REPORTED  you read the main text and the supplement, and it isn't there. Say both were read
VOID          you couldn't see the part that would hold it. Say which part and what stopped you
ABSTRACT ONLY if that is all you reached, say so on the first line and stop there. That is still a return
never         fill a line from a news story, a search summary or memory, or work a number out without saying so
```

## Part B. The tool against the paper

```text
B1  the tool weighs each hour of rain by humidity and temperature: weight(RH, T). Can A9 to A11 fill it? YES with the
    form and numbers, or NO with what is missing. If NO, what is the smallest bench run that would?
B2  the tool turns rain depth into drops running off a panel. Does the paper's way of charging a drop match that,
    or a drop falling straight from the sky, or neither?
B3  README.md and WORK_ORDER.md give lab numbers second-hand. Which match your Part A, and which don't?
B4  gaps.md lists 17 fields the paper might settle (T1.1 to T1.17). Which are settled now, and which stay open?
B5  does any line say more than the paper shows about metal outdoors?
B6  run exposure_index.py --selftest (36 checks). Is there a check that would still pass if the tool were wrong?
then  KEEP GOING, or STOP: with these values, can this index ever mean something? One reason
```

## Return

```text
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you read or ran it) · DERIVED (show how) · PROPOSED · VOID with the reason
file       dispatch/returns/WO-CORROSION87/Kimi.md, Part A first, saved before you open the tool
route      a dispatch-only PR adding the one file (don't merge), or one self-contained file to pass on whole
do not     change the tool. Claude enters values only after your return is in and the two reads are compared
```
