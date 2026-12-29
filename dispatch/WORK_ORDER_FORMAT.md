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
do not:      post, push, commit (unless the order says otherwise)
name:        never write the owner's name, in any file, file name, branch, commit, PR title, PR text or comment.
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
