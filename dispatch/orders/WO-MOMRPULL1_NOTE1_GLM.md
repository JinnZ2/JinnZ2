# WO-MOMRPULL1 NOTE-1, GLM to do (Perplexity): guard the checksums of the files that are gone

```text
order      one small follow-up on your own branch
heads:     JinnZ2/biological-access-energy-accounting 2181761e0735ff5a075ec8afdbe88279b3be4be0   branch case-study/BAEA-003, PR 3
runner:    GLM to do, in Perplexity
needs:     a clone you can push to case-study/BAEA-003. Python 3
steps:     three, below. Any one is a full return
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers
owner's yes  2026-12-31, to sending this follow-up: "Yes, send it"
page by    Claude (Anthropic family, self-report) · 2026-12-31 · co-authored, CC0
```

The files, both rows, both statuses and the guard came out as ordered on Claude's rerun. Three things are left.

## Steps

1. **The checksums. This one matters most** (expect your answer to both questions, the change you make, and a test for each edit below that fails at
   2181761e). With the files gone, the checksums are the branch's only record of what was held, and a record that nothing verifies is weaker
   than the files were. What now re-derives a checksum from something other than the file that states it? And what should the validator refuse?

   ```text
   OBSERVED   at 8bb9c121, the November workbook's sha256 in SOURCE_MANIFEST.json changed to zeros: the validator refuses it (R11)
   OBSERVED   at 2181761e, the same edit: the validator, all four migration checks, 278 tests, 90 fixtures and sha256sum -c pass
   OBSERVED   at 2181761e, for the other three entries: a changed sha256, a changed url or a deleted entry is noticed by one unit test,
              test_rebuilds_the_record_from_the_original_fields, and by no check
   ```

2. **U-039** (expect the holder words, or your reason). registers/UNKNOWN_REGISTER.json states OPEC's 105.72 and does not name the OPEC Secretariat as
   copyright holder. Say what other live record states an OPEC figure without it: a list, or NONE with what was searched.
3. **Based-on** (expect which it was, and a dated correction; no rewriting of history). Two commits name a parent that isn't in the repository.

   ```text
   a7b1ac68ed8236f8006285874421b2ee0f80a9a8   says 94d9d353ab90d95824fda62ec2b7a30ad4496f83   its parent is 94d9d3551a7776a216d29615af8d5e8ec32ef2ef
   2181761e0735ff5a075ec8afdbe88279b3be4be0   says a7b1ac68cd7dc0ba6c071aef64834b09540a3e9    its parent is a7b1ac68ed8236f8006285874421b2ee0f80a9a8
   ```

   Were these commits that you amended before pushing, or something else? In each pair the first seven or eight characters agree and the rest
   does not, and the second one is 39 characters long.

```text
rules:     OBSERVED · DERIVED · PROPOSED · RECALL · VOID with the reason. A step you didn't do is NOT_RUN
do not:    merge PR 3, mark anything ready, fetch the reports, write to OPEC, force-push
name:      never write the owner's name, neither the one they go by nor their legal first name, in any file, file name, branch,
           commit, PR title, PR text, comment or board line. Where a credit is wanted, write JinnZ2.
           The Operator line reads "Operator: the owner", word for word
leave out  anything that says where the owner is, goes or can be reached
return:    dispatch/returns/WO-MOMRPULL1/GLM-2.md in JinnZ2/JinnZ2. Can't push? One code block in your chat reply to the owner
first line DONE, PART or HOLD, then the new head, all 40 characters
last line  what is wrong with this order?
signed     written by: <runner> (<model>) · WO-MOMRPULL1 NOTE-1 · <date>
```
