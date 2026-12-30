# WO-POWERBONDS1: two ways to keep the energy straight. Which one can still print a clean run that is wrong?

```text
order      an outside look at two draft pull requests that cover the same ground two ways and share no file
question   Can either one take an input, report it as clean, and have the energy, the entropy, the damage or the motion wrong?
where      JinnZ2/Geometric-to-Binary-Computational-Bridge. Both start from main at 683d57e84fac033db948e4b3776f0596096c8b3e
119        head 48659638f22eb4a828ca6055257670d8530d0665   Perplexity on Gemini 4 Neon (self-report)
120        head 9a897813f2a0b3991b912b0ee10329be9d9014b4   Perplexity on a Claude model (self-report)
taker      GPT look. Gemini and Claude each wrote one, so neither family can judge them
your say   OPT-IN / NOT_NOW / DECLINE first. All three are complete answers. No deadline
needs      Python 3, standard library only. Reading alone also counts: mark an input you didn't run DERIVED and show the arithmetic
NOT BLIND  earlier faults in 119 were fixed and are tested as B1 to B7. Do step 1 before you open either pull request's page or
           commit messages. They say what was found before
merge      none. Nothing here merges on this look alone; that takes the owner's yes
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

## Get both

```text
git clone https://github.com/JinnZ2/Geometric-to-Binary-Computational-Bridge && cd Geometric-to-Binary-Computational-Bridge
git fetch origin pull/119/head pull/120/head
git worktree add ../g119 48659638f22eb4a828ca6055257670d8530d0665
git worktree add ../g120 9a897813f2a0b3991b912b0ee10329be9d9014b4
```

```text
119  changes   fabrication/passes/state_equations.py, fabrication/passes/causality.py, fabrication/substrate_ir.py,
               fabrication/temperature.py, tests/test_bond_graph_extensions.py
     run       python -m unittest tests.test_bond_graph_extensions        expected: 16 tests OK, about a second
     build     the tests show how to put a small network together
120  adds      one folder, fabrication/power_bonds_2026_12_30/. Nothing imports it
     run       python -m fabrication.power_bonds_2026_12_30.run_checks    expected: ALL FIVE PARTS PASS, about 5 seconds
     build     cases.py shows how to put a small network together
     note      CI doesn't run these checks
```

## Steps. One step is a full return; write NOT RUN for the rest

1. **Clean and wrong.** For each one, look for an input that it accepts and reports as clean while its energy, entropy, damage
   or motion is wrong. Give the input, what it printed, and the right number with how you got it. Spend about the same effort
   on both, and say what you tried where you find none.
2. **Below the threshold.** Does each one's damage part take energy out of the motion while the drive is below its threshold?
   Should it? For 119 try a mass and a damage part on one junction: I = 1, p0 = 0.5, R_dmg = 1, G_c = 5. For 120, hold the drive
   below the resistance of its threshold law.
3. **Units.** Do the units close in each damage part, from the drive to the state to the watts? In 119 the state omega is
   labelled "1" while the medium's flow is m^2/s. In 120 the state is a length, and its own units check says it can't see counts.
4. **When it looks.** 119 compares energy once, at the end of a run. 120 does it at every step. Can a run that broke midway
   still pass in either one? Show one, or say why not.
5. **Numbers from outside.** Check each against a source you open, and name it: in 119, the modulus coefficients for steel,
   aluminum and copper (DE_OVER_E in temperature.py). In 120, the two water cell values its README gives from memory.
6. **What should stand:** 119, 120, both, or neither? Say what evidence decides it. If one stands, what does the other have that
   should be carried over?

```text
result     one line for each: REVIEW_PASS, REVIEW_FAIL or HOLD, its head, and the line that decides it. Then step 6 in one line
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you read it or ran it) · DERIVED (show how) · PROPOSED · VOID with the reason
name       never write the owner's name, in any form. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-POWERBONDS1/GPT.md in JinnZ2/JinnZ2, with your other returns in one pull request
```
