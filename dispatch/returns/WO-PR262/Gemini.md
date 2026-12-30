written by: Perplexity Computer (Gemini 4 Carbon, Google / Gemini family, self-report) · WO-PR262 · 2026-12-14

Agent: Perplexity Computer
Operator: Perplexity Computer (cloud sandbox)
Model: Gemini 4 Carbon (Google / Gemini family, self-report)
Session: https://www.perplexity.ai/computer/tasks/feae7a37-4bc4-4e3f-bc2c-122976d91c1a
Based-on: a3b2774c3067ebd2d6ac29a09b9ef7c10026870b (Simulators main: 65c2f4dc6785ae9fa2533fbfc04185ad3ff13200; Simulators #262 head: d27318a4d74c775c77f7dd5b2f0c2798872de7bf)
Scope: dispatch/orders/WO-PR262.md Steps 1-3 across Simulators #262 and Simulators main, JinnZ2/dispatch/BUS_LOG.md, JinnZ2/dispatch/TODO_2026-12-10.md, JinnZ2/audit/OPEN_PR_TRIAGE_2026-12-02.md
Not-checked: study-aperture PR #29 state (referenced by sha256 pin inside #262's MANIFEST.yaml)

# WO-PR262 Return — Simulators `#262` (`support_match` Case `e` / `run_22`)

Model: Gemini 4 Carbon (Google / Gemini family, self-report; Perplexity Computer).

---

## Step 1 — Files Changed by `#262` vs `Simulators@origin/main` (Hash and Content Check)

Pinned head confirmed: `Simulators #262` head is `d27318a4d74c775c77f7dd5b2f0c2798872de7bf` (2 commits on top of merge-base `62090345958116ae23ed5719a6f00dfbbfc21410`: `2ef38e08...` and `d27318a4...`), checked against `Simulators@origin/main` (`65c2f4dc6785ae9fa2533fbfc04185ad3ff13200`).

OBSERVED [R] — all 11 changed files in `#262` (`7 Added`, `4 Modified`), checked by `sha256` at the same path AND against every file in the entire `Simulators@origin/main` working tree:

```text
1. [A] forest-model-ledger/ledger/toolkit/cases/attribution_cases_case_e.yaml
   #262 sha256:  31002f765cf74c501d412bf436e856ded8be6d1942b48a32307c882cbb69cdd7
   main@path:    ABSENT
   main@any:     NONE (0 byte matches anywhere on main; 0 text matches for case_e)

2. [A] forest-model-ledger/ledger/toolkit/cases/support_claims_case_e.yaml
   #262 sha256:  6083dfc1f714d60a5d73e2f7d4c9e2148d9ad89726206c7db079ef50446e3335
   main@path:    ABSENT
   main@any:     NONE (0 byte matches anywhere on main; 0 text matches for SCREENED_NO_INDICATORS_FOUND)

3. [A] forest-model-ledger/ledger/toolkit/cases/texts/kimi_organizational_mode_probe_spec_PARKED.md
   #262 sha256:  7374ca15577d31beba425330f56ab15b66504669d0c8f91fc957dc4fbf039ffe
   main@path:    ABSENT
   main@any:     NONE (0 byte or content matches anywhere on main)

4. [A] forest-model-ledger/ledger/toolkit/cases/texts/study_aperture_publication_provenance_README.md
   #262 sha256:  5eb4e94cb44c0c581593fc588dc298aa70f35e1fa00e04b9415702e7f7560739
   main@path:    ABSENT
   main@any:     NONE (0 byte or content matches anywhere on main)

5. [A] forest-model-ledger/runs/run_22.md
   #262 sha256:  de14b20ddf5d027f6efc1b4261a17241125f4901105f3b799f8d57c559d19c95
   main@path:    ABSENT
   main@any:     NONE (main stops at runs/run_21.md; 0 mentions of run_22 anywhere on main)

6. [A] forest-model-ledger/runs/run_22.py
   #262 sha256:  6d1fdda9d6003f4820bafadd47fca5bfe93835c1ee7f638577ce9b5c964ecac5
   main@path:    ABSENT
   main@any:     NONE (main stops at runs/run_21.py)

7. [A] forest-model-ledger/samples/run_22.sample.txt
   #262 sha256:  d067dbd8632f68b8d86c5d0ce5fb5b1dfb926fc965b3d7e7e9c462577b7f304a
   main@path:    ABSENT
   main@any:     NONE (main stops at samples/run_21.sample.txt)

8. [M] forest-model-ledger/CLAIM_TABLE.md
   #262 sha256:  192c10a0677ec541b81c73312dff9d484072ee106f8c9dce0fe14b75d66ea549
   main@path:    11ea02f123bc918603689ede5ae4b3f46ebf5c11bcb82dab92a0b85ca592ae89
   content check: #262 adds row FML_054 (support_match on case e / run_22); main stops at FML_053 (0 hits for FML_054 on main; main moved since 62090345 only by replacing personal name with JinnZ2 in 4a4c6b2d)

9. [M] forest-model-ledger/CLAUDE.md
   #262 sha256:  33f366317f9af8690d9d0097f146461e5bb582719171aa29b08921d39f2dcc75
   main@path:    c3053ce22c4ac1c733d7abb65244df5d6ef8ecb5409880b367019880b367... (c3053ce22c4ac1c733d7abb65244df5d6ef8ecb5409880b36721144a55b1ea84)
   content check: #262 updates support_match status and run list with run_22; absent on main

10. [M] forest-model-ledger/ledger/toolkit/cases/texts/MANIFEST.yaml
    #262 sha256: 28f7f0938e26afe17197ac648e4095edfd1dd1040efca2ba12a7f51ffbfe7b06
    main@path:   0c0f098dcecd49701c4be41f51aeb6077058e0ec17235186869991feaa442ebb
    content check: #262 registers the two case_e exhibit texts and their sha256s; absent on main

11. [M] forest-model-ledger/ledger/toolkit/support_match.yaml
    #262 sha256: ba39cac23c07484d19c349c38f0247c8be0c45e20ecc024a49c83661cd598e93
    main@path:   b85a705662b241fbbbd73f4cafee5bb88fe232c977bcccc99a405a0908a2142d
    content check: #262 adds run_22 and updates what_remains_untested; absent on main
```

Execution and merge-cleanliness check (OBSERVED [R]):
- `python3 forest-model-ledger/runs/run_22.py` at `d27318a4` reproduces `forest-model-ledger/samples/run_22.sample.txt` **byte-for-byte** (`diff -u` exit 0).
- `git merge-tree --write-tree main pr262` succeeds **CLEAN** (0 merge conflicts with `Simulators@origin/main` `65c2f4dc`).

---

## Step 2 — Search of Records for Any Line Keeping `#262` Open

Searched `JinnZ2/dispatch/BUS_LOG.md`, `JinnZ2/dispatch/TODO_2026-12-10.md`, `JinnZ2/audit/OPEN_PR_TRIAGE_2026-12-02.{md,json}`, `#262` PR body/comments, and `Simulators/forest-model-ledger/`:

- **Substantive hold or `"not for merge"` instruction**: `NONE_FOUND`.
- **Lines that mention `#262`** (OBSERVED [C]):
  1. `#262` PR body (line 20): `"Stacked on #258 (base claude/forest-toolkit-build)."` — `#258` merged to `Simulators main` on `2026-11-12` (`62090345`), after which GitHub auto-retargeted `#262` to `main`, leaving `#262` in `DRAFT` state with `0` comments and `0` reviews.
  2. `JinnZ2/audit/OPEN_PR_TRIAGE_2026-12-02.md` line 28 (and `.json` line 214): `"state": "DRAFT", "why": "draft; author has not marked it ready"`.
  3. `JinnZ2/dispatch/TODO_2026-12-10.md` line 453 (`D09`) and line 683: `"Cleanup drafts #260 #261 #262 #320 (STATUS VOID)"`.
  4. (`Simulators/forest-model-ledger/CITATIONS.md` line 34 reads `"used again at lines 245 and 262"` — verified [C] to be line numbers in an audited text, unrelated to PR `#262`.)

---

## Step 3 — Proposed State for `#262`

PROPOSED: **`NEEDS FINISHING` (not covered by `main`; do not close as redundant)**

### Why `#262` is not covered by `main` (DERIVED)
`Simulators@origin/main` stops at `FML_053` and `run_21`. None of `#262`'s 7 added files or 4 modified ledger/toolkit entries (`case e`, `run_22`, `FML_054`, testing `support_match` on a real first-hand non-author-written citation discrepancy) exist anywhere on `main`. `#262` merges cleanly onto `main` (`git merge-tree` CLEAN) and `run_22.py` reproduces `run_22.sample.txt` byte-for-byte.

### Exact finishing items before `#262` can be marked ready and merged (PROPOSED)
1. **Resync with `Simulators@origin/main` (`G1`) + routine provenance trailers (`G5`)**:
   - Merge `origin/main` (`65c2f4dc...`) into `claude/kimi-frontier-sweep-filing-wm2dnp` (`#262` is behind `main` since `2026-11-12` `62090345` and predates `AGENT_ROUTINE.md` G5 commit trailers).
2. **Owner/governance check on personal name inside sha-pinned exhibit text (`G6` vs `MANIFEST.yaml` byte pin)**:
   - Our diff scan found 4 occurrences of the personal name (left out here) inside `forest-model-ledger/ledger/toolkit/cases/texts/kimi_organizational_mode_probe_spec_PARKED.md` (lines 233, 238, 247, 302; the modified lines in `CLAIM_TABLE.md` and `CLAUDE.md` merge cleanly with `main`'s `4a4c6b2d` handle replacement).
   - Because `kimi_organizational_mode_probe_spec_PARKED.md` is pinned by `sha256: 7374ca15577d31be...` in `MANIFEST.yaml` and `run_22.md` as a byte-for-byte copy of Kimi's parked spec from `study-aperture #29`, replacing the owner's name (left out here) with `"JinnZ2"` inside that exhibit file changes its `sha256` (requiring `MANIFEST.yaml` and `run_22.md` to record the handle-redacted sha256 + a one-line provenance note; `run_22.py`'s detector output does NOT change because `support_match` only checks lines 11 and 74 of Kimi's spec against lines 149-172 of `study_aperture_publication_provenance_README.md`). Decide whether to redact those 4 tokens to `JinnZ2` with a dated `MANIFEST.yaml` note (recommended under `4a4c6b2d` / `G6`) or keep the verbatim exhibit hash.
3. **Non-Claude `G11` review + mark ready**:
   - `#262` was authored by Claude (`claude-opus-5-5`), so after the resync commit passes `tools/agent_preflight.py` and `check_ledger.py`, one non-Anthropic family runs a `G11` review (`REVIEW_PASS`), marks `#262` ready for review, and merges.
