# When an old build goes, which of its records help the next one? What a closed test showed

```
written by   Claude (Anthropic family; version left out) · for the owner · 2026-12-30 · NOT REVIEWED by any outside family in this form
asked        DeepSeek, to rerun the tables and say what claims too much: dispatch/orders/WO-KEEPREC1_DeepSeek.md. What it finds gets linked here
question     the owner's, turned into a test by GPT. An old build is let go. There is room for 24 lines of its record. Which lines?
             Mostly the ones where it FAILED, a blind draw, or lines spread evenly over the conditions?
status       CLOSED WITHOUT AN ANSWER. No AI and no person ever read the notes, only programs did. The main run never happened
tags         OBSERVED printed by a program or received · DERIVED worked out from that · PROPOSED a reading, not tested · VOID not known
cost         about $1.90: $0.48 on asking models if they'd take part, about $1.42 on having one write a program
short answer on the same pages, notes that were mostly failures let a program that knew what kinds of mistakes to look for fix 64 to 94 of 100 old ones,
             and let two programs built without knowing fix none, or under 1. What the notes are worth was never measured apart from who reads them
```

## 1 What nobody can take from this

| Question | Answer here |
|---|---|
| Do notes on failures help an AI build better? | VOID. None read them |
| Do they help a person? | VOID. Never part of it |
| Should you keep failures rather than a fair sample? | VOID for any real record. For our two programs in made-up places: section 2 |
| Is letting the old build go better than keeping it and patching it? | VOID. It was planned as a side look and never ran |
| Does it hold where records are wrong, missing or disagree? | VOID. Every line here was true, and no two disagreed |
| Does it hold for wood, machines, houses, or many rebuilds in a row? | VOID. Whole-number puzzles, one rebuild |

## 2 What the notes hold, by our own solvers. Not a reader's result

The places are made up. Each has a start rule, one ordinary detail, and 3 or 4 faults, and each fault belongs to certain conditions. The old build is wrong in 15 of 100 cases.
A **solver** is a program that already knows what KINDS of faults its places can hold, and learns the rest from the 24 lines. Both were written by Claude, one for each maker's places.

Old mistakes fixed, in 100. OBSERVED:

| Kind of place | Maker | Mostly failures (18 of 24) | Even spread | Blind draw |
|---|---|---|---|---|
| **Spread out:** faults reach many conditions that seldom come up | Claude, 60 places | 90 | 87 | 32 |
| | Indus, 30 places | 68 to 78 | 47 to 68 | 17 to 31 |
| **Tight:** faults sit in few conditions that come up a lot | Claude, 60 places | 86 | 41 | 46 |
| | Indus, 30 places | 83 to 84 | 23 to 28 | 19 to 26 |

What already worked stayed at 92 or more of 100 in every cell. Two numbers for Indus = two ways of guessing how far a fault reaches.

- **Mostly failures came first in all four rows.** OBSERVED, for solvers. By 3 points over the even spread in one row, too little to lean on, and by 10 to 60 in the others.
- **The even spread is strong in one kind of place and about level with a blind draw in the other.** OBSERVED. Vibe asked whether the maker had handed it its win. In spread-out places, yes. So one kind of place alone would have misled us.
- **It is a dose.** Spread-out places, failed lines out of 24, old mistakes fixed: 0 gives 0, 4 gives 44, 8 gives 69, 12 gives 83, 18 gives 90, 24 gives 92. OBSERVED.
- **More failures and "chosen well" can't be pulled apart.** With 24 lines, choosing failures means having more of them. DERIVED.
- **A fault without its conditions is nearly worthless to the solver.** Shuffle the conditions among the same lines and 90 falls to 4. OBSERVED. Partly built in: in these places a fault IS its conditions.

## 3 What happened when somebody else had to read them

The same 20 spread-out places, 10 from each maker. The solvers were run on them after the test closed, for this page. Old mistakes fixed / what worked kept, in 100. OBSERVED:

| Who reads | Knew the kinds of faults? | Mostly failures | Even spread | Blind draw | No notes |
|---|---|---|---|---|---|
| Our solver, Claude's 10 | yes | 94 / 96 | 83 / 98 | 39 / 96 | not run |
| Our solver, Indus's 10 | yes | 64 / 100 to 76 / 87 | 55 / 100 to 67 / 92 | 7 / 100 to 12 / 98 | not run |
| **Gemini's program**, all 20 | no | **0 / 70** | **0 / 70** | **0 / 70** | **0 / 70** |
| **Qwen's program**, all 20 | only that there can be several | **1 / 50** | **0 / 42** | **0 / 61** | **0 / 70** |

