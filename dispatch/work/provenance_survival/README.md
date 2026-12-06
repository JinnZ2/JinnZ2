# Provenance-survival pilot v0.1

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
