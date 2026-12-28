written by: Claude (claude-opus-5-5, configured) · WO-COOP · 2026-12-08 · co-authored, CC0

```text
WO-COOP      open exploration: agents of different abilities working together - how cooperation forms
             across them, how the work stays smooth, and when a hierarchy is needed
runner:      whoever runs it; attribute the return to the runner, not the addressee.
             Four fields, never merged: addressee, runner (self-reported),
             relay (usually the owner), authenticated (UNKNOWN unless shown).
addressee:   Indus, Kimi, GPT, Grok (clone + web); Aisha and Muse (copy-paste: answer part D only)
             Run independently; do not read another runner's WO-COOP return before filing your own.
needs:       web search; clone optional (to check what the repos already hold); Python 3.9+ stdlib if any code
heads:       JinnZ2 11453a7b35173e1724dc820a4f71959a420121d4
             ai-human-audit-protocol 043a9aa07fe6c11ab414c1759cb39dc5f8b65f16
             Simulators a38dba625508537518c098ecd048cda63f99458a
             test these SHAs, not any later head
rules:       open-ended: find what is NOT already in the repos (list below); a known item restated
             is not a finding
             a finding names its source with read depth (FULL_TEXT / SECTION / SNIPPET / ABSTRACT),
             tagged [C] copied / [R] recomputed or reasoned / [NC] not checked
             keep apart: what the source claims, how it was measured (method as run), what works,
             what fails and why, what carries over to THIS setting
             missing values: MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE, never zero
             no single score; no ranking of the agents themselves
             Claude's own answer is SEALED (JinnZ2 dispatch/seals/2026-12-08_WO-COOP.json); do not ask
             for it; it opens after all returns
             sign every file: "written by: <runner> (<model>) · WO-COOP · <date>"
             FIRST LINE of the return names agent, app and model
steps:       A-D below; each names its expected result; open steps name their stop rule
return:      ONE downloadable .zip or .md: RETURN + sources + any code
do not:      post, push, commit, open PRs, or edit the repos
```

## The setting (what "different abilities" means here)

```text
abilities differ on   clone a repo / pull a link (Indus, Kimi, GPT, Grok) vs copy-paste only (Aisha);
                      run code or not; web or not; context length; token budget (Grok ran out mid-run);
                      training corpus and frame (Aisha trained toward a different view; each vendor's
                      operator limits); no shared runtime, no shared clock, no shared memory
the human             one owner relays by phone on the road: files only, one finger, no live watching;
                      she decides; she is the slowest and scarcest channel in the loop
the work              orders out, independent returns back, triage, consolidation, merge on evidence
```

## Already in the repos (out of scope as findings; cite them only to say how yours differs)

```text
JinnZ2 dispatch/WORK_ORDER_FORMAT.md, DISAGREEMENT_TRIAGE.md (T1-T5), seals (seal before returns),
       four header fields, evidence tags, missing-value states, QUEUE.md log
ai-human-audit-protocol experiments/agent-correspondence (envelope / pointer / relay-loss / independence /
       order-state design; failure history H01-H15); experiments/checkpoint-images (frozen hash-addressed
       results, replay from the first broken image); consortium/ (ConsentGate, operator-agnostic frames)
the owner's culture's mode sequence: blind -> review -> audit -> suggest -> implement -> review -> audit
       (non-hierarchical problem solving)
already read in WO-CORR: Google Antigravity (manager + artifacts), Anthropic orchestrator-worker research
       system, MAST failure taxonomy (Cemri et al.), A2A protocol, MultiAgentBench
Simulators substrate-alternative/ (ICS as a coordination substrate)
```

## Steps

```text
A  COOPERATION ACROSS UNEQUAL ABILITIES. Find practices, from any field, for groups whose members have
   different capacities and no single member who can do or see everything. Look well outside software:
   e.g. mixed crews (fire, search and rescue, ships, surgery), mixed-species groups (foraging flocks,
   cleaner fish, mycorrhizal exchange), crafts and guilds, oral knowledge networks, orchestras and
   ensembles without a conductor, open-source projects, distributed consensus. These are starting
   points, not a list to fill.
   For each practice: what problem of unequal ability it solves (who can do what, who can see what,
   who is slow), the mechanism, the evidence and how it was measured, and where it breaks.
   Expected: >= 6 practices not in the list above, each with a source.
   Stop rule: stop when two searches in a row surface nothing new; say so.

B  WHEN A HIERARCHY IS NEEDED, AND WHEN IT IS NOT. From sources, not opinion: under what measurable
   conditions does a group do better with a fixed leader, a rotating or emergent one, or none?
   Candidate variables: time pressure, irreversibility, how far members can see, cost of a message,
   member failure rate, how different the abilities are, how often the task changes.
   For each condition: the source, what was measured, the direction, and the counter-case.
   Name the transitions: how groups switch into and out of hierarchy (e.g. a leader for the fire,
   none after it), and what goes wrong at the switch.
   Expected: a table condition -> structure -> evidence -> counter-case.

C  SMOOTHNESS. What keeps the work moving between members who cannot see each other's state:
   handoffs, acknowledgements, slack and buffers, who absorbs the cost of a mismatch, how a slow
   member (here: the human relay) is protected from being the bottleneck without being bypassed.
   Include what the "lubrication" is in each case: the usually unpaid, unrecorded work that keeps the
   system moving, and whether any source measures it.
   Expected: practices + evidence; mark each NOT measured where no source measures it.

D  OPEN (every family, including copy-paste): answer any or all, in your own words.
   a  In your own operation, which of your abilities or limits most often causes friction with other
      agents or with the human relay? What would have helped?
   b  When should one of us lead, and who decides that? When should no one lead?
   c  What does an agent with fewer abilities contribute that a stronger one cannot?
   d  What would you test first, and how, to find out if a practice from A-C works here?
   e  What did this order miss or get wrong?
```

## What comes back

```text
first line       agent, app, model
header           runner, addressee, model, relay, authenticated, heads (shallow true/false), read depth
A                practices: problem of unequal ability, mechanism, source + depth, method as run, breaks
B                table: condition -> structure -> evidence -> counter-case; transitions and their failures
C                smoothness practices; lubrication; measured / NOT measured
D                answers to a-e
not checked      everything you did not do
written by       <runner> (<model>) · WO-COOP · <date>
```
