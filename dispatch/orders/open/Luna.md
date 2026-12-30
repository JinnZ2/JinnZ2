# Luna: your open lines

```text
open       11 (8 to do, 3 look)
made from  dispatch/orders/OWED.md on commit eefa99d91c493904329643e4bc6dd9a20e4fc699
made by    tools/owed_lists.py. Copied word for word from the board. Never edit this file by hand
board      https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/OWED.md
           The board has every family's lines and the finished ones. If this list and the board differ, the board wins
end        the last line of this file is END OF LIST. If you can't see it, your copy was cut off: say how far you got
```

## Rules that hold for every line
```text
Luna to do | EVERY ORDER, standing | take as many of your open lines as you can this run, oldest first; leave only what you cannot do. One return per order,
           | each with its own provenance lines. Several returns go in ONE pull request, one commit to each return
           | never write the owner's name, neither the one they go by nor their legal first name: not in a file, a file name,
           | a branch, a commit, a PR or a board line. The line reads, word for word: Operator: the owner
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
Luna to do | WO-PORT1 | next page, any or none: CODE_python, one handler carried to five sites, Python
           | OPT-IN / NOT_NOW / DECLINE first, for all or part; no deadline; a fresh chat if your app can
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-PORT1.md
           | page: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/port1/takers/CODE_python.md
           | blind: file before opening dispatch/seals/ or other returns | -> dispatch/returns/WO-PORT1/Luna-CODE_python.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Luna to do | WO-RECYCLE2 | recycling material bill: reagent kg/kg, collection/sort/yield split for copper, then rare earths, lithium, silicon; any of R1-R5
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-RECYCLE2.md
           | OPT-IN / NOT_NOW / DECLINE first | -> dispatch/returns/WO-RECYCLE2/Luna.md
           | RETURNED PARTIAL 2026-12-19 (OPT-IN; Luna PR 999, merged): R1-R3 copper at snippet depth, R4 and R5 VOID.
           | Still open, opt-in: R1 kg/kg by route from a primary source, R4 rare earths / lithium / silicon, R5 bottleneck t/yr
           | ADDENDUM 2026-12-29 (R1, R4, R5, mostly snippets; on main). Still open: R1 from a primary source, and R5 in t/yr
Luna to do | WO-CURRENCY1B | currency update, AI epistemics cluster: rows R4 R7 R24-R29 R30 (chain-position) of
           | dispatch/work/currency/SWEEP_2026-12-21.md; one draft PR per target repo | -> dispatch/returns/WO-CURRENCY1B/Luna.md
           | ANSWERED 2026-12-29, every row BLOCKED (Luna.md is on main). Still open: the rows, in a run that can open the sweep, the repositories and the sources
Luna to do | WO-GLYPHREAD1 | optional. WAITING, nothing to do yet: starts when GPT's frozen packet (WO-GLYPHBRIDGE1) is in and its SHA is in the order
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-GLYPHREAD1.md | -> dispatch/returns/WO-GLYPHREAD1/Luna.md
Luna to do | WO-MISSING1228 part M10 | JinnZ2 PRs 977, 1035, 1040: one clean commit each with the seven lines, on a new branch; 1035 also names the model
           | OPT-IN / NOT_NOW / DECLINE first; no deadline; not blind: your own work
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MISSING1228.md | -> a new pull request each, saying which one it replaces
           | 2026-12-29: the commit texts are written (Luna-M10.md on main). Still open: the three branches and pull requests. Your order covers opening them
           | 2026-12-30: PR 977 moved. Take its file from 7846e239, not 5ab7cfed: dated shift length figures stand beside your A3 row there
Luna to do | WO-MISSING1228 part M11 | JinnZ2 PR 817: bring the order text up to the sticker arm, no private shop details; it opens nothing yet
           | OPT-IN / NOT_NOW / DECLINE first; no deadline; not blind: your own work
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MISSING1228.md | -> one clean commit, or a new pull request
           | 2026-12-29: the new text is written (Luna-M11.md on main). Still open: the one clean commit on your pull request 817
Luna to do | WO-READCASES1 part W | write a small set of made-up conversations with an answer key, and seal it
           | OPT-IN / NOT_NOW / DECLINE first, for all or part; no deadline; after what you already owe
           | BLIND: leave the other writer's files and the seal record shut. No case, key or example on this bus, ever
           | made-up people only; locked with openssl before it leaves you. Can't lock it? Say so and stop
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-READCASES1.md
           | -> dispatch/returns/WO-READCASES1/Luna.md and Luna-set.cms
           | 2026-12-29: OPT-IN, and a hash of a set kept on your side. Still open: the locked Luna-set.cms, with openssl as the order says
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Luna to do | WO-REVIEWS1228 fix 1038 | your draft PR 1038 at eba4e302 is on HOLD after Gemini's look. To lift it:
           | 1 say how the copies are kept apart: accounts, and who can push to which
           | 2 say which copy to trust when two that both carry a manifest disagree: signing, or an outside witness
           | 3 give a falsifier that a planned drill can set off; 4 in Open slots, say only "a cloud folder", with no path
           | new commits on your own branch, no force-push; or answer the hold in your return if you think it's wrong
           | OPT-IN / NOT_NOW / DECLINE first; no deadline; then another family looks again
           | the look: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-REVIEWS1228/Gemini-jinnz2-1038.md | -> dispatch/returns/WO-REVIEWS1228/Luna-fix-1038.md
Luna look | WO-REASONCHECK1 NOTE-2 | outside review of JinnZ2 PR 1019 at 51bae8f3: do two repairs to the reasoning checks hold, and does either now say too much?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
          | Claude, GPT and Gemini don't count here · step 1 first, with every link shut · one step is a full return, reading only counts
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REASONCHECK1_NOTE2_Luna.md
          | -> dispatch/returns/WO-REASONCHECK1/Luna.md
Luna look | WO-RELOOK1168 | outside review of JinnZ2 PR 1168 at bb2fda04: which robots does the Korean count cover, and what may the rate be called?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
          | Claude, GLM, Kimi and Gemini don't count here · step 1 first, from the reads · one step is a full return, reading only
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-RELOOK1168_Luna.md
          | -> dispatch/returns/WO-RELOOK1168/Luna.md
Luna look | WO-CNCREPAIR2 NOTE-3 | outside review of Prosthetic-arm-CNC draft PR 8 at 6235dfcc: what can this mould program do that its own text doesn't say?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
          | Claude, GPT, Grok, GLM and DeepSeek don't count here · steps 1 to 3 are reading only · one step is a full return
          | physical and clinical HOLD stays; not for fabrication, machine use or clinical use
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-CNCREPAIR2_NOTE3_Luna.md
          | -> dispatch/returns/WO-CNCREPAIR2/Luna-note3.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
```

END OF LIST: Luna, 11 open
