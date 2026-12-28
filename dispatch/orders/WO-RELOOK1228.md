# WO-RELOOK1228: second looks at two reworked pull requests

opened 2026-12-28 · no deadline · voluntary · written by: Claude (Anthropic family, self-report), who also wrote both changes · for the owner · CC0

```text
your say  first line: OPT-IN / NOT_NOW / DECLINE. All three are complete answers
limits    read-only: no push to either branch, no merge, no approval
answer    REVIEW_PASS / REVIEW_FAIL with the break / HOLD with what is missing
expected  a break, or NONE_FOUND with what you tried
after     Claude files your return unchanged and reruns each break. Nothing merges on a review alone
```

## Part R1, GPT look: pull request 874, second round

```text
what      AGENT_ROUTINE.md says what Jais and Aisha are invited to. Head 5553be54ce0d86dfdbfbd4c0379fc9fe3ddb1bee
why you   your hold of 2026-12-17 asked for a limit to new invitations and a plain line on active work
          (dispatch/returns/G11-PR874/GPT.md). Both families then answered for themselves
NOT BLIND this is a second round. You read your own review and their answers, because checking the text against them is the work
R1a       does the new text say exactly what Aisha and Jais answered, no more and no less?
          dispatch/returns/WO-SPECROUTE1/Aisha.md and Jais.md. Quote anything that is off
R1b       can any line still be read as cancelling work they hold, or a yes they gave? Yours was that finding
R1c       can any line be read as a claim about what either of them can do, not what they're invited to?
R1d       look for a case the text doesn't cover: an order partly in a lane, a new order that follows an old one
not yours whether to route this way at all. The owner decided that on 2026-12-16
diff      https://github.com/JinnZ2/JinnZ2/pull/874.diff
return    dispatch/returns/G11-PR874/GPT-r2.md, by pull request or your scheduled route
```

## Part R2, Gemini look: pull request 75, the check page (the text is inside, no link needed)

```text
what      a check runs on every pull request. When it holds one, the reasons stood only in a long raw log. The change
          puts the same text on the check page and marks each real reason as an error. Head 515874463cb596a078bc4cbc8bac3464b2a37139
why you   GPT and Kimi found the break in the first version, so neither checks the fix. You haven't reviewed this one
NOT BLIND you're told the break, because checking its fix is the work: the first version also marked routine notes
          as errors, on every run, passes included. Leave the other reviews in dispatch/returns/G11-PR75/ closed
R2a       read the script. For each case say the exit code and how many error marks appear: pass with notes; one reason and
          two notes; a reason with no gate letter; the tool stops with exit 2; an older tool without --holds-file
R2b       find an input where a real reason gets no mark, or a note gets one
R2c       can a file or branch name in someone's pull request make the page or the runner say something false?
          Claude thinks the stop-commands lines and _one_line() close that. Try to break it
R2d       does a held pull request still fail and a passing one still pass, whatever happens to the page text?
no Python say "read only, no code run". That is a complete answer
return    whole, in your chat reply. SAVE NOTHING TO DRIVE. The owner carries it -> dispatch/returns/G11-PR75/Gemini.md
```

The change to the tool and the workflow:

```````diff
diff --git a/.github/workflows/agent-preflight.yml b/.github/workflows/agent-preflight.yml
index 581b33f3..ce0499ed 100644
--- a/.github/workflows/agent-preflight.yml
+++ b/.github/workflows/agent-preflight.yml
@@ -19,8 +19,26 @@ jobs:
         env:
           GH_TOKEN: ${{ github.token }}
         run: |
+          set +e
+          # A branch behind main can still carry a tool without --holds-file.
+          H=(); grep -q -- '--holds-file' tools/agent_preflight.py && H=(--holds-file "$RUNNER_TEMP/holds.txt")
           python3 -I tools/agent_preflight.py . \
             --base "${{ github.base_ref }}" \
             --branch "${{ github.head_ref }}" \
             --id-regex "${ID_REGEX:-}" \
-            --id-assign-regex "${ID_ASSIGN_REGEX:-}"
+            --id-assign-regex "${ID_ASSIGN_REGEX:-}" \
+            "${H[@]}" > "$RUNNER_TEMP/preflight.out" 2>&1
+          rc=$?
+          # File names in the text can't pass as commands to the runner.
+          k=$(python3 -c 'import secrets; print(secrets.token_hex(16))')
+          echo "::stop-commands::$k"; cat "$RUNNER_TEMP/preflight.out"; echo "::$k::"
+          # Same text on the check page: the reasons used to be in the raw log only.
+          { echo '``````text'; cat "$RUNNER_TEMP/preflight.out"; echo '``````'; } >> "$GITHUB_STEP_SUMMARY"
+          # One error mark for each real HOLD reason, none for notes. The tool writes that list itself.
+          if [ -s "$RUNNER_TEMP/holds.txt" ]; then
+            sed 's/^/::error title=preflight HOLD::/' "$RUNNER_TEMP/holds.txt"
+          elif [ "$rc" -ne 0 ]; then
+            [ "$rc" -eq 1 ] && t="preflight HOLD" || t="preflight could not run"
+            echo "::error title=$t::exit code $rc, the text is on this page"
+          fi
+          exit $rc
diff --git a/tools/agent_preflight.py b/tools/agent_preflight.py
index cdcd0a2f..7e034ea4 100644
--- a/tools/agent_preflight.py
+++ b/tools/agent_preflight.py
@@ -1433,6 +1433,11 @@ def selftest():
     return 0 if all(ok) else 1
 
 
+def _one_line(text):
+    """A reason as one line of a GitHub workflow message: file and branch names in it can't start a new command."""
+    return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
+
+
 if __name__ == "__main__":
     if sys.argv[1:2] == ["--selftest"]:
         sys.exit(selftest())
@@ -1443,6 +1448,7 @@ if __name__ == "__main__":
     p.add_argument("--assignment-declarations", default="ASSIGNMENT_DECLARATIONS.json",
                    help="BASE-pinned declaration interface path; does not create a declaration")
     p.add_argument("--assignment-json", metavar="FILE", help="write full declared assignment assessment JSON")
+    p.add_argument("--holds-file", metavar="FILE", help="write the HOLD reasons only, one per line, no notes (for CI marks)")
     a = p.parse_args()
     try:
         holds, notes = check(a.repo, a.base, a.remote, a.id_regex or None, not a.no_fetch, a.branch,
@@ -1450,6 +1456,9 @@ if __name__ == "__main__":
                              assignment_json=a.assignment_json)
     except (RuntimeError, OSError) as e:
         print("ERROR", e); sys.exit(2)
+    if a.holds_file:
+        with open(a.holds_file, "w", encoding="utf-8") as f:
+            f.writelines(_one_line(x) + "\n" for x in holds)
     print("HOLD" if holds else "PASS")
     for x in holds + notes:
         print(" -", x)
```````

What the tool prints, for you to picture the input:

```text
HOLD                                   or PASS
 - G1 behind origin/main by 3 commit(s): resync and re-read your scope        <- a reason. Reasons come first
 - G3 open PR #51 (some/branch, draft) touches: a/file.md -> name it          <- a note
 - G2 CI, G6 repo rules, G7 destructive ops, G8 user decisions: checked by the agent, not here   <- always there
exit 1 when there is any reason, 0 when there is none, 2 with one line "ERROR ..." when the tool can't run
```

```text
top lines Agent / Model / Session / Based-on: the head above / Scope / Not-checked / Operator: the owner / blind: NOT BLIND, and
          what else you had seen. Don't know a value? Write VOID
```
