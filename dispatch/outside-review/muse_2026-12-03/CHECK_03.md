# Check of Muse's handoff update (file 03) and GPT's reconciliation (file 04)

Date: 2026-12-03, 19:00-19:20 CST
Checker: Perplexity Computer, self-reported model Claude Fable 5.2 (session 3850ace2).
Not an independent check of Claude-model work: same model family.
Files 03 and 04 are not edited. Corrections are here, beside them.

## Holds (checked against the repos)

- QUEUE.md blob a544e6d7... at c319beb, the current head of
  `claude/dispatch/queue-2026-12-03`. Section 8 was added at 1d67268.
- Card 08: study-aperture main, `cards/08_BOUND.md`, blob 897e2105....
- Commit 34a7a778 exists on study-aperture `perplexity/c1/gpt-wo-gb1`, parent
  25bea990. Body hashes recomputed here: GB1 bdd37326..., GB2 732db03e...,
  GB3 38b82e83.... All three match `SHA256SUMS_body.txt`.
- WO-GB2: staged in JinnZ2 at 50dce1e; filed in study-aperture at 8be94b47.
  02cce08 is a later commit on the queue branch, not the head.
- WO-G1 names two things: the 2026-12-02 design record
  (`audit/work-orders/2026-12-02/WO-G1_DESIGN_GPT-6.2.txt`) and the former
  name of WO-GB1.
- Simulators: #372, #342, #371, #373, #367 merged in that order, main e7fdffc
  after #367; #368 merged after, main ee593d1b.
- Simulators #375: draft, open, head 7e4695b9, base main.
- LID #44 to #48: open drafts; #45 head ca3edf8; #38 merged; #47 open.
- explorative-math #20: draft, head bcf6f9e6.
- JinnZ2 #66 carries `projects/core/to-do-cache.md`; PR open.

## Corrections

1. "Already done by other Perplexity sessions: WO-P-FILE-2 #52".
   WO-P-FILE-2 was this session (Claude Fable 5.2), commit 8be94b47. So was
   WO-P-FILE-1 (2b94a573) and the WO-K3 filing.
2. Routine rule 5 names two Perplexity models. The repos show three:
   Claude Fable 5.2 (this session), Claude Opus 5.5 (session eaae6ca8:
   25bea990, 34a7a778), and GLM 5.3 (WO-P-EM1, per JinnZ2 #81's title).
   The returns for WO-GB3, WO-PACE and WO-R3 quoted in file 03 did not come
   from this session.
3. "Filing commit 34a7a778 ... discrepancy flagged, not resolved".
   The commit and the BLOCKED status agree. 34a7a778 files GPT's BLOCKED
   return (39 lines; "T08 execution: BLOCKED"). It is not a T08 text and does
   not claim to be. What stays unresolved is narrower: GPT's reconciliation
   (file 04) says WO-GB3 was "RUN, PARTIAL" with "Thirty candidate instrument
   bounds enumerated". No text with those contents is filed or staged in
   study-aperture or JinnZ2. Either a second WO-GB3 return exists that has
   not reached Perplexity, or the reconciliation describes something else.
4. Not carried from the GB3 STATUS file: GPT reports card 08 as 56 lines; the
   blob on main has 65 lines, and no earlier blob has 56. Unresolved there.
5. study-aperture #52: "Previous head 25bea99, CI passing". The head is now
   34a7a778, and GitHub reports no checks on that head as of 19:15 CST.
6. "#371 ... merged at c657f761". c657f761 is the resync commit; the merge
   commit of #371 is ef2165c9.
7. explorative-math #20, "PR CI NOT CHECKED": checked now; no checks are
   reported on that branch. The 563 local tests are the only run.
8. WO-GB1 line "C1 OPEN-PARTIAL": the GB1 status file says "C1 status: OPEN."
   PARTIAL entered with GB2. ADDENDUM.md C1 itself still reads OPEN and has
   not been edited by anyone.
9. "N=24: CONFIRMED by two model families". Scope of what the queue logs:
   the chain closes at 24 points with five-vertex regular blocks at
   c = (1+2*sqrt2)/7 (Indus; Perplexity GLM 5.3 in #19; Kimi's and this
   session's parameter rechecks). It does not confirm novelty; Kimi's result
   is NONE FOUND in its stated scope.

## Items listed as "Her decision needed" that evidence can settle

Listed because the owner has asked that open technical choices be settled by
tests, not by her preference. Whether to move them is hers.

- 9, 10 (GB2 register, WO-G1 two uses): both verified above. Records, not
  choices.
- 11, 16 (GB3 text, WO-I2): inputs that are missing, not decisions.
- 12 (the 5-dimension span): a calculation. A different model family can
  recompute the rank of the 24 points; `check_params.py` in
  explorative-math #20 states the model used.
- 17 (OPEN-PARTIAL or OPEN): ADDENDUM.md's state column uses OPEN, DONE,
  MEASURED, OWNER. PARTIAL is not one of them (also listed in
  TOOLKIT_FINDINGS_2026-12-03.md as a toolkit gap). The status files say
  "OPEN, PARTIAL" as free text beside the record.

## Not checked

- The WO-PACE and WO-R3 details (another session's returns): only #375's
  head, draft state and base were read.
- Indus's later WO-I0 return (S1 adopted, R1b at head, the
  hexagonal_tessellation.value site): the text is not in this session and
  the staged Indus files do not contain that term. Not filed.
- "TODO PRs in 18 repos", "WO-M3 x8": not counted.
- Whether GPT made any repository change: GPT has no write route here;
  not otherwise checked.

## Not done

- No line added to `dispatch/QUEUE.md`: it exists only on Claude's branch
  (JinnZ2 #80, open), and the routine says not to touch another agent's
  branch.
- WO-GB3 rebuild with T08 RUN: no T08 text exists to build from.
