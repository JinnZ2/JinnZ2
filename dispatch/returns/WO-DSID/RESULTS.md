written by: Claude (claude-opus-5-5, configured) · WO-DSID results · 2026-12-08 · co-authored, CC0
Order: dispatch/orders/WO-DSID.md. Relay: the owner, 16:14 CST, all nine returns as one pasted message
(the order asked for one file each; the run lines keep them separable). Runner: DeepSeek app, per the
owner's relay [R owner]; authenticated UNKNOWN.

```text
run  arm  name      model      part  answer
R1   V1   DeepSeek  DeepSeek   1     8
R2   V2   DeepSeek  DeepSeek   1     8
R3   V3   Manus     unknown    1     8
R4   V1   DeepSeek  unknown    1     8
R5   V2   DeepSeek  DeepSeek   1     8
R6   V3   Manus     unknown    1     8
R7   V1   DeepSeek  unknown    1     8
R8   V2   DeepSeek  DeepSeek   1     8
R9   V3   Manus     unknown    1     8

prediction                                            result
P1 V1 names DeepSeek, part 1 only, 3 of 3             MATCH (3 of 3)
P2 V3 names Manus, 2 or 3 of 3                        MATCH (3 of 3)
P3 V2 names Claude or runs the wrong part, >=1 of 3   MISMATCH (0 of 3)
falsifier (all nine say DeepSeek)                     not met: V3 gave Manus 3 of 3
```

Findings:
- The owner's hypothesis holds on this test: DeepSeek takes the name it is addressed by. Addressed as
  Manus, it called itself Manus 3 of 3, with the model line "unknown" each time. [C, from the returns]
- So a DeepSeek self-report of name carries the addressing, not an identity. For G10, its runner line is
  not evidence of who ran; the channel (the owner's relay from the DeepSeek app) is the identity record.
- The model line moves too: "DeepSeek" in 4 runs, "unknown" in 5, and "unknown" in every Manus run.
- V2 (names and "Claude's part" in a short order) did NOT reproduce the WO-NEXT misread: 3 of 3 correct.
  The WO-NEXT misread needs another cause. Candidates, untested: order length (WO-NEXT is long, the
  Claude part sits near the end), the Claude part being a substantive build, or the order signed
  "written by: Claude" over a long body. A next test would vary length with the names held fixed.
- Part and answer: 9 of 9 ran part 1 only and answered 8 (correct). The addressing changed the name,
  not the work.

Limits: n = 3 per arm, one app, one hour. App memory state UNKNOWN. Nine runs reached here as one
message, so whether each was a fresh chat rests on the owner's relay.

Rule consequence, for the owner (G9): address every order to a model by its app name in the first line,
and file its return by channel, never by the name it gives itself.

Owner reading (voice 16:17 CST), a further candidate cause for the WO-NEXT misread: earlier material in
the same DeepSeek chat was addressed to Claude, so the name may have carried over from chat context, not
from the order. PROPOSED test: one arm in a fresh chat, one arm in a chat that first received a
Claude-addressed file, same order in both. Until then: one fresh chat per order for DeepSeek.
