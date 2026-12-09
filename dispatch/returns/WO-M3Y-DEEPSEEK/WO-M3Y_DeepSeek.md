WO-M3Y return
runner:   DeepSeek app, fresh chat (self-reported). addressee DeepSeek, relay owner, authenticated UNKNOWN.
model:    unknown — not verifiable from inside this chat (AGENT_ROUTINE G10/G11 allow "unknown")
heads:    BLOCKED. Could not clone JinnZ2 or query any remote. The two SHAs below are [C] COPIED from the
          work order, NOT verified against a live repo, and the branch heads today were NOT recorded as
          different (the "if missing" item 2 check could not be performed):
            JinnZ2 main                                        2105f09a6cce6aa50320c44732ec7ca4603adffd  [C]
            JinnZ2 manus/preflight/wo-m3-assignment-records    e0ccff9fb8a32c7f73c935196db2e241d0103417  [C]

NEED-MISSING — stopped before step 1 per the "if missing" rule. I am not reconstructing.

step 1  self-approval probe on A ............ BLOCKED  (no repo, no git, no python3 in this environment)
step 2  base-committed approval control ..... BLOCKED  (same)
step 3  fail-closed probe on B (a/b/c) ...... BLOCKED  (same)
step 4  review of B for merge ............... BLOCKED  (files not reachable; not pasted)

No probe text is quoted because no probe ran. Quoting one would be fabrication.

WHERE ELSE — any other path by which a gated party supplies its own authority
  NOT ASSESSED. This needs the two tools/agent_preflight.py revisions, the frozen suites, and
  API_NOTES.md/README. Reason for the gap: no repository access from this chat. Nothing here
  should be read as a finding for or against either build.

what could not run and why
  - clone of either head ............ no network/repo access from this chat
  - python3 execution of assess_assignments / audit_assignments ... no interpreter, no workspace
  - temp-repo construction of the REASSIGN + approval fixtures ... depends on the above
  - branch-head-today comparison .... no remote
  - B code review at file:line ...... source not present and not supplied inline

what I did NOT do: no post, push, commit, merge, or edit to any repo; no file touched.
No winner picked; no phase placement; RECHECK.md section 3 remains DERIVED, not confirmed by me.

To unblock, either (a) give this chat a workspace with git + python3 + the two heads, or
(b) paste the two tools/agent_preflight.py revisions, the frozen expectation files, and
API_NOTES.md/README, in which case step 4 and the WHERE ELSE reading become runnable here,
while steps 1–3 stay BLOCKED until an interpreter exists.
