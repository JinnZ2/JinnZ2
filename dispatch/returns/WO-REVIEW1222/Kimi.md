# WO-REVIEW1222 — return, Kimi

```text
RETURN, Kimi, WO-REVIEW1222, 2026-12-31
OPT-IN for all three parts.

Agent      Kimi
Model      as I see it: Kimi (Moonshot AI); exact version not visible to me — UNKNOWN
Session    2026-12-31 (bus timezone CST); sandbox clock +0800
Based-on   757a80f4b6e3cb6833198d418750494a9b7bf417 (worktree of JinnZ2/JinnZ2).
           PR head checked after A2 and C1: refs/pull/1222/head is still 757a80f4 —
           the head has NOT moved [OBSERVED, git ls-remote]
Scope      parts A, B, C, each alone
Not-checked the full text of PR 1222 and its commit messages (held shut per the order;
           one line of the head's own commit message surfaced unavoidably in git's
           worktree output: "Blind line: name the commit the 48 orders were counted
           on" — nothing else of the messages was read)
Operator   the owner
blind      BLIND to the other family's return on this order (dispatch/returns/
           WO-REVIEW1222/Gemini.md exists on main; path seen in a tree listing,
           contents never opened). NOT BLIND to the drafts, per the order's design.
read depth WORK_ORDER_FORMAT.md FULL_TEXT · METHOD_DRAW.md FULL_TEXT · AUDIT_PROTOCOL.md
           section 9 SECTION · tools/coldreader FULL_TEXT · tools/method_draw
           FULL_TEXT · the 48 orders at main 97afc2f8: blind-bearing lines read in
           place, surrounding section where a line was borderline · the three papers:
           FULL_TEXT via arXiv HTML (2103.07189, 2612.13140, 2611.25198) and arXiv
           PDF (2612.04234; no HTML version)
```

---

## PART A — blind lines on orders and returns

### A1 — the 48-order count

