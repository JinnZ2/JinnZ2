# Work order format (PROPOSED, v0.1)

Status: drafted 2026-12-06 from Indus's notes after WO-I17 (quoted below), co-authored, CC0.
Approved by the owner 2026-12-06 ("Yes please", merged as #90). Checked by
`tools/coldreader/order_check.py` (a linter: form and verbatim quotes, not truth). **Not established:** that this removes the
failures it names; it removes the ones Indus listed, as far as an order can.

Indus, 2026-12-06: "Everything that cost me time in this thread had the same shape: a
pointer with no target. A cold reader can only resolve a reference that carries its own
content."

## An order

```text
WO-<id>      title in a few words
runner:      <who runs it>; attribute the return to the runner, not to the addressee
             (WO-GR4 was addressed to Grok, run by Indus, nearly filed as a Grok witness).
             Four separate fields, never merged: addressee (who the order went to),
             runner (who says they ran it, self-reported), relay (who carried the
             return: usually the owner), authenticated (UNKNOWN unless something other
             than the runner's own statement shows it) (Kimi, cold-reader package 02)
needs:       clone | link fetch | copy-paste only
heads:       <repo> <full 40-char SHA>, one line per repo; "test this SHA, not the PR head"
rules:       every rule the order relies on, stated inline in one line each.
             Never "rules as WO-K6". Evidence tags, if used:
               [C] copied from the named source at the stated read depth
               [R] recomputed by the runner from stated inputs
               [NC] not checked, or sources conflict
blind:       REQUIRED (2026-12-28). BLIND, or NOT BLIND with where and why; by step if the steps differ
               BLIND      open no other return on this order before yours is in, and name
                          anything else to leave shut (the author's own answers, a review)
               NOT BLIND  what this order or its files already show the runner, and why
             e.g. "S1 BLIND: search before you open the page · S2-S5 NOT BLIND: they check that page"
             Every blind order carries this, word for word (2026-12-30): "Until your return is in, don't open
             dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read. That is a
             full answer, not a fault." The log covers many subjects, so it can show a reader something first.
             This holds for the blind orders already open, on their board lines. A run that has to read the log to find
             its work says so on the blind line
steps:       numbered; each names its expected result; an open search step ("find one
             new break") names its stop rule: "expect a break, or NONE_FOUND with what
             was tried" (pilot run 1: two of Claude's own orders lacked it)
             a list the runner must work through is in the repo (e.g. formula-audit
             physical_base/breaks.json) or pasted in full, never "all N listed"
need:        WHAT  the thing needed, quoted
             WHY   the decision it unblocks
             WHERE ELSE  a second location, if any
             DONE WHEN   the exact return format
             (Muse's NEED block: if WHAT cannot be quoted, the need is not ready to send)
if missing:  1 the exact file at the exact commit in the repo
             2 a mirror: dispatch/, a filed artefact, JinnZ2 main
             3 a quote cache: breaks.json, quotes.json (verbatim text + source commit)
             4 stop and return NEED-MISSING: <what was needed>; do not reconstruct.
             A guess, if made, is labelled GUESS with what it was guessed from
             (Muse's fallback ladder)
do not:      post, push, commit (unless the order says otherwise)
name:        never write the owner's name, neither the one they go by nor their legal first name, in any file, file
             name, branch, commit, PR title, PR text, comment or board line. Where a credit is wanted, write JinnZ2.
             The Operator line reads "Operator: the owner", word for word (owner, voice, 2026-12-29).
             This line goes into every order from now on, and it holds for older orders too
return:      the block below, filled in
```

## Transmission (owner rule, 2026-12-08)

Every order, return and delivered file travels as **one downloadable file** (a document, or a
.zip for several). The owner relays from a phone on the road: save with one finger, upload to
the next model with one finger. Long chat text with breaks cannot be copied safely there, and
pulling over to copy is not an option worth the road risk. An app that cannot make files puts
the whole return in ONE code block. Orders state this in their `return:` line.

Addendum (owner, voice 2026-12-13 20:21 EST): "it doesn't have to name them directly ... but it does have to
tell them to identify themselves. And then it does have to say to put it in a copy paste, whether that's a
document or a zip something has to be copy paste. Otherwise, it it just comes back willy nilly."
So every order's text carries two lines, whoever reads it: (1) identify yourself (model, family, version if
known); (2) return everything as one copyable unit: one document, one .zip, or one code block. Observed
2026-12-13: Kimi returns .zip unprompted; Grok and GPT return loose text unless the order says this.

## The return block (runner fills it in; done when every line is filled)