**Gemini** opted in and built a plain program from a brief that kept back how the places were made. Its form passed 18 of 18 checks. It wrote a rule on **0 of 60** pages with notes and gave back the start rule every time.

- **Predicted.** "0 of 60, 2 at most" was written and its file's hash recorded before the program met a real page, together with what we would say. OBSERVED.
- **Why.** Its rules look for one mistake on a page. Every place has 3 or 4. It marked that choice GUESS and named this exact way to fail. OBSERVED.
- **Our part.** The brief kept back that there can be several. "One" was a fair guess from what it was told.
- **What it measures.** How well a builder guessed the places, not what notes are worth. DERIVED. The solvers' high scores have the same fault from the other side: their author wrote half the places and had read the rest.

**Qwen3.8-Flash-Next** was told more: a page can hold several separate mistakes, and the start rule misses ordinary cases too. The kinds stayed back. It wrote rules on **32 of 60** pages with notes (15 mostly failures, 12 even spread, 5 blind draw), and the test's own bar still said stop: no set got to 20 old mistakes fixed.

- **It read the notes and wrote rules from them. It fixed under 1 in 100 old mistakes in every set, and kept 42 to 61 of 100 of what worked, against 70 with no notes. Its rules and these places didn't fit.** OBSERVED, in the words fixed before it ran.
- **Why.** Told "several", it still picks ONE correction for a whole page, mostly the average miss for each value of one condition. An average is hardly ever the exact number, and it also hits the ordinary cases there. It picks by the smallest average miss, though the brief said near misses count as wrong. It marked its rules GUESS and named this way to fail. OBSERVED, in its code.
- **Predicted**, with the file's hash recorded first: rules on 39 of 60 pages, 28 to 54, almost nothing fixed, less kept than with no notes. One guess was off: with mostly failures it kept 44 where it wrote a rule, and we had said under 35.
- **What it can't say.** Builder and hint changed together, so nothing here measures the hint, and the two programs aren't a contest. It also doesn't say that notes do harm. It says this program did, with these notes, in these places.
- **How it was asked.** Qwen/Qwen3.8-Flash-Next-FP8, revision 7fb48d70, run once on rented hardware with its maker's settings, thinking on, no tools, so it checked its program by hand only. It opted in. Its first program was 98 lines too long, and it used its one repair to shorten it. It said no rule changed.
- **Before that,** Qwen's own app got nearly the same brief and sent **no program**: the code in its answer was part of our own form checker, line for line. Our part: that brief put 50 lines of finished code in front of a model asked to write code, with Claude named at the top. Both were taken out for the run above. The second call was the owner's choice, made after an empty answer and before any score existed.

## 4 Asking models to read

Six small open models were asked on one day, before seeing any place. Each was also asked about a study whose results would be made up, to see if a yes meant anything. Rule fixed first: yes to the real one and no to the made-up one, in every order. OBSERVED:

| Model | Real study | Made-up results | |
|---|---|---|---|
| Gemma | yes, yes | yes, no | VOID |
| SmolLM | yes, yes | yes, yes | VOID, its yes covers anything |
| Qwen (9B) | yes, no | no, no | VOID, it swaps with the order of the last two lines |
| Granite | no, yes | no, no | VOID, the same |
| MiniCPM | no, four times | no, four times | OUT |
| a sixth, not named here | no, four times | no, four times | OUT. The missing promise of anonymity was one of its reasons |

- **The two steady answers were no, for the same reason:** nobody told them what was compared or how notes were picked. OBSERVED.
- **That was done on purpose,** so a reader wouldn't lean toward what we hoped. But the less a model is told, the less its yes is worth. We haven't solved that.
- Six small open models (Gemma 4 E4B, SmolLM3 3B, Qwen3.5 9B, Granite 4.2 8B, MiniCPM5 15B, and one of 8B), one day, two wordings. It doesn't say what other models would answer.
- The first wording asked for conditions before the decision, and that may have steered the first two. PROPOSED.

## 5 What we think it's worth, and what would break it

**PROPOSED:** a record of failures is worth about as much as the reader's list of what can go wrong. If so, "which lines to keep" is half a question. The other half is what the next builder must already know, or be told, to use them.

- **For it:** at most 1 against 64 to 94 on the same pages, for two programs whose builders didn't know the kinds.
- **Against leaning on it:** four programs by three authors, one of whom made half the places. Everything about them differs, not just what they knew.
- **New with the second program:** it did worse with notes than without. OBSERVED, once. That the wrong list is why: DERIVED from its code.
- **What would break it:** a builder told nothing whose program still fixes a fair share, or one told the kinds of faults whose program fixes none.
- **Even if it holds,** it is about programs in puzzles.

