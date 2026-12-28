# STUDYTRACK1 · study tracker: anchor -> explore -> gap -> lead -> WO -> review -> claim table

written by: Claude (claude-opus-5-5) · STUDYTRACK1 · 2026-12-22 · co-authored, CC0
Operator: the owner
status: PROPOSED · not a gate until adopted under AGENT_ROUTINE G1-G11 · tool: tools/dispatchtools/study_tracker.py
request (owner, voice 2026-12-22, paraphrased): one format for every repo to show where each study stands
(anchored, exploring, gaps, leads vs more-information), take weekly review finds, turn new routes into
work orders for the relevant families, review returns, update the claim table with a scope statement.
builds on: method-layer experimental/gap-organization (gap register, fill_conditions.jsonl) ·
dispatch/STUDY_WATCH_* (direction vocabulary) · dispatch/OPEN_ITEMS.jsonl · dispatch/WORK_ORDER_FORMAT.md ·
manifold_research/CLAIM_TABLE_VERSIONING.md (version chain) · Luna edge-walk + GPT scope-transition (2026-12-22)

## 1 · flow

```text
 FIND  (Perplexity weekly, study watch, a return, an owner question)
   │   row: find_id · target element · direction · read_depth · runner · source · ask
   ▼
 TRIAGE  study_tracker.py triage            direction            -> new element   lane
   │                                        TOWARD_FILL(_PARTIAL) -> LEAD          rerun-or-replicate
   │                                        BOUNDS                -> CANDIDATE     scope-refinement-review
   │                                        AGAINST               -> CANDIDATE     falsification-review
   │                                        UNASSESSED            -> MORE_INFO     read-deeper
   │                                        CONFIRMS_OPEN         -> GAP stays     none
   │                                        target not in study   -> EXPLORING     explore (new route)
   │   thin read (SNIPPET/ABSTRACT/BLOCKED) never carries a LEAD -> MORE_INFO
   ▼
 WO DRAFT  per lane -> families from ROUTING (current access, not capability)
   │   owed lines "<Family> to do" / "<Family> look"; paste file for Jais/Aisha/Qwen
   │   the family that found it does not verify it (finder dropped from rerun/review lanes)
   │   DRAFT only: posting and merging wait on the owner's yes
   ▼
 RETURN  filed per WORK_ORDER_FORMAT (runner/addressee/relay/authenticated split, read depth)
   ▼
 REVIEW  pair = Gemini + GPT (Kimi offline); seat filled from Perplexity-GLM / Grok / Indus
   │     when a pair member is the runner or finder. Differences -> DISAGREEMENT_TRIAGE T1-T5.
   ▼
 ANCHOR GATE  (study_tracker.py claims)       all must hold
   │   scope statement · evidence locator · PASS from 2 families other than the runner ·
   │   no standing FAIL · tag OBSERVED or DERIVED · strictest engineering standard shown
   │   where infrastructure or continued existence is at stake
   ▼
 CLAIM TABLE  dispatch/studies/CLAIM_TABLE.jsonl, append only, version chain:
       id · version · current · supersedes · update_reason (new_evidence | error_correction |
       scope_refinement | falsification_partial) · claim · SCOPE · evidence_basis ·
       falsification_criteria · tag · review · date      -> "within this scope, valid"
       merge = owner yes per PR
```

A find never closes a gap by itself. The gap element keeps its state until a reviewed return moves it.
A ruled-out route becomes DEAD with its scope and stays in the record (recycling: nothing pulled is waste).

## 2 · study record  (dispatch/studies/ST-<slug>.json, one per study)

```text
id            ST-<slug>
title
opened/updated YYYY-MM-DD
repos         repos the study touches
provenance    originator ("the owner" for owner ideas) · formalizer families · sources [drive id |
              repo path, sha256, read_depth]
function      what the work must accomplish, stated apart from the inherited method (GPT scope §1)
elements[]    one row per piece of the study:
   id · state · tag · text · scope · evidence · gap_link · register_id · review[] · runner ·
   wo · claim_id · predicate · falsifier
work_orders   WO ids drafted/posted for this study
claim_table   claim ids that entered the table
void          slots knowingly empty, named
```

