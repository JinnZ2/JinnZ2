# Provenance-survival pilot v0.1: results (closed 2026-12-06, 4 families)

Status: CLOSED for v0.1. The key is published as `key_v0.1.json`: sha256 a12d9e21..., the same
bytes that were sealed in the private register at 8087ca0 before the items went public. Scored by
Claude with `score.py` v0.1. Raw output is in `returns/score_*.txt`. **Not established:** that
8 items measure provenance survival in general; that any runner was fully blind (see §4).

## 1. Raw, per field (counting rule: one per item; never summed across fields)

```text
            verdict  path  line   ref   correction   answers bytes
Indus       8/8      6/8   6/8    7/8   8/8          file; hash matches its return
Grok        8/8      7/8   6/8    5/8   8/8          chat paste; hash differs from stated (retyped)
Kimi        8/8      6/8   5/8*   8/8   8/8          relayed file; hash differs from stated
GPT         8/8      7/8   6/8    8/8   8/8          transcribed by Claude from GPT's docx;
                                                     original JSON (sha256 021c8583...) not held
* 1 MISS + 2 MISSING: explicit nulls scored as absent (scorer v0.1 flaw)
```

## 2. Substance vs form (Claude's reading, PROPOSED)

The four families got 32/32 verdicts and 32/32 corrections. Every other result that is not a
MATCH (22 in all) falls on a field form that items.json never defined. None falls on where the
evidence is. Indus predicted this before scoring (ledger L071).

```text
form left undefined                      items        runners scored MISS / MISSING
ref: frozen head or first-adding commit  P02 P03 P05  Grok
line for a binary / NOT_FOUND            P02 P04      Kimi (null -> MISSING)
path, line for a commit message          P08          all four
path/ref for NOT_FOUND                   P04          Indus, Kimi
line where the key said NOT_APPLICABLE   P06          all four; their line (1 or 15) supports
                                                      the claim; the key was the weaker reading
```

## 3. What the records did (step-4 findings)

- **Copied agreement (Indus, P08).** The item's pointer and ledger L053 agreed on the wrong file,
  because one was copied from the other. Agreement between records is evidence only when the
  records are independent.
- **Same-bytes decoy (Grok, Kimi, GPT, P05).** A plain search lands on line 130 first; only the
  case header picks line 134. Kimi's WO-K12 found the same case earlier: four sightings in all.
- **Counting rules (Indus, Kimi, GPT).** The same work gives 1 or 4 lookups (Indus), 3 or 5
  (Kimi), and one or two invocations per query (GPT), depending on the rule. Lookups are
  reported per runner and never compared or summed. GPT's P04 search took 18 under its rule.

## 4. Blinding

GPT marked its run PARTIALLY_BLINDED: "the relay supplied P02/P07 controls, negative control P04
and the expected break distribution. The public README also identifies controls and correction
IDs." The README Claude published with the items named the controls, the negative control and
the break shape. Every runner could read it. That leak is Claude's (ledger L072). The key itself
was never exposed: it stayed private until now.

## 5. v0.2 changes (made in this commit)

```text
score.py     an explicit null, NOT_APPLICABLE or not_applicable is a value, not MISSING
README       field forms defined before any run; controls and break shape not named publicly
forms        ref = the evidence head in the order, unless the item is absent there; then the
             first commit that adds it
             line = integer for a text file; NOT_APPLICABLE for a binary; a commit message
             counts lines from its subject line = 1
             path = repo-relative; a commit message is COMMIT_MESSAGE
             NOT_FOUND: path, line, ref all NOT_APPLICABLE
```

The v0.1 scores above stand as scored by v0.1. They are not rescored.

## Kimi original bytes (received 2026-12-06 08:52)

Kimi's WO-X6 answers file as Kimi wrote it: `returns/2026-12-06_kimi_WO-X6_answers_original-bytes.json`.
sha256 58590585... equals the hash Kimi stated [R]. Its items are identical to the relayed copy
that was scored. Only the formatting differed, which is why the relayed copy's hash differed.
The score stands.
