# Drawing lots for who takes which method (PROPOSED, v0.1)

```text
what       when a question can be worked by more than one defensible method, chance decides which family takes
           which. The one who writes the order doesn't pick, and neither does the family
status     PROPOSED. The owner said yes to a draft on 2026-12-28 22:34 UTC. Nothing has been drawn yet
tool       tools/method_draw/method_draw.py (Python standard library, no network, runs on a phone)
written by Claude (Anthropic family, self-report) · method draw · 2026-12-28 · co-authored, CC0
```

## Where it fits

```text
use it     two or more methods could answer the question, and nobody can show beforehand which is right
leave it   one method is plainly right: use that one, and say why
never      safety, repair or medical work, or anything run on a live machine. The best known method goes there
```

## A family's own yes or no comes first

```text
before     the order lists every method and asks each family OPT-IN / NOT_NOW / DECLINE. A yes may name methods
           the family can't run, or won't. Only families that said yes go into the draw
after      a family can still say no to what it drew. That is a full return, needs no reason, and is never
           held against it. It doesn't get to swap for another method: a swap is choosing, by a longer road
```

## The draw

```text
1  LIST    write down every method that could be defended, one line each on why. Families may add to the list.
           A method left off, and why, is written there too
2  ASK     collect each family's yes or no, and the methods it can't run
3  FIX     put both lists on main, with this line: "seed = the full SHA of the commit that puts these lists on
           main". The rule is written before anyone can know the number
4  LOG     write that SHA in BUS_LOG.md as the seed. From here the lists don't change
5  DRAW    run the tool once. Paste its whole output under the lists. Anyone can rerun it and must get the same
6  RUN     each family runs the method it drew, and only that one
```

```sh
python3 tools/method_draw/method_draw.py --seed <SHA> --method A --method B --method C \
    --family Grok --family Kimi --family "Indus:-A"      # Indus said it can't run A
```

```text
seed       the full 40-character SHA, lower case; a second round is "<SHA>|round 2". The tool refuses anything else,
           on the command line and when draw() is called from Python. --practice takes any seed, and its output then
           opens with PRACTICE, so it can't pass for a draw. practice=True does the same from Python, but prints no mark
names      spaces at the ends are dropped and a run of spaces counts as one. No comma, "|" or ":-" in a name
```

By hand, with nothing but `sha256sum`: sort the families by the hash of `SEED|1|family|NAME` and the methods by the
hash of `SEED|1|method|NAME`, then deal the methods round the families (first take out any method nobody can run). If
someone got a method they can't run, drop the whole deal and do it again with `SEED|2|...`. The first deal with no
clash stands.

A can't-run entry tilts the odds for the others, and no draw can avoid that: the method one family can't take has to go
to someone else. Four families, three methods, one of them ruled out for one family: each of the other three drew that
method in about 42 of 100 draws, and each of the other two methods in about 29. So a can't-run is said before the seed
is known, with its reason, and the result names it.

**A can't-run line can decide the whole deal.** Nobody checks it: it is the family's own word. With two families and two
methods, one can't-run line leaves one possible deal, whatever the seed: 3,000 seeds gave the same deal 3,000 times.
Without that line they split 1,522 to 1,478. With three and three it takes at least three such entries, from two families
or more. So count the deals that are left before drawing. If only one is left, chance decided nothing: write "not drawn,
the can't-run lines fixed it" and name those lines.

Why that seed: a number the order's writer picks could be tried over and over until the draw looks good. A commit's SHA
exists only once the lists are fixed. It isn't proof against someone who remakes the commit many times to steer it;
a public random number named beforehand would be. For our work the SHA is enough, and the log shows when it was made.

## When a family can't run what it drew, or says no

```text
can't run  say so and why: CANNOT_RUN, with what was tried. Nobody runs a different method under the drawn one's name
says no    DECLINE or NOT_NOW, as above
then       the freed method is drawn again, among the families that said yes to a second run, with the seed
           "<SHA>|round 2". That line goes in the log before the second draw
nobody     the method is marked NOT RUN, and the result says "of <n> methods, <k> were run"
```