```text
states   ANCHORED   valid within scope; gate passed; claim_id set
         CANDIDATE  evidence or rerun in hand; review pair not passed
         EXPLORING  route open, no claim
         GAP        named missing piece (fill condition in text; register_id -> method-layer gap id or VOID)
         LEAD       a find points at a route that could fill a GAP/EXPLORING element (gap_link)
         MORE_INFO  needs more reading/data before it can be a lead (gap_link)
         PARKED     kept, no work now (owner's call, or no instrument at the needed resolution)
         DEAD       ruled out in its scope; kept
tags     OBSERVED | DERIVED | PROPOSED | UNKNOWN
VOID     every field present; unfilled = "VOID", never blank, never zero (WORK_ORDER_FORMAT missing values)
review[] {family, verdict: PASS | FAIL | RERUN_MATCH | RERUN_MISMATCH, note}
         RERUN_MATCH is evidence, not a PASS: it does not open the gate
```

## 3 · edge-walk hook

When a study element says error / impossible / boundary / problem, fill `predicate` and `falsifier` from
Luna's edge-walk template (dispatch/proposals/STUDYTRACK1/WORKED_RUN.md §edge walk): claim verbatim ·
desired function · denominator · scope envelope · predicate · impossibility class (formal / physical /
resource / not-observed / superlative) · deviation-as-signal (F2, needs its own test) · lane switch +
transition buffer · falsifier · cost ledgers (joules UNKNOWN until sourced). A boundary with no predicate
is a label, and the checker refuses CANDIDATE/ANCHORED/DEAD without a scope.

## 4 · routing table (in study_tracker.py; edit the table when access changes)

```text
rerun-or-replicate        Indus GPT Grok Luna            (clone + run)
read-deeper               GPT Perplexity-GLM Perplexity-Gemini
explore                   Luna GPT Grok Indus
scope/falsification review Gemini GPT  (+ Perplexity-GLM Grok Indus as fill seats)
imaging-video             Gemini        citation-check   GPT (scite)
non-english               Jais Indus    politics/justice/governance/social  Aisha
paste-only                Jais Aisha Qwen  (full-text paste file, owner relays)
```
Routing records current access, tools and conditions, not capability (owner, 2026-12-17).

## 5 · weekly intake

Perplexity weekly review and the study watch already emit rows with direction + read depth. Proposed:
each weekly return adds `target` = study element id (ST-<slug>/<element>) where it can; rows without a
target open EXPLORING elements in a holding study ST-INBOX for the next triage. No routine is set by this
proposal. Proposed recurring run, owner's call: weekly, after the Perplexity review lands, run
`study_tracker.py triage` on the new rows and post one draft PR of WO drafts for the owner's yes.

## 6 · tool dispatch and per-family tool pulls

```text
dispatch/TOOL_DISPATCH.jsonl   one row per tool: TD id · path · family · date · drive id · sha256 ·
                               bytes · stdlib/offline · run line · rerun result · purpose (quoted) ·
                               domains · status · notes
dispatch/TOOL_PULLS.jsonl      one row per pull: date · family · model · tool (TD id) · task_id (WO) ·
                               domain · task_type · outcome · provenance       missing = VOID
study_tracker.py pulls         per domain, per family: fraction of that family's pulls going to each
                               tool (n shown). Never raw counts across families.
```
Separating task-driven from family-driven tool choice (design, PROPOSED, no claims yet):
- the same task (same WO text, same tools offered) goes to >=2 families; only those tasks score.
  `pulls` lists tasks run by one family as single_family_tasks: not scored.
- compare fractions within a domain; a family's lean = its fraction minus the mean of the other families
  on the same tasks.
- tool offer order shuffled per family where the order allows; offer list recorded in the WO.
- outcome is logged beside the pull, so "pulled tool X" and "X helped" stay separate.
- unlogged pulls are VOID, never zero.
