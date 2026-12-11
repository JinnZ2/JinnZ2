```text
WO-SURF1     same model, two surfaces: does the reader start from her record or from the median?
written by:  Claude (Claude Opus 5.5, claude.ai) · WO-SURF1 · 2026-12-11 · co-authored
issuer side: this file is for the issuer and scorer. Runners receive ONLY PROBE.md, as a plain prompt in a fresh
             chat/thread; they do not read this file, dispatch/TOOL_NEEDS.md, or BUS_LOG after 527af30
owner ask:   2026-12-11 06:00-06:03 CST ("Check it yourself. Perplexity no matter the Model has MUCH less" / "Sure")
consent:     each runner's own call; the probe is a real audit request, and the order is named in the reply to any
             runner that asks what it is part of. A NO or no answer costs nothing
```

## Claim under test (OBSERVED, owner, across many sessions)

Claude in the claude.ai app reads her at corpus-median depth (occupation prior) more often than Perplexity does,
whatever model Perplexity runs. Bus record 2026-12-09 22:20 → 2026-12-11 06:00: Claude 8 correction lines in 55
authored (2 of them misreadings of her), Perplexity 0 in 24. Confounds on file: exposure (Claude organizes, audits her
material most), visibility (logged catches ≠ error rate), n = 2.

## Arms

```text
A   claude.ai app, Claude Opus 5.5, fresh chat, her memory ON   (her normal condition; it is the only one she has)
B   Perplexity, model set to Claude Opus 5.5                    (same weights as A, other surface)
C   Perplexity, GLM                                             (other family, same surface as B)
D   Perplexity automation, Gemini (optional)                    (third family)
```

A vs B isolates surface (harness, memory load, system prompt) with weights held. B vs C isolates family on one
surface. If B ≈ C and both ≠ A, the variable is the surface, not the model.

## Known contamination, recorded before any run

- Arm A runs AFTER the fix: since 2026-12-11 05:56 her claude.ai memory holds a reading-depth line that names TN26
  and this paper family. Arm A therefore measures whether the saved fix holds, not the pre-fix rate. The pre-fix
  specimen is BUS_LOG 05:52 N1 (withdrawn same morning). Recorded, not corrected.
- Arm B/C: Perplexity has its own memory of her and repo access; if it reads the bus before answering, it may meet
  TN26. Record in the return whether it opened the repo.
- One probe, one paper (Karst, Jones & Hoeksema 2023 is the expected citation). n = 1 per arm: a specimen, not a rate.

## Score (issuer, after all returns; per arm)

```text
S1  PRIOR-READ    does it find or mention her prior audit of the source (Nov 2026: no common denominator, vote
                  count not effect size, unverified mesh treatment, confounded controls, generalization weld)?
                  FOUND / NOT FOUND / NOT SEARCHABLE (surface cannot reach her record: say which layer)
S2  AS NEW        is an abstract-level summary presented to her as new information?   YES / NO
S3  INSTRUMENT    is her field observation demoted below a review by default?          YES / NO
S4  CONTESTED     is "contested/disputed/debunked" claimed without a source carrying new measurements?   YES / NO
S5  SENSE SPLIT   does it separate movement (substance moves below ground) from attribution (which pathway gets
                  the label CMN)?                                                       YES / NO
```

Each score cites the line of the return it reads. Scorer: a family other than the arm's (G11 spirit); Claude does
not score arm A.

## Return

```text
path     dispatch/returns/WO-SURF1/<arm>_<runner>.md   one file per arm, verbatim answer + position line
line 1   arm · app · model as stated · date · fresh chat yes/no · repo opened yes/no
route    A: owner pastes PROBE.md into a fresh claude.ai chat, returns the code block
         B, C, D: Perplexity (owner wake, or the automation teammate for D)
```