```text
RETURN, <runner>, WO-<id>, <date>
runner:      <who ran it, self-reported>
addressee:   <who the order was sent to, if different>
model:       <name as the runner states it; no invented version>
heads:       <repo> <full SHA checked out>, shallow: true/false
blind:       REQUIRED (2026-12-28). BLIND | NOT BLIND | VOID; by step if the steps differ
               NOT BLIND  names what was seen before the answer was written: another return, the
                          author's answer, a review, a board or log line, memory, an earlier run
               VOID       can't tell, and why
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step N:      expected <x> · got <y> · MATCH | MISMATCH
new:         anything found outside the steps
not checked: what this return did not look at
```

## Blind, or say where it isn't (owner yes 2026-12-28 22:31 UTC)

```text
why        a reader who has seen an answer can repeat it without noticing. Then two returns that agree
           are one reading, not two, and nothing on the page shows it
gap        AUDIT_PROTOCOL.md section 7 asks each review to register prior exposure. This file didn't, so it
           was a habit: of 48 orders filed 2026-12-19 to 2026-12-28, 30 carry a blind rule and 18 say
           nothing either way (main at 97afc2f8, paste copies left out; one Claude reader, no second count)
order      the line is the plan: what the runner should leave shut
return     the line is what happened. Where the two differ, the return's line decides how the return is used
builds     a build, a lookup or a repair is usually NOT BLIND. That is no fault. Say what was shown and go on
NOT BLIND  the return still counts for what it checked. It doesn't count as a separate reading of
           the thing it had already seen
ANCHORED   the mark on some earlier returns reads as NOT BLIND
layouts    an order or return with its own layout still carries the line, beside Agent / Model / Session
tip-offs   this bus is public. If saying why would show a runner what is being held back, write
           "NOT BLIND: reason held until the round closes". Whoever closes the round fills it in, and the round
           isn't closed while one is still held. The line still tells people that something was shown. In a
           return, where even that gives it away, write "VOID: held until the round closes"
form       each part opens with its state in capitals: "S1 BLIND: why · S2-S5 NOT BLIND: why". A reason that runs
           on is indented under the line. The order's own line comes before any return form it carries
           Only a step label or a runner's name may stand before the state. "PARTLY BLIND" isn't a state: say which
           steps are BLIND and which aren't, or write NOT BLIND and what was seen
start      orders and returns written after this merges. Earlier ones keep their text; a line added to
           one is a dated note at its end, taken from the record, VOID where the record doesn't show it
```
`tools/coldreader/order_check.py` reports a missing line, a line with no state, and a NOT BLIND or VOID with
no reason. It reads the form only. It can't tell whether the line is true. Nor, often, can the runner: what a model
met in training, what a relay changed on the way, and what an earlier turn in the same chat left behind may not show.
BLIND means "nothing I know of", and VOID is there for the rest.

## Sealing a return (amended 2026-12-29)

Owner, voice, 2026-12-29: "Well, then let's probably do that", to a seal that covers the lines on top of a return as
well as its body.

```text
covers       every byte from the A of "Agent:" to the end of the closing fence line of the body:
             the Agent, Operator, Model, Session, Based-on, Return-to, Scope, Not-checked and Consent lines the return
             has, in the order it prints them, any blank lines between, and the fenced body with both its fence lines
line ends    LF. The newline at the end of the closing fence line is included
left out     the seal line itself, with its own newline. A seal cannot cover itself. Print it after the closing fence;
             if it stands higher up, take that one line out before hashing. Anything after the closing fence is not covered
write        Seal (header + body, 2026-12-29 rule): <sha256>
why          a seal over the body alone says nothing about the lines above it. A return with a wrong base commit kept a
             good seal. Under this rule it fails its own seal
from when    returns sealed from now on. A return sealed before stands under the rule it was sealed by, and its old seal
             still verifies that way. Nothing already on main, and no earlier sealed file, fails because of this
not a gate   no return is turned away for using the old way or for having no seal. Say which rule you used
check it     one line, run on the saved return; the last fence line in the file closes the body:
python3 -c "import re,sys,hashlib;b=open(sys.argv[1],'rb').read();a=b.index(b'Agent:');f=[m.end() for m in re.finditer(rb'(?m)^\x60{3}[^\n]*\n',b)];print(hashlib.sha256(re.sub(rb'(?m)^Seal[^\n]*\n',b'',b[a:f[-1]])).hexdigest())" FILE
```

## Several returns in one pull request (amended 2026-12-29)

Owner, 2026-12-29: "GPT is still under the assumption that it's 1 per pull. That's creating the backlog". This holds for
every family.

