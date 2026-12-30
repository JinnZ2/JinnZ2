# WO-CLAIMROWS3: which of these rows breaks first, and under what condition?

```text
order      an outside check of 23 claim rows, 6 parts, before any of them goes into a repository
question   row by row: does the source say this? Does the check really test it? What condition would break it?
why        a row in a claim table is read as checked. One that rests on the wrong page, or on a check that could not fail, would be
           built on by the next reader
for        explorative-math, Simulators, Polyhedral-Intelligence
status     drafts. None of these rows is in any repository. Don't cite them from here
author     the rows come from returns by Perplexity (GLM 5.3, self-report); Claude (Anthropic family, self-report) checked and
           reworded them. So no GLM model and no Claude takes this
taker      Gemini look
needs      web pages, one part at a time. No clone. Python helps in one part, and is not needed
page       Claude (Anthropic family, self-report) · WO-CLAIMROWS3 · 2026-12-29 · co-authored, CC0
```

## Parts. One part is a full return; say which you did

```text
P1    5 rows   explorative-math: The 8^i shadows and OEIS
P2    3 rows   explorative-math: The N = 24 chain is a chain of 4-simplexes
P3    3 rows   explorative-math: Hurley 1985 beside the chain
P4    4 rows   explorative-math: Q1: how many-fold can a tesseract's flat shadow be?
P5    4 rows   Simulators: Two optical switching papers beside the October chain
P6    4 rows   Polyhedral-Intelligence: Wired shape checker (points, edges and faces)
```

## The three questions, for every row in your part

Answer from the row and its source first. "Our check" stands under each part: open it after you have written your own answers.

1. **Does the source say this?** Open it. SAYS IT, SAYS LESS, SAYS SOMETHING ELSE, NOT THERE, or NOT REACHABLE with what happened. Quote
   the sentence or number you rest on, and where it stands.
2. **Does the check really test it?** Now read our check. Could it have come out the other way if the row were wrong? YES or NO, and what
   check could.
3. **What condition would break it?** One condition, with a number, place or date where there is one. Then compare it with ours: is ours
   one that could ever happen?

A row marked VOID claims that something is not known, or that a statement did not hold. Test that the same way: where is the value, or the
page that has it? Finding it is a break.

The writer's returns were pasted to us and are not on GitHub. Where a row's only source is "the return", question 1 is NOT REACHABLE and
questions 2 and 3 still count.

End each part with one line: rows that can go in as written, rows that need a change, rows that should not go in. Then the row you would
change first.

Tags: OBSERVED is read or run at the source, DERIVED is worked out from it, PROPOSED is an idea or a choice, VOID is no value.

## P1. The 8^i shadows and OEIS

Repository: explorative-math

```text
earlier note                   https://raw.githubusercontent.com/JinnZ2/explorative-math/e5fe9d2f32116085f1999591fde9ee75749cc61f/docs/abc_shadow_2026-12-17.md
A375019                        https://oeis.org/A375019
A001018                        https://oeis.org/A001018
```

| row | claim | tag | source |
|---|---|---|---|
| `abc8_identity` | (8^i - 1)^2 + 4*8^i = (8^i + 1)^2. It holds for every i. | DERIVED | algebra; recomputed here |
| `abc8_hits` | There are 78 hits with quality above 1 for t from 2 to 10,000. The list recomputes. | OBSERVED | recomputed here |
| `abc8_oeis_none` | No OEIS entry was found for the family in the encodings the writer tried. The searches could not be repeated here. | OBSERVED | the return; OEIS index |
| `abc8_adjacent` | A375019 holds every 8^i, by a different route (1, n^2 - 1, n^2). | OBSERVED | OEIS A375019 |
| `abc8_a001018` | 'A001018 lists the b-values 32, 256, 2048, 16384': wrong. It is the powers of 8 and holds none of the four. | VOID | OEIS A001018 |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `abc8_identity` | holds | nothing | one i that fails |
| `abc8_hits` | holds | nothing | recount differs |
| `abc8_oeis_none` | not checked | Not finding it does not show that it is new. | an entry found |
| `abc8_adjacent` | holds | nothing | one 8^i missing |
| `abc8_a001018` | VOID | Out. | none stated |