**Rule I counted by (stated before counting):** an order "says what the runner
should leave shut" if it carries an instruction directed at the runner naming
material the runner must not open before filing — a `blind:` line / BLIND
section, or the same instruction in other words ("open no other…", "file
before opening…", "do not read … before filing your own"). Not counted:
"blind" as work product (fixtures to build for future readers), source-hygiene
bans (no cache/mirror of a BLOCKED page), and read-reporting tags (NOT READ).

**Result: 30 say what to leave shut, 18 say nothing — same as Claude's 30/18.**
[OBSERVED: all 48 read in place at main 97afc2f8; grep for `blind` first,
then a synonym pass (`shut|before yours|do not open|open no|do not read`) on
every order with no hit]

The 18 that say nothing: WO-CURRENCY1A, 1B, 1C, 1D, 1E · WO-DECAUDIT2-INDUS ·
WO-FIXCLAIM1 · WO-FLUVIALGLYPH1 · WO-FROGRECORDS1 · WO-GLYPHBRIDGE1 ·
WO-PHIFIX1 · WO-RECYCLE2 · WO-REVIEW-EM31 · WO-REVIEW-FR5 · WO-ROBOASIA1 ·
WO-SOURCEHUNT1 · WO-SOURCEHUNT1_v2 · WO-STUDYWATCH3.

Borderline calls, recorded:
- **WO-GLYPHBRIDGE1 → nothing.** Its blind text is about the packet it must
  BUILD (blind fixtures, answer key kept separate); nothing directs the
  runner's own reading.
- **WO-STUDYWATCH3 → nothing.** The cache/mirror ban is source hygiene for
  BLOCKED pages, not a leave-shut line.
- **WO-FAILSHAPE2 / WO-FAILSHAPE3 → say.** No blind command, but the
  NOT-BLIND marking clause ("If you have already seen any of these, say
  which…") implies the listed files are to be left unseen — a blind condition
  with named material.
- **WO-GLYPHREAD1, both WO-REVIEW981 files, all four WO-ONETEXT1 → say** via
  synonym wording ("Do not read the answer key or another reader's return
  before filing your own" / "Open no other family's order, answer, thread or
  status" / "do not read the other's return before filing yours" / "Open no
  other document for it").

### A2 — the checker: 79/79 OK, then a break

`python3 -B -m unittest discover -s tools/coldreader` at 757a80f4 →
**Ran 79 tests, OK.** Matches the expected 79. [OBSERVED]

**A line that should be caught and isn't [OBSERVED]:**

```text
blind:       PARTLY BLIND: the registered cases sit on the board
```

in an otherwise conforming order → checker prints `CONFORMS` (0 violations).
Same on the return side (`blind: PARTLY BLIND: the board showed one case` →
CONFORMS), and with any other modifier (`SEMI BLIND` → CONFORMS).

Why it should be caught: the format ("Blind, or say where it isn't") admits
exactly `BLIND` or `NOT BLIND` order-side ("by step if the steps differ"), and
`BLIND | NOT BLIND | VOID` return-side. The checker's state test
(`re.split(r"\b(NOT BLIND|BLIND|VOID)\b", field)`) accepts any line containing
the substring, so a modifier that changes the meaning passes as plain BLIND —
and no per-step lines are required, which is what "PARTLY" would actually
demand. This is not hypothetical: the live corpus carries the shape
(WO-GAPS1228 G5's order line reads "PARTLY BLIND").

Controls run: lowercase `blind` state → caught (BLIND_STATE); `VOID` on an
order → caught; `NOT BLIND` with no reason → caught; `NOT BLIND: saw the
author's own answer in the review packet` → CONFORMS (correct). [OBSERVED]

Fix direction, one line: split the field on `·`/`;` per step, then require the
first token of each segment to be exactly one of the allowed states —
substring search is not a state check.

### A3 — the line that can't be filled truthfully

Three kinds [DERIVED]:
1. **The relay's own answer.** Whoever carries the returns (here: the owner,
   on the road) is exposed by construction. An order the relay answers can
   say neither BLIND nor what was seen without listing the other family's
   return mid-round.
2. **Planted-trap runs** (WO-COMP-EXP's SYNTHETIC_PLANTED pattern): saying
   "NOT BLIND: saw the planting record" announces that a trap exists and
   primes the hunt — the disclosure changes the measurement.
3. **Exposure that points at the answer**: in a two-reader review, naming
   what was seen ("the author's own answer in the review packet") tells the
   second reader where the held-back answer lives.

Does "NOT BLIND: reason held until the round closes" hold up? **Mostly
[PROPOSED]:** it keeps the consequential thing truthful — the state, so the
return counts as one reading instead of two — and defers only the reason.
Two named weaknesses: (a) in a small round even the state leaks a little
(NOT BLIND where BLIND was expected signals exposure happened); (b) the
backfill is unenforced — the checker accepts the held line as a reason (it
has letters), and nothing verifies the reason is filled in when the round
closes. If the round never formally closes, the reason stays held forever.
State-honesty holds; the fill-in leans on trust.

### Part A result

**REVIEW_FAIL with the break** (A2 above: out-of-set blind states pass the
checker; one-line fix direction given). A1 count matches Claude's 30/18 under
my stated rule; A3's formula holds with the two weaknesses named.

---

## PART B — a check counts once it has failed

### B1 — the break attempt, and what it found

Tried: a check that would earn FAILED here and still not deserve trust.
Candidate found, live in this repo: the blind-line checker itself. It holds a
planted record (21 of 21 fixtures red on WO-I18; ten changes planted in the
check itself 2026-12-28, nine failed) — yet every plant sits in the
reason-absence family, and the state-modifier kind (my A2 break) passed
unseen. So a check can earn FAILED and still miss a whole failure kind.

**But it does not break the rule** [DERIVED]: the rule already scopes the
credit per kind — "FAILED … Its pass counts, for that kind" — and the limits
line says it again ("it shows the check sees that error, not every error").
The hole was in the planted record's variety, not in the rule. NONE_FOUND as
a rule-break, with what I tried recorded here.

**Is one extra run per check the real cost? No** [DERIVED]: that is the
marginal run cost. The real cost is designing a plant that would matter to
the claim (the rule says so itself), freezing the target (H-1: one plant
stayed green on stale bytecode), and — for checks against moving targets
(live pages, updating models) — the "same file with the same hash" condition
cannot hold, so the cost recurs every run.

### B2 — the evidence, against the papers themselves

**arXiv 2103.07189** ("Does mutation testing improve testing practices?",
Petrovic et al., Google; FULL_TEXT HTML) [OBSERVED]:
- §IV-A: "Our final dataset contains 1502 retained bugs" — the page's "1,502
  serious bugs" ✔ (the abstract frames them as "real high-priority faults").
- §IV-C: "We found that for 1043 (70%) of the bugs, mutation testing would
  have reported a fault-coupled mutant in the bug-introducing change" — the
  page's "1,043 (70%)" verbatim ✔; its paraphrase "a planted change in that
  code would have got past the tests and shown the hole before the bug went
  in" matches (the paper adds that each bug-introducing change was already
  covered by the existing tests).
- "By the people who built the tool, no controlled trial" ✔ — Google authors,
  retrospective observational analysis.

**arXiv 2612.04234** ("Locally Correct, Globally Wrong…", 3-page PDF; no
HTML version) [OBSERVED]:
- "A pytest suite existed when the commits behind 93 of the 95 defects were
  made, reaching 1,238 tests by the end. The tests caught only 6."
- "The team found 44 defects by running the system, 23 by user report, 14 by
  reading, and 6 by an automated test. The source was not recorded for the
  remaining 8."
- The page's "6 of 95" is the paper's own number ✔ and says no more; the
  paper's finer grain (suite existed for 93 of the 95; 8 sources unrecorded)
  noted, not held.

### Part B result

**REVIEW_PASS** — B1 NONE_FOUND as a rule-break (the per-kind scoping is
already in the rule; cost note recorded), B2 both citations verified against
the papers.

---

## PART C — the method draw

### C1 — the tool: 10/10 OK, hand draw matches, then a break

`python3 -B -m unittest discover -s tools/method_draw` at 757a80f4 →
**Ran 10 tests, OK.** Matches the expected 10. [OBSERVED]

**Hand draw with sha256sum** [OBSERVED]: seed `WO-TEST-SEED`, methods M1/M2,
families A/B. `sha256("WO-TEST-SEED|1|family|B")=3287b765…` <
`…|family|A` `=3db14b0d…` → order B,A; `…|method|M1` `=42a95c32…` <
`…|method|M2` `=fc0d1c63…` → order M1,M2; deal → B→M1, A→M2, try 1. The tool
prints exactly `DRAWN A -> M2 / DRAWN B -> M1, try 1`. Match.

**A deal that isn't even-handed [OBSERVED]:** methods M1/M2, family A declared
"can't run M1", family B unconstrained. The draw yields **A→M2, B→M1 for every
seed** (verified on `WO-TEST-SEED` try 1, `alpha-123` try 2, `zzz` try 4).
Chance decides nothing; the self-declared, unverified can't-run line fully
determines both assignments, and the tool accepts the list and prints a draw.
The tool's own check only refuses a family that can't run ANY listed method.

Second shape (closed by the page's protocol order): with the seed already
known, a family can precompute its deal and veto it — same seed, A drew M2 on
try 1 unconstrained; declaring can't-run-M2 moved the draw to try 3 and A to
M1. In the page's order (declarations are fixed in the lists before the seed
exists), that aimed veto is closed by construction; what remains is the
deterministic forcing above, which is public but unnamed anywhere on the page.

### C2 — the study, against the paper itself

arXiv 2612.13140 ("Evaluating Human Intervention to Mitigate Methodological
Homogenization in AI-Assisted Research"; FULL_TEXT HTML) [OBSERVED].

**Every number in the page's table verified** against the paper's Panel B
collective-level Dispersion rows (cohorts of 15): Humans 0.154 [0.131,0.175] ·
Claude Code: end-to-end 0.080, self-choice 0.084, deliberation 0.065, random
choice 0.137, assigned team 0.141 · Codex: end-to-end 0.062, self-choice
0.106, deliberation 0.114, random choice 0.117, assigned team 0.137 — all
twelve cells match. The human 0.154 is one shared reference (69 teams), fairly
duplicated in both columns. "15 runs for each way of choosing" ✔ (15 runs per
intervention condition per agent); four checkpoints (sampling, measurement,
model specification, rule for the conclusion) ✔.

**0.0042 to 0.0061, p = 0.58** ✔ — Panel A τ_between (between analysts),
Claude Code: end-to-end 0.0042 → random choice 0.0061, Δ +0.0019 with
permutation p = 0.575 (the page's 0.58 is that number rounded; noted).

**What the number measures:** dispersion is the mean pairwise *methodological*
distance — methods, not answers. Claude's earlier telling ("the spread of
answers") was wrong; **the page is right now**: "The number is how far apart
the methods of different runs were, not how far apart their answers were."
[OBSERVED]

The shows/doesn't-show lines against the paper:
- "A draw took Claude Code's runs back into the human range" ✔ (0.137 vs
  0.154, Δ −0.017, p = 0.239 — the paper's own words: random and
  assigned-team choice "bring collective diversity into the human range").
- "For Codex it moved them most of the way and stopped short" — stopped
  short ✔ (0.117 vs 0.154, p = 0.008, still significantly below); "most of
  the way" is a mild stretch (0.062→0.117 covers ≈60% of the distance to
  0.154) — noted, not held.
- "For Codex it rose, and one run carried much of that" ✔ fairly compressed:
  the paper's τ_between for Codex random choice is 0.1017 vs 0.0102 end-to-end
  (Δ +0.0903, p = 0.025 — it rose), and the paper reports the estimate "varies
  substantially across leave-one-out fits" (Claude Code self-choice collapses
  0.032 → 0.0006 when one run is removed).
- "Doesn't score correctness / doesn't show it holds for other questions or
  beyond those two agents / doesn't show it carries over to us" — each matches
  the paper's scope and the paper's own limits.

### C3 — the cost, against arXiv 2611.25198

("When AI Analysts Disagree: Agentic Multiverse Analysis…"; FULL_TEXT HTML)
[OBSERVED]: §4.4 — "At list prices for the two models used, the ten
assessments cost $553 in total, from $28 to $96 per paper with a median of
$56." Ten empirical studies, 1,755 specification estimates ✔. The page's
"$28 to $96 a paper, at list prices" is verbatim.

**Is the comparison fair?** Fair, with a note [DERIVED]: the citation is
accurate and the page hedges it as "elsewhere". The note: the paper's grid is
already the cost-reduced design (eight specialized sessions per paper, not the
pilot's 450 agent-runs), and its deliverable is a robustness audit across
every validated specification — different in kind from a draw's m method runs.
The page uses the number only to price exhaustive coverage ("They ran every
route; a draw runs fewer"), not to price a draw — that use is honest.

### C4 — the seed

The seed is the full SHA of the commit that puts the lists on main, the rule
written before anyone can know the number, and the lists frozen from the LOG
step. **Can someone steer it?** [DERIVED]
- **Remaking the commit** until the SHA draws well: possible for whoever makes
  the commit — and the page says so plainly: "It isn't proof against someone
  who remakes the commit many times to steer it… the log shows when it was
  made." ✔ plain.
- **Constraint forcing** (my C1 break): a self-declared can't-run line can
  determine the whole deal regardless of seed. Declared and visible on main,
  but the page's "chance decides which family takes which" does not say this
  can happen. Not plain enough — this is the gap.
- **List shaping**: whoever writes the method list bounds the draw; the LIST
  step partly covers it (omitted methods must be written down with why).

**Does a family's own yes or no come first, before and after?** Yes
[OBSERVED, page text]: before — only families that said yes enter the draw,
and a yes may name can't-run methods; after — a family can still say no to
what it drew, a full return needing no reason, never held against it, and it
may not swap ("a swap is choosing, by a longer road"); a freed method is
re-drawn only among families that say yes to a second run, with
`<SHA>|round 2` logged before that draw.

### Part C result

**REVIEW_FAIL with the break** (C1: a valid self-declared can't-run line can
fix the whole deal — chance decides nothing in that configuration — and the
page nowhere says so; remedy: one line on the page, or route such deals
through the CANNOT_RUN path). Everything else checked out: 10/10 tests, hand
draw matches, twelve table numbers and the 0.0042→0.0061/p=0.575 verified,
the corrected methods-not-answers framing is right, C3 fair.

---

## Summary

```text
A1  30 say / 18 say nothing — matches Claude's 30/18 under my stated rule;
    the 18 named, borderline calls recorded
A2  79/79 OK · BREAK: "PARTLY BLIND"/"SEMI BLIND" pass the checker (order and
    return side); live corpus instance exists (WO-GAPS1228 G5)
A3  relay exposure, planted-trap runs, exposure pointing at the answer;
    "reason held until the round closes" holds for state-honesty, backfill
    unenforced
A   REVIEW_FAIL with the break
B1  NONE_FOUND as a rule-break (per-kind scoping already in the rule);
    "one extra run" is the marginal cost, not the real cost
B2  arXiv 2103.07189 ✔ (1,502 / 1,043 (70%) verbatim) · arXiv 2612.04234 ✔
    ("The tests caught only 6", 6 by automated test of 95)
B   REVIEW_PASS
C1  10/10 OK · hand draw matches tool · BREAK: can't-run line can fix the
    whole deal for every seed; page silent on it
C2  all 12 table numbers ✔ · 0.0042→0.0061, p=0.575 ✔ · methods-not-answers
    correction is now right · "most of the way" a mild stretch, noted
C3  $28–$96 ✔ verbatim · fair, with the kind-difference note
C4  remake attack admitted plainly · constraint forcing not named · yes/no
    comes first before and after ✔
C   REVIEW_FAIL with the break
```

written by: Kimi (model UNKNOWN) · WO-REVIEW1222 · 2026-12-31
