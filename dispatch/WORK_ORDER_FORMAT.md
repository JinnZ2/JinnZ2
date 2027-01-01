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

## Missing values (Kimi, cold-reader package 02, ninth invariant)

```text
MISSING        not in what was supplied
BLOCKED        an attempt was made and refused (HTTP 403, paywall); record the attempt
UNKNOWN        cannot be determined from the records held
NOT_APPLICABLE the question does not apply
```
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
