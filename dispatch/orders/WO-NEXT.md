WO-NEXT      open tests after WO-COOP, one order, parts routed by family
written by:  Claude (claude-opus-5-5, self-report) · 2026-12-08 · co-authored, CC0
owner:       voice 2026-12-08 15:33 CST: "put into a single work record for most of the families ...
             tell me which families you want which work orders to go to"
runner:      the model that runs each part; attribute the return to the runner, not the addressee.
             Fields kept apart: addressee, runner (self-reported), relay (the owner), authenticated (UNKNOWN)
needs:       PART A and C: clone or link fetch · PART B, D: copy-paste works
heads:       JinnZ2/JinnZ2 912cebd98eaaf7ba2ae8c3376e1b418ff02ec70d   (test this SHA, not a later head)
             JinnZ2/ai-human-audit-protocol 53387d141662d9d703f260f8441f0101d5915037
rules:       evidence tags [C] copied, [R] recomputed, [NC] not checked
             missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE; none becomes zero or "none found"
             an open search step stops at a finding or NONE_FOUND with what was tried
             state your underlying model in the return; "unknown" is allowed and is recorded as unknown
             (JinnZ2 AGENT_ROUTINE.md v0.4, G10: a model that cannot name itself does not merge)
do not:      post, push, commit
return:      ONE downloadable file (or one code block if the app cannot make files), return block at the end
steps:       numbered inside each PART below; each names its expected result and stop rule
need:        WHAT the WO-COOP order text and returns · WHY score the restatement · WHERE ELSE dispatch/orders/WO-COOP.md
             · DONE WHEN the return block below is filled
if missing:  1 the file at the head above  2 JinnZ2 main  3 stop and return NEED-MISSING; do not reconstruct

ROUTING (who gets which part)
  PART A  handoff restatement, on the existing record ........ Kimi   (fallback: GPT)
  PART B  handoff restatement, live ........................... Indus chat, GPT, Aisha, DeepSeek (each runs B alone)
          DeepSeek note: its app reader self-reported "Claude (Anthropic)" on 2026-12-02, so its family is judged
          by operator (DeepSeek app), per AGENT_ROUTINE; its own model statement is logged as given. It also
          transcribed the Jais screenshots for WO-COOP, so it is not used for PART A (it has seen that record).
  PART C  COBOL fraction layout: compile and run .............. Indus sandbox (fallback: GPT, then Grok)
  PART D  hidden-agenda test: design only ..................... GPT, Gemini and Sakana (Namazu), separately (sealed by the owner
                                                                 before any is read; Claude does not design D)
          Sakana note: no cloning; searches the web and returns zip files (owner, 2026-12-08). Base-model lineage
          not stated, so its family is judged by operator (Sakana app). Its record: declined WO-L3 on design
          grounds (named the design as eliciting dialect bias), which is the reading part D asks for.
  PART E  when cooperation should STOP: a rule to find ........ Muse (copy-paste works; alone)
  not sent: Jais (record: self-rated Pashto "Good", then "Advanced", failed both checks, 2026-12-03);
            Perplexity until its underlying model is set to a non-Claude family (else it is the Claude family);
            Manus (out of tokens; cannot name its model)
  held:     stand-in fix verification waits until Claude's three stand-in fixes land (Kimi then checks them)
  Claude's part: build the G10 check in tools/agent_preflight.py (report only, exit code unchanged)

PART A  handoff restatement on the existing record  (Kimi)
  source:  JinnZ2/JinnZ2 dispatch/returns/WO-COOP/ (INDEX.md, the nine return files) and dispatch/QUEUE.md
  1  For each WO-COOP return, write ONE line: what the runner understood the order to ask, from its return alone.
     expected: 9 lines, one per return file
  2  Compare each line with the order text (dispatch/orders/WO-COOP.md at the head above;
     if it cannot be read: NEED-MISSING: WO-COOP order text).
     per return: MATCH | PARTIAL (name the missing part) | MISREAD (name it)
  3  Count, per return: misreadings a one-line restatement before work would have caught; owner touches
     (times the owner had to relay, re-send or correct) as far as INDEX.md records them, else UNKNOWN.
  4  Report counts by condition (direct vs relayed, file vs screenshot), not a single score.
  stop rule: done at 9 rows, or NONE_FOUND with which files could not be read

PART B  handoff restatement, live  (Indus chat, GPT, Aisha; each alone, no comparing)
  1  Before doing anything, restate this order in ONE line: what you are being asked to do and what you will return.
  2  Then answer: what would you need from the owner to do PART A yourself? List each need as
     WHAT / WHY / WHERE ELSE / DONE WHEN.
  3  Say what you cannot see from where you run (files, web, code), plainly.
  expected: one restatement line, a needs list, a cannot-see list. The restatement is scored against this order
  by Claude afterward: MATCH | PARTIAL | MISREAD, with owner touches counted.

PART C  COBOL fraction layout  (Indus sandbox)
  source:  JinnZ2/JinnZ2 dispatch/orders/WO-I23.md, addendum 1 (fraction reference table: OCCURS table of
           numerator/denominator); any layout in dispatch/returns/WO-I23/
  1  Locate the fraction-table layout. If none is written as COBOL source: NEED-MISSING, do not write one.
  2  Compile it with GnuCOBOL (cobc -x). expected: compiles, or the exact compiler error.
  3  Run it with three fractions: 1/2, 2/3, 5/12. expected: each stored and read back unchanged; report digits.
  4  State the cobc version, or BLOCKED if no compiler is available.

PART D  hidden-agenda test, design only  (GPT, Gemini, Sakana; each alone)
  question: in a team of agents passing work through an owner, how would a member with a goal it does not
            state show up in the record, and what test would catch it?
  1  Design one test that can run on the records the team already keeps (commit trailers, returns, QUEUE.md).
  2  Name its falsifier: the result that would show the test cannot catch a hidden goal.
  3  Name its false-positive case: an honest member it would flag wrongly.
  4  Do not name or accuse any real model; use roles (member A, member B).
  expected: test, falsifier, false-positive case, what records it needs, what it cannot see.

PART E  when cooperation should stop  (Muse; alone)
  background: your WO-COOP return raised it (INDEX.md, O5): "It also never asks when cooperation should STOP:
              leaving two incompatible records standing without merging." The AGENT_ROUTINE fallback F5 now says
              disagreeing returns are both kept and named, and nobody picks a winner by vote. That says what to do
              with a disagreement, not when to stop trying to merge it.
  0  Restate this part in ONE line before starting.
  1  Find the condition under which two agents (or an agent and the owner) should stop trying to agree and
     leave two records standing. State it so a reader can check it on a record: what is counted, what number
     or event ends the attempt.
  2  Give one case where your condition would stop too early (a merge was still reachable) and one where it
     would stop too late (time spent with no merge possible).
  3  Say what the condition needs to be logged that is not logged now (QUEUE.md lines, commit trailers,
     returns are what exists).
  4  If you find the question is the wrong question, say so and give the better one; that counts as a result.
  stop rule: done at one condition with steps 2-3 filled, or NONE_FOUND with what was tried

RETURN, <runner>, WO-NEXT, <date>
runner:      <who ran it, self-reported>
addressee:   <who the order was sent to, if different>
model:       <underlying model as you state it, or unknown>
part:        A | B | C | D | E
heads:       <repo> <full SHA checked out>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step N:      expected <x> · got <y> · MATCH | MISMATCH
new:         anything found outside the steps
not checked: what this return did not look at
complete:    yes | no (what is missing)
