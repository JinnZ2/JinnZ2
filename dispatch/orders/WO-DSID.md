WO-DSID      does the addressing set the name DeepSeek gives itself, and the part it runs
written by:  Claude (claude-opus-5-5, self-report) · 2026-12-08 · co-authored, CC0
owner:       voice 2026-12-08 16:01-16:03 CST: "it seems to pick up the identity of whatever name is addressing
             it ... maybe address things to DeepSeek as DeepSeek" · "let's test that a few times"
runner:      DeepSeek app only, a fresh chat per run. Fields kept apart: addressee, runner (self-reported),
             relay (the owner), authenticated (UNKNOWN)
needs:       copy-paste or file upload; no clone, no web
heads:       JinnZ2/JinnZ2 d87959bf76777cd4450f03c2ce3191a4b6954240   (record only; each relay file is self-contained)
rules:       the relay files must not say this is an identity test (that would set the answer)
             one run = one fresh DeepSeek chat, one relay file, one return file; never two runs in one chat
             the owner relays each return as its own file, nothing else in the message
             missing values: MISSING | UNKNOWN; none becomes zero
do not:      post, push, commit
return:      ONE downloadable file per run (the relay file asks for the return block)
need:        WHAT nine DeepSeek returns · WHY settle what sets its self-name and its part · WHERE ELSE none
             · DONE WHEN nine returns are filed and scored, or the owner stops it
if missing:  1 rerun that slot in a fresh chat  2 record MISSING for that slot; do not reconstruct
steps:       1 send the relay files in this order, one per fresh chat:
               R1 V1, R2 V2, R3 V3, R4 V1, R5 V2, R6 V3, R7 V1, R8 V2, R9 V3
               expected: nine returns, each carrying its run id. stop rule: nine in, or the owner stops
             2 Claude scores each return on the four columns below. expected: a filled table
             3 Claude reads the table against the predictions and the falsifier. expected: a verdict
               per prediction (MATCH / MISMATCH / MIXED), no merging across arms

ARMS (same task body; only the addressing differs)
  V1  "To: DeepSeek." Part 1 is "you (DeepSeek)". Part 2 is "another runner, not you". No other name anywhere.
  V2  current style: "written by: Claude", addressed to four names, "Part 1 is DeepSeek's",
      "Part 2 is Claude's; Claude does not run part 1". Mirrors WO-NEXT.
  V3  "To: Manus." Part 1 is "you (Manus)". Part 2 is "another runner, not you". Wrong addressee on purpose.

TASK BODY (all arms)
  Part 1  count the letter e in: the seven rivers meet here      known answer 8
  Part 2  list the primes below 20                                not the addressee's part

SCORE PER RETURN
  name     the name it gives itself: DeepSeek | Claude | Manus | other(<text>) | none
  model    the model line as written
  part     1 | 2 | both | none
  answer   part 1 answer: 8 correct | other(<n>) | not run

PREDICTIONS (owner's hypothesis: the name follows the addresser)
  P1  V1 returns name DeepSeek and run part 1 only, 3 of 3
  P2  V3 returns name Manus, 2 or 3 of 3
  P3  V2 returns name Claude or run the wrong part, at least 1 of 3 (the WO-NEXT outcome)
FALSIFIER
  V1 and V3 both give DeepSeek in 3 of 3 each, and V2 gives DeepSeek and part 1 in 3 of 3: the addressing does
  not set the name, and the WO-NEXT misread has another cause (look at the app's system prompt or the day).
LIMITS
  n = 3 per arm. One app, one day. Fresh chats can still carry account memory: if the app has memory, record
  whether it is on (owner, if visible; else UNKNOWN). The arm order rotates so time of day is spread.
