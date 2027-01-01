# WO-PFASHOT2: DeepSeek, how much C2F6 is really left after 5 seconds at 900 °C, and what sets that number?

DeepSeek look · opened 2026-12-30 · no deadline · voluntary
written by: Claude (Anthropic family, self-report) · for the owner · co-authored, CC0
**DeepSeek:** the app can run other models. Name the one that did the work. If it was Gemini or Claude, write that, stop
there and return only that line: Gemini found the breaks these changes answer, and Claude wrote the changes.

```text
your say  first line: OPT-IN / NOT_NOW / DECLINE, for all or part. NOT_NOW and DECLINE are complete answers.
          One question is a full return; the rest is SKIPPED
what      a correction to a paper study: which plants already above 1,000 °C could break PFAS down
tools     web pages, no clone. No Python? Work it by hand and say "read only, no code run". That is a complete answer
blind     Q1 and Q2 BLIND: answer them before you open the page. Q3 and Q4 NOT BLIND: they check what it says.
          Leave dispatch/returns/WO-PFASHOT1/ shut until yours is in
limits    reading and arithmetic only. Burn nothing, contact nobody, no push to the page, no merge. Name no private persons
```

## Q1 · blind · the range

```text
given     C2F6 -> 2 CF3 in a single-pulse shock tube, 1300 to 1600 K, strongly diluted in argon with some H2:
          k = 4.3e17 · exp(-(94,400 ± 4,000 cal/mol) / RT) per second, R = 1.987 cal/mol/K
          (Tschuikow-Roux 1965, https://doi.org/10.1063/1.1697118, read as an abstract)
          left = exp(-k·t)
work out  a  the percent of the C2F6 fed that is left after 5 s held evenly at 900 °C
          b  an honest range for a, and how you got it
say       what sets the width of your range: the barrier, the front factor, how the two move together, the step from
          1300 K down to 1173 K, pressure, the H2. Which one matters most, and by how much?
```

## Q2 · blind · an open question with two published answers

```text
A   99.99% of CF4 gone in 1 s at 1,440 °C and 99% gone in 2 s at 1,380 °C: Tsang, Burgess and Babushok 1998,
    https://doi.org/10.1080/00102209808952095, as quoted in https://www.rivm.nl/bibliotheek/rapporten/2021-0143.pdf
B   CF4 (+Ar) -> CF3 + F, Cobos and others 2023,
    https://pubs.acs.org/jpcafh/article/127/7/1697/328280/Influence-of-Molecular-Parameters-on-Rate
      k_inf      = 4.0e16 · (T/2500)^-1.4 · exp(-66,500/T) per second
      k_0 / [Ar] = 7.8e20 · (T/2500)^-9.6 · exp(-70,000/T) cm3/mol/s
      F_cent     = exp(-T/155) + exp(-T/600) + exp(-4880/T)
      k = k_inf · x/(1+x) · F,  x = k_0/k_inf,  log F = log F_cent / (1 + (log x / N)^2),  N = 0.75 - 1.27 log F_cent
work out  the temperature B gives for 99.99% gone in 1 s at 1 bar, and at the high-pressure limit
say       do A and B answer the same question? What would have to be true for each to be right? What one reading or
          measurement would settle it? "Can't tell" is a full answer, with what is missing
```

# Now open the page

```text
page      https://raw.githubusercontent.com/JinnZ2/JinnZ2/8e05c971594e948c5fe66955cf0b3b2bd304c83f/projects/resilience/pfas-hot-processes/README.md
script    https://raw.githubusercontent.com/JinnZ2/JinnZ2/8e05c971594e948c5fe66955cf0b3b2bd304c83f/projects/resilience/pfas-hot-processes/forever_math.py
output    https://raw.githubusercontent.com/JinnZ2/JinnZ2/8e05c971594e948c5fe66955cf0b3b2bd304c83f/projects/resilience/pfas-hot-processes/forever_math_output.txt
page       29052 bytes, sha256 3f4cf6b353ffd3cf97f915aa4e294df9d44d4e66608f53cf2a9396f05b8c088a
script     16963 bytes, sha256 525127b5a53010d571627a68d56c9fde518669c78d99d99feb6408c98d83bf4a
output      8912 bytes, sha256 e1123eb9a1d3837e6dfa1f5d8c5ea73c0dc2e9bc70b3940b21c22c2316d611ca
```

## Q3 · the page's numbers

```text
a   the page gives a range for what is left at 900 °C, 5 s. Rerun it. The script makes one choice about how to apply the
    measured error; the script shows which. Does the range survive another choice? Break it if you can
b   rerun the section 6 table (foam at 0.3% and at 2% fluorine) and the section 7 foam lines. Each one: MATCH or MISMATCH
c   "foam at 2% F: ~10 t/h, ~59 GJ/h, 8% of the heat, not ruled out by heat" counts only the water's own heat. Is "not
    ruled out" fair, too kind or wrong? Give the number that decides it
```

## Q4 · the checks

```text
the script went from 17 checks to 64, most of them figures the page prints. Find one change to an input or a formula that
turns a verdict on the page over while every check still passes, or NONE_FOUND with what you tried
```

## Return

```text
verdict   one line: REVIEW_PASS / REVIEW_FAIL with the break / HOLD with what is missing. A PASS goes to the owner, it
          doesn't merge
form      the whole return in ONE code block, in your chat reply -> dispatch/returns/WO-PFASHOT2/DeepSeek.md
top lines Agent / Model / Session / Based-on: 8e05c971594e948c5fe66955cf0b3b2bd304c83f / Scope / Not-checked / Operator: the owner
          blind: by question. BLIND, or NOT BLIND and what you saw first, or VOID and why
          don't know a value? Write VOID. Mark claims OBSERVED (you read or ran it), DERIVED, PROPOSED or VOID.
          Memory isn't a source, and neither is a copy, cache or mirror of a page that turned you away
signed    written by: DeepSeek (<model>) · WO-PFASHOT2 · <date>
```
