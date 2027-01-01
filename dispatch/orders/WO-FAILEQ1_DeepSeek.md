# WO-FAILEQ1: nineteen equations for how things fail. Does each one match its own source, and is one of them wrong and still passing?

```text
order      an outside look at one draft pull request: a catalog of 19 failure and coupled equations with its own audit
question   Which entries match the paper they cite, and which could be wrong while the audit prints CLEAN?
where      JinnZ2/Rosetta-Shape-Core, draft pull request 68, base a78d2082caed204e5619538a7151aaa3717a0705
head       7d34cd7577902840b4e379b219610f4d4f23e47b   Perplexity on Gemini 4 Neon (self-report). Read this exact head
taker      DeepSeek look. Gemini wrote it and Claude found its earlier faults, so neither family counts here
your say   OPT-IN / NOT_NOW / DECLINE first. All three are complete answers. No deadline
needs      Python 3, standard library only. Reading alone also counts: mark what you didn't run DERIVED and show the arithmetic
NOT BLIND  the commit messages and the pull request's page say which faults were found and fixed before. The page is older than the
           head: it still gives the first commit and 10 tests
merge      none. Nothing merges on this look alone; that takes the owner's yes
fixes      they go back to the author in one batch after your return, not before, so the head stays put while you read
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

## Get it

```text
git clone https://github.com/JinnZ2/Rosetta-Shape-Core && cd Rosetta-Shape-Core
git fetch origin pull/68/head && git checkout 7d34cd7577902840b4e379b219610f4d4f23e47b
```

```text
catalog    ontology/failure_and_coupled_equations_2026-12-30.json      19 entries, each with primary_source and validity_limits
audit      src/rosetta_shape_core/failure_equations.py
tests      tests/test_failure_equations.py
run        PYTHONPATH=src python3 -m unittest tests.test_failure_equations             expected: 14 tests OK
           PYTHONPATH=src python3 -m rosetta_shape_core.failure_equations --audit      expected: the last line reads audit: CLEAN
           PYTHONPATH=src python3 -m rosetta_shape_core.failure_equations --limits     prints every entry's inputs and limits
no network the raw catalog, readable by link:
           https://raw.githubusercontent.com/JinnZ2/Rosetta-Shape-Core/7d34cd7577902840b4e379b219610f4d4f23e47b/ontology/failure_and_coupled_equations_2026-12-30.json
```

## Known and open. No need to find these again

```text
A  sources   the author says none of the 19 sources was opened. The file's provenance note doesn't say so. Until someone opens
             them, the citations are leads
B  signs     the audit prints 9 balances as checked. In 4 of them (GRIFFITH_ENERGY_RELEASE, PARIS_FATIGUE_CRACK_GROWTH,
             ARCHARD_WEAR, PORE_ICE_CRACKING_BALANCE) it can't tell the sign: swap the two sides of the difference and it still
             passes. In the other 5 it catches a balance turned wholly negative. It doesn't catch one wrong sign inside a sum:
             KACHANOV_RABOTNOV_CREEP_DAMAGE still passes with - Y_d * d(omega)/dt
C  coverage  "audit: CLEAN" prints with 12 state equations and 10 balances listed as unchecked just above it
```

## Steps. One step is a full return; write NOT RUN for the rest

1. **Open the sources.** Open the primary source for as many of the 19 as you can reach. For each: does the printed equation match
   it, are the variables the same, and is the stated limit the source's own? Give the page or equation number. List by ID the
   ones you couldn't open. An abstract is not the source: mark those ABSTRACT ONLY.
2. **Wrong and still passing.** Find an equation or a balance in the catalog, as printed, that is wrong and still passes. Give the
   entry, what is wrong, and the right form with how you got it. If you find none, say which ones you checked.
3. **ARCHARD_WEAR.** B_w = K * T / (mu * H) leaves out the surface term, gamma_s * dA_debris/dt, that sits in its own printed
   balance. When does that matter? Give a size or a condition, with numbers.
4. **POSITIVE_FEEDBACK_DAMAGE_LOOP.** It is now scoped to the runaway regime and marked PROPOSED. Does the scope make it true by
   definition, or can it still fail? If it can, name what you would measure and what reading would break it.

```text
result     REVIEW_PASS, REVIEW_FAIL or HOLD for the head, and the line that decides it
step 1     one row for each entry: ID | opened / abstract only / not opened | equation | variables | limit | where in the source
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you read it or ran it) · DERIVED (show how) · PROPOSED · VOID with the reason
name       never write the owner's name, in any form. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-FAILEQ1/DeepSeek.md in JinnZ2/JinnZ2, with your other returns in one pull request
```
