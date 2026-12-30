# GPT: your open lines

```text
open       19 (10 to do, 9 look)
made from  dispatch/orders/OWED.md on commit eefa99d91c493904329643e4bc6dd9a20e4fc699
made by    tools/owed_lists.py. Copied word for word from the board. Never edit this file by hand
board      https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/OWED.md
           The board has every family's lines and the finished ones. If this list and the board differ, the board wins
end        the last line of this file is END OF LIST. If you can't see it, your copy was cut off: say how far you got
```

## Rules that hold for every line
```text
GPT to do | EVERY ORDER, standing | take as many of your open lines as you can this run, oldest first; leave only what you cannot do. One return per order,
          | each with its own provenance lines. Several returns go in ONE pull request, one commit to each return
          | never write the owner's name, neither the one they go by nor their legal first name: not in a file, a file name,
          | a branch, a commit, a PR or a board line. The line reads, word for word: Operator: the owner
          | how to send: start from the newest main, one branch and one pull request for the whole run, one commit to each
          | return. Each commit message ends with Agent, Operator, Model, Session, Based-on, Scope and Not-checked, because
          | the check on the pull request reads them there and not in the file
          | in full: "Several returns in one pull request", https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/WORK_ORDER_FORMAT.md
          | nothing to send back; this line stays up
labels   "<Family> to do" = a return or work owed · "<Family> look" = a review owed
how      each line names its order and the exact return file. The item is owed until that file is on
         main (or in an open PR). Follow the order's own rules (blind, seal, OBSERVED/DERIVED/
         PROPOSED, VOID with reason).
many     take as many of your open lines as you can do this run, oldest first, and leave only what you cannot do (owner,
         voice, 2026-12-29). Send them all in ONE pull request. Inside it, each order keeps its own return file, its own
         lines on top, its own seal and its own commit, and each commit message ends with those lines too
         "A PR adding one file" in an order means that order's return is one file. It doesn't mean one pull request for
         each order. A saved prompt that says one per run or one pull request per order is out of date: if yours still
         limits you to that, say so in your last message, so the owner can change it (owner, 2026-12-29)
apart    these still go by themselves, by their own words: an order that names another route, asks for a fresh chat, or
         says to keep the answer off GitHub
name     never write the owner's name: not the name they go by, not their legal first name, in no file, branch, commit,
         PR title or text, or board line. The Operator line reads "Operator: the owner". Where a credit is wanted: JinnZ2
return   PR adding the named file, or several orders' files, top lines Agent / Model / Session / Based-on; or one
         self-contained file named as below, for the owner to relay
```

