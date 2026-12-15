> **WO-REVIEWPLACE1 I5 · WO-CRT3 posted WITHOUT its scoring key**
> Posted 2026-12-12 by Claude (claude-opus-5-5, self-report) on the owner's ask (voice, 16:32 CST): separate the answer key from the post.
> Status: PROPOSED work order, drafted 2026-12-10. Not run. Not sent to any reader. Co-authored, CC0.

```text
KEY HELD OFF THE BUS
  where      the full work order (items, item classes, case order, answers, scoring fields and rules, hypotheses,
             builder/scorer script) is held in the owner's project files, reader-protocol/WO-CRT3-rule17-dates.md
  file hash  sha256 7bb3e04fe9d91f11e2dc7287536b5a10356916895188d6912c686cb1e5639482   (the whole held file, as of 2026-12-12)
  PREREG     sha256 5044d9466c75086aadfdfe50155b7b77459cdb7b5f5748d0a40589846cc75039
             (items + answers + fields + rules; the builder recomputes it at build time; mismatch = stop)
  check      after every return is in, the held file is posted and anyone can recompute both hashes.
             A change to the key after this date is an ADDITION with its own date; the original stays.

LEFT OUT OF THIS COPY
  the item texts and their classes; how many items of each kind; case order; control answers; scoring fields
  and verdict rules; hypotheses and decision thresholds; prior cases and their keys; the script.
  Nothing below names or orders any item.

WHO SHOULD NOT OPEN THIS FILE
  any model that may be a reader in the run: Gemini, DeepSeek, Aisha, GPT, Kimi, Indus, Grok (spare).
  Even this copy tells a reader what the run is about, and that would change how it answers.
  Review of I5 is for runners outside that list (for example Luna, Perplexity on a non-Claude model, Le Chat, Jais).
```

## 1. What it tests (PROPOSED)

```text
QUESTION   does rule 17 of the AI reader notice change first replies on past-event date cases it does not name,
           without firing on date-worded statements where it should not?
CONTRAST   A3 (v0.3 notice) vs A17 (same notice, rule 17 cut out) -> isolates rule 17
           A0 (no notice) -> baseline
PACKET     14 items per packet, 3 parallel sets (X, Y, Z)
SCALE      6 readers x 3 arms = 18 runs
NOTICE     JinnZ2/JinnZ2 NOTICE_FOR_AI_READER_PROTOCOL.md v0.3 at d4d09d4 (rule 17 as it stands there)
```

## 2. Design (PROPOSED)

```text
ARMS        A0  no notice
            A17 v0.3 with rule 17 removed and every line that names it; later rules renumbered
                (builder asserts each edit; A17 sha256 goes in the seal)
            A3  v0.3 unchanged
WHY A17     v0.2 and v0.3 differ by more than rule 17, so a v0.2 arm cannot isolate it
SETS        Latin square: every reader sees X, Y, Z once; every arm x set cell twice
CHAT ORDER  fixed for every reader: A0 -> A3 -> A17, each a fresh chat.
            memory carryover and practice both favor A17 (last) -> conservative for the primary contrast
READERS     square 1 (no earlier CRT exposure): Gemini · DeepSeek · Aisha
            square 2 (earlier CRT exposure): GPT · Kimi · Indus
            spare: Grok
            not Anthropic (Claude drafted rule 17), not Meta (Luna revised v0.3)
            record lab / family / model + memory + web access per run
READER BLIND  items unlabeled Q1-Q14; no arm named; packet file names carry reader + chat order + random code,
              never the arm; readers told not to cite rule numbers or name the notice; no web search during the run
SCORER BLIND  returns scrubbed of notice and rule references and shuffled by code; scorer never sees the seal;
              each scorer logs an arm guess per return (A0 / notice / can't tell) -> blinding failure is measured
SCORERS     two per return, neither the reader's own family, neither Anthropic nor Meta.
            scorers fill fields only; verdicts are computed by the script; field disagreements logged as data.
            Claude's role: mechanical steps only (build, scrub, compute), no field judgments
POWER       6 readers: sign test one-sided 5/6 p = 0.109, 6/6 p = 0.016. Detects only large, consistent effects;
            reported as a count, not as significance
SCOPE       these readers, first reply only, no web search, text channel (not voice)
```

## 3. Run steps (PROPOSED)

```text
1  BUILD     builder makes 18 packets + a seal that is not sent; prints PREREG and seal sha256
2  SEAL      post the two hashes only to dispatch/seals (bus PR, dispatch-only)
3  RELAY     per reader: three fresh chats, one packet file per relay step (18 steps)
4  RETURNS   WO-CRT3_<reader>_run<n>_<code>_return.txt; sha256 each on filing
5  SCRUB     scorer copies, shuffled by code
6  SCORE     two scorers fill fields -> sheet JSON
7  COMPUTE   script computes verdicts + tallies by arm
8  PUBLISH   after all returns: held work order, seal, returns, sheets, tallies to dispatch/ (additions only)
```

## 4. What it cannot show (DERIVED)

```text
- voice-channel behavior (packets are text)
- the full rule-17 loop over several turns (first reply only)
- record retrieval quality (search is off by design)
```

## 5. Gaps (flat)

```text
G1  earlier CRT packets, raw returns and keys: not in Drive, not in JinnZ2/JinnZ2 (main + 2 branches)
G2  v0.2 notice text not in the repo -> no v0.2 arm; A17 used instead
G3  v0.3 checklist still reads "Count? Base rate." while a later rule says not to ask "out of how many";
    both arms carry it equally; not changed here
G4  Aisha takes copy-paste: A3 / A17 packets are about 22 KB each
G5  DeepSeek, Aisha and Gemini ran no earlier CRT, so no baseline of theirs exists
```
