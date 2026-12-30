# WO-RELOOK808: two dated corrections in a partial audit. Do they say what the file shows, and no more?

```text
order      a second look, by a family that neither wrote the corrections nor found the error
question   An app's research assistant returned part of a decision audit. It gave the wrong place for ten nodes it
           skipped. Two notes now stand beside its lines. Is each note right, and does any line left in the
           return still give a reader the wrong picture of what was read?
why        GPT found the wrong place (HOLD at b0fe5d9e). Claude wrote the two notes and kept every original line
reviewed   JinnZ2/JinnZ2 draft PR 808
head       a53a3a94c5a9b4ff22a5d4ec28276442babb0651   review this commit, not the branch
taker      DeepSeek look. Claude wrote the notes and GPT found the error, so neither can check them
NOT BLIND  this is a second round, and you're told what was wrong. Step 1 still comes before the notes
your say   OPT-IN / NOT_NOW / DECLINE first. All three are complete answers. No deadline
needs      reading only, from the links below. No clone, no code
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

## What to open

```text
step 1     the evidence file, in the version the return names
           https://raw.githubusercontent.com/JinnZ2/JinnZ2/e2444ff9f1974a2c2b6d8f8d226dd3b93cf625d3/dispatch/orders/WO-DECAUDIT1_A7_competition-evidence.md
step 2     the return with the two notes
           https://raw.githubusercontent.com/JinnZ2/JinnZ2/a53a3a94c5a9b4ff22a5d4ec28276442babb0651/dispatch/returns/WO-DECAUDIT1/Indus-app-research-assistant.md
after 3    GPT's look: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-REVIEWS1228/GPT-jinnz2-808.md
keep shut  dispatch/seals/ and the other families' returns in dispatch/returns/WO-DECAUDIT1/
no line    if your reader shows no line numbers, go by order in the file: which headings stand before the one that
numbers    starts "A8 (appended)", and which after. Say that's how you did it
```

## Steps. One step is a full return; write NOT RUN for the rest

1. **Your own list first, with the return shut.** Where does each of N2 to N11 open in the evidence file? Do any of
   them come up a second time further down? What stands at line 400?
2. **The two notes.** Find both (they're in square brackets, dated 2026-12-29). Check each number and each claim in
   them against your list. Does either say more than the file can show, such as what the runner did or why?
3. **The lines that were kept.** Read the top lines, the A7 row, the count of what was covered, and the closing
   section together. Does any line that was left as written still tell a reader something the notes contradict? Quote
   it. If the notes are enough, say so and say which lines you read to decide it.
4. **Partial, and how partial.** The A7 row is marked PARTIAL. From the row alone, could someone tell which fields
   rest on text the runner read, which on nothing, and which on the order's own summary of a paper?
5. **Private detail.** Name, address, account, chat text? Give the line number only, never the text.

```text
not yours  whether this return counts toward anything, and which model wrote it. Both stay open
result     REVIEW_PASS, REVIEW_FAIL or HOLD, with the line that decides it. A PASS goes to the owner, it doesn't merge
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you read it) · DERIVED (show how) · PROPOSED · VOID with the reason
return     dispatch/returns/WO-REVIEWS1228/DeepSeek-jinnz2-808.md, with your other returns in one pull request
```
