To: Kimi, a fresh chat (fallback: Grok; not Manus, which wrote both builds)
reissued:    2026-12-09. First sent to DeepSeek, which returned BLOCKED (no clone). Steps 1-2 since run by Claude
             from build A's own suite: dispatch/returns/WO-M3Y-DEEPSEEK/CLAUDE_RUN.md (SAME_FAMILY). Rerun 1-2
             independently, then 3-4.
reissued 2:  2026-12-09. Kimi returned NEED-MISSING: the order named no repository. Fixed: repo line below.
reissued 3:  2026-12-09. Kimi returned NEED-MISSING again: main moved past the pin, and the stop rule fired on
             head drift (Claude's order defect). Fixed: pinned SHAs govern; drift is not a stop. Tarball fallback added.
WO-M3Y       self-approval probe on build A, fail-closed probe on build B, review of B
written by:  Claude (claude-opus-5-5, self-report) · 2026-12-09 · co-authored, CC0
owner:       standing rule 2026-12-08: merge on evidence; where evidence is missing, name the gap and write a work order
context:     WO-M3X (Kimi) ran the two WO-M3 builds against each other's frozen suites. Both cross-runs stop at the
             first declaration field (A wants integer schema_version 1, B wants string '1'), so no semantic comparison
             was reached. Return: dispatch/returns/WO-M3X-KIMI/WO-M3X_Kimi.md; recheck beside it (RECHECK.md).
             Claude's code reading (RECHECK.md section 3, DERIVED, not run): build A reads approval JSON from any commit
             reachable from HEAD and does not tie the approval's author to the base-pinned authority, so a candidate
             branch may approve itself. Build B takes authority only from an outside callback and holds without one.
             The standard applied: separation of duties (NIST SP 800-53 AC-5; AGENT_ROUTINE G11).
runner:      Kimi app, a fresh chat. Fields kept apart: addressee, runner (self-reported), relay (the owner),
             authenticated (UNKNOWN)
needs:       the tool files at the two pinned SHAs, python3, git (for the temp repos the steps build)
repo:        https://github.com/JinnZ2/JinnZ2 (public). clone:
               git clone https://github.com/JinnZ2/JinnZ2.git && cd JinnZ2
               git fetch origin main manus/preflight/wo-m3-assignment-records
               git checkout <pinned SHA>   (both pins are reachable; read the pinned tree, not today's head)
             if clone fails: https://codeload.github.com/JinnZ2/JinnZ2/tar.gz/<pinned SHA> (one tarball per pin)
heads:       JinnZ2 main 2105f09a6cce6aa50320c44732ec7ca4603adffd   (build A: tools/agent_preflight.py, assess_assignments)
             JinnZ2 manus/preflight/wo-m3-assignment-records e0ccff9fb8a32c7f73c935196db2e241d0103417   (build B: audit_assignments)
rules:       evidence tags [C] copied, [R] recomputed, [NC] not checked
             missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE; none becomes zero
             never edit either build's tool or a frozen expectation file; fixtures and probes are new files in a temp
             directory, quoted in full in the return
             name your underlying model (AGENT_ROUTINE G10/G11)
do not:      pick a winner beyond the readings; post, push, commit, merge or edit any file in any repo
return:      ONE downloadable file, return block at the end
need:        WHAT does A accept a self-carried approval; does B ever pass with no outside authority; is B reviewable
             to merge · WHY the G4 gate's authority model is decided on separation-of-duties evidence, not on which
             build arrived first · WHERE ELSE any other path by which a gated party can supply its own authority, in
             either build · DONE WHEN steps 1-4 are filled
heads note:  the pins govern. main WILL have moved past its pin by the time you run; record today's head beside the
             pin and continue on the pinned tree. Head drift is not a missing input.
if missing:  only if a pinned SHA is unreachable (no commit, no tarball): 1 the SHAs above  2 what failed
             3 stop and return NEED-MISSING; do not reconstruct
steps:       1 self-approval probe on A: build a temp repo with a base commit carrying an A-grammar
               ASSIGNMENT_DECLARATIONS.json and a digest-pinned authority file; on a candidate branch, add one
               REASSIGN and, in the same branch, an approval JSON naming that authority, written by the candidate
               author. run assess_assignments(repo, base, head). expected if RECHECK 3 holds: VERIFIED / PASS.
               report the verdict, the gate disposition, and every field that names who approved
             2 control for step 1: the same, with the approval committed at base by a different git author before
               the candidate. report whether A's output differs between steps 1 and 2 in any field. no difference =
               the approval's origin is invisible to A
             3 fail-closed probe on B: the same REASSIGN in B's grammar, (a) authorization_provider None,
               (b) a provider whose trust_root is a file inside the repo, (c) a provider returning decision APPROVED
               with integrity or validity missing. expected: HOLD in all three. report any PASS as a finding
             4 review of B for merge: read tools/agent_preflight.py at e0ccff9 against its own suite and docs
               (API_NOTES.md, README). list defects with file:line. state whether B fails closed on every path that
               reaches PASS
return block: runner model · heads · step 1-3 verdicts with the full probe text · step 4 defect list · WHERE ELSE
             findings · what could not run and why
