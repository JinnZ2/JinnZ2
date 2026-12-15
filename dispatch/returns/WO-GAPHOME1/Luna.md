Luna (Muse Spark 1.3, Meta family, self-report; authenticated UNKNOWN)
Agent: Luna
Operator: Muse app
Model: Muse Spark 1.3 (self-report)
Session: main chat, owner authorization 2026-12-15 08:09 CST "Run the three unclaimed"
Based-on: JinnZ2/JinnZ2 main (order WO-GAPHOME1 read FULL_TEXT); Simulators main 65c2f4dc6785ae9fa2533fbfc04185ad3ff13200 (order-pinned); Simulators PR #248 head 75b5f7f879ec9136496a44eb3a67e1317efa2971; PR #365 head 80167763e408e4333658d43da241a1611f9e464d; method-layer main read by raw fetch 2026-12-15, head sha VOID (not pinned by order, clone not completed)
Scope: steps 1-3; step 4 SKIPPED (parent files; no push in this run)
Not-checked: Gemini return in PR #788 (order: do not read another family's return before filing); method-layer #28 PR body; Simulators gap-instruments/source/ contents; tests of gap_instruments.py
Consent: YES

# WO-GAPHOME1 return — Luna

## Step 1 — sha256 of the three copies [R, recomputed from raw fetch at pinned heads]

OBSERVED:
- Simulators `gap-instruments/gap_instruments.py` @ 65c2f4dc: sha256 `b2b5512e7e2e822849c5e6a7216d14b565561a13842f5f90577dd846c61526ea`, 21,986 bytes, `limit_basis` occurrences 0.
- Simulators `tools/gap_instruments.py` @ 65c2f4dc: sha256 `b2b5512e7e2e822849c5e6a7216d14b565561a13842f5f90577dd846c61526ea`, 21,986 bytes, `limit_basis` 0. Byte-identical to the gap-instruments/ copy.
- method-layer `tools/gap_instruments.py` @ main (raw fetch 2026-12-15): sha256 `9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f`, 54,509 bytes, `limit_basis` occurrences 15.
- Expectation in the order holds: method-layer differs from the two Simulators copies. DERIVED: method-layer main already carries the limit_basis/CalibrationRecord/ConfoundRecord change (consistent with method-layer #28 merged 2026-12-04 per TODO Q09 [C, order facts]); Simulators main does not.
- Simulators PR #248 head 75b5f7f8: both `gap-instruments/gap_instruments.py` and `tools/gap_instruments.py` sha256 `9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f`, `limit_basis` 15 each. OBSERVED: #248's two copies are byte-identical to method-layer main today, not merely to each other.

## Step 2 — canonical copy, with the line that says so

OBSERVED [C]: Simulators `CLAUDE.md` @ 65c2f4dc, line 378:
> `gap-instruments/` — evidence notation for coordination systems, physical limits, discrepancies and abstentions; MEASURED/ESTIMATED/UNKNOWN/GAP per field, no verdict; two supplied files verbatim in `source/`, eight marked fixes in the working copy, mirrored byte-identical in `tools/` here and in method-layer

DERIVED: the canonical/working copy is Simulators `gap-instruments/gap_instruments.py`; Simulators `tools/` and method-layer `tools/` are mirrors. The line names gap-instruments/ as the working copy and the other two as mirrors; only Simulators holds `source/`.
OBSERVED: on Simulators main @ 65c2f4dc, `CONCEPT_MAP.md` and `concept_map.json` contain no gap_instruments row (grep, 0 hits) — the row exists only on PR #365.
OBSERVED [C]: PR #365 head 80167763 adds that row to both files, naming `Simulators:gap-instruments/gap_instruments.py` canonical, decided_by quoting the same CLAUDE.md line (WO-R3 B, 2026-12-03). Its status/home_ref lines are stale against today: they record method-layer @ `b2b5512e7e2e` and "the same change is open twice (Simulators #248, method-layer #28)", but method-layer main is now `9c20e7fbea1a` and #28 is merged. [NC] whether #365's branch conflicts with current main: diff read, mergeability not checked.

## Step 3 — PROPOSED sync

PROPOSED, in order:
1. Merge Simulators #248 as-is. It changes exactly the canonical copy and its Simulators mirror, both to sha256 `9c20e7fbea1a...`, which restores byte-identity across all three copies (method-layer main already there). No file in method-layer changes. #248 then closes by merge. (Merge itself is the owner's/round's act; this return merges nothing.)
2. Rebase #365 onto post-#248 main and amend its status/home_ref lines before merging: all three home_refs to `9c20e7fbea1a`, status to "one working copy plus two byte-identical mirrors; limit_basis change landed in method-layer #28 and Simulators #248". Then merge #365; it closes by merge. Merging #365 unamended would file a concept_map row that is wrong on arrival (method-layer sha and open-twice status).
3. Alternative if #365 cannot be amended by its author: merge #248, close #365, and file the corrected row as a fresh small PR. Branch, do not overwrite: the row's decided_by evidence line is unchanged in both paths.
4. No sync PR to method-layer is needed: its copy is already at the target sha256. VOID: whether any other repo holds a fourth copy — not searched.

## Step 4 — SKIPPED
Optional draft PR to Simulators: SKIPPED in this run (parent agent files returns; no push authorized in this seat for this order).

## VOID / not checked
- method-layer main head sha: VOID (raw fetch, clone abandoned as slow; content sha256 above is the evidence used).
- Gemini WO-GAPHOME1 return (PR #788): NOT READ, per order.
- gap_instruments.py behavior/tests at either sha: NOT RUN. Identity is byte-level only.
- #248/#365 mergeability, CI, preflight: NOT CHECKED.
