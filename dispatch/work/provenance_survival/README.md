# Provenance-survival pilot (v0.1 closed; v0.2 forms defined)

Status: PROPOSED. Set up 2026-12-06 at the owner's request ("yes please", voice, 07:01). The
scorer passes its selftest and scores the key against itself as 8/8 per field. **Not
established:** that 8 items from these repos measure provenance survival in general; nothing
has been run by a reader yet.

Source of the design: "provenance survival", Kimi's AERN deep-research report §8.2 (private
register, audit/pathfinding/aern/deep_research_kimi/). The report proposed injecting claims
with known dependency graphs and scoring what a fresh reader can reconstruct. Here the claims
are already filed, and their true locations are known from corrections the families made.

```text
items.json   8 claims as they were first written, each with its original pointer
             2 controls: P02, P07 resolve as pointed; P04 is a negative control (no such file)
             the rest broke in a known way: wrong place, content mismatch, ambiguous quote
key          held in the private register only; sha256 a12d9e21... in items.json and score.py
score.py     per item, per field: verdict, path, line, ref, correction -> MATCH / MISS /
             MISSING; no total, no weights; refuses a key whose hash differs
```

The answers are recoverable from the public record on purpose: the ledger's correction lines
(L063, L064, L066, L068) and the filed returns. Finding them is provenance surviving. Each
answer says how it was found (`found_via`) and how many lookups it took, with its rule.

Order: `dispatch/orders/WO-X6.md`.

## v0.1 closed (2026-12-06)

Four families ran WO-X6 (Indus, Grok, Kimi, GPT). The key is published (`key_v0.1.json`, same
hash as sealed) with all returns and scores: `RESULTS_v0.1.md`. Verdicts 32/32 and corrections
32/32. Every other miss falls on a field form this README never defined.

Lesson for v0.2 (ledger L072): the section above named the controls, the negative control and
the break shape before any run, so no runner was fully blind (GPT flagged it). A v0.2 item set
says nothing publicly beyond the claims, the pointers and the field forms:

```text
ref        the evidence head in the order, unless the item is absent there; then the first
           commit that adds it
line       integer for a text file; NOT_APPLICABLE for a binary; commit-message lines count
           from the subject line = 1
path       repo-relative; a commit message is COMMIT_MESSAGE
NOT_FOUND  path, line, ref all NOT_APPLICABLE
```