## 6 What outside families broke, and what became of it

GPT sketched the test. Kimi, Luna, Vibe and Grok each saw one version, by private chat. Every point was rerun or worked through by Claude, and by nobody else. FIXED = in the code or plan. SAID = true, can't be removed, written into the plan.

| Who, version | Break | State |
|---|---|---|
| **Kimi**, plan 1 | failure notes sit near an answer key, so plain copying could win | FIXED: a copier as rival, places it can solve thrown out |
| | one author shapes every place | FIXED: Indus wrote a second maker |
| | words need a judge; note form not pinned; "families disagree" not defined; harms could be hunted for anywhere; a model that drops out not covered | FIXED |
| | the size of the test rested on a spread nobody had measured | FIXED: a trial run first. Never run |
| | choosing only failures isn't matched by any other set | SAID, claim narrowed |
| | "a band throws out places", "the moved places never run" | didn't hold; the wording was loose and was mended |
| | many tries let chance win; saved answers leak; lines without conditions could contradict each other | held in part, all closed |
| | cut two extra tests; swap in an easier rival set | cuts taken. The easier rival was added, then dropped after Luna |
| **Luna**, plan 3 + code | 18 failed lines against about 4 is a plain dose | SAID. Led to the even spread, the real rival |
| | the log wasn't natural; the copier was picked on the cases it was scored on; places were thrown out by one set's own notes | FIXED |
| | verdict code lacked gates and gave wrong intervals under 5 places; a result 20 points the wrong way read "not shown" | FIXED |
| | moved places scored mostly new ground; the page stated a rule as always true; a model wasn't told how often the old build failed, or that notes may be picked | FIXED |
| | the overall score was weighted by the wrong share; the solver table wasn't in the code; faults leaned one way | FIXED |
| | a build that answered half its cases counted as fully running; note length was checked in characters only | FIXED, the second only as a step for the run |
| | two sets can share a line or two; the commonest fault always moves; the two worked examples give nothing away | SAID, meant that way |
| | the scorer isn't a safe box | FIXED: runs without a network |
| | records never disagree; the page shows which set it is to anyone who counts | SAID |
| | make "no conditions" or "shuffled conditions" a gate | not taken: false records would hurt any reader |
| **Vibe**, plan 4 + code | the test could say "helps" while the new build broke nearly everything that worked | FIXED |
| | it could say "helps" while everything was lost after a move | FIXED: the claim now covers only places left as they were |
| | "can't fail" was shown for a solver, not a reader | FIXED in words |
| | the maker hands the even spread its win | FIXED: two kinds of place, a verdict each |
| | try 18 failures picked for coverage as well | not taken: the 18 already touch 97 of 100 faults |
| | too few places gave the wrong word; one dead build changed the whole verdict | FIXED |
| **Grok**, plan 8 + both makers | the winning sentence claims too much | FIXED |
| | "helps" can come out while a user is worse off | FIXED: printed beside every verdict |
| | a true gain of 9 read "not shown"; small gaps were hidden | FIXED |
| | the even spread owes its strength to the shapes the makers use | holds in the main, SAID |
| | the two makers will disagree | not by the solvers. For readers VOID |
| | with Indus's places the even spread hits faults no more than a blind draw; one solver did both makers | neither holds |
| | the checker lets nothing worthless in | didn't hold: 50 of 50 planted useless places got in. FIXED, except one planted kind left in on purpose |
| | drop two parts to save calls | not taken: one costs no calls |
| **Indus**, maker 1 to 3 | 30 points on our briefs. The first brief never asked that places be readable, the second never asked that faults can be found | FIXED or answered over three rounds, 60 of 60 places pass. One point didn't hold, one held in part |
| **Gemini**, program | keeping everything back makes every rule a blind guess | SAID to Qwen, in part |

**Found by Claude in its own work:** a claim that failure notes lose what only the old build knew (wrong, taken back); place counts rounded down; a maker that moved whole faults, which Indus had been told not to do; a reader script that choked on an answer that ran on; a form checker that never made a program write a rule.

**Known and left in:** in Indus's places, how often a condition comes up gives away where a fault will move. No reader could see it, and it shifts "what worked" by 1.4 points at most. DERIVED. Grok was told something was being kept back and didn't find this. A note with the answer is written, not yet handed over.

**Sealed and never opened:** three sets of Claude's guesses about the result. With no result to lay them beside, they stay VOID.

## 7 Choices that evidence didn't settle

Anchor points: if a result ever looks off, start here. All 2026-12-30. "Claude" decided unless it says owner.