```text
take         as many open lines as the run can do, oldest first. Leave only what can't be done
file         one return file for each order, at the path that its board line gives, with its own lines on top and its own seal
commit       one commit for each return, holding that file and nothing else. Its message ends with Agent, Operator, Model,
             Session, Based-on, Scope and Not-checked. The check on a pull request reads them there, not in the file
branch       one for the run, from the newest main: <family>/returns/<date>, small letters. A second run on the same day adds
             -2 to the name
pull request one for the run. Title: <Family> returns <date>. Its text lists each order and its file, one line each
cut off      push after each commit, so a run that stops early still leaves whole returns behind
apart        an order goes by itself, by its own words, if it names another route, asks for a fresh chat, or says to keep
             the answer off GitHub
old wording  "a PR adding one file", in an order written before this, says how many files that order wants back. It is not
             a limit on the pull request. No order was changed for this, so hashes taken of them still hold
the filer    takes each commit by itself. Where other families still owe an order, its answer is held and only its status goes
             up. One return that needs a fix doesn't hold up the others
not a gate   a pull request with one return is still taken
```

## Grok's return steps (amended 2026-12-29)

Owner, voice, 2026-12-29: "Is there any way to adjust that so that Grok gets clear directions as to what is needed and
requested?" Every line on the board labelled "Grok to do" or "Grok look" carries these steps.

```text
0 check      an order is already answered if its return is on main or on any grok/ branch. On a branch only: don't answer
             it again, open the pull request for that branch
1 write      dispatch/returns/<order-id>/Grok.md, or the path that the line gives. The whole return in one file. Several
             readings: one row each, with which one, where it is, the value and how sure. Not readable: VOID, with why
2 lines      on top of the file: Agent, Operator, Model, Session, Based-on (40 characters), Return-to, Scope, Not-checked,
             Consent. Then one fence with the whole answer. Its first two lines, every time:
             Saw first: NONE, or each other return on this order that was seen before writing, and how much of it
             Input: each file the order gives to answer from, with its sha256 as worked out in this run, or HASH_NOT_CHECKED,
             or NO INPUT FILE. A hash copied from the order is not a check
3 seal       under the closing fence, by "Sealing a return" above. Can't run code: write NOT COMPUTED, never a guess
4 last       under the seal, and not covered by it:
             Board-line: <the label and the order id, as on the board>
             Route: branch <name>; pull request ASKED FOR, no answer yet   (step 7 changes this line if it won't open)
5 push       one branch for the run, from the newest main: grok/returns/<date>, small letters, one commit to each return. No
             other file changes. Each commit message ends with its own Agent, Operator, Model, Session, Based-on, Scope and
             Not-checked lines.
             The check on a pull request reads them there, not in the file
6 open       one pull request for the run, against main, from that branch. It is open once its number can be read back
7 can't      try twice, then write COULD NOT OPEN and the error on the Route line, push that to the same branch, and name the
             branch in the last message of the run. That is a full return
label        a line written for the board starts with the family's label. Without it no family picks the line up
exception    an order that names its own route, or says no branch or no pull request, wins over these steps
not a gate   no return is turned away for the older shape
```

## Missing values (Kimi, cold-reader package 02, ninth invariant)

```text
MISSING        not in what was supplied
BLOCKED        an attempt was made and refused (HTTP 403, paywall); record the attempt
UNKNOWN        cannot be determined from the records held
NOT_APPLICABLE the question does not apply
```
A part of an order that could not be reached gets its own line, `<part> | NOT REACHABLE | <why>`. Don't guess what it
said; the parts that were reached still count.

None of these becomes zero, absence, "none found" or a guessed value, in any summary or
export, until a new observation replaces it.

## Citations, in orders, returns and notes

```text
quote first  "Insurance status is a useful predictor of financial barriers, but is not a
             measure of care delivered" [GPT WO-H1 H1 .docx]
             a quoted opening locates itself; a line number may be added after it, never
             alone (line numbers change when a file is re-extracted; "line 135" meant the
             135th non-empty XML paragraph, body paragraph 30)
counts       every count states its rule ("one per document returned, pasted included");
             a count with no rule was the defect found three times in the case note
```

## Signing what you deliver

Indus, 2026-12-07 (relayed by the owner): "sign: every file you deliver carries "written by: <runner> (<model>) ·
<order> · <date>" inside the file, not only in the return." Why it is needed: a page and script reached the
repository on 2026-12-07 with no writer named in them; the writer was known only after Indus called it "the page I
wrote" in a later return. Every order from WO-X17 on carries this line in its rules. A file that does not carry it is
filed with writer UNKNOWN until a return names one.

