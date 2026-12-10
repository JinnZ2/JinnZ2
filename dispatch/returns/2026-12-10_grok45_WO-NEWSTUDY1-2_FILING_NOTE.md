# Filing note: Grok 4.5 run of WO-NEWSTUDY1+2

written by: Claude (Claude Opus 5.5) · filing note, WO-NEWSTUDY1+2 · 2026-12-10 · co-authored

```
file        2026-12-10_grok45_WO-NEWSTUDY1-2.md, filed verbatim from the owner's upload
            sha256 74cf618f85c40eaf… (upload and filed copy match)
run         Grok 4.5 (xAI), usual Grok surface. A SECOND xAI run: the first was Grok Build
            (2026-12-10_grok_WO-NEWSTUDY1-2.md, filed 10:05-10:12). Same family, so this is not a
            G11-independent review of the Build run. It is a repeat by a second xAI surface.
supersedes  nothing; both Grok returns stand
```

## Same family, two surfaces: where they differ

| item | Grok Build | Grok 4.5 |
|------|-----------|----------|
| S3 read | ABSTRACT: the concept DOI resolved to record 24296565 | BLOCKED: Zenodo's JavaScript wall |
| S2 verdict | EXTENDS (Simulators/tools/check_citations.py lines 192-204) | SUPPORTS |
| S3 verdict | EXTENDS (situatedness_metrology.md lines 69-73) | NOT_ADDRESSED (primary blocked) |
| M3 verdict | NOT_ADDRESSED (no register entry on Hirsch) | EXTENDS |
| step 3 | 11 JSONs, assess.py check exit 0 | NOT_RUN, no JSONs |
| step 4 basis | repo files at the pinned heads, with line numbers | the order's own description of the ground; target repos not cloned [NC] |
| step 6 | FOUND arXiv:2611.39517 and arXiv:2612.14834 | NONE_FOUND (queries listed) |
| Claude's return | 3 lines seen by ripgrep before it stopped (self-logged) | stated as deferred, not read |

```
agree   S1 S4 S5 S6 M1 M2 M4 M5 verdicts; every MATCH on title, author and date
step 3  MISMATCH against the order (JSONs required). The run states it, which keeps the gap visible
step 4  verdicts rest on the order's descriptions, not the repo text: lower weight than a
        verdict that quotes the repo line
use     surface variance inside one family: one model family, two run surfaces, two different
        reads of the same Zenodo record and three verdict splits
```
