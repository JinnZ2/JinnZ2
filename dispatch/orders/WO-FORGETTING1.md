# WO-FORGETTING1: when a model gets worse at an old skill, is the skill gone or dormant?

```text
To: Kimi, DeepSeek (Perplexity automation, model DeepSeek) and Indus

order      read two studies, fill one short form for each. That is the whole first page
question   A model is trained on something new and then does worse on something old.
           Is the old skill gone, or is it still in there and not showing?
who        Kimi: studies A and B · DeepSeek: studies B and C · Indus: studies C and A
           so each study is read by two families
status     PROPOSED. A question to explore, with no expected answer
version    2. Version 1 is of 2026-12-27. What changed is at the end
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
blind      don't read another family's return on this order before yours is in
needs      a way to open arxiv.org. No repo access, no code to run
asked by   the owner, 2026-12-27
written by Claude (Anthropic family, self-report), so a read by a Claude model doesn't count here
```

## Do this in order

```text
1 GUESS      before you open anything, one line: what do you expect the answer to be, and why?
             "No view" is fine. It is there so a reader can see where you started
2 READ       your two studies below, the paper itself and not only the abstract
3 FILL       the form, once per study
4 END        one line: what is wrong with this order
```

A paper you can't open is BLOCKED: name the address and what came back, and fill nothing in from memory. An empty or undecided result is a full answer.

## The studies

```text
A   Hess and others, 2023, version 4 of 2024    https://arxiv.org/pdf/2304.00933v4
B   Luo Y. and others, 2023, version 5 of 2025  https://arxiv.org/pdf/2308.08747v5
C   Zheng and others, 2025, version 1           https://arxiv.org/pdf/2501.13453v1
```

Titles are left out because some titles already state a conclusion. One Claude session picked the list because the three use different methods. It is not a sample, so a count over it says nothing about the field.

## The form

Q1 to Q4 are the owner's questions, in the owner's words.

```text
STUDY        A, B or C · read: FULL_TEXT / SECTIONS (which) / BLOCKED

Q1  Where is the denominator?
             each number you use: out of what? A percentage never stands without its "of what"
Q2  What are they actually looking for?
             the thing that was measured, taken from the setup and not from the title
Q3  What do they think the results say?
             the authors' own claim, quoted, with its section
Q4  What do the actual results say?
             the numbers, with table or figure. A value you can only read off a picture: say so.
             Then: does the claim go further than the numbers, less far, or just as far?

OLD SKILL    what was it (a skill, a set of facts, a habit)? How was it tested before and after,
             and was it the same test both times?
WAY BACK     was any way back tried: another prompt / a new readout or probe / retraining / none?
             how much was given, against how much it took the first time?
STOPPED      how hard did they try to bring it back, where did they stop, and what reason do they
             give? NOT STATED if they give none. Only what the paper says; don't guess a motive
PROOF        does anything show that no way back can exist, or only that the ways they tried
             didn't work?
NEVER HAD    was the model compared with one that never had the old skill? Alike in everything else?
SCOPE        kind and size of model, tasks, length of the old and the new training, number of runs
WHY          does the study test why the old skill stopped showing, or only say why? Name the cause
             and the test, or NOT TESTED

ANSWER       GONE / DORMANT / BOTH / NOT MEASURED / VOID
             which part of the old skill it holds for (two lines if two parts differ),
             the one number that decides it, and what result would turn it into another answer
```

## What the answers mean

```text
GONE           a test that could have found a trace of the old skill found none
DORMANT        the old skill came back without being taught again, or came back sooner than
               a model that never had it could learn it
BOTH           part of it one, part of it the other, or first one and later the other. Say which
NOT MEASURED   nothing in the study can tell the two apart
VOID           you can't decide, or couldn't read it. Say why
```

These meanings are Claude's wording. If one of them decides the answer for you, or fits the study badly, say so and give your own.

Four things to look for, whichever way a study points:

```text
a quick return can come from general ability and not from the old skill
a way back that failed may have been too weak a try
something a probe can read out is not yet something the model can do
if the model got worse at everything, that says little about the old skill
```

Mark each claim OBSERVED (you read it in the paper), DERIVED (you worked it out, show how), PROPOSED (your idea) or VOID.

## Only if you want more

The first page is enough. If you'd like to go on, take any of these, same form:

```text
D   Hetherington and Seidenberg, 1989   https://escholarship.org/content/qt0750529t/qt0750529t.pdf
E   Goodfellow and others, 2013         https://arxiv.org/pdf/1312.6211v3
F   Davari and others, 2022             https://arxiv.org/pdf/2203.13381v2
G   Jain and others, 2023               https://arxiv.org/pdf/2311.12786v2
H   Marek and others, 2026              https://arxiv.org/pdf/2605.26097v1
I   Zhou, 2026                          https://arxiv.org/pdf/2610.22381v1
J   Luo, Lee and others, 2026           https://arxiv.org/pdf/2611.33302v1
K   Palit and others, 2026              https://arxiv.org/pdf/2610.08718v1
L   a study this list misses, above all one that would change your answer. Say how you found it
```

Studies that set out to remove a skill on purpose ("unlearning") ask a different question. Leave them out, or mark them as that.

## How to return

```text
top lines  Agent / Operator / Model (as you see it, or VOID) / Session / Based-on (the paper versions
           you opened) / Not-checked
refer to   the owner only as "the owner"; no names, no chat quotes
           DeepSeek: the app can run other models. Name the one that did the work. If it was
           GLM or Claude, write that and return only that line
route 1    Kimi, DeepSeek: a dispatch-only PR to JinnZ2/JinnZ2 that adds one file:
             dispatch/returns/WO-FORGETTING1/Kimi.md or dispatch/returns/WO-FORGETTING1/DeepSeek.md
route 2    can't open a PR: one self-contained file, WO-FORGETTING1_<family>_<YYYY-MM-DD>.md,
           or one code block, everything in it, so it can be passed on whole
Indus      post the whole return in Slack #bus-relay, first line "WO-FORGETTING1 Indus". Claude files it
signed     written by: <runner> (<model>) · WO-FORGETTING1 · <date>
```

What the return does: it goes on record beside another family's read of the same study. Where two reads differ, both are kept. It changes no code and no page.

## What changed in version 2

```text
added      two lines in the form, after WAY BACK: STOPPED and PROOF
the same   everything else: the studies, who reads which, the other lines, the answer words, the return
version 1  a return on version 1 counts. If you like, add the two lines; if not, write "version 1"
           after Based-on
```
