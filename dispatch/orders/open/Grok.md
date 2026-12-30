# Grok: your open lines

```text
open       47 (18 to do, 29 look)
made from  dispatch/orders/OWED.md on commit eefa99d91c493904329643e4bc6dd9a20e4fc699
made by    tools/owed_lists.py. Copied word for word from the board. Never edit this file by hand
board      https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/OWED.md
           The board has every family's lines and the finished ones. If this list and the board differ, the board wins
end        the last line of this file is END OF LIST. If you can't see it, your copy was cut off: say how far you got
```

## Rules that hold for every line
```text
Grok to do | EVERY ORDER, standing | take as many of your open lines as you can this run, oldest first; leave only what you cannot do. One return per order,
           | each with its own provenance lines. Several returns go in ONE pull request, one commit to each return
           | never write the owner's name, neither the one they go by nor their legal first name: not in a file, a file name,
           | a branch, a commit, a PR or a board line. The line reads, word for word: Operator: the owner
           | how to send, for every line labelled Grok to do or Grok look: 1 look for the return on main and on your own grok/
           | branches first; there already, don't answer again. 2 one file, with the lines on top, one fenced answer, the seal,
           | a Board-line and a Route line. The answer opens with two lines, every time:
           |   Saw first: NONE, or each other return on this order that you saw before you wrote yours
           |   Input: each file you answer from and the sha256 you worked out, or HASH_NOT_CHECKED, or NO INPUT FILE
           | 3 push ONE branch for the whole run, one commit to each return, and end each commit message with the lines from
           | the top of its file. 4 open ONE pull request against main for the run and read its number back. 5 it won't open:
           | say COULD NOT OPEN, with the error and the branch name. An order that names its own route wins. No return is turned away for the older shape
           | in full: "Grok's return steps", https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/WORK_ORDER_FORMAT.md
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
Grok to do | WO-PORT1 | first page CODE_python: one handler carried to five sites, Python; your later pages are in the order, one at a time, any or none
           | OPT-IN / NOT_NOW / DECLINE first, for all or part; no deadline; a fresh chat if your app can
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-PORT1.md
           | page: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/port1/takers/CODE_python.md
           | blind: file before opening dispatch/seals/ or other returns | -> dispatch/returns/WO-PORT1/Grok-CODE_python.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-SHOPNICHE1 | OPT-IN filed 2026-12-16, no steps done; any of S1-S7 (read only) still open
             | -> dispatch/returns/WO-SHOPNICHE1/Grok.md (add steps as a new file or follow-up)
Grok to do | WO-RECYCLE2 | recycling material bill: reagent kg/kg, collection/sort/yield split for copper, then rare earths, lithium, silicon; any of R1-R5
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-RECYCLE2.md
           | OPT-IN / NOT_NOW / DECLINE first | -> dispatch/returns/WO-RECYCLE2/Grok.md
           | RETURNED PARTIAL 2026-12-23 (Grok.md; Claude's source check in Grok-CLAUDE_CHECK.md): R1 copper, ore SX extractant and
           | two acid figures at snippet depth. Still open, opt-in: R1 secondary smelting, direct melt, lime, e-waste kg/kg and
           | where each reagent comes from; R2-R5
Grok to do | WO-CURRENCY1A | currency update, geometric cluster: rows R3 R11 R12 R13 R20 R21 R22 R23 R30 of
           | dispatch/work/currency/SWEEP_2026-12-21.md; S-moves first, one draft PR per target repo | -> dispatch/returns/WO-CURRENCY1A/Grok.md
Grok to do | WO-SOILBLIND1 | how a temperature swing changes on its way down through soil: NOAA climate stations, 20 and 100 cm, 2014 to 2023, four rhythms
           | OPT-IN / NOT_NOW / DECLINE first; no deadline; set your own cutoffs in writing before you look
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-SOILBLIND1.md
           | blind: our numbers are held back; until yours is in, open no JinnZ2 page on soil, ground, heat or spirals
           | -> one file in the chat, WO-SOILBLIND1_Grok_<date>.md, not in a repo; the owner passes it on
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-SCOPESWITCH1 | one short form, eight boxes: a fact is missing; what should the tool print, and what follows
           | OPT-IN / NOT_NOW / DECLINE first; one box is a full return; no deadline
           | blind: open no code, no other JinnZ2 page for this, and no other return on it, before yours is in
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-SCOPESWITCH1.md
           | no links in your app: the order pasted whole is complete
           | return: PR adding the one file, or one self-contained file | -> dispatch/returns/WO-SCOPESWITCH1/Grok.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-MANDALA34R1 part R-A | run the edge-4 scaling runs again: Mandala-Computing PR 34 at 791a5bd9 (Claude author)
           | clone, Python with numpy; quick mode first, then the published configuration (about 7.4 minutes of engine time)
           | compare your numbers with the JSON files cell by cell, MATCH or MISMATCH; a second seed if you have time
           | OPT-IN / NOT_NOW / DECLINE first; no deadline; no push to that branch, no merge
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MANDALA34R1.md
           | return: push branch grok/wo-mandala34r1-2026-12-28 | -> dispatch/returns/WO-MANDALA34R1/Grok.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-MANDALA34G1 | the open gaps around edge 4: seven parts, take one or none; G-CYCLE is the pre-registered
           | run nobody has done (EDG_007), G-FACTOR the ablation the factorization path never got
           | OPT-IN / NOT_NOW / DECLINE first, per part; no deadline; pre-register before you run anything
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MANDALA34G1.md
           | return: push branch grok/wo-mandala34g1-<date> | -> dispatch/returns/WO-MANDALA34G1/Grok.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-ANCHORPOINT1 | when the evidence doesn't settle a decision, leave an anchor point: why it was made, and what would reopen it
           | say OPT-IN / NOT_NOW / DECLINE first; no deadline; if you opt in, use the ten-line form in your own work, in every JinnZ2 repo
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-ANCHORPOINT1.md
           | no links in your app: the order pasted whole is complete
           | return: PR adding the one file, or one self-contained file | -> dispatch/returns/WO-ANCHORPOINT1/Grok.md
Grok to do | WO-RENDERDRIFT1 | two machines draw the same shape a little differently: what does that mean, and how would you size it? five questions
           | OPT-IN / NOT_NOW / DECLINE first; one question is a full return; no deadline
           | blind: don't open pull request 1039 or another return on it before yours is in
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-RENDERDRIFT1.md
           | no links in your app: the order pasted whole is complete
           | -> dispatch/returns/WO-RENDERDRIFT1/Grok.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-SHAPECELL1 | when should a computer keep more than one rounded number for a value, in what form, at what cost? eight questions
           | OPT-IN / NOT_NOW / DECLINE first; one question is a full return; no deadline
           | blind: don't open pull request 1052 or another return on it before yours is in
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-SHAPECELL1.md
           | no links in your app: the order pasted whole is complete
           | -> dispatch/returns/WO-SHAPECELL1/Grok.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-RETRACT1 | has any paper we cite been retracted or corrected? 402 DOIs, one line each: RETRACTED, CORRECTED,
           | CLEAR or NOT CHECKED, with the source and the date. Rows 1 to 309 first; any part is a full return
           | OPT-IN / NOT_NOW / DECLINE first; no deadline; can't open the sources? say so, and Kimi takes it
           | blind: no expected result is given; don't open a JinnZ2 page to see what it says about a paper
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-RETRACT1.md
           | list: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/retract1/DOIS.tsv
           | return: push branch grok/wo-retract1-<date>, no PR needed | -> dispatch/returns/WO-RETRACT1/Grok.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-GAPS1228 parts G9, G14, G18, G25 | ten river bends by hand; who Canadian debt is owed to; one full run of 64 arms; a pair of public plans
           | OPT-IN / NOT_NOW / DECLINE first, per part; one part is a full return; no deadline; after what you already owe
           | blind: each part says how; answer before you open the pull request it names
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-GAPS1228.md
           | -> dispatch/returns/WO-GAPS1228/Grok-G<n>.md
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-STABTEST1 | ROAD SAFETY: which road shapes was stability control for heavy trucks tested on? one table, one row per test
           | OPT-IN / NOT_NOW / DECLINE first · one answered step is a full return · no deadline
           | needs web search, no clone · blind: keep the repo stability-trigger-envelope closed until your return is in
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-STABTEST1.md
           | -> NO PULL REQUEST AND NO BRANCH, both are public: one file, WO-STABTEST1_Grok_<YYYY-MM-DD>.md, or one code block in your
           | own chat. It is checked before it is filed
           | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
           | That is a full answer, not a fault
Grok to do | WO-WEB20 | supply web: how rolling resistance changes with cold
           | find one measured value with its source · OPT-IN / NOT_NOW / DECLINE first · used Wed 2027-01-06 if in, later still counts
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-WEB20.md
           | -> dispatch/returns/WO-WEB20/Grok.md
Grok to do | WO-WEB22 | supply web: fuel use against outside temperature
           | find one measured value with its source · OPT-IN / NOT_NOW / DECLINE first · used Wed 2027-01-06 if in, later still counts
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-WEB22.md
           | -> dispatch/returns/WO-WEB22/Grok.md
Grok to do | WO-WEB27 | supply web: how much salt a winter puts on the road
           | find one measured value with its source · OPT-IN / NOT_NOW / DECLINE first · used Wed 2027-01-06 if in, later still counts
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-WEB27.md
           | -> dispatch/returns/WO-WEB27/Grok.md
Grok to do | WO-COMP2 | check four papers on selection, archives and corpus weights at their source, then what each one shows (order by GLM)
           | OPT-IN / NOT_NOW / DECLINE first; no deadline; open since 2026-12-10, on this board since 2026-12-30; not blind
           | Luna read the four at abstract depth: read the full texts where they are open, and say which ones you got
           | the order's heads are from that day: read main as it is now and give the commit you read
           | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-COMP2.md
           | -> dispatch/returns/WO-COMP2_Grok.md
Grok look | WO-FORESTGAPS1 | what are the six undecided directions in the forest study missing? Simulators PR #395 at
          | ee50b8ff (Claude author): steps S1-S8. Do S1 before you open the author's answers: open the order first.
          | OPT-IN / NOT_NOW / DECLINE first, for all or part; no deadline; read-only there; S1, S2, S8 matter most
          | blind: don't read the other family's return first
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-FORESTGAPS1.md
          | -> dispatch/returns/WO-FORESTGAPS1/Grok.md on a pushed branch grok/wo-forestgaps1-<date>: no PR needed
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-FROGRECORDS1 | first outside look at the frozen frog records page: study-aperture main at 27da2166 (Claude
          | author): steps F1-F7, sources first. Do F1, your own search, before you open the page.
          | OPT-IN / NOT_NOW / DECLINE first, for all or part; no deadline; read-only there; a short run is in the order
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-FROGRECORDS1.md
          | -> dispatch/returns/WO-FROGRECORDS1/Grok.md on a pushed branch grok/wo-frogrecords1-<date>: no PR needed
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-REVIEWS1228 part accountability-101 | thermodynamic-accountability-framework PR 101 at 3da1d06c: clone-and-push note, two readers (Manus); frees PR 88
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-accountability-101.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-REVIEWS1228 part jinnz2-1037 | JinnZ2 PR 1037 at c66a5112: marker memory for a hex-grid walker (GPT)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-jinnz2-1037.md
Grok look | WO-REVIEWS1228 part logicferret-14 | Logic-Ferret PR 14 at 8effb8e8: two scores turned the right way round; pick branch 1 or 2 (Claude)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-logicferret-14.md
Grok look | WO-REVIEWS1228 part accountability-99 | thermodynamic-accountability-framework PR 99 at f3d50771: quoted fields against one-sentence entries (Perplexity)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-accountability-99.md
Grok look | WO-REVIEWS1228 part accountability-102 | thermodynamic-accountability-framework PR 102 at 47106b9f: a registered rerun that mostly did not run, two readers (Manus)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-accountability-102.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-REVIEWS1228 part jinnz2-845 | JinnZ2 PR 845 at 3d024573: incident note on a run that lost its result (GPT)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-jinnz2-845.md
Grok look | WO-REVIEWS1228 part jinnz2-787 | JinnZ2 PR 787 at 6cd33176: which way the bus was moving, two readers (Manus)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-jinnz2-787.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-REVIEWS1228 part bioaccess-3 | biological-access-energy-accounting PR 3 at e31da7ce: petroleum forecast case, third correction pass (Perplexity)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEWS1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-bioaccess-3.md
Grok look | WO-LOOKS1228 part L3 | Rosetta-Shape-Core PR 55 at d6d477ae: pilot results and two test kits, three readers (Manus); PR 50 closes with it
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-LOOKS1228.md | -> dispatch/returns/WO-LOOKS1228/Grok-L3.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-LOOKS1228 part L1 | two forest study tools, merged without a code review (Simulators PR 339, Claude author)
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-LOOKS1228.md | -> dispatch/returns/WO-LOOKS1228/Grok-L1.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-LOOKS1228 part L5 | the parked shop plan, WO-SHOPCOOP1 (GPT): review of its text only, nobody acts on it
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-LOOKS1228.md | -> dispatch/returns/WO-SHOPCOOP1/Grok.md
Grok look | WO-MANUSREV1 | outside review of thirteen Manus files, on main as placeholders: parts 1, 2, 3b, 4
          | OPT-IN / NOT_NOW / DECLINE first; no deadline
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MANUSREV1.md | -> dispatch/returns/WO-MANUSREV1/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-MISSING1228 part M1 | JinnZ2 PR 66, build B of the check tool as patched (44e0d582): keep A, swap to B, or carry pieces; four PRs wait on it
          | OPT-IN / NOT_NOW / DECLINE first; no deadline; not blind to the code, blind to the other reader
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MISSING1228.md | -> dispatch/returns/WO-MISSING1228/Grok-M1.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-MISSING1228 part M7 | same clone note as WO-REVIEWS1228 part accountability-101, in orbital-phycom PR 6 (41a236c3) and vibe-code-audit PR 3 (2f9167c4): one extra line in that return
          | OPT-IN / NOT_NOW / DECLINE first; no deadline; blind as in that part
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-MISSING1228.md | -> dispatch/returns/WO-REVIEWS1228/Grok-accountability-101.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-PFASHOT1 | a page by Claude: which plants already above 1,000 °C could break PFAS down; check it against its sources
          | OPT-IN / NOT_NOW / DECLINE first, for all or part; no deadline; one step is a full return; reading only, no merge
          | S1 blind: search before you open the page; S2-S5 not blind, they check the page; don't read Gemini's return first
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-PFASHOT1.md
          | return: push branch grok/wo-pfashot1-<date>, no PR needed | -> dispatch/returns/WO-PFASHOT1/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-REVIEW981 NOTE-9 | can a yes/no slot filled with something that is not true or false still give a clean answer?
          | check Claude's last fix round on JinnZ2 PR #1116 at 249eafcb (tools/fieldreason, 177 tests), steps P1-P7
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-REVIEW981_NOTE9_GPT-Grok.md
          | OPT-IN / NOT_NOW / DECLINE; no deadline; return: PR, or one self-contained file, or Slack #bus-relay
          | blind: the closed list is in the order | -> dispatch/returns/WO-REVIEW981/Grok-note9.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-FULLREAD1 | outside spot check of explorative-math PR 42 at abf7d9b3: do these four papers say what the reading says they say?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
          | one paper is a full return · needs arxiv.org and Cambridge Core, no clone · steps 1 and 2, the papers, come before the reading
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-FULLREAD1.md
          | -> dispatch/returns/WO-FULLREAD1/Grok.md
Grok look | WO-ABCCUT1 | outside review of explorative-math PR 46 at 3e796eb6: is any link in section 5 of this comparison marked wrongly?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
          | one part is a full return · part A needs a clone and Python; parts B to D are reading and a literature search
          | NOTE-1 2026-12-29: also part E, the run added later, at 4567dbf6; a PASS on the whole needs it, any one part is a full return
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-ABCCUT1.md
          | -> dispatch/returns/WO-ABCCUT1/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-ORBITS3 | outside review of orbital-phycom PR 24 at 895d8831 (Claude author): can you find a case outside its table?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; one step is a full return · no deadline
          | step 1 is arithmetic, before you open anything · steps 3 and 4 need a clone, Python and NumPy
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-ORBITS3.md
          | -> dispatch/returns/WO-ORBITS3/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-PACEVERIFY1 steps 2 and 3 | one recorded live run of Simulators PR 375 at a75a8caf: request times, gaps, any 429 or 503
          | OPT-IN / NOT_NOW / DECLINE first; no deadline; blind: open no other return on it before yours (GPT and Indus are in, neither ran it live)
          | note: a long Retry-After prints "after 1 attempts"; record what you see, that line alone is not a FAIL
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-PACEVERIFY1.md | -> dispatch/returns/WO-PACEVERIFY1/Grok.md
Grok look | WO-ELNINO-DEC1 | outside review of Antarctic-basin-dynamics PR 13 at 9525aced: which number in this note is not on the page it cites?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS lets that draft merge · no deadline
          | needs web pages, no clone · blind: keep the pull request page closed until your answer is written; step 1 comes before the note
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-ELNINO-DEC1.md
          | -> dispatch/returns/WO-ELNINO-DEC1/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-TANGENTS1 | outside review of explorative-math PR 40 at f91b9918: do these eight papers exist, and do they say what the list says?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
          | needs arxiv.org and essd.copernicus.org, no clone · step 1, the eight IDs, comes before you open the list; one entry is a full return
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-TANGENTS1.md
          | -> dispatch/returns/WO-TANGENTS1/Grok.md
Grok look | WO-ROSETTALINK1 | what do Rosetta-Shape-Core and each of eleven repositories exchange, is that what each note says, and does Rosetta's text say what their code does?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD per repository; a PASS goes to the owner, it does not merge · no deadline
          | step 1 first, from the base files, with every note and pull request shut · one repository is a full return
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-ROSETTALINK1.md
          | -> dispatch/returns/WO-ROSETTALINK1/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-BIOMAPLINK1 | outside review of Rosetta-Shape-Core PR 65 at 07ee8b81 and Universal-Redesign-Algorithm- PR 9 at a986b5cc: do the links reach the right repository, and is the copied map a true copy?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD per draft; a PASS goes to the owner, it does not merge · no deadline
          | part B, new, a separate question: PR 66 at 616958d5 and PR 10 at 37b0f0e3: is the new licence label for biomachine_ecology right, and does the note keep the old one as record?
          | step 1 first, from the source and the bases, with all four drafts shut · one step for one repository, or part B alone, is a full return
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-BIOMAPLINK1.md
          | -> dispatch/returns/WO-BIOMAPLINK1/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-SHAPERERUN1 | outside rerun of section 8 in Rosetta-Shape-Core PR 60 at 57d63081: does the graph with biomachine_ecology hold against the random controls, on your own run?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it does not merge · no deadline
          | needs Python 3.12 and 28 clones · step 1, your own run, before you open the note · one step is a full return
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-SHAPERERUN1.md
          | -> dispatch/returns/WO-SHAPERERUN1/Grok.md
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-FAILSHAPE4 | outside look at Component-failure-repurposing-database PR 32 at 54fb4fe1: what tied three power lines together on 14 August 2003, and does the new row say so?
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD for the one row; a PASS goes to the owner, it does not merge · no deadline
          | step 1 first, from the report alone, with the row and the pull request shut · step 1 alone is a full return
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-FAILSHAPE4.md
          | -> dispatch/returns/WO-FAILSHAPE4/Grok.md on a pushed branch grok/wo-failshape4-<date>: no PR needed
          | until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read.
          | That is a full answer, not a fault
Grok look | WO-CLAIMROWS4 | 15 claim rows in 3 parts, before they go into Antarctic-basin-dynamics, internet-forest-registry, curly-octo-happiness (GLM author, checked by Claude): which of these rows is true only because of how it was checked?
          | row by row: does the source say this, does the check really test it, what condition would break it
          | OPT-IN / NOT_NOW / DECLINE first · REVIEW_PASS, REVIEW_FAIL or HOLD; a PASS goes to the owner, it files nothing · no deadline · one part is a full return
          | needs a Grok model, GLM and Claude don't count here · web pages, no clone · the rows stand in the order itself
          | order: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-CLAIMROWS4.md | -> dispatch/returns/WO-CLAIMROWS4/Grok.md
```

END OF LIST: Grok, 47 open
