<!-- SPDX-License-Identifier: CC0-1.0 -->
# Outside time anchors for the seal records

Co-authored (Kavik + Claude). Tool: `tools/sealed_build/ots.py` (OpenTimestamps format, stdlib).
Order: owner's yes 2026-12-16 03:02:59Z to "D2 seal strength" (comparison of demanding AI setups, 2026-12-16).

What a stamp proves: the file's sha256 existed no later than the Bitcoin block that the proof reaches.
It cannot move a date earlier than the day it was made. For a seal already opened, a stamp made after
the opening proves only that the record has not changed since the stamp. The strength is for seals
stamped at sealing time, and for any seal not yet opened.

Check one: `python3 tools/sealed_build/ots.py check dispatch/seals/<file>.json` (proof covers this file),
then `ots verify <file>.json.ots` with the official client for the Bitcoin step.

| record | sha256 of the record file | seal state on 2026-12-16 | stamp | proof file |
|---|---|---|---|---|
| 2026-12-07_WO-X15.json | 58f2d8f9c7578d0bd7203a07d07afece141ac32157bc2af4320ffb4950c63f76 | opened | NOT STAMPED (VOID) | VOID |
| 2026-12-08_WO-COOP.json | c22e3be8fdf9ed5e3b7c3ae99cfee65a904524d4d1d6474043ba5c8ca6f774b1 | opened | NOT STAMPED (VOID) | VOID |
| 2026-12-08_WO-CORR.json | 4cec7755225a11a1a15c9f0c3b60664c1a552c25e153d88512ef54c1665e6fee | opened | NOT STAMPED (VOID) | VOID |
| 2026-12-08_WO-SHAPE.json | a863f30e4630bcb98081826da738bfad809361e3182742e6dfcfca0fc57a4ae5 | opened | NOT STAMPED (VOID) | VOID |
| 2026-12-08_WO-STANDIN.json | 4987c477f1181a3a9f691574d32b7928b24e6e7612e9e470a992e26e509c0efb | opened | NOT STAMPED (VOID) | VOID |
| 2026-12-13_WO-FORM1.json | c82e9ff470a6b1a7b8e095b821f235123c0dfbc7a9a5e1928458fb15f50aebbb | plaintext not posted | NOT STAMPED (VOID) | VOID |
| Simulators forest-model-ledger/holdout/holdout_commitment.json | a742d2e8cc0b291b2b1919aa1f8230e3ee34fc60fa68bffe2b20575cff34cf2b | sealed, Phase B not started | NOT STAMPED (VOID) | VOID (goes beside the file in Simulators) |

[OBSERVED] 2026-12-16 ~03:10Z: the calendars (a.pool.opentimestamps.org, b.pool.opentimestamps.org,
a.pool.eternitywall.com) and archive.softwareheritage.org were refused by this cloud session's egress proxy
(CONNECT 403, "network settings don't allow this host"). Nothing was submitted. The rows stay VOID until a
session whose network allows those hosts runs `ots.py stamp`, then `ots.py upgrade` a few hours later.

[OBSERVED] Earliest commit of these record files in this repo's history at their current path:
0ff164d (2026-12-14T13:54:52-06:00); through renames, 2b0a253 and earlier (2026-12-13). Git dates are
set by the committer, so they are not an outside anchor.

Going forward (PROPOSED): stamp each new seal record in the same session that seals it, before the
order goes out, and commit the `.ots` beside it.
