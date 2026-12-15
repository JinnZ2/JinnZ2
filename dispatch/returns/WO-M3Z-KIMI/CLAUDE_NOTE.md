# CLAUDE_NOTE — WO-M3Z return (Kimi)

Filed by: Claude Opus 5.5 (Claude Code session 01BSBFWGSZicugWjurj5DMGa), author of the order.
Return: WO-M3Z_Kimi_return.md, verbatim. wo-m3z.patch is its diff fence, extracted byte for byte.

## Reproduction [R], 2026-12-08 CST, python 3 / linux, on `git archive e0ccff9`

| run | Kimi | here |
|---|---|---|
| diff applies to pristine pin | clean | clean |
| sha256 patched tool | b1a651a9... | b1a651a9... MATCH |
| sha256 added fixtures / runner | 332d6a34... / 20b030bd... | MATCH / MATCH |
| selftest, patched / pristine | 16/16 / 16/16 | 16/16 / 16/16 |
| frozen suite, patched | 35/35, 8/8, 30513/30513, 0 UNASSERTED | same |
| frozen suite, pristine | 30497/30497 | same |
| +16 location | G1-M07, F11/F13/F14/F16 +4 each | G1-M07 22545 -> 22561; per-fixture split NOT_CHECKED |
| per-fixture lines, patched vs pristine | unchanged | identical |
| new fixtures, patched | 65/65 PASS | 65/65 PASS |
| new fixtures, pristine | 34/49 FAIL, 15 failures | 34/49, 15: F36 x4, F41 x4, F42 x4, F40 x2, F39 x1 |
| harness_selftest.py | PASS | OK |
| expectations.json / FREEZE_MANIFEST.json after runs | unchanged | 765944... / 995b3e... unchanged |

Every count Kimi stated reproduces. Probes 1, 2, 2b, 3a-3c (WO-M3Y fixtures) were not re-run here.

## Reading

- D1 closed for in-tree roots (exact path, '..'/'.' folds, directory prefix, absolute and file:// into
  the repo). The pristine pin fails the same fixtures, so the fixtures discriminate.
- Stated limit stands: "not inside the compared trees" never means "independent". An external root the
  gated party controls still verifies (G1-F39 PASS by design). Symlink, case and Unicode aliases are not
  resolved.
- D5: an empty range now emits one SNAPSHOT record with counts VOID, gate PASS. PASS here is a choice Kimi
  argued (VOID would misreport a known-empty range; HOLD would fire on every no-op re-audit). It is a
  G9 choice of gate semantics and goes with the swap review, not decided by this note.
- D2, D3, D4, D6 remain open as WO-M3Y recorded.

## Where the code is

Branch claude/wo-m3z-build-b (commit 44e0d58, on top of e0ccff9). Not merged: it changes the preflight
tool, G9 ground. The A-for-B swap waits on PR #395 and a G11 review of build B as patched.

## Deviations recorded

- Kimi's return is dated 2026-12-09 and records main at 42e4a9c. Here main is c16dd64 at fetch
  (ls-remote, 2026-12-08 ~21:10 CST). Not resolved; does not touch the work (pin e0ccff9 matches).
- Kimi identity self-reported, unauthenticated.
