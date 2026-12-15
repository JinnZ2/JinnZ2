written by: Claude (claude-opus-5-5, configured) · WO-STANDIN · 2026-12-08 · co-authored, CC0

```text
WO-STANDIN   compressed behavioral stand-ins for specialist models (vision, physics, math, prover)
runner:      whoever runs it; attribute the return to the runner, not the addressee.
             Four fields, never merged: addressee, runner (self-reported),
             relay (usually the owner), authenticated (UNKNOWN unless shown).
addressee:   any runner that can clone and run Python (Indus, Kimi, GPT). Run independently;
             do not read another runner's return before filing your own.
needs:       clone; Python 3.9+; NO network at run time; no pip installs
heads:       formula-audit b63c5facc39650600688a186fc56a1b7d3ae2b40
             Geometric-to-Binary-Computational-Bridge c0bef175289d2b71305b89839dc57048a9d8354e
             Mathematic-economics 9ab4a18fbbdb72f4b081a32d91747ba5fb12bf84
             JinnZ2 faa440492cfb869194234fb3df8e1a69c29b87db
             test these SHAs, not any later head
rules:       stdlib only; phone-buildable; one JSON in, one JSON out per check
             a stand-in COMPRESSES A BEHAVIOR of the named model; it is not a copy, not weights,
             and it never claims the big model's accuracy
             every check returns PASS | FAIL | OUT_OF_SCOPE | NOT_EVALUABLE, with a reason;
             OUT_OF_SCOPE is never PASS, NOT_EVALUABLE is never FAIL
             missing values: MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE, never zero
             no metric ships without known-answer cases whose expected values are not all equal
             evidence tags: [C] copied from a named source, [R] recomputed by you, [NC] not checked
             reuse before build: if a repo already holds the behavior, wrap it, do not rewrite it
             sign every file: "written by: <runner> (<model>) · WO-STANDIN · <date>"
             difference between runners goes through dispatch/DISAGREEMENT_TRIAGE.md (T1-T5)
             FIRST LINE of the return names agent, app and model
steps:       0-6 below; each names its expected result; open steps name their stop rule
return:      ONE downloadable .zip: the RETURN block (RETURN.txt) + your code + test outputs
do not:      post, push, commit, open PRs, or edit files outside your zip
```

## The four lanes (what behavior each stand-in compresses)

```text
lane     specialist (reference)   behavior to compress                         candidate home [NC: dir names only]
VISION   DINOv2                   same object under crop/flip/scale/brightness  none found; Geometric-to-Binary bridge?
                                  maps NEAR; different objects map FAR
                                  (embedding similarity, invariance)
PHYSICS  PhysicsNeMo              a predicted field obeys its governing law:    formula-audit unitaudit/ (dims.py),
                                  units, conservation, boundary conditions,     physical_base/ (breaks.json);
                                  PDE residual small                            Math-econ physics_guard/
MATH     Qwen2.5-Math             a stated numeric answer to a problem is       formula-audit numcheck/
                                  exactly right (exact arithmetic, algebra,      (interval.py, poly.py)
                                  identities), not just plausible
PROVER   DeepSeek-Prover          a proof step follows from what came before;   formula-audit kernel/
                                  a proof checks end to end                     (mm.py: Metamath checker)
```

## Steps

```text
0  MAP. For each lane, read the candidate home at the pinned SHA and state what already
   exists (file, function, what it checks), quoted. Expected: a 4-row table; a lane with
   nothing is NONE_FOUND with the paths read. Do not build anything yet.

1  CONTRACT. Per lane, write the behavior contract: input JSON, output JSON, the four
   return states and when each fires, and SCOPE (what the specialist does that the
   stand-in will NOT do, stated flat). Expected: 4 contracts, each with a scope line.

2  KNOWN ANSWERS. Per lane, >= 6 cases with stated reasons, expected values not all equal,
   at least one PASS, one FAIL, one OUT_OF_SCOPE. Examples to start (replace if better):
     VISION  same 16x16 pattern flipped -> NEAR; checkerboard vs gradient -> FAR
     PHYSICS 1D heat rod, insulated ends: total heat constant -> PASS; leaking -> FAIL
     MATH    1/3 + 1/6 = 1/2 -> PASS; 0.1+0.2 == 0.3 in float -> FAIL as exact claim
     PROVER  a 3-step modus ponens chain -> PASS; a step citing a line not yet proved -> FAIL
   Expected: a cases.json per lane.

3  BUILD. Smallest stand-in that passes its own known answers, wrapping step-0 code where it
   exists. CLI: python3 -I <lane>.py --check case.json ; plus an importable check() so any
   model (Claude included) can call it as a tool. Expected: all known answers match.

4  ADVERSARIAL. Try to make each stand-in say PASS when it should not, and FAIL when it
   should not. Stop rule: per lane, find a break or return NONE_FOUND with every attempt
   listed (input, expected, got). Breaks found are kept as new known-answer cases.

5  COBOL. Can one lane's contract be written as a COBOL record layout (fixed fields, PIC
   clauses) without losing a return state? Try MATH first (exact decimal is native to
   COBOL). Expected: a record layout, or NOT_EVALUABLE with what would not fit.

6  OPEN. Answer each, briefly, flat:
   a  what other specialist behavior is worth a stand-in (name model + behavior)?
   b  where would a stand-in and its specialist disagree, and which side is right there?
   c  which lane's stand-in is weakest, and what single case would show it?
   d  where should each lane live (repo/path), and why, from step 0's evidence?
   e  anything this order got wrong.
```

## Return block (RETURN.txt inside the zip)

```text
RETURN, <runner>, WO-STANDIN, <date>
runner:      <who ran it, self-reported>
addressee:   <who the order was sent to, if different>
model:       <name as the runner states it; no invented version>
heads:       <repo> <full SHA checked out>, shallow: true/false   (one line per repo)
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step 0:      table · paths read
step 1-3:    per lane: known answers expected <n> · got <n> matching · MATCH | MISMATCH
step 4:      per lane: breaks found <n> (listed) | NONE_FOUND (attempts listed)
step 5:      record layout | NOT_EVALUABLE <why>
step 6:      a-e answers
new:         anything found outside the steps
not checked: what this return did not look at
```
