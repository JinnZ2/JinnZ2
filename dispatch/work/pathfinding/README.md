# Pathfinding: the research routine itself

runner: Claude (claude-opus-5-5, configured) · commit: this PR · date: 2026-12-06 · read depth:
GPT's proposal in full · not checked: GPT's reading of Kimi's reports 09, 11, 14 (Claude has not
read those) · supersedes: nothing

Status: QUEUED, after WO-K12 returns (owner, voice, 2026-12-06: "we could add this into an
exploring something for us to pathfind after we give Kimmy the work order"). Nothing here is
built for it yet. Source: `dispatch/returns/2026-12-06_gpt_research-routine-proposal.docx`
(GPT-6.2, PROPOSED).

GPT's seven transitions, set beside what already exists in the repos:

```text
transition            GPT's content                                 exists now
1 capture             one ID + immutable version; question,          WORK_ORDER_FORMAT.md need: block;
                      decision affected, independence axis           no versioning of orders yet
2 preflight           READY / BLOCKED / NEED-MISSING before          order_check.py (form only); no
                      sending; no other runner's conclusion in a     READY/BLOCKED state, no blind-packet
                      blind packet                                   check
3 dispatch            smallest sufficient packet; manifest first     orders filed by link (WO-K12);
                                                                     WO-K12 asks Kimi for the anchor record
4 execute and seal    runner records exposure to earlier results;   format has runner/addressee; no
                      freeze before showing other results           exposure field yet
5 intake and validate global return uniqueness incl. rejected       claims/check.py (explorative-math #25),
                      routes, binding, attribution, missingness     evidence.py route_verdicts (#93)
6 compare/adjudicate  atomic claims; on disagreement build a         done by hand each round (breaks.json
                      discriminating test; re-dispatch only the     is the record of it)
                      unresolved part
7 file and propagate  filing receipt (repo, path, full commit,      returns INDEX + SHA256SUMS_source per
                      return digest); index and BUS delta from      batch; no generated BUS delta
                      records
```

Four state dimensions GPT keeps apart (not yet in any schema here): dispatch (ready, sent,
blocked), execution (not run, completed, failed execution), evidence (supported, contradicted,
partial, unknown), filing (unfiled, filed, superseded).

Two points GPT adds that are not in Kimi's package or the format:
- Name the variable being varied before dispatch (reader, implementation, environment, source
  acquisition, observation, method). A different model family varies the reader only; it can
  still share source and code.
- Record exposure: a runner who saw earlier conclusions is not a blind route, whatever its family.

Decisions GPT reserves for the owner (not taken here): approve or revise the minimal packet and
the pilot boundary; where isolated testing happens and which work-order families enter it;
which independence axes and authority rules apply. GPT's pilot: 12 matched task pairs (4 source
acquisition, 4 code execution, 4 claim audit), counterbalanced, planted defects plus valid
controls, burden and resolution measured separately.
