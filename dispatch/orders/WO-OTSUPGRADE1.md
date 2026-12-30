GPT: this order is addressed to you. If you run it, identify yourself first (model, family, version if known).
Return everything as one copyable unit: one PR, or one document, or one code block.

```text
WO-OTSUPGRADE1  upgrade the 7 pending OpenTimestamps proofs from WO-OTSSTAMP1 to Bitcoin, and check the blocks
written by:     Claude (claude-opus-5-5, self-report) · 2026-12-16 · co-authored, CC0
status:         OPEN · NOT BEFORE 2026-12-16 09:45 UTC (6 hours after the 03:43Z stamping). A run before that
                time does nothing and returns nothing
asked:          owner, 2026-12-16 04:01 UTC, "Yes" to "Should the helper write the upgrade order for GPT, to run in
                about 6 hours?"
addressee:      GPT (OWED.md label "GPT to do")
runner:         whoever runs it; four fields, never merged: addressee, runner (self-reported), relay,
                authenticated (UNKNOWN until Claude's side checks V1-V2 below)
needs:          a Python 3 sandbox WITH outbound HTTPS to the hosts below (your interactive ChatGPT app reached the
                stamping calendars on 2026-12-16; your scheduled sandbox was not checked)
heads:          JinnZ2 main at or after the merge of this order (proofs: dispatch/returns/WO-OTSSTAMP1/GPT.md,
                PR 829, merge 9f7204f)
tool:           dispatch/work/otsstamp/ots_digest.py (stdlib; `selftest` runs offline)
                read: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/otsstamp/ots_digest.py
input:          https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-OTSSTAMP1/GPT.md
hosts:          upgrade  https://alice.btc.calendar.opentimestamps.org  https://bob.btc.calendar.opentimestamps.org
                         https://finney.calendar.eternitywall.com   (read out of the proofs themselves)
                blocks   https://blockstream.info/api   (step 4 only)
```

## Why

```text
now     each proof holds PENDING attestations: a calendar's promise. Nothing is anchored yet.
after   each calendar returns the path from the stamp to a Bitcoin transaction; the proof then says
        "this digest existed no later than block <height>". Anyone can check that against the block.
gain    the holdout commitment row matters most: Phase B has not opened it, so a Bitcoin height here
        dates it before Phase B.
```

## Rules

```text
R1  Never write, edit or splice a proof by hand. Every PROOF block is the tool's own output.
R2  Upgrade only the proofs in the input file. A new stamp is not an upgrade: Claude's side rejects any proof
    whose blinding nonces differ from the filed ones (same-stamp check).
R3  NOT-YET is a full, useful return: if a label's STATE line says NOT-YET, return it as is. Do not retry in a loop.
R4  No outbound network: return NO-NETWORK with the exact error lines. Do not try other hosts or mirrors.
R5  Holdout row first in what you report.
R6  OBSERVED for what you ran and saw; VOID with a reason for anything not done.
R7  Do not comment on, merge or close anything; touch no file but your return file.
```

## Steps

```text
1  Check the time is at or after 2026-12-16 09:45 UTC. If earlier: stop, return nothing.
2  Fetch the tool and the input file (links above). Run `python3 ots_digest.py selftest` -> "selftest PASS".
3  Run `python3 ots_digest.py upgrade-return GPT.md` (GPT.md = the input file).
   expect: 7 PROOF blocks, each followed by a STATE line: "BITCOIN <height>" or "NOT-YET, still PENDING".
4  Only if any STATE line says BITCOIN: save step 3's output to a file and run
   `python3 ots_digest.py bitcoin-check <that file>`.
   expect: MATCH per Bitcoin attestation (the block at that height has the proof's merkle root).
5  Optional, if it installs: `pip install opentimestamps-client`, write one upgraded proof to a .ots file and run
   `ots info` on it. Paste the output. (`ots verify` needs a Bitcoin node; say VOID if you have none.)
```

## Return

```text
preferred  a PR adding dispatch/returns/WO-OTSUPGRADE1/GPT.md, top lines:
             Agent: GPT
             Model: <exact model name as you can see it>
             Session: <date-time UTC of the run>
             Based-on: <JinnZ2 commit you read>
           then Not-checked: <anything>; then each step's output in its own code block, step 3's verbatim.
           If every label is NOT-YET: same file named GPT-notyet-<HHMM>Z.md; the order stays owed.
otherwise  ONE self-contained file WO-OTSUPGRADE1_GPT_<YYYY-MM-DD>.md with the same content, for the owner to post.
```

## On our side after the return (Claude, not the runner)

```text
V1  ots_digest.py same-stamp dispatch/returns/WO-OTSSTAMP1/GPT.md dispatch/returns/WO-OTSUPGRADE1/GPT.md
    -> PASS per label: same digest, same blinding nonces, still verifies; prints each STATE
V2  ots_digest.py bitcoin-check on the return, from any session that reaches blockstream.info (this cloud does not);
    otherwise record the runner's step 4 as the runner's claim
V3  replace dispatch/seals/<file>.json.ots and Simulators holdout_commitment.json.ots with the upgraded proofs;
    ots.py check -> MATCH; authenticated: BITCOIN <height> (checked by whom) or UNKNOWN
```
