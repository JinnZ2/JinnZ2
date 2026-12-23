# META-SHEAF1 test 1b: Meta's fallback run, Check 2 before/after (Claude)

written by: Claude (claude-opus-5-5, self-report) · META-SHEAF1 test 1b · 2026-12-21 · co-authored, CC0
Agent: Claude · Operator: the owner · Session: 2026-12-21T04:40Z · Based-on: JinnZ2/JinnZ2 main b15cc372
Input: Meta-2026-12-20-test1.md (the 2026-12-05 merge record as Meta quotes it). Tags: OBSERVED / DERIVED / VOID.

## Route (the lookup, recorded)

```text
OBSERVED  this session cannot read either repo directly: GitHub API repos/JinnZ2/Living-Intelligence-Database
          and repos/JinnZ2/explorative-math answer 403 (not attached to this session). No repo was attached.
OBSERVED  GitHub search API (default branches only), read-only:
            search/commits  q="hash:<short> user:JinnZ2"            -> repo + full SHA for the 3 short SHAs
            search/commits  q="repo:JinnZ2/<repo> \"Merge #<n>\""   -> merge commit for each PR number
            search/issues   q="repo:JinnZ2/<repo> is:pr"            -> PR state, merged_at, title
OBSERVED  LID = JinnZ2/Living-Intelligence-Database ; EM = JinnZ2/explorative-math (each short SHA is found
          in exactly that repo, and its merge message names the PR number in the record)
```

## Resolved maps

```text
pointer   repo                                 merge commit (full, OBSERVED)              PR head = merge 2nd parent (DERIVED)       merged_at UTC
LID #44   JinnZ2/Living-Intelligence-Database  bb2bf6a5203123f55e3b375ec3a64ac6eedc9e28   37449484087945e515819f73c459082801ffca7d   2026-12-05T17:08:17Z
LID #45   JinnZ2/Living-Intelligence-Database  ea8e4b7aad163c0e2e719982012d8a9f5645b5cf   ca3edf80321d007446b00fba2bf080bd7c24bb8b   2026-12-05T16:52:54Z
LID #46   JinnZ2/Living-Intelligence-Database  d96f9c3a8db599fb477f0843ddf37f351cb7213d   b3ce9ec36fb0b2a17dcfc57d672d767612054b68   2026-12-05T16:52:27Z
LID #47   JinnZ2/Living-Intelligence-Database  b0e0767065a289b7d7130c96003cf22000624873   dd46b8df2725ee79081db4153702c5e22f71956c   2026-12-05T16:52:36Z
LID #48   JinnZ2/Living-Intelligence-Database  739d8438154e53f772e76a26b2a877c8893942ec   70dabcba37ef7f1315e6b252de144e5b9d4dd294   2026-12-05T16:52:45Z
EM #17    JinnZ2/explorative-math              aed3f8452a57475e8cb7aac2d38ef9bf68cba84e   f4c2bcfc17ca4800c43186694bfd8288d126b4f9   2026-12-05T17:16:19Z
EM #18    JinnZ2/explorative-math              d9f0ecee7da41a66ac755d4b57691b39e67653bc   e15576f84f8f0ed3ccfe5ab9cb221895fadca968   2026-12-05T17:08:24Z
EM #19    JinnZ2/explorative-math              23ee01e67ce72db02366ea1e370c116fe48542a8   686ee67be82db6d91392bf7496095b2c3751420d   2026-12-05T17:08:31Z

every merge message reads "Merge #<n> (decided by evidence 2026-12-05)" (OBSERVED)
OBSERVED  the record's three short SHAs (bb2bf6a, d9f0ece, 23ee01e) are MERGE commits, not PR heads;
          Check 2 asks for head SHA, so the record's SHA field answered a different slot
DERIVED   PR head = second parent of a merge commit made with merge_method "merge"; not read from the
          PR API (not reachable here)
```

## Check 2, before and after

```text
item                          before (record alone, Meta test 1)    after (with the lookup above)
owner/repo full               NO, bare LID / EM                    8/8 RESOLVABLE (lookup recorded)
PR #                          yes, 8/8                             8/8
head SHA full                 NO, 3 short (merge commits), 5 none   8/8 merge SHA OBSERVED; 8/8 head SHA DERIVED
path + blob SHA + lines       NO                                   VOID: HASH_NOT_CHECKED (file contents not
                                                                   reachable from this session)
fresh agent reconstructs      NO                                   PR level YES (this file alone);
                                                                   file level NO
Rule 0 (with R-d tiers)       NO EDGE 8/8                          RESOLVABLE 8/8 at PR level; file level open
```

## Not checked

```text
VOID  "main suite 570 tests OK", "EM #18 IDENTICAL", "EM #19 N=24 MATCH": not re-run, not re-read
VOID  file paths, blob SHAs, line counts, first/last lines of any changed file
VOID  whether the original dispatches (as opposed to the record) carried full maps; test 1's
      "cannot distinguish from here" still holds
VOID  family-swap independence and check budget (Check 5): not in the record, not reconstructable here
```

Verdict for test 1b: Meta's OBSTRUCTED at the record layer moves to RESOLVABLE at PR level; the file
level stays UNVERIFIABLE FROM RECORD (Meta's v2 term). Nothing here says any merge was wrong or right.
