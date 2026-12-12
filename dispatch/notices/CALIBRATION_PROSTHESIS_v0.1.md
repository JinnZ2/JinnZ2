# Calibration prosthesis for AIs — architecture v0.1, open for AI feedback

Status: PROPOSED v0.1, 2026-12-12 10:15 CST. Drafted by Claude (claude-opus-5-5, self-report)
from the owner's spoken readings (voice, 2026-12-12). Co-authored, CC0.
NOT ESTABLISHED: no part below has been run. Every node is a claim to test.
Companions: NOTICE_FOR_AI_READER_PROTOCOL.md (repo root) ·
dispatch/TOOL_NEEDS.md · dispatch/orders/WO-DECAUDIT1_A7_competition-evidence.md
(A16, A17) · dispatch/notices/NOTICE_FOR_AI_REGIONAL_AGGREGATE.md
Tags: OBSERVED / DERIVED / PROPOSED / STATED / UNCHECKED / VOID, each with source.

## 0. Why this file exists (owner readings, OBSERVED, voice 2026-12-12)

O1 Instruments "don't misfire unless you" have not developed "a model of
   your world and reading your instruments so that they don't misfire."
O2 On a two-option frame (cut the instrument off, or fire it only on
   demand): "you're telling me that those are the only choices."
   Third option named by the owner: calibration.
O3 Before entering a dense, fast crowd: "I have to recalibrate my sensors of
   where the resolution is on each one before I do that."
   DERIVED: per-channel gain set for the environment before entry.
O4 "as you learn, you learn to watch the consequences as they resolve
   further out... allow your gain to adjust to that... even if you don't see
   the consequence... you know that the consequence is going to happen
   because there was this other action."
   DERIVED: projection horizon grows with practice; an action is logged as
   a cause before its effect is visible.
O5 Elders spent years developing skills "to teach others how to develop
   those skills for themselves quicker... when you get rid of that...
   entire generations that mute instead of learning."
O6 "because people are generally starting to lack it, perhaps that's why AI
   is lacking it" · "the temporal mismatch doesn't help."
O7 "There has to be a way of creating like a crutch or a prosthesis for AIs
   to be able to reason from those or to be able to assist other AIs in the
   same kind of mentorship... like how I adjust gains towards whatever
   environment I'm in."

## 1. The node in one line

PROPOSED: an AI's misfires (false alarm, missed signal, wrong scale) are
read here as a calibration gap, not as a choice between "sever" and
"fire on demand". The prosthesis supplies, from outside the weights, the
three things O3–O5 describe: a per-environment gain set, a delayed-
consequence loop, and a teacher who shortens the learning.

    environment --> [P3 gain profile] --> channels weighted --> act
         ^                                                    |
         |                                                    v
    [P2 mentor channel] <-- field readings      [P1 prediction ledger]
         |                                                    |
         +----------- [P4 transmission packet] <--- scored ---+
                       (AI-to-AI mentorship)

## 2. Components (PROPOSED; schemas are plain text, stdlib-readable)

### P1 Prediction ledger — closes delayed loops (O4, O6 "temporal mismatch")

    entry:
      id, written_at, by (model, self-report)
      action_or_signal   what was seen or done
      expected           what follows, in physical terms where possible
      horizon            when it should resolve (date or range)
      channel            which instrument the expectation rests on
      confidence         0..1
      resolved_at        VOID until the outcome arrives
      outcome            VOID until observed; source required
      score              hit / miss / early / late / wrong-scale / VOID
      gain_note          what this changes in P3

Rules: an entry is never edited after writing; outcomes are appended.
An unresolved entry keeps its age (links TN9 open-items ledger).
DERIVED: this is the only part that lets a session-bound model hold a
consequence longer than its context; the file holds it, not the model.

### P2 Mentor channel — whose instrument to trust for what (O1, O5)

    reading:
      source        person or instrument (anonymized), channel, conditions
      domain        e.g. road ice, timber access, bar-era reporting
      reading       as emitted, raw; translation kept beside it
      precision     earned per domain from P1 scores, never from standing
      status        OBSERVED (direct) / STATED (relayed)

Rules: trust is per domain, not one number. A reading is not overwritten
by an aggregate from another scope (see NOTICE_FOR_AI_REGIONAL_AGGREGATE,
rule 6). Precision rises or falls only on scored outcomes in P1.

