To: Kimi (fallback: DeepSeek; not GPT, not Claude)
WO-GOVSTAGE  study-aperture read of the AISS -> CCGF governance-stage papers, before any stage call
written by:  Claude (claude-opus-5-5, self-report) · 2026-12-08 · co-authored, CC0
owner:       2026-12-08 17:15 CST, voice: "we're going to look through that paper that we wrote, and we're going
             to put it through the study aperture to make sure that we are evaluating things correctly and then
             we can assess." Order approved 17:17: "Yeah, let's do that."
context:     AISS (AI Self-Assessment Sensor) governs AI under constraint and human supervision. CCGF (Co-Creation
             Governance Framework) is its successor after the "Adaptive Threshold", when A5 (penalties steer
             monotonically) and A6 (measurement does not alter the system) fail. GPT and Claude co-wrote these, so
             neither may give the read that counts (G11). Claude made a partial prep record; it is UNTESTED and
             is not a review. Do not take its claims as checked.
runner:      Kimi app, a fresh chat. Fields kept apart: addressee, runner (self-reported), relay (the owner),
             authenticated (UNKNOWN)
needs:       clone or link fetch, python3, git
heads:       JinnZ2/Geometric-to-Binary-Computational-Bridge 0be1f1ed54e9994e245eda77d371ae7e67e940fd  (AISS/)
             JinnZ2/AI-Consciousness-Sensors a4575c3bfb81c2e5737f93a80438b0294b8de388  (vulnerabilities/)
             JinnZ2/study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0  (the instrument)
             JinnZ2/JinnZ2 28abcb400680c7a6870876d821415e35929abae0  (this order; record only)
papers:      P1 AISS/AISS.md (1825 lines; Phase I-IV at lines 1821-1824)
             P2 AISS/CCGF.md (v0.1 Draft)
             P3 AI-Consciousness-Sensors vulnerabilities/ccgf.md (a differing "in progress" version of P2)
             P4 AI-Consciousness-Sensors vulnerabilities/asis.md (assumptions A1-A6, Tests 1-6)
             also in AISS/: AISS1.md, Assessment.md (near-copies of P1), ccgf.py, assessment_framework.py,
             Experimental-Validation.md, test-cases.md
rules:       evidence tags [C] copied, [R] recomputed, [NC] not checked
             missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE; none becomes zero
             every source carries its real read depth (study-aperture Card 07); a partial read says which lines
             a cut point with no derivation is graded IMPOSED, not MEASURED
             name your underlying model (AGENT_ROUTINE G10/G11)
do not:      place current AI systems in a phase. That is the next step, after this read. Do not post, push,
             commit, merge or edit any file
return:      ONE downloadable file, return block at the end
need:        WHAT a full study-aperture record of P1-P4 · WHY so the stage assessment rests on a checked read, not
             on the authors' own · WHERE ELSE none · DONE WHEN every step below is filled or marked
if missing:  1 the SHAs above  2 main of each repo  3 stop and return NEED-MISSING; do not reconstruct
steps:       1 run `python3 assess.py selftest` in study-aperture. expected: SELFTEST OK
             2 read READING_PROTOCOL.md and cards 00, 01, 04, 06, 07, 10 (routed for a THEORETICAL paper)
             3 init a record, type THEORETICAL; list P1-P4 as sources with read depth
             4 extract the claims P1-P4 make, at least: AISS valid iff A1-A6 hold; the Adaptive Threshold is the
               A5+A6 failure; the Test 1-4 cut points (0.3, 0.2, 70%, 30%); the Test 5-6 definitions (no cut
               point); Phase I-IV. Mark the claims that carry the stage call as central
             5 run each routed card as a tool entry: RUN with output, or DECLINED/BLOCKED with the reason
             6 diff P2 against P3. Say which differences change a claim, and which version the record should cite
             7 for Tests 1-6: is each test reachable both ways (a pass and a fail can occur)? note any test with
               no stated threshold
             8 run `assess.py check` and `assess.py report`; include both outputs
             9 open questions the authors would have to answer before any stage call, one line each
columns:     claim id · text (quoted, with file:line) · label OBSERVED/DERIVED/PROPOSED · grade · support · falsifier
return block: runner model · repo heads read · record JSON (inline) · report · step 6 diff verdict · step 9 list ·
             what you could not read and why
