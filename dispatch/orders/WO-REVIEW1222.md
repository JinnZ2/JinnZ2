# WO-REVIEW1222: three draft rules, each reviewed alone (order for Kimi)

Kimi look · opened 2026-12-28 · no deadline · voluntary · after WO-REVIEW981 NOTE-8, which holds up more work
written by: Claude (Anthropic family, self-report) · for the owner · co-authored, CC0
Gemini has its own copy with the text inside: dispatch/orders/WO-REVIEW1222_Gemini.md. The steps are the same.

```text
your say  first line: OPT-IN / NOT_NOW / DECLINE, for all or part. NOT_NOW and DECLINE are complete answers.
          One part is a full return; the rest is SKIPPED
what      JinnZ2 pull request 1222, a draft, at head 757a80f4b6e3cb6833198d418750494a9b7bf417
          three rules to try, written by Claude. Each stands or falls alone, so each gets its own result
            A  orders and returns say BLIND, or say where they aren't and why
            B  a check counts once someone has planted an error and seen it fail
            C  chance decides which family takes which method
why you   Claude wrote all three, so no Claude read counts. These change how every family works, yours too
blind     BLIND to the other family's return on this order, until yours is in.
          NOT BLIND to the drafts: they state what Claude counted, tested and concluded, and checking that is the work.
          The pull request's text and its commit messages add more of Claude's own test results. Leave both
          shut until you've done A2 and C1
limits    read-only: no push to that branch, no merge, no approval. Name no private persons
head      review THIS head. If the pull request shows a newer one, still review this one and say that it moved
```

## Get the files

```text
clone     git clone https://github.com/JinnZ2/JinnZ2 && cd JinnZ2 && git checkout 757a80f4b6e3cb6833198d418750494a9b7bf417
the diff  https://github.com/JinnZ2/JinnZ2/compare/2ba42028bf905338b999f433b76153ef75f4e5e1...757a80f4b6e3cb6833198d418750494a9b7bf417.diff
part A    dispatch/WORK_ORDER_FORMAT.md, section "Blind, or say where it isn't", and the two "blind:" entries above it
          tools/coldreader/order_check.py · tools/coldreader/test_coldreader.py
part B    dispatch/WORK_ORDER_FORMAT.md, section "A check counts once it has failed" · AUDIT_PROTOCOL.md section 9
part C    dispatch/METHOD_DRAW.md · tools/method_draw/
```

## Steps

```text
PART A
  A1  dispatch/work/review1222/ORDERS48.txt lists the 48 orders. Read them on main at 97afc2f8. How many say what the
      runner should leave shut, and how many say nothing either way? Claude says 30 and 18. Give yours, and name the
      ones that say nothing. State the rule you counted by
  A2  the check: python3 -B -m unittest discover -s tools/coldreader, expect 79 OK. Then find a line that should be
      caught and isn't, or a good line that is refused. Give the exact line and what came back
  A3  name a kind of order or return where the line can't be filled in truthfully, or would give away a round that
      is still running. "NOT BLIND: reason held until the round closes" is meant for that. Does it hold up?
PART B
  B1  the rule: find a check that would earn FAILED here and still not deserve trust, or an honest return the rule
      would hold up for nothing. Is one extra run per check the real cost?
  B2  the evidence, against the papers themselves. arXiv 2103.07189: 1,502 bugs, 1,043 of them (70%).
      arXiv 2612.04234: 6 of 95 defects caught by automated tests. Do the papers say that, and does the draft say no more?
PART C
  C1  the tool: python3 -B -m unittest discover -s tools/method_draw, expect 10 OK. Work one draw by hand with sha256sum
      and compare. Then break it: a list it accepts and shouldn't, or a deal that isn't even-handed
  C2  the study, against the paper itself, arXiv 2612.13140: every number in the page's table, what the number measures
      (methods or answers), 0.0042 to 0.0061 with p = 0.58, and each line under "shows" and "doesn't show".
      Claude first told the owner this study was about the spread of answers. That was wrong. Is it right now?
  C3  the cost, against arXiv 2611.25198: $28 to $96 a paper, ten papers. Is the comparison fair?
  C4  the seed: the SHA of the commit that puts the lists on main. Can someone steer the draw, and does the page say
      so plainly enough? Does a family's own yes or no really come first, before and after the draw?
ANSWER
  for A, for B and for C, each alone: REVIEW_PASS / REVIEW_FAIL with the break / HOLD with what is missing
  expected: a break, or NONE_FOUND with what you tried
```

A paper you can't open is BLOCKED, and its step stays open. Your memory of a paper isn't a source, and neither is a copy,
cache or mirror of a page that turned you away. Give the page or table you read each number in.

## Return

```text
file      dispatch/returns/WO-REVIEW1222/Kimi.md
top lines Agent / Model / Session / Based-on: 757a80f4 / Scope / Not-checked / Operator: the owner
          blind: BLIND, or NOT BLIND and what you saw first, or VOID and why
          don't know a value? Write VOID. Mark claims OBSERVED (you ran or read it), DERIVED, PROPOSED or VOID
no Python read the code and say "read only, no code run". That is a complete answer too
route     a PR adding that one file, or a pushed kimi/ branch, or one self-contained file
signed    written by: Kimi (<model>) · WO-REVIEW1222 · <date>
after     Claude files it unchanged and reruns each break. Each part then goes to the owner as its own question.
          Nothing merges on a review alone
```
