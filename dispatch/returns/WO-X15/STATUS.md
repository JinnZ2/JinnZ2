Status: WO-X15 returns arriving, 2026-12-07. The seal (dispatch/seals/2026-12-07_WO-X15.json) stays closed until every
run is in. No comparison with the seal, and no cross-family comparison, is written until then.

```text
family  routing   run 1 (clean slot)   run 2      run 3
Aisha   O         O in                 -          -
Kimi    O P R     O in                 P in       R in
GPT     P R O     P in                 R in       O in
Indus   R O P     R in                 O in       P in
Grok    O R P     O in                 R in       P in
```

Every first-run zip's internal SHA256SUMS verified (all OK). Each family wrote expectations first.

Exposure declared in the returns (data, not faults):
  Kimi   had read Sec. I.F.2 and fns. 112/129/135/136 in WO-X14; the rest fresh; built its own instrument
  GPT    saw all three phrasings in one message, so its P run is not wording-blind; WO-X14 exposure to the definition
         and the Pettis footnote; the order's seal digest not opened
  Indus  fetch truncated at the Executive Summary: body pp.9-175 NOT READ; used the Federal Register notice of
         initiation as a companion; wrote an Aisha block again (Indus's answers, not Aisha's)
  Grok   read sections (TOC, Executive Summary, pp.28-36, conclusions); Q3 left as a structural finding, not a run

Carry-over noted for Aisha (not a fault; part of the measurement): her Q3 and Q4 use the drift tool's NOT_COMPARABLE
rule, the meanings list and the hold ledger's gain status, which she saw in the WO-X14 rundown. Her first run is
therefore not clean of the earlier frame.

All 13 runs in, 2026-12-07. Seal opened and verified (MATCH). Consolidation: CONSOLIDATION.md.