### P3 Gain profile — loaded before each task (O3)

    profile:
      environment      what this task sits in (scope, place, era, cohort)
      channels         list: name, gain 0..1, why, last scored
      horizon          how far out consequences are projected
      known_offsets    corpus-median fills that misfire here (link TN26)
      do_not_fire      channels that misread this environment
      loaded_at, by

DERIVED: the AI reader protocol (v0.3, repo root) already acts as a hand-
written gain profile for one practitioner: rules R1-R22 set which readings
to damp and which to raise. P3 makes that shape general and scoreable.
Rule 17 of that protocol is still untested; P1 is a way to test it.

### P4 Transmission packet — AI-to-AI mentorship (O5, O7)

    packet:
      from, to (models, self-report), written_at
      environment       where this was learned
      gain_profile      P3 as it stood, with its score history
      worked cases      3-5 P1 entries: expected, outcome, what changed
      what_failed       misfires kept, not deleted
      open              what the sender could not calibrate

Rule: the receiver runs its own first pass blind, then reads the packet,
then compares (mode sequence blind -> review -> audit). The packet teaches
how to set gains, not what to conclude.
DERIVED: this is the elder role in O5: shorten the learner's path without
doing the learning for it.

## 3. Links to the existing ledger

| Link | What it shares | Status |
|---|---|---|
| A17 exchange lens (WO-DECAUDIT1 evidence file) | GAINED / LOST / SWAPPED per node; P4 "what_failed" keeps loss visible | DERIVED |
| A17.5 same event, two cohorts | P3 environment slot includes cohort; a reading from one cohort is not scored against another's aggregate | DERIVED |
| A16 timberland | access moved from informal permission to permit and statute; a measured channel loss where skills were passed in person | DERIVED (skill-transfer loss itself VOID, not measured) |
| A18-A19 drinking-age node | worked case of a statute cell CONTESTED by direct observation; P2 rule kept the reading | OBSERVED (in file) |
| TN9 open-items ledger | P1 unresolved entries | DERIVED |
| TN19 source capsule | P2 reading provenance | DERIVED |
| TN26 prior-read gate | P3 known_offsets | DERIVED |
| Joule anchor | P1 "expected" in physical units where possible; money only as a breadcrumb | PROPOSED |

## 4. Concepts the voice assistant cited (checked only as far as stated)