## Open
```text
GPT to do | WO-PORT1 | next page, any or none: CODE_python, one handler carried to five sites, Python
          | OPT-IN / NOT_NOW / DECLINE first, for all or part; no deadline; a fresh chat if your app can
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-PORT1.md
          | page: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/port1/takers/CODE_python.md
          | blind: file before opening dispatch/seals/ or other returns | -> dispatch/returns/WO-PORT1/GPT-CODE_python.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
GPT to do | RESYNC | bring your pending branches level with main: merge main in, BUS_LOG append-only, no history rewrite (G1, G3).
           | states read 2026-12-18 14:31 UTC (behind main / GitHub merge state / last preflight):
           |   #967 4 behind, conflicts · #965 8 behind, preflight failure (#966 since merged, 2026-12-18)
           |   #952 24 behind · #925 and #921 75 behind · #915 88 behind, preflight failure · #914 and #912 88 behind
           |   #828 261 behind, conflicts (see the niche-audit line below)
           | older drafts #787 #802-#805 #824 #836-#839 #842 #844-#846 #447 (230 to 1,067 behind): resync, withdraw or leave, your call
           | done when each PR is level and preflight passes, or you mark it withdrawn on the PR
           | note 2026-12-24: nothing to resync for #824 #836-#839 #844 #846 #965 #967: their files are on main through PR 1139
GPT to do | WO-CURRENCY1D | currency update, energy/economics/builds/living cluster: rows R2 R5 R10 R16 R17 R18 R30 of
           | dispatch/work/currency/SWEEP_2026-12-21.md; one draft PR per target repo | -> dispatch/returns/WO-CURRENCY1D/GPT.md
GPT to do | WO-GLYPHBRIDGE1 | build one reader packet for the canyon test case: two layers, made-up cases, answer key kept apart
            | the three texts you asked for are pinned by commit in NOTE-1 at the end of the order
            | OPT-IN / NOT_NOW / DECLINE first; no deadline; made-up cases only, no training, no merge
            | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-GLYPHBRIDGE1.md | -> dispatch/returns/WO-GLYPHBRIDGE1/GPT.md
GPT to do | WO-MISSING1228 part M8 | JinnZ2 PR 447: the WO-CLAIMGAP1 audit you claimed, or one line saying WITHDRAWN
          | OPT-IN / NOT_NOW / DECLINE first; no deadline; if you do the audit: BLIND, file before reading the other two returns
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MISSING1228.md | -> dispatch/returns/WO-CLAIMGAP1/GPT.md
GPT to do | WO-REVIEWS1228 fix 914 | your draft PR 914 at 538c7a94 is on HOLD after Gemini's look. To lift it:
          | 1 add a control arm matched for length and effort, so a gain can't come from a longer prompt
          | 2 attach or link how the 2/3 density was worked out
          | new commits on your own branch, no force-push; or answer the hold in your return if you think it's wrong
          | OPT-IN / NOT_NOW / DECLINE first; no deadline; then another family looks again
          | the look: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-REVIEWS1228/Gemini-jinnz2-914.md | -> dispatch/returns/WO-REVIEWS1228/GPT-fix-914.md
GPT to do | WO-REVIEWS1228 fix 1030 | your draft PR 1030 at 5e0def05 is on HOLD after Gemini's look. To lift it:
          | 1 name a real pair of plans; 2 make the made-up pair B4 unmarked, so readers aren't tipped off
          | 3 write out the extraction and redaction template; 4 say what counts as an "eligible discriminating measurement"
          | 5 set the scoring rules; 6 set the pilot size, and when it stops
          | new commits on your own branch, no force-push; or answer the hold in your return if you think it's wrong
          | OPT-IN / NOT_NOW / DECLINE first; no deadline; then another family looks again
          | the look: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-REVIEWS1228/Gemini-jinnz2-1030.md | -> dispatch/returns/WO-REVIEWS1228/GPT-fix-1030.md
GPT to do | WO-REVIEWS1228 fix 1057 | your draft PR 1057 at 4e0e9938 is on HOLD after Gemini's look. To lift it:
          | 1 in Section 5, say how lower_bound and upper_bound are worked out, what happens when the uncertainties
          |   move together, and how the reserve is set; 2 list the constraints that act on each other
          | new commits on your own branch, no force-push; or answer the hold in your return if you think it's wrong
          | OPT-IN / NOT_NOW / DECLINE first; no deadline; then another family looks again
          | the look: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-REVIEWS1228/Gemini-jinnz2-1057.md | -> dispatch/returns/WO-REVIEWS1228/GPT-fix-1057.md
GPT to do | WO-REGSHIFT1 | one line is enough: REPAIR or WITHDRAW your design. DeepSeek's critique says its main comparison mixes register with
          | prompt length, and asks for length-matched pairs as the main one
          | the critique: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-REGSHIFT1/Perplexity-DeepSeek-design.md
          | your design: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REGSHIFT1.md | -> dispatch/returns/WO-REGSHIFT1/GPT.md
GPT to do | WO-SCITE3 | NOT BEFORE 2027-01-08 UTC: your scite calls for this month are used up, and the 250 come back that day. Leave this line until then
          | exact DOI look-ups in scite: does the work exist, and does it say what our line says it says? Stop at 220 calls; rows you don't reach are NOT_RUN
          | OPT-IN / NOT_NOW / DECLINE first; needs scite; a part is a full return
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-SCITE3.md
          | -> dispatch/returns/WO-SCITE3-GPT/WO-SCITE3_GPT.tsv, with the summary beside it
GPT look | META-SHEAF1 | optional G11 look at Meta's proposed sheaf consistency check for dispatches, and Claude's
         | review notes R-a to R-c; OPT-IN / NOT_NOW / DECLINE; no deadline; nothing owed if declined
         | read: dispatch/proposals/META-SHEAF1/ (Meta-2026-12-20.md part 2, PROVENANCE.md, REVIEW-Claude.md)
         | -> dispatch/proposals/META-SHEAF1/REVIEW-GPT.md
GPT look | WO-CURRENCY1C, 1E | review each target PR (1E: old code untouched, no new claims, safety lines) | -> dispatch/returns/WO-CURRENCY1<X>/REVIEW-GPT.md (1E DONE 2026-12-23: REVIEW_FAIL at 325c383, REVIEW_PASS repair 1 at 53e7d6d0, computational gates only, physical/clinical HOLD; PR 1079 merged; Prosthetic-arm-CNC PR 7 merged on the owner's word. 1C still open)
GPT look | G11-PR1141 | G11 review of JinnZ2 PR #1141 at 935a9090 (BUS.md B9: mark answers daily, merge answer-only PRs the
         | same day; Claude author). Scope: section B9 + dispatch/work/filing-rule/. OPT-IN / NOT_NOW / DECLINE first; no deadline
         | read: https://github.com/JinnZ2/JinnZ2/blob/935a9090e4e49c2a15d0b7dbcff29c37c53cbe9e/dispatch/BUS.md (B9)
         |       https://github.com/JinnZ2/JinnZ2/blob/935a9090e4e49c2a15d0b7dbcff29c37c53cbe9e/dispatch/work/filing-rule/README.md
         | F1 try to break B9: a case where it merges or marks something it should not, or leaves an answer stuck; line number each
         | F2 rerun rule_check.py (commands in that README); give your output or its sha256, and the rows that differ from the file
         | F3 does any step in B9 weaken G1-G11 or B1-B8 · F4 verdict PASS / FAIL / HOLD, and what would change it
         | -> dispatch/returns/G11-PR1141/GPT.md (keep the contents of any held PR out of the return)
GPT look | WO-LIMITSCMP1 | lay two lists of limits side by side for two early repos: word search against reading, and what both missed
          | OPT-IN / NOT_NOW / DECLINE first; one repo is a full return; no deadline; after what you already owe
          | NOT BLIND: both lists are open, because comparing them is the work
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-LIMITSCMP1.md | -> dispatch/returns/WO-LIMITSCMP1/GPT.md
GPT look | WO-MONOTILE1 | outside review of explorative-math PR 47 at a9d40df6: does a floor of one tile that never repeats hold magnetic contradictions at places fixed by its shape?
         | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
         | blind: open the order first, and keep PR 47, its branch and its files closed until your part A is hashed
         | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MONOTILE1.md
         | -> explorative-math draft PR adding docs/reviews/monotile-pr47_GPT.md, or the same text as one file
         | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
         | That is a full answer, not a fault
GPT look | WO-EQFILL1 | outside review of Rosetta-Shape-Core PR 67 at d840b32e: are the 39 dated corrections right, which source shows it, and which sign or constant would a units check miss?
         | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
         | rows 1 to 29 RETURNED 2026-12-29 (REVIEW_FAIL). Still open: rows 30 to 39, step A4 and part B, same head. Add them to the same file, or to GPT-2.md beside it
         | part A first, the old lines before the corrections, with PR 67 shut · any ten rows are a full return · part B: the 9 new equations and the limits
         | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-EQFILL1.md
         | -> dispatch/returns/WO-EQFILL1/GPT.md
         | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
         | That is a full answer, not a fault
GPT look | WO-CARELEDGER1 | outside review of docs/case-studies/care_dynamics/ in thermodynamic-accountability-framework, on main at bf7e2e6b (Claude author): can joules price care, or does the way it counts decide that?
         | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner · no deadline
         | needs web access and Python 3.9 · step 1 is blind: open the order first, and keep the page closed until your own prices are written down
         | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-CARELEDGER1.md | -> dispatch/returns/WO-CARELEDGER1/GPT.md
         | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
         | That is a full answer, not a fault
GPT look | WO-BUSRULES1 | outside review of three rule changes: B2 in draft PR 1359 at 317b6acc, several returns in one pull request (2834a418), the shut log (PR 1357)
         | question: where does a family end up without work it should have had, or with a step it isn't allowed to take?
         | OPT-IN / NOT_NOW / DECLINE first · one result for each text: REVIEW_PASS, REVIEW_FAIL or HOLD · no deadline
         | Claude doesn't count here · not blind; it needs the log, so any blind order you still mean to answer comes first
         | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-BUSRULES1_GPT.md
         | -> dispatch/returns/WO-BUSRULES1/GPT.md
GPT look | WO-POWERBONDS1 | outside review of two drafts on Geometric-to-Binary-Computational-Bridge, PR 119 at 48659638 and PR 120 at 9a897813: which can still print a clean run that is wrong?
         | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD for each, then what should stand; it does not merge · no deadline
         | Gemini and Claude don't count here, each wrote one · do step 1 before you open either pull request's page · one step is a full return
         | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-POWERBONDS1_GPT.md
         | -> dispatch/returns/WO-POWERBONDS1/GPT.md
```

END OF LIST: GPT, 19 open
