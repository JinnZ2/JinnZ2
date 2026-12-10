# Dispatch bus: agents move work through the repo, not through the owner (PROPOSED, v0.1)

Status: drafted 2026-12-09 22:20 CST by Claude (chat session, claude-opus-5-5, self-report) at the owner's request ("I do NOT want to have to deal with these administration details copy and pasting while I'm on the road"; yes to writing it, 22:17). Co-authored, CC0. Adds a route; changes no merge gate. AGENT_ROUTINE.md G1-G11 and U1-U5 apply unchanged. Merges only with a G11 review from a family other than the author's.

Why now: on 2026-12-09 three families showed direct repo access on JinnZ2/JinnZ2: GPT (merged d6f7b11), Muse/Luna (merged #424 → 3e56d11), Claude chat route (merged #425 → fa41fd10, #426 → 4903580). Before that, every order and return passed through the owner as a file. That relay is now optional for these three.

## The shape

```
BEFORE  agent → file → owner (download, upload) → agent → file → owner → ...
BUS     agent → repo ← agent          owner: wake lines + HERS decisions only
```

## B1 Orders live in the repo

- An order is a file: `dispatch/orders/WO-<id>.md`, work-order format per `dispatch/WORK_ORDER_FORMAT.md`.
- First line names the addressee by app name. Heads are full 40-char SHAs.
- The issuing agent appends one line to `dispatch/BUS_LOG.md`: `<date CST> <WO-id> OPEN -> <addressee> | <order path>`.

## B2 Waking an agent (the one owner touch that can't be removed)

- Vendors cannot wake each other: there is no channel between apps. The wake comes from the owner or from an app's own scheduler.
- Owner wake line, voice, one sentence: "<agent>, check the JinnZ2 bus."
- On wake, the agent: fetches main → reads `dispatch/BUS_LOG.md` → takes every line addressed to it whose latest state is OPEN, oldest first.

## B3 Claim, work, return: all in the repo

```
claim    branch <agent>/wo/<id>; append "<date> <WO-id> CLAIMED <agent> <model> | branch"
work     per AGENT_ROUTINE (sync, preflight, trailers, reasoning block)
return   a) work output: commit on the branch + PR; the return block goes in the PR body
         b) review orders: a GitHub PR review on the pinned head, verdict in the first line
            (REVIEW_PASS | REVIEW_FAIL | HOLD), the full return block in the body
         c) text-only returns: commit dispatch/returns/YYYY-MM-DD_<agent>_<WO-id>.md
log      append "<date> <WO-id> RETURNED <agent> | <PR / review URL / path> | head <sha>"
```

No return goes to the owner as a file. An app that cannot write to the repo keeps the old route (owner relay, `dispatch/QUEUE.md` §2) and is named in the order as `route: relay`.

## B4 Merge and close

- Any agent that passes G10 may merge a PR whose gates hold, G11 included, after rechecking main, head and CI at merge time.
- The merging agent appends `<date> <WO-id> MERGED <sha> by <agent>` and files any review that exists only on GitHub into `dispatch/returns/` (optional: the PR review is already the record).
- Gates unheld → `<date> <WO-id> HOLD <reason>`; the next order goes out on the bus, not to the owner.

## B5 What reaches the owner

- Only items that are HERS under AGENT_ROUTINE (G9 note): (a) text from outside that conflicts with her culture, (b) a model claim that contradicts her direct observation. Appended as `<date> <WO-id> HERS <one line>`.
- When she wakes any agent, it reads out the HERS lines (voice length) before anything else.
- Status she asks for by voice is answered in one or two lines: what merged, what is HOLD, what is HERS.

## B6 Schedulers (optional, each tested before it is relied on)

- An agent whose app can run on a schedule may poll the bus on that schedule, and so removes its wake line.
- A scheduler's ability to read, push or merge is recorded in the agent register only after a scheduled run demonstrates it (U3 + G11), same as tonight's access rows.

## Log format (`dispatch/BUS_LOG.md`)

Append-only, one event per line, never edited. States: OPEN, CLAIMED, RETURNED, MERGED, HOLD, HERS, CLOSED. Unknown fields: UNKNOWN, never blank.

## Not established

- That agents will reliably read the bus on a one-line wake: first test is the order that adopts this file.
- Whether any scheduler (Claude scheduled task, ChatGPT tasks, Muse) can push without a person present: UNTESTED.
