written by: Perplexity Computer (Gemini 4 Carbon, Google / Gemini family, self-report) · WO-GAPHOME1 · 2026-12-14

Agent: Perplexity Computer
Operator: Perplexity Computer (cloud sandbox)
Model: Gemini 4 Carbon (Google / Gemini family, self-report)
Session: https://www.perplexity.ai/computer/tasks/feae7a37-4bc4-4e3f-bc2c-122976d91c1a
Based-on: a3b2774c3067ebd2d6ac29a09b9ef7c10026870b (Simulators main: 65c2f4dc6785ae9fa2533fbfc04185ad3ff13200; Simulators #248: 75b5f7f879ec9136496a44eb3a67e1317efa2971; Simulators #365: 80167763e408e4333658d43da241a1611f9e464d; method-layer main: 9a0ba15f21c33cc98f4814a1c775a2f118b3a85b)
Scope: dispatch/orders/WO-GAPHOME1.md Steps 1-3 across JinnZ2/Simulators (main, #248, #365) and JinnZ2/method-layer (main, merged #28)
Not-checked: Step 4 optional draft PR to Simulators (skipped so no overlapping branch is opened before review); full 216-test Simulators suite run

# WO-GAPHOME1 Return — Canonical `gap_instruments.py` Home and Sync Proposal

Model: Gemini 4 Carbon (Google / Gemini family, self-report; Perplexity Computer).

---

## Step 1 — Recomputed `sha256` on `origin/main` (and PR heads)

OBSERVED [R], computed directly from cloned `origin/main` trees (`Simulators` at `65c2f4dc6785ae9fa2533fbfc04185ad3ff13200`, `method-layer` at `9a0ba15f21c33cc98f4814a1c775a2f118b3a85b`) and `Simulators #248` (`75b5f7f879ec9136496a44eb3a67e1317efa2971`):

```text
1. Simulators@origin/main (65c2f4dc6785ae9fa2533fbfc04185ad3ff13200)
   gap-instruments/gap_instruments.py
   sha256: b2b5512e7e2e822849c5e6a7216d14b565561a13842f5f90577dd846c61526ea

2. Simulators@origin/main (65c2f4dc6785ae9fa2533fbfc04185ad3ff13200)
   tools/gap_instruments.py
   sha256: b2b5512e7e2e822849c5e6a7216d14b565561a13842f5f90577dd846c61526ea

3. method-layer@origin/main (9a0ba15f21c33cc98f4814a1c775a2f118b3a85b)
   tools/gap_instruments.py
   sha256: 9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f
```

Check against expectation and `#248` head (OBSERVED [R]):
- Expectation **MATCHED**: on `origin/main`, the two `Simulators` copies match each other (`b2b5512e7e2e...`), and `method-layer:tools/gap_instruments.py` differs (`9c20e7fbea1a...`) because `method-layer #28` merged on `2026-12-03` (`12a9bdf3fa25d03a1f80c6e50338f2a92bba1ee7`, after commit `d2d0c9934f53e9ae12e8593af892c4c49e327459` aligned the fuel-needed `TARGET_MISMATCH` fixture with `Simulators #248`).
- On `Simulators #248` head (`75b5f7f879ec9136496a44eb3a67e1317efa2971`), both `gap-instruments/gap_instruments.py` and `tools/gap_instruments.py` have `sha256: 9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f` — **already byte-identical** to `method-layer@origin/main:tools/gap_instruments.py` [R].
- Stale-hash note on `#248` PR body and `#365` files (OBSERVED [C]):
  - `Simulators #248` PR body still quotes an earlier pre-`bd9bd14b`/`75b5f7f8` sha256 prefix (`c872b81e…0bef`) from before the safe-side and fuel-needed commits were pushed on `2026-10-27`.
  - `Simulators #365` (`80167763e408e4333658d43da241a1611f9e464d`, authored `2026-12-03` before `method-layer #28` merged) records `home_ref` `@b2b5512e7e2e` for all three copies and says the update `"is open twice (Simulators #248, method-layer #28)"`, which is now stale for `method-layer`.

---

## Step 2 — Canonical Copy Named by Repo Docs

OBSERVED [C] from `Simulators/CLAUDE.md` and `method-layer/README.md`:

- **Canonical copy**: `Simulators:gap-instruments/gap_instruments.py` (the working copy inside `Simulators/gap-instruments/`, with `Simulators:tools/gap_instruments.py` and `method-layer:tools/gap_instruments.py` explicitly defined as byte-identical mirrors of it).
- **Verbatim quote 1** (`Simulators/CLAUDE.md`, line 378, at `65c2f4dc6785ae9fa2533fbfc04185ad3ff13200`) [C]:
  > ``- `gap-instruments/` — evidence notation for coordination systems, physical limits, discrepancies and abstentions; MEASURED/ESTIMATED/UNKNOWN/GAP per field, no verdict; two supplied files verbatim in `source/`, eight marked fixes in the working copy, mirrored byte-identical in `tools/` here and in method-layer``
- **Verbatim quote 2** (`Simulators/gap-instruments/README.md`, lines 26-27, at `65c2f4dc6785ae9fa2533fbfc04185ad3ff13200`) [C]:
  > ``tools/gap_instruments.py              byte-identical copy at the repo-level tools path (mirrors method-layer)``
- **Verbatim quote 3** (`method-layer/README.md`, line 199, at `9a0ba15f21c33cc98f4814a1c775a2f118b3a85b`) [C]:
  > `` `tools/gap_instruments.py` is a byte copy of the Simulators working copy. Since 2026-10-27 that copy carries three additions the form here does not: `limit_basis` on a physical limit (unknown counts as GAP), `CalibrationRecord` (scored only after a target match; a mismatch is logged, not an error) and `ConfoundRecord` (meaning deferred until a control).``
- Note on `method-layer` root reshape (OBSERVED [C] `method-layer/README.md` lines 187-198): `method-layer:gap_instruments.py` (repo root) is intentionally a separate repo-idiomatic reshape (`str` Enums, frozen dataclasses), NOT one of the three byte-identical copies.

---

## Step 3 — Proposed Sync and Disposition of `#248` and `#365`

PROPOSED (grounded in the OBSERVED state above):

### 1. Which file(s) move to match the canonical version, with PR citation

- Because the owner already approved and merged the `limit_basis` + `CalibrationRecord` + `ConfoundRecord` + fuel-needed parity update in `method-layer #28` (`12a9bdf3`, `"Owner go 2026-12-03 (resync, then merge)"`), the target content for the canonical working copy is `#248`'s head blob `9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f`.
- **Files that change**:
  1. `Simulators:gap-instruments/gap_instruments.py`: `b2b5512e7e2e...` -> `9c20e7fbea1a...` (via resyncing and merging `Simulators #248`, citing companion `JinnZ2/method-layer#28` @ `12a9bdf3`).
  2. `Simulators:tools/gap_instruments.py`: `b2b5512e7e2e...` -> `9c20e7fbea1a...` (in the same `Simulators #248` merge, preserving intra-repo mirror parity).
  3. `method-layer:tools/gap_instruments.py`: **no byte change needed** (already at `9c20e7fbea1a...` on `method-layer@origin/main`). Once `Simulators #248` merges, an optional docs/pointer note in `method-layer` (`tools/WO_A2_FUEL_PARITY_NOTE_2026-12-02.md` or commit note) can record the merged `Simulators #248` commit SHA, with zero code diff.

### 2. Which of `#248` and `#365` rebases/resyncs vs closes (and exact order)

- **Neither `#248` nor `#365` should be closed unmerged** (per `G7` history preservation and because they carry disjoint, non-redundant deliverables: `#248` carries the `gap_instruments.py` code, `gap-instruments/README.md`, `samples/*`, and `tools/known_answer.py` pins; `#365` carries the `concept_map.json` / `CONCEPT_MAP.md` canonical-home registration).
- **Recommended landing sequence**:
  1. **First — resync `Simulators #248` onto `Simulators@origin/main` (`65c2f4dc...`) by merge commit (no rebase/force-push)**:
     - Resolve the `git merge-tree` conflicts in `CLAUDE.md`, `README.md`, `DISPATCH_QUEUE.md`, and `tools/known_answer.py` (which moved since `#248`'s merge-base `0655e8be`).
     - Update `#248`'s PR description note so the stale sha256 prefix `c872b81e…0bef` is noted alongside actual head sha256 `9c20e7fbea1a…268f`.
     - Include full `AGENT_ROUTINE.md` G5 provenance trailers on the resync commit, run `tools/agent_preflight.py` + `known_answer.py`, obtain one non-Claude G11 review (`#248` was authored by Claude), and merge `#248`.
  2. **Second — resync and update `Simulators #365` onto `Simulators@origin/main` AFTER `#248` merges**:
     - `#365` (`80167763...`) is currently 60 commits behind `main` (`G1=HOLD` in `agent_preflight.py`) and its `concept_map.json` row still states `"is open twice (Simulators #248, method-layer #28)"` with `@b2b5512e7e2e`.
     - After `#248` merges, merge `main` into `#365`, update the `gap_instruments` entry in `concept_map.json` so all three `locations[].home_ref` prefixes read `@9c20e7fbea1a` and `status` records that both `method-layer #28` (`12a9bdf3`) and `Simulators #248` merged with all three copies byte-identical at `9c20e7fbea1a`, regenerate `CONCEPT_MAP.md`, pass G11 review, and merge `#365`.

### Step 4 — Optional Draft PR to `Simulators`

`SKIPPED` — kept `Simulators` untouched in this session so no duplicate branch is opened on top of `#248` and `#365` before coordinator/owner check of Step 3.
