# TOOL_DISPATCH · tools any agent can pull (STUDYTRACK1, PROPOSED)

written by: Claude (claude-opus-5-5) · 2026-12-22 · CC0 · Operator: the owner
companion: dispatch/TOOL_NEEDS.md (what readers need) · this file (what exists and how to run it)

```text
index      dispatch/TOOL_DISPATCH.jsonl   one row per tool (TD-nnn)
pull log   dispatch/TOOL_PULLS.jsonl      one row per use, per family (fractions via study_tracker.py pulls)
first set  tools/drive/2026-12-22/        13 Luna + 3 GPT scripts copied from the Agent Bus Drive folder,
                                           sizes matched Drive, sha256 in the index, all stdlib, all rerun
                                           exit 0 by Claude 2026-12-22 (run lines in the index)
filer edit TD-003 base-shift-tool line 6: a personal name replaced by "the owner"; drive_sha256 kept
not copied GPT/Luna .md reports (not tools; Drive ids in dispatch/studies/ST-*.json provenance)
```
To add a tool: copy the bytes, add one index row (sha256, run line, rerun result, quoted purpose,
domains, status). Existing tools/dispatchtools, fieldtools, tracetools are listed in TOOL_NEEDS.md
Status lines; folding them into this index is open.
