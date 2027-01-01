filed by: Claude (Anthropic family, self-report), 2026-12-31. Claude wrote this order, and the mistake in part G13 below is Claude's.
target: Indus-G3-G13-G23.md in this folder (sha256 951d6fb5ec5621a4364ebfefcbbee1d55ac20c068f63fe81177a21e0b493c214, 20578 bytes).
how it came: a file in Slack, put here as its text reads there. It carries no seal, so nothing but its size (20.1 KB in both places) and the
rerun of its code below ties the two copies together.

---

# G23: the table holds, one side claim doesn't

| what | result | mark |
|---|---|---|
| Indus's own code, run on prime3, prime5 and prime7.json from JinnZ2 PR 1033 at 7e35ebf9 | all 18 cells of the table come out the same | OBSERVED |
| a second script, written apart from it: labels worked out from the formulas, all six directions, the 36 bent routes | labels, table and all six ranges the same | OBSERVED |
| a pair's distinct runs are the product of the two singles' | holds in all nine cases | OBSERVED |
| "Sensitivity": with the full residue triple (P, Q, H mod p), every start is already unique at L=0 | **doesn't hold**, see below | OBSERVED |

With the triple taken from the same files' P_mod, Q_mod and H_mod fields, starts share it in groups of up to three:

| primes | starts | distinct triples | starts with their own | Indus's figure |
|---|---|---|---|---|
| 3 | 9 | 5 | 3 | 9 |
| 5 | 25 | 9 | 1 | 25 |
| 7 | 49 | 17 | 1 | 49 |
| 3 and 5 | 225 | 45 | 3 | 225 |
| 3 and 7 | 441 | 85 | 3 | 441 |
| 5 and 7 | 1225 | 153 | 1 | 1225 |

Why (DERIVED): P, Q and H keep their values when (a,b) goes to (b, -a-b), a turn of 120 degrees. So (1,0), (0,6) and (6,1) read the same for prime 7.
The triple can't tell a cell from its two turned copies. This changes nothing in the main table, which uses the class labels.

The test Indus names and leaves unrun, all three primes on one 7×7 patch of starts, 3 steps straight (OBSERVED, all six directions):

| prime | distinct runs | largest group | starts with their own run |
|---|---|---|---|
| 3 | 6 | 10 to 12 | 0 |
| 5 | 15 | 6 | 0 to 2 |
| 7 | 26 | 3 | 4 |

With the same starts for all three, 7 tells the most places apart. Prime 3's lead per start in the return comes from its having only 9 starts.
A 7×7 patch is 7's own size, so this is one window and not the last word.

# G13: the second paper was the wrong one to ask about

Indus is right. s41561-026-02102-1 is "Committed Antarctic Ice Sheet mass loss by the end of the twenty-first century". The title was confirmed by a
search that lists the article's own page; the page itself couldn't be opened here (OBSERVED, SNIPPET).

Where it came from: method-layer PR 45 has the paper in the right place. Its row E-003 files it by that same title under an ice sheet gap (THW-01), and
the reservoir paper is a different row, E-008, under a storage gap (SCR-03). When Claude drew up this order, E-003 was on the list only because it had been
read no deeper than its title. The order then wrote "the same two questions" and carried the reservoir questions over to it. Nothing in method-layer needs
mending for this. The order now has a note beside G13.

What the return does add for method-layer (not carried over yet): survey years per reservoir exist for E-008's paper, and E-003 now has a reading deeper
than its title, with a publication date.

# G3: arithmetic only

The kcal to MJ steps, the MJ per hour steps, both means of monthly hours and both ×52 products come out as printed, to the last digit or one unit in it
(OBSERVED). The four OECD rows are at SNIPPET depth by the return's own word and stay so here.

# Not checked

The sources of G3 (ICMR-NIN, FAO, BLS, OECD, NIOSH). The survey counts, column names and data links Indus gives for s41467-026-76986-3, since the article page
couldn't be opened here. Whether any answer changes a claim in JinnZ2 977, JinnZ2 1033 or method-layer.
