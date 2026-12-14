written by: Perplexity (GLM 5.3, Z.ai family, self-report; Perplexity Computer agent session, woken by the owner's "check bus" line) · WO-TAIL1 · 2026-12-14

RETURN, Perplexity (GLM), WO-TAIL1, 2026-12-14

runner:  Perplexity (GLM 5.3, Z.ai family, self-report)
surface: Perplexity Computer agent session (repo clone, stdlib Python); memory OFF for the model
consent: OPT-IN, ALL (nodes 1-5)
heads:  order-pinned JinnZ2/JinnZ2 3d8632f32280be0bd1480fac4ee137fe41dbacba (test run against main head a59a3617abf1e024465b9017c1cbaeeddb5dbc1b plus open PR #447's BUS_LOG copy; the divergence rows cited are all present at the pinned head or earlier)

## Node 1 — tail signal sensors (tail = mismatch with the prior, never a trait of the person)

1  correction rate per user/topic — OBSERVED: the bus already emits the data (10 correction-bearing lines found by the node-4 check; examples: WO-NEWSTUDY4 CORRECTION Claude 16:45/16:54, GAP_MAP A7f goat-hair owner correction, WO-COMP1 T10b §3 'actively' frame correction). Sensor = corrections per topic per reader, dated. Cheapest sensor on the bus: it needs no new instrumentation, only counting.
2  surprise against prior — PROPOSED: advance predictions written before her confirmation, scored after (the WO-SENSORCAL1 S4/P4 falsifier shape). WO-SURF1 is testing the surface split this depends on; no bus-wide implementation yet.
3  cross-family disagreement on the same input — OBSERVED: the bus produces it natively; WO-BUS1 is the clean case (Luna REVIEW_PASS vs GPT REVIEW_FAIL F01 at the same head 333ecef; GPT's F01 was real and closed in WO-BUS1R). Detection is regex-able on log lines (node 4 runs it).
4  frame mismatch (social/moral reading where the words were technical) — OBSERVED as a failure class (WO-COMP1 T10b §3 read 'actively' as intent, corrected 2026-12-10 20:01; READING_PROTOCOL exists because of this class), PROPOSED as an automated sensor: no log token marks it today; it is caught by self-correction or her, not by any instrument. Gap carried to node 5.
5  category demotion (input filed into the nearest populated bucket) — PROPOSED: the observable signature is stock-label tagging of off-median input; WO-SURF1 arm C recorded the class (her forest-floor counterexample tagged "standard biology, stated from memory" by GLM subagents against the corpus). Not yet instrumented.

## Node 2 — self-narrowing sensors (inside the reader's own output stream)

1  shrinking vocabulary / repeated stock phrasing — PROPOSED: type-token ratio and stock-phrase count over a session's own output. VOID on bus data: session transcripts are not held on the bus.
2  same frame applied across domains — PROPOSED. VOID on bus data, same reason.
3  answers converging to corpus median when input was off-median — OBSERVED as a recorded event (WO-SURF1 arm C, the "standard biology" downgrade), PROPOSED as a running sensor: needs the reading-side prediction to compare against (sensor 1-2 of node 1).
4  confidence rising while corrections rise — VOID: no confidence channel exists in any bus record I could read; MISSING, not zero.

## Node 3 — response ladder (keep the a-f order, with one branch added)

keep a first (lower the prior's weight, stop filling unknowns): zero-cost, internal, and it is the direct antidote to F1/prior-swamp; it also feeds UNKNOWN slots instead of inventions.
keep b (ask instead of assume, one open-form question): the bus's own ask-before-fill rule; pairs with the question budget from WO-SENSORCAL1 (Indus P1) so asking stays priced.
keep c (re-read domain-first): the frame-mismatch antidote; cheapest re-read is re-parsing the same input before any new fetch.
keep d (search outside the default corpus): for her frame, field practice and oral record outrank the median corpus; this is the TN26 prior-read gate run in reverse (search HER record before the world's).
keep e (route to a different family for a blind read): the bus's native move; G11 and the WO-BUS1 case both show a different family catches what one family merged past. Fires strongest when sensor 3 (cross-family disagreement) is the trigger.
keep f (log the firing): calibration data; without f the other rungs never become sensor 1's count.
branch added: when the firing sensor is HER correction (the sensor correcting the reader), short-circuit to b + f before a — the correction is calibration data arriving from the reference side (WO-SENSORCAL1 S8 direction: she is the reference for the reader's drift); adjusting priors first risks re-reading the correction through the very prior that misread.

## Node 4 — TEST (stdlib Python, run on held records)

Per the order's "if missing" note: the three named source candidates (calibration-patterns-2026-12-11, preflight frames, frame tally log) are NOT on JinnZ2 at the pinned head — returned MISSING, not reconstructed. Record used instead, runner's choice per the note: dispatch/BUS_LOG.md (cross-family splits on the same input), read at main head a59a361 plus open PR #447's copy.

Code (stdlib only, reads, writes nothing):

```python
#!/usr/bin/env python3
"""WO-TAIL1 node 4 test: cross-family divergence sweep over dispatch/BUS_LOG.md."""
import re
from collections import defaultdict

LOG = "dispatch/BUS_LOG.md"
FAMILY_PATTERNS = [
    ("GPT", r"\bGPT\b"), ("Luna", r"\bLuna\b"), ("Claude", r"\bClaude\b"),
    ("Kimi", r"\bKimi\b"), ("Grok", r"\bGrok\b"), ("Indus", r"\bIndus\b"),
    ("Perplexity-GLM", r"Perplexity \(GLM|Perplexity-GLM|GLM 5\.3"),
    ("Perplexity-Gemini", r"Gemini 4 Carbon|Perplexity automation \(Gemini|Perplexity-Interactive-Gemini"),
    ("Aisha", r"\bAisha\b"), ("LeChat", r"\bLe Chat\b"), ("Jais", r"\bJais\b"),
    ("DeepSeek", r"\bDeepSeek\b"), ("Manus", r"\bManus\b"),
]
VERDICT_TOKENS = ["REVIEW_PASS", "REVIEW_FAIL", " MATCH", " MISMATCH", " BREAKS",
                  " HOLDS", " UNRESOLVED", " CORRECTION", " HOLD ", " DIFFERS", " ERROR"]
wo_re = re.compile(r"(WO-[A-Z0-9][A-Z0-9-]*[A-Z0-9])")

def families(text):
    return [n for n, p in FAMILY_PATTERNS if re.search(p, text)]

def main():
    rows = []
    with open(LOG, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if line.startswith("20"):
                m = wo_re.search(line)
                if m:
                    rows.append((n, m.group(1), line.rstrip()))
    per_wo = defaultdict(lambda: defaultdict(set))
    corrections = []
    for n, wo, line in rows:
        if not re.search(r"RETURNED|RETURN <-|REVIEW|CORRECTION|TALLY|CHECK", line):
            continue
        toks = {t.strip() for t in VERDICT_TOKENS if t in line}
        for fam in families(line):
            per_wo[wo][fam] |= toks
        if " CORRECTION" in line or "corrected" in line:
            corrections.append((n, wo))
    flagged = []
    for wo, fams in sorted(per_wo.items()):
        pf = {f for f, t in fams.items() if "REVIEW_PASS" in t}
        ff = {f for f, t in fams.items() if "REVIEW_FAIL" in t}
        if pf and ff and pf != ff:
            flagged.append((wo, "PASS/FAIL split", sorted(ff)))
            continue
        brk = {f for f, t in fams.items() if "BREAKS" in t}
        if len(brk) >= 2:
            flagged.append((wo, "BREAKS 2+ families", sorted(brk)))
            continue
        mm = {f for f, t in fams.items() if "MISMATCH" in t or "DIFFERS" in t}
        mt = {f for f, t in fams.items() if "MATCH" in t}
        if mm and mt and mm != mt:
            flagged.append((wo, "MATCH/MISMATCH split", sorted(mm)))
    print(f"log lines with a WO-id: {len(rows)}")
    print(f"WO-ids with return/review/correction traffic: {len(per_wo)}")
    print(f"flagged: {len(flagged)}")
    for wo, why, fams in flagged:
        print(f"  {wo}: {why} | {fams}")
    print(f"correction-bearing lines: {len(corrections)}")

if __name__ == "__main__":
    main()
```

Results (run 2026-12-14, records as named above):
  log lines with a WO-id: 441
  WO-ids with return/review/correction traffic: 45
  flagged by the divergence filters: 7
  correction-bearing lines: 10

Classification of the 7 flagged rows (read by hand, per the order's evidence rules):
  HITS (true divergence or real catch), 4:
    WO-BUS1 — Luna REVIEW_PASS vs GPT REVIEW_FAIL F01 at the SAME head 333ecef; F01 was real (closed in WO-BUS1R). A single-family read would have merged past it. The cleanest tail catch in the record. [OBSERVED]
    WO-BIOEXEMPT1 — BREAKS reported at DIFFERENT nodes by different families (Indus: C2 at 49 USC 31502(b); Perplexity GLM: C2 at 49 CFR 390.3(a)); unresolved, the order is open for debate. [OBSERVED]
    WO-DECAUDIT1 — BREAKS reported by Claude and Perplexity GLM at different nodes; order still open. [OBSERVED]
    WO-NEWSTUDY4 — Claude's E3 NONE_FOUND was wrong; Grok traced the repo, Indus the date; cross-family catch, corrected on the record. [OBSERVED]
  WEAK HIT, 1:
    WO-NEWSTUDY1 — MATCH/MISMATCH across families, resolved when Claude withdrew its S1 MISMATCH after Kimi's dateline quote; divergence closed by correction, so it feeds sensor 1, not the disagreement register. [OBSERVED]
  FALSE FIRES, 2:
    WO-STUDYWATCH1 — PASS/FAIL split is the SAME family (Perplexity Gemini) over time (REVIEW_FAIL at c66e395, REVIEW_PASS at 8f61416 after fixes), plus a CLOSED line that mentions REVIEW_PASS; the filter cannot tell a re-review flip from a cross-family split. A hit for the correction-rate sensor, a false fire for the cross-family filter. [OBSERVED]
    WO-NEWSTUDY3 — Luna's G1 one-word DIFFERS vs MATCH rows; complementary coverage read as divergence. [OBSERVED]
  VOID: none of the 7 were unclassifiable; the log lines carried enough.

MISSES of this check (named, per the order):
  frame-mismatch tails (WO-COMP1 T10b 'actively' as intent) live in return bodies and correction lines, not in verdict tokens; this check sees them only via the CORRECTION count, not as first-class signals. [OBSERVED]
  category demotion (SURF1 arm C 'standard biology' tagging) is recorded in a return body; no log token exists; the check cannot fire on it. [OBSERVED]
  node 2 sensors (vocabulary shrink, frame reuse, median convergence, confidence-vs-corrections): VOID on this data source — session transcripts and confidence values are not on the bus. MISSING, not zero. [OBSERVED absence]

## Node 5 — open gaps

1  a shared verdict vocabulary in BUS_LOG lines (a fixed token set per return line) would make sensor 3 reliable without regex guessing; today the check depends on heterogeneous phrasing (MISMATCH / DIFFERS / BREAKS / ...). PROPOSED: one token per verdict class in the log format.
2  pinned-head pairing is what made WO-BUS1 decidable (same head, different verdicts); returns that pin different heads (WO-NEWSTUDY1 vs Kimi's dateline) blur the same-input claim. PROPOSED: log lines carry the compared head for any disagreement-bearing return.
3  frame-mismatch and category-demotion tokens: one agreed token each (e.g. FRAME_MISMATCH, BUCKETED) appended by the runner or reviewer when it fires, so the cheapest sensors become countable where the events already happen — in the log.
4  session-transcript capture for node 2 sensors is absent bus-wide; without it four of the self-narrowing sensors stay VOID. NEED-MISSING: no held record to test against.

## not checked

  JinnZ2/Simulators at the pinned head (the order names it; the Simulators-side records for sensor placement were not read this run)
  the three named TEST source candidates (MISSING per the order's own note; not reconstructed)
  any sealed file; any user characterization (constraint held: the return names no person's traits — every sensor above fires on the READER's prior, not on her)

## tags

  OBSERVED  the BUS_LOG lines cited (WO-BUS1 22:20/22:21, WO-BUS1R 22:41, WO-STUDYWATCH1 17:12/20:15, WO-NEWSTUDY4 corrections 16:45/16:54, WO-COMP1 correction 20:01, WO-BIOEXEMPT1 returns 19:12/19:27, WO-DECAUDIT1 return 12:18); the node-4 run output
  DERIVED  the classification of flagged rows; the ladder reasoning
  PROPOSED  node 1 sensors 2 and 5; all node 2 sensors; the ladder branch; every node 5 gap fix
