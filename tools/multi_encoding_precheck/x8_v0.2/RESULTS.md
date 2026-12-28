# WO-X8 part A (pre-check v0.2): results (closed 2026-12-06, 4 families)

Status: CLOSED. Runners: Indus (SARVAM), GPT (OPENAI), Grok (XAI), Kimi (MOONSHOT). Key
published as key_x8_v0.2.json (same bytes as sealed). Items Y02, Y04, Y06, Y07 are CONSTRUCTED;
do not cite them. Each delivered one zip; every internal SHA256SUMS passes; each answers file matches the
sha256 in its return; no SEAL_MISMATCH. Scored by precheck.py against the sealed key (992cb04a...).

## Verdicts: 32/32 match the key, including Y04 OVERREACH for all four.

## Per encoding (caught of 4 not-true · false flags of 4 true)

```text
        Indus    GPT      Grok     Kimi
E1      0 · 0    3 · 0    4 · 0    2 · 0
E2      0 · 0    0 · 0    1 · 0    0 · 0
E3      2 · 0    3 · 0    4 · 0    3 · 0
E4      4 · 0    4 · 0    4 · 1    4 · 1   (Grok Y05, Kimi Y03: no single quote states it)
E5      2 · 0    4 · 0    4 · 0    3 · 0
E6      4 · 0    4 · 0    4 · 0    4 · 0
E8      2 · 0    3 · 2    2 · 0    2 · 0   (GPT: Y01, Y05, the point is "about", not on the series)
first_out on false items: E6 for every runner on Y02, Y04, Y06, Y07 (GPT, Indus, Kimi); the baseline on
the original bytes was the first encoding to flag in the coarse-to-fine order
```

## Findings for v0.3 (Claude's reading, PROPOSED)

1. **Lineage, not just substrate (Indus A3).** E4 reads the transcription and E6 the original,
   but "the transcription was made FROM the original. They are two removes from one document,
   not two substrates." v0.2 fixed the label, not the dependence. v0.3: each item declares
   derived_from, and precheck reports TRANSCRIPTION_OF_BASELINE: E6 then checks transcription
   fidelity, not truth. The only encodings that can disagree with the document are E2 and E3.
2. **Approximations need a stated tolerance (GPT E8; Grok E4).** "About 11 percent", "about
   half": strict pass conditions flagged true items. v0.3: each item states its tolerance, and
   E4 for derived claims is "the inputs are quoted", not "the result is quoted".
3. **The substrate count counts strings (Indus d).** precheck prints substrates=5 beside a
   SHARED_SUBSTRATE note. v0.3: print "distinct substrate strings (lineage not checked)".
4. **E8 on a causal claim (Indus A3)** is NOT_APPLICABLE, not a point picked to fit.
5. **Different substrates, same blind spot (Kimi A3).** On Y02, E2 (physics) and E5 (language)
   both read IN_LINE on a false claim. Both check the claim's own framing and never touch a source
   number. Agreement across independent substrates is not evidence when what they share is the
   claim itself.

## Part B (chain.py) and part C (energy)

B: three families found three gaps (Indus: unrecorded runner; GPT: UNKNOWN inside a list; Kimi:
missing lineage record read as different sources). Fixed in #115 and #121, fixtures D-R1, D-U2,
D-L2. C: DOE chapter byte-identical from GPT, Grok, Kimi; USGS 1975 byte-identical from Grok and
Kimi (dispatch/work/k1_energy/).
