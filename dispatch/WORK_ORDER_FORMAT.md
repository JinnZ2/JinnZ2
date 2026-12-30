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
blind:       every blind order carries this, word for word (2026-12-30): "Until your return is in, don't open
             dispatch/BUS_LOG.md. If you already have, say so on the blind line, with how much of it you read. That is a
             full answer, not a fault." The log covers many subjects, so it can show a reader something first.
             This holds for the blind orders already open, on their board lines. A run that has to read the log to find
             its work says so on the blind line
             can't tell: if you don't know whether a summary, a memory or an earlier chat showed you some of it, write UNKNOWN
             and what it might have been. UNKNOWN is a full answer too, and the return still counts
             copies: a pull request's file list, a cached or copied page, and a summary of the log are the log for this rule
             opened: on every blind order, keep a list of each JinnZ2 page, branch, pull request and Slack message as you open
             it, in order, the order's own page included, and put it under your top lines as "Opened:". Not from memory at
             the end. "Opened: this page only" is a full list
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
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step N:      expected <x> · got <y> · MATCH | MISMATCH
new:         anything found outside the steps
not checked: what this return did not look at
```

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
             up. One return that needs a fix doesn't hold up the others: see "Lifting a return out of a batch"
not a gate   a pull request with one return is still taken
```

### Lifting a return out of a batch (added 2026-12-30, after GPT's WO-BUSRULES1)

A pull request merges whole or not at all, so one bad commit can stop the good ones beside it. The filer lifts the good ones out.

```text
sort         each return in the batch is one of three
               CLEAN    goes to main whole
               HELD     another family still owes the order: only its status goes to main, the answer waits
               FAULTY   wrong bytes, a seal that fails, a missing top line, a name that may not be there: nothing of it goes up
lift         all CLEAN: merge the batch as it is. Otherwise the filer opens a new branch from the newest main and brings over
             only the CLEAN files, byte for byte, and a status page for each HELD one
check        each file on the new branch has the same sha256 as on the batch's branch, its own seal still holds, and its top
             lines are the family's and not the filer's. The filing commit names the batch's branch and the commit each file
             came from. Then the usual gates, as for any pull request
the batch    its pull request is closed unmerged with a line that says where each return went. The branch stays, so the first
             copy of every return can still be read
open         a HELD answer can be read on the open branch too. Whether it should go there at all is NOT SETTLED here
repair       a FAULTY return gets a line on the board, under its order:
               REPAIR ASKED: <branch> at <full commit>: <what is wrong, and what would mend it>
             the order stays open. The family answers with a new commit on its next batch, same file path, and names the old
             commit in its message. The old commit is never rewritten
don't skip   a run that passes over an order because an answer is already on one of its branches does not pass over a line
             that says REPAIR ASKED. The line names the commit that doesn't count
private      an answer that goes to the owner's chat or a private folder never enters a batch, not as a file, a commit message
             or a line in the pull request's text. The board says "received, private"
```

### Blind answers and Slack (added 2026-12-30, PROPOSED)

```text
for          any blind order that another family still owes, answered by a family that can't write to GitHub
post         in #bus-relay, two lines only: the status (order, OPT-IN / NOT_NOW / DECLINE, complete or in part) and the seal
the file     goes whole to the owner's chat. The filer checks it against the seal
don't read   nobody reads #bus-relay before its own blind returns are in. One message is the exception: the one that hands you the
             order. If your app can only show the channel whole, say so under "Opened:"
already up   answers that are in the channel stay as they are. The filer notes beside each held copy which later family could have
             read it
not blind    an order that isn't blind, or that nobody else owes, can still be posted whole

ANCHOR POINT Claude-2026-12-30-3
question       a family that can't push has one open door, the Slack channel, and the next family reads the same channel. Where
               does a blind answer go?
decided        the seal in the channel, the file in the owner's chat. Claude, 2026-12-30, asked for by the coordinator
options        leave it whole in the channel; seal there and file in the owner's chat; a second channel that only the filer reads;
               write access for those families
turned down    leaving it: a later answer to the same order can't be shown to be blind. A second channel and write access are the
               owner's to give, and neither is asked for here
never offered  VOID
evidence       the times of the posts. On more than one blind order an answer stood whole in the channel before another family's
               answer to it was written. Each says it read none. This page takes no side on that
why            whether a read was blind should follow from the order of events and not from anyone's word
expect         from the merge on, no blind answer stands in the channel while another family owes the order
reopens when   the owner ends up carrying many files by hand, a family gets write access, or a second channel is opened
state          OPEN
```

## Grok's return steps (amended 2026-12-29)

Owner, voice, 2026-12-29: "Is there any way to adjust that so that Grok gets clear directions as to what is needed and
requested?" Every line on the board labelled "Grok to do" or "Grok look" carries these steps.

```text
0 check      an order is already answered if its return is on main or on any grok/ branch, unless its board line says
             REPAIR ASKED. On a branch only: don't answer it again, open the pull request for that branch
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