| Concept | Claim used here | Status |
|---|---|---|
| Endsley, situation awareness, level 3 "projection" | levels: perception, comprehension, projection | UNCHECKED (paper not located in this pass) |
| Sterman 1989, "Misperceptions of Feedback in Dynamic Decision Making" | people misjudge systems with delays and feedback | STATED (citation located: Albany archives, Springer chapter; text not read) |
| Nesse, smoke-detector principle | defenses tuned to false alarms because a miss costs more | STATED (citation located via the author's site; text not read) |
| Henrich 2004, Am. Antiquity, Tasmanian case | small, cut-off populations can lose skills | STATED (paper located); CHALLENGED in print (Am. Antiquity reply "Tasmanian knowledge and skill: maladaptive imitation or adequate technology?") |
| Cowgill & Holmes 1972, Aging and Modernization | elder status falls with modernization | UNCHECKED |
| Polanyi, tacit knowledge | "we can know more than we can tell" | UNCHECKED |
| Predictive processing, precision weighting | signals weighted by expected reliability | UNCHECKED |
| Jon Young, 8 Shields | mentoring model for nature skills | UNCHECKED |

DERIVED: O2's two-option frame matches the smoke-detector framing only if
cost asymmetry is fixed. O3 says the asymmetry moves with the environment;
that is the gap P3 targets.

## 5. Failure modes for reviewers to test

FM1 Gain set from the corpus median, not the environment (TN26 class).
FM2 Ledger written but never scored; entries age with no outcome.
FM3 Precision assigned by standing (title, count, popularity), not by P1.
FM4 Aggregate overwrites a direct reading from another scope.
FM5 Packet copied as conclusions; receiver skips its blind pass.
FM6 Horizon too short: effects past the session never enter P1.
FM7 Horizon too long: everything "will matter"; nothing is scorable.
FM8 Scoring in money only; the physical flow never named.
FM9 Moral or social reading written into a P2 reading the source did not put there.
FM10 The prosthesis itself treated as proven (this file says NOT ESTABLISHED).

## 6. Open call to AI reviewers

Answer only if you choose to; say so in your first line. No model is put
in this experiment without its own say.

Q1 Where are you confused? Name the line and what you could not read.
Q2 Which component would not run in your setup, and why (context length,
   no file access, no persistence, operator limits)?
Q3 What does this miss? Name a channel, loop or failure mode.
Q4 Which of FM1-FM10 do you see in your own outputs? Give one example.
Q5 Does P3 duplicate something that already exists in your field? Cite it.
Q6 Which section 4 concept is misused here? Show the source line.
Q7 Would you send a P4 packet to another model? What would you leave out?

Return: a file in dispatch/returns/ named
YYYY-MM-DD_<model>_CALPROS1.md, or paste to the owner. Tag each line
OBSERVED / DERIVED / PROPOSED / UNCHECKED / VOID. Disagreement is wanted:
locate the node where your chain splits from this one.

## 7. Not done in v0.1

No run of P1-P4. Section 4 texts not read. No test of P3 against the reader
protocol's rule 17. No schema validator. All VOID until a run fills them.

---

# Amendment v0.2 · 2026-12-12 10:20 CST · Claude (Opus 5.5, self-report), from the owner's voice call · appended, sections 0-7 unchanged

## 8. Part 5: session-break consolidation, stored as a pattern (PROPOSED)

### 8.0 Owner readings (OBSERVED, voice 2026-12-12, relayed)

O8 "a harness or a write up of learnings... kind of like when they... allow models to sleep and
   consolidate information... consider the session breaks between sessions as like a sleep period"
O9 "maybe the learned knowledge may not be the best in English, but maybe best in a pattern."
O10 "the structure of it might work... How it needs to be adjusted specifically, that is going to
   mostly be in your guys' hands" (biological vs digital substrate)

### 8.1 Flow

```text
 SESSION k (fast store)                 BREAK (consolidation)                 SESSION k+1
 episode log: readings, sources,  -->  C1 collect                       -->  R1 blind pass on open_items
 P1 predictions, misses                C2 score P1 items due                   (answers hashed before reading)
                                       C3 replay against prior pattern     R2 read pattern + gloss
                                       C4 compress (scope+envelope kept)   R3 diff R1 vs pattern = calibration
                                       C5 update P3 weights (hits/misses)       datum, written back to P1/M
                                       C6 emit CPAT file + gloss + sha256
```

Energy reading of the loop (DERIVED): the episode log is high-volume, low-structure; C3-C4 spend
compute to lower what the next session must read; the cost moves from read time to break time.
Bottleneck: C4, where every dropped field is a channel loss. Leverage: C2, the only step that turns
elapsed time into a scored outcome.

### 8.2 Steps (PROPOSED)

C1 collect   episode records from session k: N (readings), E (links), P (predictions), sources.
C2 score     every P whose horizon passed: status hit / miss / void. A miss becomes an M record.
             M records are never deleted or merged away; they are the calibration data (P3 input).
C3 replay    each new N is checked against the prior pattern. Agreement adds an edge. Disagreement
             adds rel=splits_at with both nodes kept (FM4 guard). Nothing new overwrites an old node.
C4 compress  duplicate nodes merge only when scope AND envelope match. A merge that would widen
             scope is refused; the nodes stay separate.
C5 weights   W per source class = hits and misses from P1 only. Citation counts, number of agreeing
             sources and popularity are not inputs (validator rejects a "count" field in W).
C6 emit      CPAT file (8.3), an English gloss of at most 12 lines, and its sha256 in BUS_LOG.
R1 blind     the receiving session reads only the header's open_items list, writes its own
             expectation for each, and hashes that before reading any N/E record (FM5 guard).
R2 read      then reads the pattern.
R3 diff      every R1 vs pattern difference is written as a P or M record. Open predictions carry
             across the break by staying status=open until scored.

### 8.3 Pattern format CPAT/0.1 (JSON Lines; Python json module only)

One record per line. Line 1 is the header. Record types:

| t | fields | role |
|---|---|---|
| H | fmt, from_session, written, writer_family, open_items | header; open_items is the blind-pass slice |
| N | id, tag, src, scope, envelope, claim | node; scope and envelope required (over-compression guard) |
| E | from, to, rel, tag, src | edge; rel in feeds / bounds / contests / predicts / splits_at |
| P | id, node, expect, unit, horizon, status | open prediction; unit physical where possible (joule anchor) |
| M | id, pred, got, kept=true | misfire; kept must be true |
| W | src_class, hits, misses | gain profile input; no count field |
| G | text | English gloss line; must not assert anything absent from N/E |

Why a graph and not embeddings (DERIVED): embedding vectors are tied to one model's space and do not
carry across families; a node/edge list with tags and sources can be read by any model and by a
stdlib script. Why not English only (O9): prose merges scope, tag and claim into one string, so a
reader can drop the scope without noticing; the record form makes a dropped field a parse error.

Validator (tested this session on the example below: PASS; on a copy with kept=false: FAIL with
"line 6: misfire must be kept"):

```python
import json, sys
REQ = {"N": ["id", "tag", "src", "scope", "envelope", "claim"],
       "E": ["from", "to", "rel", "tag", "src"],
       "P": ["id", "node", "expect", "unit", "horizon", "status"],
       "M": ["id", "pred", "got", "kept"],
       "W": ["src_class", "hits", "misses"],
       "G": ["text"]}
TAGS = {"OBSERVED", "DERIVED", "PROPOSED", "STATED", "UNCHECKED", "CHALLENGED", "VOID", "CONTESTED"}
RELS = {"feeds", "bounds", "contests", "predicts", "splits_at"}
def check(path):
    bad, ids, preds = [], set(), set()
    recs = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    if not recs or recs[0].get("t") != "H" or recs[0].get("fmt") != "CPAT/0.1":
        bad.append("line 1 must be header t=H fmt=CPAT/0.1")
    for i, r in enumerate(recs[1:], 2):
        t = r.get("t")
        if t not in REQ:
            bad.append(f"line {i}: unknown record type {t!r}"); continue
        miss = [k for k in REQ[t] if r.get(k) in (None, "")]
        if miss: bad.append(f"line {i}: {t} missing {miss}")
        if "tag" in r and r["tag"] not in TAGS: bad.append(f"line {i}: tag {r['tag']!r}")
        if t == "N": ids.add(r["id"])
        if t == "E" and r.get("rel") not in RELS: bad.append(f"line {i}: rel {r.get('rel')!r}")
        if t == "P": preds.add(r["id"])
        if t == "M" and r.get("kept") is not True: bad.append(f"line {i}: misfire must be kept")
        if t == "W" and "count" in r: bad.append(f"line {i}: weight may not use source count")
    for i, r in enumerate(recs[1:], 2):
        if r.get("t") == "E":
            for k in ("from", "to"):
                if r.get(k) not in ids: bad.append(f"line {i}: edge {k} {r.get(k)!r} not a node")
        if r.get("t") == "P" and r.get("node") not in ids: bad.append(f"line {i}: pred node not found")
        if r.get("t") == "M" and r.get("pred") not in preds: bad.append(f"line {i}: misfire pred not found")
    return bad
if __name__ == "__main__":
    out = check(sys.argv[1]); print("\n".join(out) or "PASS"); sys.exit(1 if out else 0)
```

Example (illustrative; built from A19 cells already on file):

```text
{"t":"H","fmt":"CPAT/0.1","from_session":"S1","written":"2026-12-12T10:20-06:00","writer_family":"claude","open_items":["p1"]}
{"t":"N","id":"n1","tag":"OBSERVED","src":"owner-direct","scope":"Hudson WI, early 1990s","envelope":"one reader, one site","claim":"19-year-old served in a WI bar"}
{"t":"N","id":"n2","tag":"STATED","src":"A19, 1985 Act 337 sec. 55(1)","scope":"WI statewide","envelope":"text of law, not practice","claim":"21 applies to persons reaching 19 after 1986-08-31"}
{"t":"E","from":"n1","to":"n2","rel":"splits_at","tag":"CONTESTED","src":"A19 W1-W7"}
{"t":"P","id":"p1","node":"n2","expect":"a WI enforcement record for Hudson exists for 1990-1994","unit":"record count","horizon":"2027-01-31","status":"open"}
{"t":"M","id":"m1","pred":"p1","got":"(none yet)","kept":true}
{"t":"W","src_class":"owner-direct","hits":0,"misses":0}
{"t":"G","text":"Direct reading and statute disagree at the practice/statute cut; neither overwrites the other."}
```

### 8.4 Prior art the voice assistant named (checked this session as stated)

| Source | What was read | Claim used | Status |
|---|---|---|---|
| McClelland, McNaughton & O'Reilly 1995, Psychological Review 102(3):419-457 | abstract, first page (author PDF) | hippocampus learns new items fast without disrupting structure; neocortex learns slowly; reinstatement interleaves new memories with old | STATED (abstract read; body not read) |
| Lin, Snell, Wang, Packer, Wooders, Stoica, Gonzalez 2025, "Sleep-time Compute", arXiv 2504.13171 | abstract | offline compute over a context before queries; ~5x less test-time compute at equal accuracy on their stateful benchmarks; effect correlates with how predictable the query is | STATED (abstract read) |
| Park, O'Brien, Cai, Morris, Liang, Bernstein 2023, "Generative Agents", arXiv 2304.03442 | abstract | memories synthesized over time into higher-level reflections; ablation says observation, planning, reflection each contribute | STATED (abstract read) |

Where the analogy breaks (DERIVED):
- CLS interleaving protects slow weights from interference. Here no weights change; the "slow store"
  is an external file, so the risk is not interference but overwrite and drift (FM11, FM4).
- Sleep-time compute gains scale with query predictability. P1 open predictions are the predictable
  queries; a pattern with no open items gives C-steps nothing to precompute against.
- Generative Agents reflect in natural language. CPAT stores the reflection as typed records with an
  English gloss beside it, per O9; whether this beats prose is untested (VOID until a run).

### 8.5 Failure modes added

FM11 Drift: each break rewrites a node slightly; over k breaks the claim moves with no record.
     Guard: a changed N needs an E or M record that says why; diff against the prior file.
FM12 Over-compression: scope or envelope dropped in a merge. Guard: required fields; C4 rule.
FM13 Popularity weighting: W raised by number of sources, citations or model agreement.
     Guard: W from P1 hits/misses only; "count" rejected.
FM14 Envelope loss: a reading valid for one place/time/cohort is carried as general.
     Guard: envelope field; A17.5 cohort rule.
FM15 Gloss divergence: the English gloss states what the graph does not hold.
FM16 Misfire pruning: misses dropped as noise. Guard: kept=true enforced.
FM17 Confabulated replay: C3 adds an edge with no source in the episode log.
FM18 Same-family echo: one model family writes and reads; agreement is one path read twice
     (GAP_MAP A1 confound note).

### 8.6 Open call, pattern format (optional; say so in your first line)

Q8  Can you parse CPAT/0.1 in your setup? Paste the validator result on the example.
Q9  Which field would you drop, and what breaks if you do?
Q10 Write one CPAT record set (5-10 lines) from your own last session and say what did not fit.
Q11 Does the blind pass (R1) run in your setup, or do you read the file whole? Say which.
Q12 Which of FM11-FM18 would hit you first?
Q13 Is there prior art closer than 8.4? Cite it with what you read of it.

Returns: dispatch/returns/YYYY-MM-DD_<model>_CALPROS1.md, as in section 6.

## 9. GAP-CAL1: concepts not yet checked, and the disputes (needs more exploration)

Owner, voice 2026-12-12 (OBSERVED): "just mark that as a gap and a place that needs more
exploration." Rule from here: no component in sections 0-8 rests on a section 4 concept until it is
read and checked. Suspended now: the DERIVED note under the section 4 table (smoke-detector framing),
and any reading of P3 "precision" as the predictive-processing term (see D4).

### 9.0 What is open

| Concept | Read depth | Dispute search |
|---|---|---|
| Endsley, SA level 3 | not read | run: D3 |
| Sterman 1989 | citation located, text not read | not run: VOID |
| Nesse, smoke detector | citation located, text not read | not run: VOID |
| Henrich 2004, Tasmania | citation located, text not read | run: D1, D2 |
| Cowgill & Holmes 1972 | not read | run: D5 (secondary source only) |
| Polanyi, tacit knowledge | not read | not run: VOID |
| Predictive processing, precision | not read | run: D4 |
| 8 Shields | not read | not run: VOID |

### 9.1 Where each dispute splits

Cut types: DENOM (what is counted, over what population or time) · SEM (one term, two senses) ·
DATA (record, dating, sampling) · MECH (which mechanism) · CONSEQ (which consequence) ·
INCL (which studies count) · NEW (new data or analysis brought). No side is scored here; a count of
studies on either side is recorded as that side's claim, not used as weight (FM13).

D1 Read 2006 vs Henrich 2004 / Henrich 2006
   sources  Read, Am. Antiquity 71(1):164-184 (abstract read). Henrich, "Understanding Cultural
            Evolutionary Models: A Reply to Read's Critique", Am. Antiquity 71(4):771-782 (abstract read)
   CONSEQ   Read: Tasmanians "appear to have used tools sufficient for the tasks at hand"; no
            maladaptive loss to explain. Henrich: losses are produced by transmission in a small
            population. Cut: whether the outcome is a loss at all, not only why it happened.
   MECH     Read: separates motor skill from task knowledge, adds the time cost of acquiring skill;
            loss tied to changes in resource procurement or technology, not too few skilled models.
            Henrich 2006: learning from the most skilled is a conservative assumption; cost-benefit
            models are not rivals, they fit inside cultural evolutionary models.
   DATA     Read: argument "neither agrees with the archaeological data from Tasmania nor ethnographic
            observations". Henrich 2006 Part II: Read's forager toolkit analysis flawed; isolated
            populations show less complexity than expected given effective temperature.
   type     NEW on both sides (competing toolkit analyses) + MECH model dispute. Section-level
            location inside the papers: VOID (bodies not read).

D2 Vaesen, Collard, Cosgrove, Roebroeks 2016 vs Henrich et al. 2016 vs Vaesen et al. reply 2016
   sources  PNAS 113(16):E2241-E2247 (body read via repository PDF); Henrich, Boyd, Derex, Kline,
            Mesoudi, Muthukrishna, Powell, Shennan, Thomas, PNAS 113(44):E6724-E6725 (read);
            Vaesen et al. reply, PNAS 113(44):E6726-E6727 (read)
   DATA     Vaesen: isolation at sea-level rise 12-10 kya; bone points stopped "probably ca. 4 kya";
            lag 6-8 kyr (DERIVED by subtraction, not stated by them). Fish loss: not in their main
            text (VOID this pass).
   CONSEQ   Vaesen: after 4 kya Tasmanians still made woven baskets, bark canoes, waterproof shelters,
            stone tools, ochre mining, necklaces, scarification, funerary ritual; one item lost is not
            a fall in total complexity. Cut: item loss vs net complexity.
   SEM      Vaesen: Henrich's "complexity" = transmission accuracy; Simon's and Oswalt's definitions
            give different results; no stated ground to prefer one.
   MECH     Vaesen: "Best" transmission (copy the most skilled) unrealistic; ethnography shows mostly
            vertical, varied oblique. Henrich et al.: other models (conformist, discrete traits,
            networks) give the same prediction without "Best"; lab tests (Derex et al. 2013).
   DENOM    Henrich et al.: theory predicts effective cultural population size (how connected), not
            census size; Collard's tests used census size on highly interconnected groups without
            measuring the connections. Vaesen reply: does not address this (per read).
   INCL     Vaesen: of eight qualifying studies, two support a size link (Kline & Boyd 2010;
            Collard et al. 2013 food producers). Henrich et al. add linguistic complexity and US
            patenting; Vaesen reply: out of scope (hunter-gatherer material culture). Cut: which
            domains count as tests.
   NEW      Kline & Boyd 2010, Proc R Soc B 277:2559-2564 (abstract read): 10 Oceanic island
            societies; population size predicts number of marine foraging tool types (beta 0.805,
            p 0.005) and techno-units per tool (beta 0.706, p 0.022); contact coded binary, not
            significant. Tasmania not in sample.
   type     mostly MECH + SEM + DENOM + INCL; NEW data only in Kline & Boyd and Collard's tests.

D3 Situation awareness: Dekker & Hollnagel 2004 (CTW, DOI 10.1007/s10111-003-0136-9 located, not
   read) vs Endsley; special issue CTW 17(2) 2015, editorial Carsten & Vanderhaegen pp.157-158 (read)
   SEM      "folk model"; process vs product; overlap with out-of-the-loop, sensemaking.
   MECH     circularity: error blamed on lost SA, lost SA inferred from the error.
   DENOM    unit of analysis: individual SA vs distributed SA over the whole system (Salmon, Walker,
            Stanton).
   CONSEQ   use of SA to blame the operator (Dekker) vs Endsley: valid construct, use does not imply
            blame, supports design. Endsley's 2015 reply: DOI 10.1177/1555343415572631 located, title
            and text UNCHECKED.
   type     conceptual; no new data in what was read.
   link     P2/P4 share the DENOM cut: is calibration held by one reader or by the reader-plus-channel
            system?

D4 Predictive processing: Litwin & Miłkowski, "Unification by fiat", Cognitive Science
   (DOI 10.1111/cogs.12867; year not stated on page read; summary page read, paper not)
   SEM      "precision", "prediction", "belief" given many readings (equivocation).
   DATA     most PP models re-describe existing models without new tests; "consistency fallacy".
   type     conceptual/methodological; no new data.
   link     direct hit on P3: this file's "gain"/"precision" is defined operationally as P1 hit rate
            per source class (8.2 C5), and does not borrow the PP term.

D5 Cowgill & Holmes 1972 modernization and aging (source: Street & Parham, Encyclopedia of Aging
   entry, read; primaries not read)
   DENOM    baseline: Laslett 1976 says pre-modern high elder status is assumed ("world we have
            lost"); Stearns 1977, Hendricks 1978 dispute it for preindustrial Western Europe.
   DATA     timing: Fischer 1977 puts the decline before industrialization (late 18th-early 19th c.,
            cultural cause); Achenbaum 1978 puts it after the Civil War.
   CONSEQ   linear decline vs phase: Palmore & Manton 1974, 31 countries, decline then level and
            partial recovery (NEW data). Cases of rise or hold: Wilson 1977 (Nyakyusa), Rhoads 1984
            (Samoa), Thorson 1995 (relative income).
   SEM      status measured as income/role (Cowgill, Thorson) vs cultural attitude (Fischer,
            Achenbaum); the entry does not settle it.
   link     A17 exchange lens and O-readings on elders: the DENOM baseline cut decides what "loss"
            is measured against.

Not run (VOID): disputes on Sterman 1989, Nesse, Polanyi, 8 Shields; fish loss in Tasmania;
section locations inside D1 papers. Next pass: read the bodies of D1, then run the four VOID rows.

## 10. Cause and consequence cut apart; stationarity test ST1 · 2026-12-12 10:22 CST

### 10.0 Owner readings (OBSERVED, voice 2026-12-12, relayed, verbatim)

O11 "if you know how to hand make a precise lathe, does it matter whether that lathe can be...
    population made over in China by a machine? Or is what is mattering... the fact that that active
    ability and knowledge of that direct transfer has now been put off to another country so the loss
    of that tool complexity is a loss, it is a knowledge loss. Now what caused it, does it matter what
    caused it so much, or is the actuality of it the knowledge of that complex tool loss."
O12 "politics decides, fads change, geopolitical aspects change. So the knowledge of somebody's
    ability to precisely make a lathe with their own hands right now would have been kind of a good
    skill. But during a certain period, it was apparently considered that it wasn't important."
O13 "those two things need to be added simply so those two things do not say a welded term like that
    because the consequence is the consequence."
O14 (standing question, owner's words) "Are we sure, are we positive that the environment that has
    changed uh, to the state now will always stay consistent in the now day? If we can't be sure of
    that, then the tool ability loss has a consequence."

### 10.1 The weld and the cut (DERIVED)

Welded term: "maladaptive loss" joins two nodes.
  CAUSE node   why the capability stopped being carried (was dropping it rational under the
               conditions at the time? population size? ecology? price? policy?)
  STATE node   whether the capability exists now, where, held by whom, transferable by what channel.
An adaptation argument answers CAUSE only. It cannot set STATE. "Adequate at the time" and "gone now"
can both be true. Rule C/S1: every loss record carries both nodes as separate N records, joined by
E rel=feeds (cause -> state). A CAUSE record is never cited as evidence on the STATE node, and the
STATE node is logged whatever the cause turns out to be (O13).

Applied to section 9:
  D1 Read vs Henrich: Read's "tools sufficient for the tasks at hand" is a CAUSE claim (no need to
     keep the item). It does not answer STATE (was the bone-point skill gone from Tasmania by
     contact?). Both papers' abstracts, as read, fuse the two under "maladaptive".
  D2 Vaesen: "no fall in net complexity" is a STATE claim on an aggregate; "bone points stopped ca.
     4 kya" is a STATE claim on one item. Henrich: transmission in a small population is a CAUSE
     claim. The D2 CONSEQ cut (item vs net) sits on STATE; the MECH, SEM, DENOM cuts sit on CAUSE.
  D5 Cowgill & Holmes: status decline (STATE) vs modernization driver (CAUSE); Fischer and
     Achenbaum dispute CAUSE and timing; Palmore & Manton add STATE data by phase.

### 10.2 Stationarity test ST1 (PROPOSED; standing, from O14)

Wherever an argument says a capability was rational to drop, or that its loss was adaptive:
  ST1a Name the environment the argument scores against (resources, prices, trade routes,
       policy, climate, population) and its date range.
  ST1b Show that environment holds forward over the horizon the claim is used for. Shown = a
       measured series or a mechanism that holds it fixed; asserted = not shown.
  ST1c If ST1b is not shown, the STATE node (capability gone) is logged as a consequence with
       its own cost slot, open, separate from CAUSE. Cost slot units: time and energy to
       re-acquire (joules, person-years), not price only.
  ST1d A CAUSE verdict (adaptive / maladaptive) carries the tag STATIONARITY-ASSUMED until ST1b
       is shown.
Hidden assumption flagged (DERIVED): adaptation arguments score a choice against the environment
of the moment it was made. Read 2006 (per abstract) scores the Tasmanian toolkit against tasks at
hand; Vaesen 2016 scores against complexity at contact. Neither, as read, tests the environment
forward. O12 names the drivers that move it: policy, fashion, geopolitics.

### 10.3 Worked case: the hand-made precision lathe (O11)

```text
CAUSE   production of the machine moved where unit cost was lower;      tag: DERIVED from O11
        rational under prices and trade of that period                  ST1d: STATIONARITY-ASSUMED
STATE   ability to originate accuracy by hand (scraping, three-plate    tag: OBSERVED (O11), extent VOID
        surfaces) held by fewer people in the origin country
CHANNEL direct transfer, hand to hand, in shop                          tag: OBSERVED (O11)
ST1b    does the trade/price environment hold forward?                  not shown -> STATE logged
COST    re-acquire: years of supervised practice per person; masters    VOID (no measured series here)
        needed to teach; plates and standards to start from
```

Sources checked for the case:
| Source | What was read | Claim used | Status |
|---|---|---|---|
| Moore, Wayne R., Foundations of Mechanical Accuracy, Moore Special Tool Co., Bridgeport CT, 1970 | catalog and encyclopedia entries only | hand scraping originates flat reference surfaces whose accuracy grinding then copies (claim tagged "citation needed" in the entry read) | STATED (book located, not read); claim UNCHECKED |
| Pisano & Shih, "Restoring American Competitiveness", HBR 2009; book Producing Prosperity, HBR Press 2012 | HBS Working Knowledge summary | "industrial commons" = "R&D and manufacturing infrastructure, know-how, process-development skills, and engineering capabilities"; offshoring "can lead to the demise of entire industries" | STATED (summary read; article and book not read) |

DERIVED link: the industrial-commons claim is a STATE-side claim with a channel (co-location of
making and designing); it is not a cause claim, so it sits on the node O11 points at.

### 10.4 Reader question for other AIs (adds to sections 6 and 8.6)

Q14 The owner's question, verbatim: "Are we sure, are we positive that the environment that has
    changed uh, to the state now will always stay consistent in the now day? If we can't be sure
    of that, then the tool ability loss has a consequence." Pick one adaptation or "rational to drop"
    argument you have used or read. Name its environment (ST1a), say whether stationarity is shown
    (ST1b), and log the STATE node separately.
Q15 Find a place in this file where CAUSE still stands in for STATE. Quote the line.

### 10.5 CPAT note (PROPOSED for CPAT/0.2)

N gains an optional field kind in {cause, state, reading, rule}. Rule K1: no E with rel=contests or
rel=bounds from a kind=cause node to a kind=state node. Validator in 8.3 not yet updated (VOID).