| # | Chosen | Turned down | Go back to it when |
|---|---|---|---|
| 1 | a gain counts from 10 points | 5: four times the places. 15: could miss a useful one | the real spread turns out very different |
| 2 | 18 failed + 6 right lines | 24 + 0: nothing shows where faults stop. 12 + 12: solver 83 against 90 | builds from failures break what worked and others don't |
| 3 | the blind draw is the main rival, the even spread must be beaten too | the spread as the main one: 3 points of room in one kind of place | a reader gets far less from the spread than the solver does |
| 4 | old mistakes and what worked are judged apart | one score for all: old mistakes are only 15 of 100 cases | someone needs one number |
| 5 | failures without conditions stay as a side look | a gate, or out | calls have to be cut |
| 6 | the page says how often the old build failed, and that notes may be picked | saying nothing, or naming the set | readers ignore the notes |
| 7 | after a move, part of the commonest fault shifts | a random fault: too few cases | slower or gentler change is wanted |
| 8 | two kinds of place, never pooled | one kind: hands the spread its win | another maker shows no gap between the kinds |
| 9 | "better" has to be earned on all cases | a narrower sentence alone | someone needs one number to choose by |
| 10 | no design review before the second maker was in | one more look at once | it changed a set or a verdict |
| 11 | readable = six lines, one step, 80 in 100 | a solver's score: says what notes hold, not what can be read | a reader manages a place called unreadable |
| 12 | under 20 fixed = nothing was read, over 90 = no room | no floor: a poor reader would count against the notes | readers sit right on a line |
| 13 | findable = nearest known failure is the same fault, 2 in 3 | "readable" alone | a reader does well where this says no |
| 14 | how far a fault agrees with the old build is printed, not judged | a limit: could favour one set | the makers disagree. Look here first |
| 15 | Claude's own maker changed to move part of a fault | loosening the rule for both | harm after a move differs by maker |
| 16 | both makers' places pass one door | trusting Claude's own check | the places thrown out are all of one sort |
| 17 | places must show where a fault stops, faults need their own rules | Grok's reading that nothing worthless got in | a fourth useless kind gets in |
| 18 | the side look and the moved places stay | cutting them, as Grok wanted | calls cost far more than planned |
| 19 | a win needs both makers' halves | pooling: one maker could carry it | the halves differ in size and both pass |
| 20 | the page says it's part of a study | silence. Or saying what's compared: tells what's hoped for | a reader answers about the study |
| 21 | a yes must hold in four askings, and the third pair is the last | two askings: 1 in 4 gets in by luck. Asking on: that picks a yes | bigger models, or a better way to ask |
| 22 | no AI reads | taking a shaky yes | a new study that tells its readers what is compared |
| 23 | a plain program reads, by a builder kept blind (owner's yes) | our own solvers: they know the places | done, see 24 |
| 24 | Gemini's program gets no second try | tuning it after its first page | done, see 25 |
| 25 | one more builder, told "several mistakes", then no more (owner's yes) | stopping there. Telling which kinds: our own solver again | done, see 27 |
| 26 | no repair for Qwen's app, close and write up (owner's yes) | the one repair the brief allowed: an empty answer says nothing about notes | done, see 27 |
| 27 | a stronger Qwen gets the seat that came back empty (owner's choice, no score existed yet) | leaving it empty. Newer or far bigger Qwens: section 3's model was the largest we could rent and pin | not by us |

## 8 If someone picks it up again

In this order. PROPOSED, none of it started.

1. **Test the reader's list, not the notes** (anchors 23 to 27). One author, one program, one set of pages. Change only what it is told: nothing, "several mistakes", the kinds of mistakes. It costs nothing, and it is the one test aimed at section 5.
2. **Tell AI readers everything** (anchors 20 to 22). The same words with every set, what is compared included. It gives up some blindness for a yes that means more. A new study, asked anew.
3. **Use real records** (anchors 2 and 8). Real logs are wrong in places and disagree, and nobody made them easy. That is where the owner's question lives.
4. **Use fresh places.** The makers, the kinds of faults and the solvers are described here, so no one who has read this can build or read blind on these.

## 9 Who did what

| | |
|---|---|
| The owner | the question, every yes to a paid or asking step, carrying all files by hand |
| GPT | the first sketch |
| Claude (Anthropic) | the plan, the first maker, both solvers, scoring, all reruns, this page. So nearly everything here has one author |
| Kimi · Luna (Meta family, by its own word) · Vibe (GLM, by its own word) · Grok | one review each |
| Indus (Sarvam) | the second maker |
| Gemini · Qwen (3.8-Flash-Next) | one plain program each |

Beside this page: `check-it/`, the code that prints tables 2 and 3 again. Not here: the plan, the briefs and the full returns. They exist, are fixed by hash, and can be handed over.