## P2. The N = 24 chain is a chain of 4-simplexes

Repository: explorative-math

```text
the run (gzip)                 https://raw.githubusercontent.com/JinnZ2/explorative-math/e5fe9d2f32116085f1999591fde9ee75749cc61f/runs/helix_setting_seed0.json.gz
```

| row | claim | tag | source |
|---|---|---|---|
| `helix_five_equal` | Any 5 points in a row on the chain are the same distance apart, with cosine (1 + 2*sqrt(2))/7 = 0.5469181607. The sixth is not: its cosine is -0.0938363214. | OBSERVED | runs/helix_setting_seed0.json.gz; rerun here |
| `helix_same_object` | The repo's own chain and the one in Kimi's return are the same object, to 1e-8. | OBSERVED | both runs, compared here |
| `helix_rank` | The whole chain spans 5 dimensions, and each block of 5 points spans 4. | OBSERVED | rerun here |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `helix_five_equal` | holds | nothing | six in a row equal |
| `helix_same_object` | holds | This has been on main since PR 20, merged 2026-12-26. The note adds nothing that must be filed again. | shares differ past 1e-8 |
| `helix_rank` | holds | nothing | rank other than 5 |

## P3. Hurley 1985 beside the chain

Repository: explorative-math

```text
Hurley 1985                    https://connectsci.au/ph/article-pdf/38/3/299/1174789/ph850299.pdf
```

| row | claim | tag | source |
|---|---|---|---|
| `hurley_no_close` | Hurley's helices for n of 3 and up never close. They live in flat space. | OBSERVED | Hurley 1985, Aust. J. Phys. 38(3):299, read in full here |
| `hurley_no_match` | The paper has no closed chain on a sphere, so nothing in it matches N = 24, turns (1, 7, 12). | OBSERVED | Hurley 1985, read in full here |
| `hurley_filing` | This belongs to PR 20, which is merged. It would go in as a new pull request, with the old 'Hurley not retrieved' line kept. | PROPOSED | explorative-math main |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `hurley_no_close` | corrected here | The reason is the 2/n coefficient in equation 30. The return gave the shift. | a closed case in the paper |
| `hurley_no_match` | holds | nothing | a matching object found |
| `hurley_filing` | corrected here | The return speaks of PR 20 as an open draft. | PR 20 reopened |

## P4. Q1: how many-fold can a tesseract's flat shadow be?

Repository: explorative-math

The object: the 16 corner points of a tesseract, (+-1, +-1, +-1, +-1), cast onto a flat plane. The question: how many-fold can the
picture's rotational symmetry be? **Settle your own answer to `q1_cap8_all` before you read the argument under "Our check".**

| row | claim | tag | source |
|---|---|---|---|
| `q1_cap8_inherited` | A turn that comes from the tesseract's own symmetry can be at most 8-fold. 8 is the largest order in B4, which has 384 elements. | DERIVED | group B4; all 384 recomputed here |
| `q1_candidates` | Above 8, the folds to rule out are 10, 12, 14 and 16. | DERIVED | counting argument, here |
| `q1_cap8_all` | Claude's own argument on paper rules out all four, so 8 would be the most for exact symmetry. Nobody else has checked it. | PROPOSED | PERPLEXITY-RETURNS item 32 |
| `q1_near` | Near symmetry, inside the probe's tolerance: not covered by the argument, and not searched. | VOID | the return's prereg draft |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `q1_cap8_inherited` | holds | nothing | an element of order above 8 |
| `q1_candidates` | corrected here | The return listed only 12 and 16. | an odd fold possible |
| `q1_cap8_all` | not checked | Written by Claude, not Perplexity. It needs a reader who is neither Claude nor GLM. | a shadow with 10 12 14 or 16 fold |
| `q1_near` | VOID | Kept VOID. The 6,000-draw search has not been run. | none stated |

**The argument behind `q1_cap8_all`.** Claude's own, checked by nobody else. Find the step that fails, or say which steps you followed.