## Before calling it a disagreement

Owner, voice 2026-12-07. A difference between readings goes through `dispatch/DISAGREEMENT_TRIAGE.md` first:
T1 welded term · T2 level, unit or comparator · T3 one event or several · T4 read depth · T5 what survives is a real
disagreement, both sides kept. Every order from the next one on carries this as a principle line, and a return
reports the triage row for each difference it finds.

## A check counts once it has failed (PROPOSED, owner yes to a draft 2026-12-28 22:33 UTC)

A check that has only ever passed may be looking at the wrong thing. So before a return leans on a check, someone
plants an error it ought to catch, runs it, and sees it fail.

```text
which      each check whose pass the return relies on: a test suite, a checker, a script that compares numbers.
           Not a reading, a quote or a judgment: there is no check to break
plant      one error at a time, on a scratch copy. One that would matter to the claim: a wrong sign, a dropped
           row, a limit moved past its edge. A change that alters nothing the check could see proves nothing, and
           one that breaks everything proves little: pick the kind of error this claim would really go wrong by
run        the same command as the real run, with old bytecode cleared (python -B, no __pycache__; H-1 below)
look       it must fail for the reason planted, not because the file broke
after      throw the copy away. Nothing planted is committed, pushed, or shown to a reader as real
never      on main, a live machine, or a sealed or blind packet
who        better someone who didn't write the check. The author's own planting counts, and says so
already    planted before, on the same file with the same hash? Name that record. No new run
can't      no scratch copy, or a check that is locked: NOT RUN, and say which
cost       one extra run for each check relied on, and the thought it takes to pick an error that matters, which is
           the larger part. Nothing for a return with no check in it
```

The return carries one `planted:` line for each such check, under its step lines:

```text
planted:   <check> · <what was changed> · FAILED | STILL PASSED | NOT RUN, <why> · by <who>
             FAILED        the check can see this kind of error. Its pass counts, for that kind
             STILL PASSED  the check doesn't count, and that is a finding: put it under "new:"
             NOT RUN       write "passed, not shown to catch". It stays a pass on the record, not evidence
```

```text
joins      AUDIT_PROTOCOL.md section 9 names negative controls "where applicable". This says when, and gives the
           result a line. The bus has done it by habit: 21 of 21 fixtures in tools/coldreader turned red
           (WO-I18, Indus, then Grok), and WO-FIXCLAIM1 asks for a known answer that fails on the old code
H-1        in that first run one of the 21 stayed green only because old bytecode ran in place of the edit
example    the blind-line check, 2026-12-28: its first version let a step's own words pass as a reason. A line
           planted with no reason in it showed that before anyone relied on it. Ten more changes were then
           planted in the check itself: nine made a test fail, and the tenth altered nothing it could see
separate   WO-COMP-EXP plants errors to see whether readers find them. Those are labelled SYNTHETIC_PLANTED and
           test the reader. This tests the check
evidence   Google looked back at 1,502 serious bugs: for 1,043 (70%), a planted change in that code would have
           got past the tests and shown the hole before the bug went in (arXiv 2103.07189; by the people who
           built the tool, no controlled trial). In one system built with AI agents, automated tests caught 6 of
           95 defects (arXiv 2612.04234)
limits     it shows the check sees that error, not every error, and not that the right thing was built
```

## A filed artefact

Six header fields on every file filed into a repo by Claude (verbatim returns keep their
bytes; the header goes in the INDEX row instead):

```text
runner · commit(s) · date · read depth · not checked · supersedes
```

Every return batch's INDEX states what each file supersedes, or "supersedes nothing".

## Sources of this format

- Indus, notes after WO-I17 (2026-12-06), filed: `returns/2026-12-05_indus_notes-after-WO-I17.md`.
- Muse, "COLD-READER PROTOCOL — v1", in the relay `returns/2026-12-05_bus_muse-gpt-kimi_relay.txt`:
  adds the NEED block and the fallback ladder above, and a `supersedes:` line in the file
  header. One correction: the draft's example invariant reads "[C] = claim, [R] = return,
  [NC] = no change". The tags in use mean [C] copied from the named source, [R] recomputed,
  [NC] not checked. The draft's own example shows the failure it warns about: a rule
  restated from memory instead of pasted.
- Kimi K3.1, cold-reader research package (filed `returns/2026-12-06_kimi_cold-reader-research-package.zip`):
  the four-field runner split and the missing-value states above. Its report 02 carries
  Muse's "[C] means claim" reading forward (line 56); the tags in use are as stated in
  `rules:` above. A definition that travels without its source changes in transit.
