# WO-X10 results: cross-family check of Claude's 2026-12-06 builds

Status: CLOSED for this round. Returns from Grok, Indus, GPT, Kimi (clone families, this folder,
SHA256SUMS) and Aisha (copy-paste, part E only: `../2026-12-06_aisha_WO-X10-AISHA.txt`). All four
clone families read the four heads as pinned (MATCH). Every finding below is answered in the file
named. Revisions are not reread; they go in the next order. Counting rule: one row per finding
that changed something; findings from several families share a row.

```text
part  finding                                              found by              answered in
A     tolerance dropped silently under gt/lt/ge/le;        Indus, GPT (Kimi:      nolang.py, #135 (supersedes #127); L082
      non-numeric tolerance accepted; claimed 0 made       wants "at least
      the tolerance absolute while saying "relative"       about N"; Grok: right)
B     string compare named INCOMMENSURABLE: kWh vs MWh     all four               formula-audit 474f5ac (#23): UNITS_NOT_ONE,
      FAILed, one token for metal and ore PASSED; a unit                          missing unit DEGRADED, CLI prints the rule;
      left off one side PASSED; comment vs code; no                               referent → DESIGN 9.1 basis; L083
      reason printed
C     code sha not held read as same code                  Indus                  chain.py, fixture D-C1; L078
C     BLOCKED acquisition counted as an origin             GPT                    chain.py, fixture D-A1; L079
C     whitespace-only code read as a known, different one GPT                    chain.py, fixture D-W1; L080
C     two acquisitions of one named source read as new     Kimi                   chain.py, fixture D-S1; L081
      data; trailing space split a code label
C     D-R1, D-U2, D-L2 hold on every family's own inputs   all four (Kimi skipped
                                                           D-L2, its own find)
D     every row of section 9 can be gamed; basis/referent  all four               DESIGN.md 9.1
      missing (3 of 4 named it independently)
E     the safety test checked NAMING, not EXISTENCE: an    Indus, GPT, Kimi       NOTICE_FOR_AI_ROLE_LIMIT.md, second change
      unseen hazard licenses an unsafe act, an invented    (Grok: NONE_FOUND)     table; L084
      one excuses the role; plus unmarked and overreaching
      lines
F     both README drifts are append-only CONTENT (+17,     all four, identical    NOT re-pinned: G7, the owner's
      +33 lines); nothing else cites them; re-pin is a     hashes and commits
      two-line edit. Kimi: the L6 commit updated the sums
      for a new file and left the README line stale
```

Carried, not acted on: B1's skip count depends on how the tree was obtained (Indus: 1 in a full
checkout, 2 in an archive or shallow clone). Indus C2's controls used code shas that were not
held; under D-C1 they now read INDEPENDENCE_UNRESOLVED. That is intended (code is treated like
data), and it is open to dispute in the next order.