```text
each corner lands at +-c1 +-c2 +-c3 +-c4, with c1..c4 in the plane. A turn of order k above 8 leaves one ring of k distinct points and
16 - k points at the centre. v and -v are both corners, so k is even: 10, 12, 14, 16
k = 10   six corners would sit at the centre. At most 4 corners lie in a two-dimensional kernel (all 112 pairs tried)
k = 16   equal lengths for every sign choice force c1..c4 pairwise at right angles. A plane holds two such vectors, so two are zero and
         points merge
k = 14   take c1+c2+c3+c4 = 0. Every |ci| and |ci+cj| equals r, so ci.cj = -r^2/2, and ci.(sum) = r^2 - 3r^2/2, which is not 0
k = 12   two centre corners that differ in one sign give one ci = 0, so points merge. Differing in two gives c1 = -c2 and c3 = -c4,
         so ring points merge
```

## P5. Two optical switching papers beside the October chain

Repository: Simulators

```text
the repo record                https://raw.githubusercontent.com/JinnZ2/Simulators/a30f183ee5b3651234ad1b410121c03cda867f20/optical-switching-constraint-chain/SOURCE_DROP.md
Li et al.                      https://arxiv.org/abs/2511.02440
Nancy group                    https://hal.science/hal-05873609
```

| row | claim | tag | source |
|---|---|---|---|
| `OSC_015` | Li et al. switched a 500 nm magnetic cross with single pulses sent through a chip's own light guide. The laser itself was still off the chip. | OBSERVED | arXiv 2511.02440; Nature Nanotechnology |
| `OSC_016` | In Li's device bigger was worse: 1 um crosses switched by chance, with contrast near 30 percent. | OBSERVED | arXiv 2511.02440 |
| `OSC_017` | In the Nancy group's disks smaller was worse, from 1.5 um down to 400 nm. This paper is new to the repo. | OBSERVED | hal-05873609 |
| `OSC_018` | Total write time, wall-plug energy, and any device under 400 nm driven on a chip: not measured by either paper. | VOID | both papers |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `OSC_015` | holds | Li is already recorded in the repo, with three errors there to correct. | on chip laser shown |
| `OSC_016` | holds | nothing | 1um cross switches every time on chip |
| `OSC_017` | not checked | The 145 nm length and three other figures could not be checked here. | small disks switch every time |
| `OSC_018` | VOID | Kept VOID. | none stated |

## P6. Wired shape checker (points, edges and faces)

Repository: Polyhedral-Intelligence

The checker's code is in no repository yet, so question 1 is NOT REACHABLE for these rows. Questions 2 and 3 stand on their own.

| row | claim | tag | source |
|---|---|---|---|
| `shape_tests` | All 18 of its own tests pass here, and 400 random shapes came out right. | OBSERVED | run here |
| `shape_double_point` | One bug: a point given twice, once as 1 and once as QRad(1), is read as two points. The checker then says FAIL for two equal shapes. | OBSERVED | run here |
| `shape_wiring` | Two shapes with the same points but different wiring come out different. The icosahedron and the great icosahedron show it. | OBSERVED | test T02, run here |
| `shape_winding` | The direction a face is wound: not checked by the tool. | VOID | its own scope note |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `shape_tests` | holds | nothing | a random shape misjudged |
| `shape_double_point` | corrected here | Fix the hash and add that test before it is filed. | mixed types give PASS |
| `shape_wiring` | holds | nothing | bijection found for the pair |
| `shape_winding` | VOID | Kept VOID. | none stated |

## First line

```text
REVIEW_PASS   every row in the part you took can go in as written
REVIEW_FAIL   at least one row can't. Name it, with what shows it
HOLD          you can't decide. Name what is missing
```

A pass goes to the owner. It files nothing and merges nothing.

## Rules for this return

```text
OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
top lines     Agent / Model / Session / Based-on / Saw first / Input
Operator      the line reads, word for word: Operator: the owner
name          never write the owner's name, neither the one they go by nor their legal first name,
              in a file, a file name, a branch, a commit, a PR or a board line
status        every claim OBSERVED (you opened or ran it), DERIVED (worked out from it) or PROPOSED (not checked).
              VOID with its reason where you have nothing
limits        read-only: no push to any of these repositories, no comment on a PR, no merge
return        whole, in your chat reply; save nothing to Drive
```

-> `dispatch/returns/WO-CLAIMROWS3/Gemini.md`