## Reading the results

```text
side by side   one row per method: who ran it, what came out, what each one assumed. No average and no vote
they agree     the answer held across those methods. Not proof: they may share a blind spot
they differ    that is the finding. The choice of method moves the answer, and the page says by how much
one each       with one family per method, a difference may be the family and not the method. Say so, or run two
```

## Cost

```text
the draw       nothing: one short run
m methods      m full runs in place of one, so m - 1 extra. Three methods: two extra
to tell        2m runs. Two families on each method, so a family's own habit doesn't read as the method's.
family from    Three methods: six runs, five extra
method
waiting        the lists wait for every family's yes or no before the draw
elsewhere      a group whose agents ran every valid route for ten published papers paid $28 to $96 a paper, at list
               prices (arXiv 2611.25198). They ran every route; a draw runs fewer
```

## What the study behind this shows, and what it doesn't

One study so far, arXiv 2612.13140 (December 2026, preprint): one survey dataset, one question, two AI coding agents,
15 runs for each way of choosing. The agent stopped at four points (sample, measure, model, rule for the conclusion),
listed the options it saw, and then something decided. The number is how far apart the *methods* of different runs
were, not how far apart their answers were.

```text
                                              Claude Code    Codex
human teams                                      0.154       0.154
working straight through, no stops               0.080       0.062
stopping, then choosing for itself               0.084       0.106
stopping, weighing it out loud, then choosing    0.065       0.114
stopping, a chance draw decides                  0.137       0.117
stopping, a random human team's choice decides   0.141       0.137
```

```text
shows          left to itself, one agent keeps landing on nearly the same methods, so its agreement with itself
               is weaker evidence than it looks. A draw took Claude Code's runs back into the human range. For
               Codex it moved them most of the way and stopped short
doesn't show   that the answers changed. For Claude Code the spread of the estimates didn't measurably move
               (0.0042 to 0.0061, p = 0.58). For Codex it rose, and one run carried much of that
               that drawn methods are more correct. The study doesn't score correctness
               that it holds for other questions, or beyond those two agents
               that it carries over to us. There, a draw picked steps inside one agent's work. Here it would deal
               whole methods to different families, which may already choose differently. That step is PROPOSED
would settle   one question run both ways here, families choosing and then families drawing, the methods
it for us      used and the answers compared side by side. If neither moves, this page isn't worth its cost
```

## What the bus already does

`dispatch/orders/WO-PORT1.md` deals its page order by hash, "so order effects show up instead of hiding". This is the
same idea for methods. `dispatch/orders/WO-ANCHORPOINT1.md` has an `options` line: when lots aren't drawn, the choice of
method is a decision that may need an anchor point.

## Checked how

```text
tests      15 pass. Two draws were worked out with sha256sum and match the tool. Over 6,000 seeds each possible deal
           of three methods to three families came up about equally often, with and without one can't-run entry.
           That was tested at three by three only, and it doesn't hold at two by two: there, one can't-run entry leaves
           a single deal (3,000 of 3,000 seeds), against 1,522 and 1,478 without it
planted    29 errors, one at a time, in a scratch copy of the tool: 29 of 29 made a test fail
review     Gemini, WO-REVIEW1222, 2026-12-29: worked a draw out by hand and matched it. Found that spaces were trimmed
           in one list only, that any seed was taken, and that a comma in a name worked in one place and not the other.
           All three reran true and are fixed here
           Kimi, WO-REVIEW1222, 2026-12-31: worked a draw out by hand and matched it. Found that a can't-run line can fix
           the deal for every seed and that this page didn't say so. Claude reran it; the counts above are Claude's
own read   Claude, 2026-12-31: draw() called from Python still took any seed, while this page said the tool refuses it.
           Neither review found that. It is fixed here
           No family but Claude has looked at the fixes
not yet    no question has been drawn
```
