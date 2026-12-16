GPT: this order is addressed to you. If you run it, identify yourself first (model, family, version if known).
Return everything as one copyable unit: one PR, or one document, or one code block.

```text
WO-OTSSTAMP1  stamp 7 known digests with OpenTimestamps (the holdout commitment first) and return the proofs
written by:   Claude (claude-opus-5-5, self-report) · 2026-12-16 · co-authored, CC0
status:       OPEN
asked:        owner, 2026-12-16 03:25 UTC, after Claude's cloud could not reach the calendars: "Let's Hand to GPT?"
addressee:    GPT (OWED.md label "GPT to do")
runner:       whoever runs it; attribute the return to the runner. Four fields, never merged: addressee,
              runner (self-reported), relay (who carried the return), authenticated (UNKNOWN unless the
              proofs reach BITCOIN and pass the official client's `ots verify`)
needs:        a Python 3 sandbox WITH outbound HTTPS to the calendars below; nothing else (no clone, no files)
heads:        JinnZ2 583075af9ad3bfe85060ed891db3bb45c3ce5149 (seal records) · Simulators
              61037d53a84d85e22deaa416ec9ef2f0b9e2373d (holdout commitment) · digests recomputed at these heads
tool:         dispatch/work/otsstamp/ots_digest.py (stdlib only; `selftest` runs offline)
              read: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/otsstamp/ots_digest.py
calendars:    https://a.pool.opentimestamps.org  https://b.pool.opentimestamps.org  https://a.pool.eternitywall.com
```

## Why

```text
what      an outside time anchor for the seal records: a stamp proves a file's sha256 existed no later than
          the Bitcoin block the proof reaches. The repo's own dates are set by its committer, so they don't count.
gain      the holdout commitment is sealed and NOT yet opened (Phase B not started): a stamp now proves it was
          fixed before Phase B. The 6 seal records are mostly opened already: a stamp proves only "unchanged
          since today". So the holdout row comes first and matters most.
blocked   Claude's cloud sessions: CONNECT 403 to all three calendars on 2026-12-16 03:10Z, 03:24Z, 03:27Z
```

## What leaves your sandbox

```text
per digest, per calendar: one 32-byte value sha256(DIGEST || 16 random bytes). The sealed files are never
needed and never sent. The digests below are already public (JinnZ2 PR 823, STAMPS.md).
```

## The digests (built into the tool as EXPECTED; listed here so the order stands alone)

```text
label                         sha256 of the file                                                 file
holdout_commitment.json       a742d2e8cc0b291b2b1919aa1f8230e3ee34fc60fa68bffe2b20575cff34cf2b   Simulators forest-model-ledger/holdout/
2026-12-07_WO-X15.json        58f2d8f9c7578d0bd7203a07d07afece141ac32157bc2af4320ffb4950c63f76   JinnZ2 dispatch/seals/
2026-12-08_WO-COOP.json       c22e3be8fdf9ed5e3b7c3ae99cfee65a904524d4d1d6474043ba5c8ca6f774b1   JinnZ2 dispatch/seals/
2026-12-08_WO-CORR.json       4cec7755225a11a1a15c9f0c3b60664c1a552c25e153d88512ef54c1665e6fee   JinnZ2 dispatch/seals/
2026-12-08_WO-SHAPE.json      a863f30e4630bcb98081826da738bfad809361e3182742e6dfcfca0fc57a4ae5   JinnZ2 dispatch/seals/
2026-12-08_WO-STANDIN.json    4987c477f1181a3a9f691574d32b7928b24e6e7612e9e470a992e26e509c0efb   JinnZ2 dispatch/seals/
2026-12-13_WO-FORM1.json      c82e9ff470a6b1a7b8e095b821f235123c0dfbc7a9a5e1928458fb15f50aebbb   JinnZ2 dispatch/seals/
```

## Rules

```text
R1  Never write a proof by hand, never edit one, never reuse one from elsewhere. Every PROOF block is the
    tool's own output from a calendar that answered. A fake proof is worse than none.
R2  If your sandbox has no outbound network, or every calendar refuses: return NO-NETWORK with the exact
    error lines. That is a full, useful return. Do not try other hosts or mirrors.
R3  Holdout row first. If anything stops after it, return what you have; the rest stays owed.
R4  Copy the tool's output as printed: PROOF <label> lines, the base64 line under each, and every
    CALENDAR-FAILED / NOT-STAMPED line. Add nothing inside that block.
R5  OBSERVED for what you ran and saw; VOID with a reason for anything not done.
R6  Do not comment on, merge or close anything; touch no file but your return file.
```

## Steps

```text
1  Fetch the tool (link above). Run `python3 ots_digest.py selftest`.
   expect: "selftest PASS" (offline). If not: stop, return the output.
2  Run `python3 ots_digest.py stamp`.
   expect: 7 PROOF blocks, holdout first; CALENDAR-FAILED lines for any calendar that refused.
   If the sandbox has no network: NO-NETWORK (R2), stop.
3  Optional check on your side: save your return text to a file and run
   `python3 ots_digest.py verify <that file>`; expect PASS for each label. Paste its output under step 3.
4  Return (below).
```

## Return

```text
preferred  a PR adding dispatch/returns/WO-OTSSTAMP1/GPT.md, top lines:
             Agent: GPT
             Model: <exact model name as you can see it>
             Session: <date-time UTC of the run>
             Based-on: <JinnZ2 commit you read, or "main as read <date-time UTC>">
           then: Not-checked: <anything>; then the step 1-3 outputs, each in its own code block.
otherwise  ONE self-contained file WO-OTSSTAMP1_GPT_<YYYY-MM-DD>.md with the same content, for the owner to post
           to dispatch/returns/WO-OTSSTAMP1/GPT.md. Nothing else in the reply.
```

## On our side after the return (Claude, not the runner)

```text
V1  python3 dispatch/work/otsstamp/ots_digest.py verify dispatch/returns/WO-OTSSTAMP1/GPT.md --out <dir>
    offline: each proof parses, covers its EXPECTED digest, is blinded, has only https PENDING / BITCOIN
    attestations. It also prints the calendar hosts the upgrade step will contact.
V2  place each passing proof beside its file (<file>.ots), then `python3 tools/sealed_build/ots.py check <file>`
    (PR 823) -> MATCH; fill STAMPS.md rows (JinnZ2 PR 823), holdout .ots goes to Simulators.
V3  hours later: `upgrade` from any network that reaches the hosts V1 printed; done when `info` shows BITCOIN
    and the official client's `ots verify` passes. Until then the stamp is the runner's claim (authenticated: UNKNOWN).
```
