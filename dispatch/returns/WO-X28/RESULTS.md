Status: two returns filed 2026-12-07 (GPT, Grok); SHA256SUMS 0 bad in each. GPT's applied in this commit; Grok's
could not read the repo. Owner relay: "GPT chose not to do 28 because of independence model ask"; a GPT WO-X28 return
is in the batch; GPT's read of TN19-TN23 (entries crediting GPT) is not independent (G4).
written by: Claude (claude-opus-5-5) · WO-X28 results · 2026-12-07 · co-authored, CC0

# WO-X28 results

## GPT (GPT-6.2): applied

```text
A  tornado case: warning text and FROM convention MATCH. WRONG: "70-82 mph in the record are gusts" (#70 codes
   240DEG 61KT = 70 mph of motion) -> corrected. SAYS MORE: #74 as origin proof, "never named in a discussion"
   (SPC text discusses Wisconsin), signature_for_search as a hard filter -> corrected / marked superseded
B  June 19: cited dd.meteo URLs now 404 -> IEM product ids; #124 prose 40 vs code 38 kept; direction_check SAYS MORE
   -> superseded (position unknown)
C  tests 12 OK; REJECTED gate took 'UNKNOWN' and 'not owner' as rejections; duplicate ids passed; zero tolerance
   crashed -> fixed: only an owner rejection applies, others kept as a claim; duplicate ids raise; zero tolerance
   = exact day; one test; ResourceWarnings closed
D  TOOL_NEEDS header contradiction, TN2 GPT guard, Grok G2, TN15 speed-only outrun rule, TN18 tiers vs fallback,
   TN20 wording -> fixed
E  NOTICE H1-H6 and pattern diagram presumed too much -> narrowed; "totally" as a sum -> simultaneous relations
   (glossary and field_glossary.sh); Western-English reading marked as one common reading
   NOT YET APPLIED (Mathematic-economics CASES.md: desk-reader line, "never reaches a record", exclusive bearer,
   "nobody absorbs", "design value set at the worst event", ASCE 7-28 priority) -> separate commit there
F  superseded alert report labelled; slot wind source RECORD -> OWNER_VOICE (relayed Gemini); May 27 added to the
   rank fixture; Kimi E7 contradiction ("TOR-possible" vs no tornado tag) noted: the case file does not carry it
```

## Grok (Grok 4.5)

```text
A-F  repo files not readable in Grok's sandbox: written as NONE_FOUND; by P3 that is BLOCKED (no access), not
     absence. Public: NWS MOT gives the direction FROM (agrees with GPT); Osseo EF0 June 19 confirmed by news
```

## GPT correction to its own WO-X28 E finding (owner relay, 2026-12-07 19:07)

```text
GPT     "Characterizes desk reader and attributes cause/motive unsupported" was GPT's interpretive error: a motive
        reading introduced where the original distinction concerned physical exposure and coupling to consequences.
        "A sheltered observation point and an exposed observation point occupy different positions in a system.
        Neither position implies a moral quality of the person occupying it." The legitimate evidence question:
        whether the rule writers' exposure conditions had been documented.
        Correction: preserve the physical distinction; mark unmeasured exposure conditions UNKNOWN; withdraw the
        motive-reading objection
split   the objection originated with GPT (WO-X28 E); Claude applied it by removing the line (Mathematic-economics #113)
        and restored it as physics after the owner's glossary entry (#114; JinnZ2 #272 "Sheltered")
applied CASES.md buffers cell: rule writers' exposure conditions marked UNKNOWN (this commit pair)
```

## Sarvam Indus, filed 2026-12-07; SHA256SUMS 0 bad

```text
A  tornado case: 15 MATCH, 1 wording flag, 3 CARRIED, 3 NO TEXT, 0 WRONG; motion convention used correctly; 05-27
   product re-fetched whole and matches; WW 219 named as the near-miss watch
B  June 19 locators dead (fixed before this read arrived); SE written where code gives ESE (121, 125 deg) -> fixed
C  REJECTED fix moves one block and nothing else; rows[0] is now the top non-rejected row -> docstring added
D  credits: second Indus credits on TN7, TN9, TN11 not found by phrase in the Indus zip; TN14 Grok not found in the
   Grok zip; TN15 "governed at 65 / tops out at 70" and TN18 "80 ft" are owner voice with no filed record
   (UNVERIFIED, not wrong). Its "75 is a gust" reading of TN15: see WO-X27 triage (disputed)
E  BLOCKED on CASES.md: Indus read Mathematic-economics main only. The branch biological-load-accounting EXISTS on
   origin (merged today: #113-#116); a default clone does not fetch it. Indus's "the branch no longer exists" is
   WRONG (G7, checked by gh api). Future orders give: git clone -b biological-load-accounting <url>
   "totally ... across generations": UNVERIFIED (already marked owner-reported)
F  runner conflict recorded: one family ran X28 and X29, at the owner's instruction
```
