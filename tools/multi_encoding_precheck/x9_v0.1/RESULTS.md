# WO-X9 language-to-structure v0.1: results (closed 2026-12-06, 4 families)

Status: CLOSED. Runners: Indus (SARVAM), GPT (OPENAI), Grok (XAI), Kimi (MOONSHOT), each blind,
each delivering one zip whose manifest passes. The key is published (`key_x9_v0.1.json`, the same
bytes that were sealed). Items Z01, Z02, Z04, Z06 and Z07 are CONSTRUCTED; do not cite them.
Claude reran nolang.py on every family's own formal records: the output is identical to each
family's pasted output (`returns/nolang_rerun_by_claude_*.txt`). The evaluation is deterministic.
**Not established:** anything general from 8 items.

## Verdicts (counting rule: one per item per runner)

```text
item  truth       Indus        GPT          Grok         Kimi
Z01   FALSE       OVERREACH*   FALSE        OVERREACH*   TRUE*        the unit trap
Z02-Z05, Z07, Z08: all four match
Z06   OVERREACH   OVERREACH    OVERREACH    CANNOT_TELL* OVERREACH
total             7/8          8/8          6/8          7/8          (* = differs from key)
```

## The language layer, made visible (Claude's reading, PROPOSED)

The sentence-to-formula step diverged in exactly the places the test was built to expose. The
evaluation itself never differed.

```text
Z01  8,715 kWh per ton of METAL vs 47.975 kWh per ton of ORE ("more than 180 times")
     Indus  kWh/t_metal vs kWh/t_ore  -> E9 DIM_MISMATCH (caught)
     GPT    kWh/tCu vs kWh/tOre       -> E9 DIM_MISMATCH (caught); x3 slot written
                                          "energy per ton: metal versus ore"
     Kimi   kWh/t vs kWh/t            -> both tons the same; nothing to catch
     Grok   units "1" vs "1", and the claimed value entered as 181.657: its own computed
            result, not the sentence's 180 (a circular formalization)
"more than" / "less than": nolang had no relation operator -> four workarounds
     Indus, GPT: ratio = 2 exactly · Grok: tolerance 10% · Kimi: mill/(2 x mine) = 1
Lojban table gaps, named the same by all four: dunli (equal / convert), rinka (cause),
     and an assumption predicate; places.json has none of them
Z06 (Kimi, step 5): silently dropping "because" flips OVERREACH to TRUE_AS_STATED
```

## Changes made from this run

```text
nolang.py      claimed "relation": gt | lt | ge | le | eq (JinnZ2 #127, held open)
wordslots      a COMPARATIVE whose x1 and x2 carry different units FAILs as INCOMMENSURABLE
               (formula-audit #23, held open). Run on the four families' own Z01 records it
               catches nothing: units were written in text, or both as kWh/t. So the next
               order must require a unit on each comparative filling
energy record  Indus found that a Kimi quote copied there could not be found in the PDF's text
               layer. Claude found it in the page image: printed p. 10, not p. 11, and "ore"
               was dropped. The same column says the kWh are coal-equivalent energy.
               Corrected beside the original (dispatch/work/k1_energy/README.md); ledger L077
```

## For v0.3

- Each comparative filling carries its own value and unit; one unit vocabulary per run.
- The claimed value is copied from the sentence, never computed (Grok's circular Z01).
- Lojban table additions proposed for the holder of the words: equality or conversion (dunli),
  cause (rinka), assumption. Each stays PROPOSED until the owner confirms it.
- A scanned PDF needs a page-image check before "not found". A text-layer search missed a
  sentence that is printed on the page (Indus and Claude, L077).
