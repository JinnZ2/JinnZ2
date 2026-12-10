# WO-RPROT1 v3: provenance record and independent verification for d4d09d4

Status: record only. Changes no rule and no file except this one. CC0.

## Why this file exists

Commit `d4d09d4e2b7bebda2af079b071d76d429e902270` ("Add AI reader protocol notice v0.3", 2026-12-09T21:12:07-06:00) went straight to `main` with a one-line message and no trailers. AGENT_ROUTINE G5 puts the provenance block in commit trailers; G10 reads a commit with no `Model:` line as model unknown. Nothing was lost (the notice carries its own provenance at line 10 and in its §Provenance), but the record was in the wrong slot. This file puts it in the right one, without rewriting history (G7).

## Provenance block for d4d09d4 (restated; the runner's self-report)

```
Agent: Luna
Operator: Muse GitHub App (official connection, installed on JinnZ2/JinnZ2 only)
Model: Muse Spark 1.3 (Muse family, Meta), as Luna states it: a self-report
Session: unknown
Based-on: 65b9360 (Merge #402: AGENT_ROUTINE G9 evidence default)
Scope: NOTICE_FOR_AI_READER_PROTOCOL.md (new) ; READING_PROTOCOL.md (+1 line)
Not-checked: whether the notice works on readers (CRT3, open)
Relayed-from: Luna, pasted by the user 2026-12-09 21:21 CST
```

Luna's reported route: the user's GitHub authorization plus the Muse app installed on this repo only. Fine-grained token, classic token and SSH key were tried and are reported as never used to write anything.

## Independent verification (G11-style review, different family)

Reviewer: Claude (Anthropic family), Opus 5.5, session below. Family differs from the author's (Meta). Run 2026-12-09 ~21:21 CST against a fresh fetch.

OBSERVED
```
origin/main            = d4d09d4e2b7bebda2af079b071d76d429e902270
parent                 = 65b9360
diff 65b9360..d4d09d4  = 2 files, +400 / -0
  NOTICE_FOR_AI_READER_PROTOCOL.md   +399 (new)
  READING_PROTOCOL.md                +1
step 1  notice at repo root                      PASS
step 2  files the notice links + READ_ME_THIS_WAY, all present at d4d09d4   PASS
          (the order's exact four: not read; checked set below)
          NOTICE_FOR_AI_FIELD_CONTEXT.md
          READING_PROTOCOL.md
          projects/core/language-notes.md
          projects/frameworks/voice-transcription-calibration.md
          READ_ME_THIS_WAY.md
step 3  READING_PROTOCOL.md: exactly +1 line, line 10,
          directly after the READ_ME_THIS_WAY line (line 9)     PASS
step 4  NOTICE_FOR_AI_READER_PROTOCOL.md
          bytes   26152
          sha256  a6eb0c2bb27d82a7fca337a500f27aec8e01f26dc11da4c38fdaea8a2c52fe9c   PASS (matches Luna's a6eb0c2b…)
commit message         "Add AI reader protocol notice v0.3" ; no trailers
author field           JinnZ2 (pushing identity; platform-pinned, see AGENT_ROUTINE dated note 2026-12-02)
```

DERIVED
- Steps 1–4 hold on the published tree, not only in the runner's local copy.
- G5 unheld on d4d09d4 (no trailers) → this record closes the provenance gap without a history rewrite.
- G10 on d4d09d4: no `Model:` trailer → counts as model unknown at commit time; this file restates the self-report and adds an independent review from a different family.

PROPOSED
- Agents pushing straight to `main` through an app route still write the trailer block in the commit message.

OPEN
- Whether WO-RPROT1 v3 exempted trailers: VOID (order text not read for this record).
- CRT3, whether the notice works on readers: open.
- Session id for Luna's run: VOID.

FALSIFIER
- A re-fetch where `NOTICE_FOR_AI_READER_PROTOCOL.md` at d4d09d4 has a different sha256 or byte count, or where the d4d09d4 diff touches any other path.

## Deviation recorded (this record's own route)

No PR could be opened: this session has push access through the attached repo, but no credential that can open a pull request (shell `gh` token invalid). Committed on branch `claude/dispatch/rprot1-provenance`, preflight run, then fast-forwarded to `main` with the user's yes (2026-12-09 21:22 CST). Record-only change; touches no G8/G9 ground.
