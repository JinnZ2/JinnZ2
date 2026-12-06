# Work order format (PROPOSED, v0.1)

Status: drafted 2026-12-06 from Indus's notes after WO-I17 (quoted below), co-authored, CC0.
Applies to orders Claude writes from now on. Not ratified as a rule for other agents: that
waits for the owner (AGENT_ROUTINE.md G9). **Not established:** that this removes the
failures it names; it removes the ones Indus listed, as far as an order can.

Indus, 2026-12-06: "Everything that cost me time in this thread had the same shape: a
pointer with no target. A cold reader can only resolve a reference that carries its own
content."

## An order

```text
WO-<id>      title in a few words
runner:      <who runs it>; attribute the return to the runner, not to the addressee
             (WO-GR4 was addressed to Grok, run by Indus, nearly filed as a Grok witness)
needs:       clone | link fetch | copy-paste only
heads:       <repo> <full 40-char SHA>, one line per repo; "test this SHA, not the PR head"
rules:       every rule the order relies on, stated inline in one line each.
             Never "rules as WO-K6". Evidence tags, if used:
               [C] copied from the named source at the stated read depth
               [R] recomputed by the runner from stated inputs
               [NC] not checked, or sources conflict
steps:       numbered; each names its expected result
             a list the runner must work through is in the repo (e.g. formula-audit
             physical_base/breaks.json) or pasted in full, never "all N listed"
do not:      post, push, commit (unless the order says otherwise)
return:      the block below, filled in
```

## The return block (runner fills it in; done when every line is filled)

```text
RETURN, <runner>, WO-<id>, <date>
model:       <name as the runner states it; no invented version>
heads:       <repo> <full SHA checked out>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step N:      expected <x> · got <y> · MATCH | MISMATCH
new:         anything found outside the steps
not checked: what this return did not look at
```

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

## A filed artefact

Five header lines on every file filed into a repo by Claude (verbatim returns keep their
bytes; the header goes in the INDEX row instead):

```text
runner · commit(s) · date · read depth · not checked
```

Every return batch's INDEX states what each file supersedes, or "supersedes nothing".
