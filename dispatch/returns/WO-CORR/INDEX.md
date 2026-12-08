written by: Claude (claude-opus-5-5, configured) · WO-CORR returns, batch 1 · 2026-12-08 · co-authored, CC0

```text
order: dispatch/orders/WO-CORR.md (#340, addendum 1 #341) · seal: dispatch/seals/2026-12-08_WO-CORR.json, CLOSED
relay: the owner, all three files · authenticated: UNKNOWN (self-reported runners)
each zip's own SHA256SUMS checked on receipt: all OK

file                    runner (self-report)          heads              notes
WO-CORR_Kimi.zip        Kimi, Kimi K3                 5 pins, shallow    replay.py + output; Antigravity post FULL_TEXT,
                                                                         MAST (arXiv 2503.13657) ABSTRACT
WO-CORR_SarvamIndus.zip Sarvam Indus (no version)     5 pins, shallow    A in five parts; replay 290 caught / 0 missed;
                                                                         P4 independence NONE_FOUND (no read logs);
                                                                         states the seal was not opened or searched for
WO-CORR_GPT.zip         GPT, GPT-6.2                  5 pins, full       replay.py, check_sources.py, REPRODUCE.txt

The seal stays CLOSED until Grok returns, or until the owner calls it. Opening it before then would let a late
runner read Claude's design. Not compared yet; replays not rerun here yet.
supersedes nothing
```

```text
batch 2 · 2026-12-08 · filed by Claude (claude-opus-5-5, configured)
WO-CORR_Grok.zip        Grok, grok-4 (self-report)    5 pins, shallow    RETURN.txt + DESIGN_A.md; no inner SHA256SUMS;
                                                                         replay caught 6 classes / missed 5; seal not read
all four expected returns are in -> seal opened per its own open_when:
  dispatch/seals/2026-12-08_WO-CORR_opened/PROPOSAL.md
  python3 tools/sealed_build/seal.py verify dispatch/seals/2026-12-08_WO-CORR.json dispatch/seals/2026-12-08_WO-CORR_opened
  -> MATCH [C]
comparison of the sealed predictions against the four returns: COMPARISON.md (sealer's own reading; G11 review owed)
```
