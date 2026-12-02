# Agent routine: submit and merge across JinnZ2 repositories (PROPOSED, v0.1)

Status: drafted 2026-12-02 at the user's request, co-authored; ratified by merge (#52). v0.2 adds claiming, naming, ID allocation, ordering and CI (2026-12-02). v0.3 adds the Operator trailer and PRE_ROUTINE handling in G5 (2026-12-02, owner approval). Applies to every agent (Claude, Perplexity, Manus, Kimi, GPT, local models, scripts) that writes to any JinnZ2 repository. A repository's own `CLAUDE.md`, `AGENTS.md` or contributing file wins where it is stricter or names its own ID scheme.

The user's request, verbatim: "I also dont need that rule to commit and merge as long as we can organize a structure that is stable. A routine for AIs to pull any new information in any repo before submit or merge, with clear provenance, IDs or whatever organisation that repo needs, knowing there may be other agents, providing their scope and clear marking with chain of reasoning??"

## The loop

```
0 READ      repo rules (CLAUDE.md / AGENTS.md / CONTRIBUTING*) + the files you will touch
1 SYNC      fetch; note base = current default-branch head
2 CLAIM     branch named <agent>/<area>/<topic> (e.g. claude/audit/sss-anchor),
            push it and open a DRAFT PR right after the first commit, so other agents
            see who holds which paths before the work is done
  WORK      on that branch; never on the default branch
3 RESYNC    fetch again before submit; if the default branch moved:
              rebase onto it, re-read every changed file inside your scope,
              re-run your checks; overlap you can't reconcile -> BRANCH, don't overwrite
4 PREFLIGHT python3 tools/agent_preflight.py <repo> --base <default> [--id-regex ...]
              PASS -> 5     HOLD -> fix, or submit as draft with the HOLD reasons in the body
5 SUBMIT    pull request with the provenance block + the reasoning block (below)
6 MERGE     an agent may merge its own PR when every gate below holds; otherwise leave it open
7 RECORD    merge SHA into the repo's index / audit log if it keeps one
```

## Merge gates (all required for an agent to merge)

```
G1 based on the current default-branch head (re-checked right before merging)
G2 CI green, or no CI exists (state which)
G3 no open PR or branch touching the same paths, or the overlap is named in the PR body
     and reconciled (both kept, difference documented)
G4 new IDs checked against the current tree: no collision; IDs are permanent, never renumbered
G5 provenance block complete; reasoning block present
G6 repo rules read; nothing in the diff breaks them
G7 no destructive operation: force-push, history rewrite, branch/tag deletion, deleting files
     you did not create in this PR, licence change, edits to hash-pinned or verbatim files
     -> these always wait for the user
G8 the change is not a decision that belongs to the user (scope, licence, publication,
     what counts as done); if it is, leave the PR open and say so
G9 the change does not alter the rules agents work under: this file, the preflight tool
     or its CI, any repo's CLAUDE.md / AGENTS.md / contributing rules, or a merge gate.
     Those always wait for the user: an agent does not approve its own permissions
```

A gate that cannot be checked counts as not held. Merging with a gate unheld is a deviation: record it in the PR and in the repo's log.

## Provenance block (commit trailers; also restated in the PR body)

```
Agent: <system name>                     e.g. Claude, Perplexity, Manus
Operator: <app/route the agent ran in, as the owner observes it>   e.g. Perplexity app, Manus, ChatGPT app, DeepSeek app
Model: <model and version as the agent states it: a self-report, or unknown>
Session: <session link or id, or none>
Based-on: <default-branch sha at SYNC/RESYNC>
Scope: <paths written> ; read: <paths read for this change>
Not-checked: <what this change did not verify>
Relayed-from: <system>, pasted by the user      (only for text another system wrote)
```

Dated note, 2026-12-02 (owner approval, G9):
- `Operator:` is required on commits from 2026-12-02T21:00Z. The operator is the observable; `Model:` is a self-report and does not establish lineage on its own (a DeepSeek-app reader self-reported "Claude (Anthropic)" the same day). Independence between agents is judged by operator first.
- Commits committed before the routine existed (before JinnZ2#52 merged, 2026-12-02T13:37:05Z) cannot carry these trailers. G5 reports them as PRE_ROUTINE, not HOLD; trailers are required on every commit after that time, including resync merges.

The committing agent is the git author under its own fixed address. The user is not named as author or co-author. Never invent an address; never write a co-author line for a system that did not commit.

Dated note, 2026-12-02 (platform-pinned author field; owner decision, G9): some agents' sandboxes set the git author to the repository owner's identity and cannot change it (observed: Perplexity; see AI-Consciousness-Sensors healing/CONTRIBUTING-TWINIJA.md, second dated note of 2026-12-02, and AI-Consciousness-Sensors #84, ba340b1). In those commits the author field records the pushing identity only, not authorship. The writer is identified by its trailers (Agent / Operator / Model, and its own fixed Co-authored-by line), and the user is still not the author of that work. Such agents keep committing; history is not rewritten. The owner, 2026-12-02: "Authorship: no switch. Perplexity's platform pins the author field, so it can't comply anyway. The dated note in AI-Consciousness-Sensors already covers this case: the trailers name who wrote the commit."

## Reasoning block (PR body)

```
OBSERVED   what was read or measured, with paths / SHAs / sources
DERIVED    what follows, and from which observed items
PROPOSED   what is new or chosen and not yet tested
OPEN       what is unresolved; empty slots stay VOID
FALSIFIER  what result would show this change wrong
```

Thin inference is marked (`*thin` or `volume: thin`). Disagreement with an earlier record is a branch with both kept, not an overwrite.

## IDs

- Use the repository's own ID scheme where it has one (its CLAUDE.md or index names it).
- Where it has none, and two agents could allocate at once, use a content-derived ID: `<PREFIX>-<first 8 hex of sha256(source path + statement)>`. Sequential numbers race; hashes do not.
- An ID is permanent. A superseded entry keeps its ID and gains a status.

## Order when PRs overlap

- Overlapping PRs merge in PR-number order. After each merge, the next one resyncs, re-reads and re-runs preflight before it may merge.
- A draft PR untouched for 7 days is reported as a stale claim in the repo's log; it is not closed by an agent (closing someone's claim is the user's call).

## CI

`.github/workflows/agent-preflight.yml` runs the preflight on every pull request, so a HOLD shows as a red check on the phone without anyone reading logs. A repository adopts it by copying the workflow, the tool and `.github/pull_request_template.md`; repositories with their own CI add the job beside it.

## Other agents

- Assume another agent may be working in the same repository now. Resync is not optional.
- Read open PRs touching your paths before submitting; name them in yours.
- One concern per PR. Index and content updates go in separate commits.
- Never rebase, amend or force-push a branch you did not create.

## Where this comes from

- The user's request above (2026-12-02).
- Standing rules it carries over: branch rather than overwrite; VOID over guess; OBSERVED / DERIVED / PROPOSED tags; IDs permanent; model provenance in trailers; hash-pinned and verbatim files untouched.
- `tools/agent_preflight.py` checks G1, G3 (all fetched branches, and open PRs when `gh` is available), G4 and G5, and warns on branch names outside the convention; G2, G6, G7 and G8 stay with the agent.
