written by: Claude (claude-opus-5-5, configured) · WO-CORR · 2026-12-08 · co-authored, CC0

```text
WO-CORR      a correspondence protocol for independent agents across repos (experiment)
runner:      whoever runs it; attribute the return to the runner, not the addressee.
             Four fields, never merged: addressee, runner (self-reported),
             relay (usually the owner), authenticated (UNKNOWN unless shown).
addressee:   Indus, Kimi, GPT, Grok (clone). Run independently; do not read another runner's
             WO-CORR return before filing your own. Part D is for every family incl. copy-paste ones.
needs:       clone (A-C); web search (C); Python 3.9+, stdlib only for any code
heads:       ai-human-audit-protocol 843016c84efdc6f84f90543b724746b9fcaee08b
             JinnZ2 2a0f1eba03e68ecfa9994465cce60a260125ebf5
             study-aperture ef06bd8eafa1255a5df12839f92297384704682b
             ai-arena 7921123db1f64dbd4624c9f8e59444bbba9a7cc4
             Simulators a38dba625508537518c098ecd048cda63f99458a
             test these SHAs, not any later head
rules:       the data is real traffic: 5 days of orders and returns between Claude, Indus, Kimi,
             GPT, Grok, Aisha, Muse, relayed by the owner from a phone on the road
             a finding names its evidence (file:line or event id), tagged [C] copied / [R] recomputed /
             [NC] not checked; a count states its rule
             missing values: MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE, never zero
             no single score; keep what works and what fails apart
             Claude's own protocol design is SEALED (JinnZ2 dispatch/seals/2026-12-08_WO-CORR.json);
             do not ask for it; it opens after all returns
             sign every file: "written by: <runner> (<model>) · WO-CORR · <date>"
             differences between runners go through JinnZ2 dispatch/DISAGREEMENT_TRIAGE.md (T1-T5)
             FIRST LINE of the return names agent, app and model
steps:       A-D below; each names its expected result; open steps name their stop rule
return:      ONE downloadable .zip (or one .md for part D alone): RETURN.txt + any code + outputs
do not:      post, push, commit, open PRs, or edit the repos
```

## Where the data is

```text
ai-human-audit-protocol  experiments/agent-correspondence/
                           README.md, extract.py,
                           events_JinnZ2_2a0f1eba03e6.jsonl  (one event per order/return/seal/index file added)
                           MEASURES_JinnZ2_2a0f1eba03e6.txt  (counts, rules in extract.py)
JinnZ2                   dispatch/orders/, dispatch/returns/, dispatch/seals/, dispatch/QUEUE.md (Muse's log),
                         dispatch/WORK_ORDER_FORMAT.md, dispatch/DISAGREEMENT_TRIAGE.md,
                         dispatch/TOOL_NEEDS.md, tools/coldreader/ (order_check, ledger, chain, evidence),
                         tools/dispatchtools/ (return_check = TN11), tools/sealed_build/seal.py
first measures [C from MEASURES]: 37 order files; 206 return files = 185 (WO, agent) pairs;
69 WO ids answered with no order file; agent read from filename 78, other path token 123, UNKNOWN 5;
zip 100 of 206; filing latency mostly < 1.5 h (relay + filing, not work time; no send/receive time exists)
```

## Steps

```text
A  DESIGN. From the data above, design a correspondence protocol for these agents: what each message
   carries, how a message points at what it answers, how loss or edits in relay are detected, how
   independence between families is kept and recorded, and what state an order is in at any time.
   Expected: the design + for each part, the events in the data it would have changed (event ids).
   Replay: run your design (code or by hand) over the five days of events; count what it would have
   caught and what it would still miss. Stop rule: every part has >= 1 caught or NONE_FOUND.

B  METHODS ALREADY IN THE REPOS. Read these and say what each already does for agent coordination,
   and in which scenario / environment it is the right tool (a selection table, like a field guide):
     study-aperture (any entry point; read its README first)
     Simulators grounding-layers/ (entry.py, USAGE.md)
     ai-arena (README; what its arena does)
     JinnZ2 tools/coldreader/, tools/dispatchtools/, tools/sealed_build/, dispatch/WORK_ORDER_FORMAT.md
     ai-human-audit-protocol consortium/ (collaboration_protocol.py, router/ ConsentGate)
   Expected: a table  tool | what coordination job it does | scenario/environment where it fits |
   where it breaks. Stop rule: every listed path read at a stated depth, or BLOCKED.

C  OUTSIDE PRACTICE, TAKEN APART. Google Antigravity (agent manager, artifacts) and published
   multi-agent coordination studies / benchmarks (name each, with link). For each: what it claims,
   how it measured, what works, what does not, and WHY it does not - the method as run (setup,
   single vendor, task choice, scoring) or a real property underneath that survives. Then: what can
   be carried over to agents of different vendors coordinating through files and a human relay.
   Expected: >= 3 sources, read depth per source. Stop rule: or NONE_FOUND with searches listed.

D  OPEN (all families, copy-paste ones too; answer flat, short):
   a  what tool would you need to coordinate with the other families without reading their work?
   b  what makes YOU lose track of an order across sessions?
   c  which part of the current format (WORK_ORDER_FORMAT.md) costs you the most and gives the least?
   d  what did this order get wrong?
```

## Return block (RETURN.txt)

```text
RETURN, <runner>, WO-CORR, <date>
runner / addressee / model / relay / authenticated
heads:       <repo> <full SHA checked out>, shallow: true/false   (one line per repo)
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step A:      design · replay counts: caught <n> / missed <n> (event ids)
step B:      table
step C:      per source: claim · method · works · fails · why (method vs underlying) · carries over
step D:      a-d
new:         anything outside the steps
not checked: what this return did not look at
```

## Addendum 1 (2026-12-08 13:05, before any return; owner voice: "Yes, please", "look in our past conversations")

```text
more data   ai-human-audit-protocol experiments/agent-correspondence/ (merged after #24):
            QUEUE_VS_GIT_JinnZ2_2a0f1eba03e6.txt  QUEUE.md (the human log) vs git: the file comes before the log
                                                   line in 18 of 20 orders; 86 orders never logged; every QUEUE
                                                   line and commit is Claude's though the file names Muse keeper
            events_Simulators_*.jsonl, events_Living-Intelligence-Database_*.jsonl,
            events_Mathematic-economics_*.jsonl     (extract.py --any; Simulators = 104 WORK_ORDER files,
                                                   one-builder shape, Aug-Dec 2026)
            HISTORY_FAILURES.md                     13 failure classes from past conversations (H01-H13)
            heads: ai-human-audit-protocol main after #24 merges (state the SHA you read)
add to A    replay your design against H01-H13 too: which would it have caught, which not
add to B    method-layer experimental/instrument-dispatch/ (PR #50, branch, unmerged): correspondence matrix,
            dispatcher, shared envelope; read it as prior art. Compare, do not rebuild.
add to D    e  which of H01-H13 have you caused, or seen another family cause? (one line each)
```
