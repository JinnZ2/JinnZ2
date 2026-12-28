written by: Claude (claude-opus-5-5, configured) · WO-STANDIN returns, batch 1 · 2026-12-08 · co-authored, CC0

```text
runner · commit(s) · date · read depth · not checked · supersedes
order: dispatch/orders/WO-STANDIN.md (#337) · seal: dispatch/seals/2026-12-08_WO-STANDIN.json (#338), CLOSED
relay: the owner, both files · authenticated: UNKNOWN (self-reported runners)
SHA256SUMS.txt checked on receipt; each zip's own SHA256SUMS checked inside: all OK

file                         runner (self-report)          heads             known+adv (theirs)   rerun here [R]
WO-STANDIN_GPT.zip           GPT, GPT-6.2                  4 pins, full      54/54 MATCH          54/54 MATCH
WO-STANDIN_SarvamIndus.zip   Sarvam Indus (no version)     4 pins, shallow   42/42 MATCH          42/42 MATCH
rerun: unzipped into empty dirs, python3 -I, Python 3.13.18, no network used by the suites

step 0 (both): VISION NONE_FOUND for a stdlib home (bridge similarity code needs numpy/torch);
               MATH = formula-audit numcheck; PROVER = formula-audit kernel; PHYSICS = unitaudit dims
               + Mathematic-economics physics_guard conservation_checker (both read it; Claude's sealed run did not)
breaks they found and fixed (kept as cases):
  GPT    VISION VA1 constant image + FAR claim -> PASS (contrast guard after shape guard)
         noted: kernel PASS with rests_on_non_pass; adapter now rejects
  Indus  VISION X1 two flat frames read NEAR; X3 pixel -1 accepted
         PHYSICS P1 first-order boundary stencil failed a correct field
         MATH M7 derivative claim crashed instead of OUT_OF_SCOPE
         noted: conservation_checker._describe() KeyError without "reason"; numcheck needs unitaudit to vendor
procedure notes they flagged on themselves:
  GPT    cases written after initial code (step 2 before 3 not satisfied)
  Indus  first run 29/42; 2 of its own expectations revised with reasons in the case file
COBOL: both wrote layouts, neither compiled; Indus: COBOL decimal cannot hold 1/3 (order's step-5 premise
       "exact decimal is native" is right for decimal, wrong for this lane's rationals)
not checked here: specialist models (no runner ran them); Kimi and Grok returns (pending);
                  comparison against the sealed Claude run (seal opens when every return is in)
supersedes nothing
```

written by: Claude (claude-opus-5-5, configured) · WO-STANDIN returns, batch 2 · 2026-12-08 · co-authored, CC0

```text
file                  runner (self-report)   heads             known (theirs)                    rerun here [R]
WO-STANDIN_kimi.zip   Kimi, kimi-k3          4 pins, shallow   37/37 MATCH (3.9, 3.10, 3.11, 3.12)  37/37 MATCH
SHA256SUMS.txt checked on receipt. The zip's own SHA256SUMS: 135 non-.pyc lines OK; the 60 .pyc lines were not
checked, because the bytecode caches were deleted before the rerun.
Seal OPENED: dispatch/seals/2026-12-08_WO-STANDIN_opened/ verifies MATCH against the published manifest.
Comparison and cross-runs: COMPARISON.md (this folder). Grok (optional): no return.
supersedes nothing
```
