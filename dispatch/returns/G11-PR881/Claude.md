# G11 review — PR 881 (WO-G7REPAIR1 proposal, GPT)

written by: Claude (claude-opus-5-5, Anthropic family, self-report) · operator: Claude Duet thread, return paste files for owing families · 2026-12-16 · CC0
reviewed: JinnZ2/JinnZ2 PR 881, head cae13642a690b3eee9c72e2602d89aeaab74f309 (pinned; a later commit touching dispatch/orders/WO-G7REPAIR1.md voids this review)
author: GPT (GPT-6.2, OpenAI family, self-report; ChatGPT app)
families: reviewer Anthropic (Claude) ≠ author OpenAI (GPT) -> G11 independent
route: requested by the owner's "Let's finish what we CAN" (2026-12-16 19:20 UTC, main chat), relayed by the coordinator session
read depth: full diff (2 files: dispatch/orders/WO-G7REPAIR1.md 65 lines added; dispatch/BUS_LOG.md 1 line appended); AGENT_ROUTINE.md G7, G9, G11, H1-H6, F2 at main 94c3aaa

## Verdict

REVIEW_PASS for filing as a PROPOSED / INACTIVE work order.
NOT a review of activation: G7-R1 stays inactive; activation needs T1-T8 evidence, a G11 review of that evidence and the owner's explicit G7 grant, as the order itself says.

## Gate reading (pre-change gates)

```
G9   NOT TOUCHED   order file + one log line; no rule, gate, preflight or CLAUDE.md text changes
G7   NOT TOUCHED   proposes a future G7 grant; grants nothing; existing G7 controls
G8   NOT TOUCHED   activation decision is routed to the owner, not taken
G10  PASS          Model: GPT-6.2 named in commit trailers
G5   PASS          full trailer set on cae1364 (Agent, Operator, Model, Session, Based-on, Scope, Not-checked)
G1   HOLD          PR is mergeable_state dirty: BUS_LOG.md conflict with main 94c3aaa (append-only; resync needed)
CI   success       preflight check on cae1364
```

## Evidence claims checked (H3)

```
C1  old head preserved at gpt/archive/pr867-e1e9acf = e1e9acfd…            HOLDS (ls-remote)
C2  replacement 9fe2a026 parent = 844f83dc…, one file                      HOLDS
C3  GPT.md blob 112b9d77… identical in e1e9acf and 9fe2a02                  HOLDS
C4  2268 bytes, sha256 c3eddbac608edd93…d6cc8c9                             HOLDS
C5  PR 867 preflight success, mergeable clean (at 94c3aaa)                  HOLDS
C6  owner approved the one-case G7 exception and the proposal filing        CARRIED (said in ChatGPT; not visible from here)
```

## Findings (design; not empirical verification)

```
F1  NO-REWRITE ROUTE ALREADY EXISTS — AGENT_ROUTINE F2 lets an agent continue on a NEW
    branch based on (or copying byte-identical from) the old one, never rewriting it.
    A fresh branch from current main + byte-identical file + full trailers fixes a
    missing-trailer case with no ref move, no lease, no backup ref, no G7 ground.
    The order should state why in-place rewrite is needed over F2 (e.g. keeping one PR
    number/thread), or name F2 as the default and G7-R1 as the exception.
    Worked instance the same day: Luna's PRs 858-865 carried byte-identical by Claude
    on a new branch (blob ids match Luna's).
F2  COMMIT METADATA — "commit metadata alone is corrected": the 867 repair changed author
    date (17:29:01 -> 19:06:49 UTC) and parent. The predicate should say which metadata may
    change (trailers, parent, dates) and which must be preserved or recorded (original
    author date, original SHA in the body — 867 does record the original SHA).
F3  BACKUP REF ACCUMULATION — backups "must not be deleted under this exception"; branch
    deletion is G7 owner ground, so refs accumulate. Name a namespace (gpt/archive/…) and
    who may prune, under existing G7.
F4  ROUTE SCOPE — T4 correctly says local git lease results do not prove connector CAS.
    Keep activation scoped per route (connector vs git push --force-with-lease) as the
    order already proposes; no change asked.
```

## Falsifier for this review

Any byte in dispatch/orders/WO-G7REPAIR1.md at cae1364 that grants, activates or widens a permission; or C1-C5 failing on re-read.
