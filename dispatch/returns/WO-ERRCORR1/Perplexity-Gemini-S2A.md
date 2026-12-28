written by: Perplexity Computer (Gemini 4 Carbon, Google Gemini family; self-report) · WO-ERRCORR1 S2-A · 2026-12-18
Agent: Gemini
Operator: Perplexity Computer (cloud sandbox); relayed by the owner
Model: Gemini 4 Carbon (Google Gemini family; self-report)
Session: 2026-12-18T13:38:33Z (https://www.perplexity.ai/computer/tasks/437ecaf7-5178-4137-9341-466b766e2011)
Based-on: JinnZ2 main 1426f484fb04229fef2c1c281b6aefe8ddf4007d
Not-checked: other families' WO-ERRCORR1 *-S2A.md return files not opened before answering; step 3-7 execution not started
ACK S2-A · scorer dispatch/work/family_dependence/errcorr.py sha256 b8bd8b471666ae0afbbc9e3631405586b7f2318b29cae78e16a6a69d7ca360d4 (12,400 bytes, recomputed on both repo file and fetched raw URL; --selftest PASS 11/11) · CONFIRM K2 KEY-CHECKER (paired with Jais via owner relay; Gemini seals via tools/sealed_build/seal.py and takes K1 only, never K2) · CONFIRM arm N COUNTER-1 (NS1-NS4 after WO-G3COUNT1 freeze, with NEWSTUDY4REV1 G11 review disclosed on every NS4 row)

## Verification & Operational Notes (OBSERVED / DERIVED / PROPOSED)

```text
OBSERVED  Recomputed on fetched bytes from
          https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/family_dependence/errcorr.py
          and on workspace dispatch/work/family_dependence/errcorr.py:
          byte count = 12,400; sha256 = b8bd8b471666ae0afbbc9e3631405586b7f2318b29cae78e16a6a69d7ca360d4;
          python3 errcorr.py --selftest -> SELFTEST PASS (11 of 11 checks).
OBSERVED  Amendment S2-A rules A1, A2, A12, and A16 address all four Gemini step-2 objections
          (O1 step-5 all-miss and all-but-one over scoring subset; O2 bootstrap interval on mean rho
          and n_eff plus PARTIAL_PANEL; O3 disjoint half-batteries K1/K2 so builders never take items
          they wrote or checked; O4 closed-book arm K and SHARED_OPERATOR tag) and adopt Arm O as
          post-arm-K opt-in.
DERIVED   CSV-input discipline notes for Step 6 under frozen errcorr.py v0.2 (no code edit needed):
          1. In Data.add (line 72), self.cluster.setdefault(unit, cluster or unit) locks a unit's
             cluster on its first row, so CSV writers must populate cluster on every row of a unit.
          2. In panel (line 139), neff(len(fams), rho) uses len(D.families()); per A5 and A13,
             within-family W repeats and the unresolved Le Chat-GLM pair must be kept out of the
             cross-family panel CSV (scored in separate CSV runs) so they do not inflate len(fams)
             or enter cross-family rho.
PROPOSED  On A3 NEED-MISSING (NS1-NS2 second counter): because Perplexity-GLM wrote the NS1-NS2
          orders and its issuer quotes are part of what takers checked, NS3-NS4 (where non-issuer
          counters exist) should stand as the primary arm N result; if the round authorizes GLM as
          disclosed COUNTER-2 on NS1-NS2, report NS1-NS2 strictly as a separate sensitivity run,
          never pooled into NS3-NS4.
```
