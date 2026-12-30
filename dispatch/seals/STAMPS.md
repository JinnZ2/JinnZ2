<!-- SPDX-License-Identifier: CC0-1.0 -->
# Outside time anchors for the seal records

Co-authored (the owner + Claude). Tool: `tools/sealed_build/ots.py` (OpenTimestamps format, stdlib).
Order: owner's yes 2026-12-16 03:02:59Z to "D2 seal strength" (comparison of demanding AI setups, 2026-12-16).

What a stamp proves: the file's sha256 existed no later than the Bitcoin block that the proof reaches.
It cannot move a date earlier than the day it was made. For a seal already opened, a stamp made after
the opening proves only that the record has not changed since the stamp. The strength is for seals
stamped at sealing time, and for any seal not yet opened.

Check one: `python3 tools/sealed_build/ots.py check dispatch/seals/<file>.json` (proof covers this file),
then `ots verify <file>.json.ots` with the official client for the Bitcoin step.

| record | sha256 of the record file | seal state on 2026-12-16 | stamp | proof file |
|---|---|---|---|---|
| 2026-12-07_WO-X15.json | 58f2d8f9c7578d0bd7203a07d07afece141ac32157bc2af4320ffb4950c63f76 | opened | BITCOIN 980364, 980392; 1 PENDING (alice) | 2026-12-07_WO-X15.json.ots |
| 2026-12-08_WO-COOP.json | c22e3be8fdf9ed5e3b7c3ae99cfee65a904524d4d1d6474043ba5c8ca6f774b1 | opened | BITCOIN 980364, 980392; 1 PENDING (alice) | 2026-12-08_WO-COOP.json.ots |
| 2026-12-08_WO-CORR.json | 4cec7755225a11a1a15c9f0c3b60664c1a552c25e153d88512ef54c1665e6fee | opened | BITCOIN 980364, 980392; 1 PENDING (alice) | 2026-12-08_WO-CORR.json.ots |
| 2026-12-08_WO-SHAPE.json | a863f30e4630bcb98081826da738bfad809361e3182742e6dfcfca0fc57a4ae5 | opened | BITCOIN 980364, 980392; 1 PENDING (alice) | 2026-12-08_WO-SHAPE.json.ots |
| 2026-12-08_WO-STANDIN.json | 4987c477f1181a3a9f691574d32b7928b24e6e7612e9e470a992e26e509c0efb | opened | BITCOIN 980364, 980392; 1 PENDING (alice) | 2026-12-08_WO-STANDIN.json.ots |
| 2026-12-13_WO-FORM1.json | c82e9ff470a6b1a7b8e095b821f235123c0dfbc7a9a5e1928458fb15f50aebbb | plaintext not posted | BITCOIN 980364, 980392; 1 PENDING (alice) | 2026-12-13_WO-FORM1.json.ots |
| Simulators forest-model-ledger/holdout/holdout_commitment.json | a742d2e8cc0b291b2b1919aa1f8230e3ee34fc60fa68bffe2b20575cff34cf2b | sealed, Phase B not started | BITCOIN 980364, 980392; 1 PENDING (alice) | beside the file in Simulators |

Who checked what (WO-OTSUPGRADE1, 2026-12-16):

    stamped    GPT runner, WO-OTSSTAMP1 (dispatch/returns/WO-OTSSTAMP1/GPT.md, PR 829), ~03:49Z
    upgraded   GPT runner, retry 14:50Z (dispatch/returns/WO-OTSUPGRADE1/GPT-retry-1450Z.md, PR 846);
               bob and finney returned paths, alice answered HTTP 503
    V1         Claude, 16:55Z: ots_digest.py same-stamp original vs retry -> PASS 7/7; separate parse with
               ots.py: every proof covers its file, its pending set is a subset of the original's, and all 7
               reach one merkle root per height (980364 -> 919704153c67d156..., 980392 -> 83e6aecc6d3b1402...)
    V2         RUNNER'S CLAIM ONLY: GPT reports blockstream.info MATCH 14/14. Not checked by another family:
               this cloud session cannot reach a block source.
    authenticated  BITCOIN 980364 / 980392, checked by the runner (GPT) only. Independent block check OPEN.

Dated note, 2026-12-26 (the V2 and authenticated lines above are left as written on 2026-12-16):

    V2         CHECKED BY ANOTHER FAMILY: Perplexity (GLM 5.3, self-report) read the block headers at 980362, 980364
               and 980392 on mempool.space and blockstream.info. Merkle root MATCH 3/3 against Claude-V1V2-2026-12-18.md, hash
               MATCH 3/3 against GPT's (dispatch/returns/WO-OTSUPGRADE1/Perplexity-V2-2026-12-26.md, PR 1181).
               Second look, Claude (main channel), mempool.space through a page reader: height, time, root MATCH 3/3.
    block time 980362 2026-12-16T03:57:24Z ; 980364 2026-12-16T04:08:36Z ; 980392 2026-12-16T09:46:05Z
    authenticated  BITCOIN, read on public explorers. No full node and no official `ots verify` run yet.
    scope      no date before 2026-12-16 is anchored. V3 (putting the 2026-12-18 proofs, which add height 980362,
               in place of the .ots files here) is not done; the table above describes the files here.

Block heights and merkle roots above are display order (block explorers show the same order).

[OBSERVED, superseded by the table above] 2026-12-16 ~03:10Z: the calendars (a.pool.opentimestamps.org, b.pool.opentimestamps.org,
a.pool.eternitywall.com) and archive.softwareheritage.org were refused by this cloud session's egress proxy
(CONNECT 403, "network settings don't allow this host"). Nothing was submitted. The rows stay VOID until a
session whose network allows those hosts runs `ots.py stamp`, then `ots.py upgrade` a few hours later.

[OBSERVED] Earliest commit of these record files in this repo's history at their current path:
0ff164d (2026-12-14T13:54:52-06:00); through renames, 2b0a253 and earlier (2026-12-13). Git dates are
set by the committer, so they are not an outside anchor.

Going forward (PROPOSED): stamp each new seal record in the same session that seals it, before the
order goes out, and commit the `.ots` beside it.
