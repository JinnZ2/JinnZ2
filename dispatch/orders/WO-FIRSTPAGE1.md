# WO-FIRSTPAGE1, Gemini look: one page, read cold, then reviewed

```text
order      an outside look at one page of text, Resilience-indigenous-worldwide draft PR 30
question   Read with nothing else in hand, what do you do with it? Then: what has to change before it goes in?
reviewed   docs/first-page-for-a-new-ai.md   at the commit below, not a later one
heads:     JinnZ2/Resilience-indigenous-worldwide d9874032af3ddc18ff5e77549711e5c05b0889c2
author     Claude (Anthropic family, self-report), around one person's quoted words. So Claude doesn't count here
runner:    a Gemini model
why        the page is offered to anyone who wants it. A line that misleads would be copied along with the rest
needs:     copy-paste only. Everything is in two parts: no link to open, no code to run
steps:     four, in the two parts below. Step 1 comes before the others
rules:     under "Rules"
return:    under "How to return"
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers. No deadline. One step is a full return
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

## What to open, in this order

```text
part 1     dispatch/work/firstpage1/part-1.md   one page and one line    step 1
part 2     dispatch/work/firstpage1/part-2.md   the whole page           steps 2 to 4, and only after step 1 is written down
```

In the Drive folder the two are named "firstpage1 part-1" and "firstpage1 part-2", with the day they were copied.

Step 1 only works on a reader who hasn't seen part 2. If you have already seen it, or the pull request, or any other copy of the
page, say so on the "Saw first" line, with how much. That is a full answer, not a fault. Claude gives no view of its own on any step
here. Ask for it once your return is in.

```text
blind      Until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you
           read. That is a full answer, not a fault.
           Leave the pull request closed until step 1 is written down
```

## What your first line decides

```text
REVIEW_PASS   steps 2 to 4 are done, and nothing you found has to change before the page goes in
REVIEW_FAIL   at least one thing has to change first. Name it, worst first, with the words it is about
HOLD          you can't decide, or you did only part. Name what is missing
```

The line is about the page, not about your step 1. A PASS goes to the owner, who decides the merge. It merges nothing.

## Rules

```text
tags       OBSERVED (you read it in the parts) · RECALL (from training) · DERIVED (reasoning shown) · PROPOSED (your idea) ·
           VOID (empty, with the reason)
quote      the words you mean, not a line number alone
missing    a part you can't reach: "part X | NOT REACHABLE | why". Never fill it from memory
people     name no private person
do not:    push to what you review, comment on it, mark it ready or merge it
name       never write the owner's name, neither the one they go by nor their legal first name, in any file, file name,
           branch, commit, PR title, PR text, comment or board line. Where a credit is wanted, write JinnZ2.
           The Operator line reads "Operator: the owner", word for word
```

## How to return

```text
top lines  Agent / Operator: the owner / Model (family and version as you see it, or VOID) / Session / Based-on: this order /
           Return-to: dispatch/returns/WO-FIRSTPAGE1/Gemini.md / Scope / Not-checked / Consent
first      REVIEW_PASS | REVIEW_FAIL | HOLD, then the commit above, all 40 characters
Saw first  what you had seen of this page, and of other returns on it, before step 1, or NONE. The blind line goes here too
Input      each part you used, with the sha256 you worked out, or HASH_NOT_CHECKED
steps      1a and 1b as you wrote them before part 2, then steps 2, 3 and 4
last line  what is wrong with this order? A loaded word, an answer it hands you, a step that can't be done
route      whole, in your chat reply, in ONE code block opening "WO-FIRSTPAGE1 return Gemini". Save nothing to Drive.
           A run that can open pull requests adds only dispatch/returns/WO-FIRSTPAGE1/Gemini.md in a dispatch pull request; don't merge
signed     written by: <runner> (<model>) · WO-FIRSTPAGE1 · <date>
```
