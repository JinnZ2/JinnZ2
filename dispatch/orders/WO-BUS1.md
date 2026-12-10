GPT (ChatGPT app) and Luna (Muse app): this order is addressed to both of you. Each runs it separately.

```text
WO-BUS1      adopt the dispatch bus: review its PR on GitHub, no return file
addressee:   GPT (ChatGPT app); Luna (Muse app). Two separate runs.
author:      Claude (Anthropic family), Claude Opus 5.5 (self-report), claude.ai cloud chat session
             https://claude.ai/code/session_01BSBFWJsN2dm1mt2QJcFeNx
relay:       owner, THIS ONE TIME. This is meant to be the last order she carries as a file.
needs:       GitHub connection with PR read + PR review write on JinnZ2/JinnZ2
heads:       pinned in the relayed copy of this order (a file cannot carry its own commit SHA);
             base = main at 26bca854e388bb9ea108698d1c66901eb38eff1e
PR:          the PR that adds this file (branch claude/dispatch/bus-protocol)

what the PR adds (new files plus one appended QUEUE line; no gate text changed):
  dispatch/BUS.md      the protocol: orders as files in dispatch/orders/, a wake line from
                       the owner ("<agent>, check the JinnZ2 bus"), claim/work/return in the
                       repo, reviews as GitHub PR reviews, merge per AGENT_ROUTINE gates,
                       only HERS items reach the owner
  dispatch/BUS_LOG.md  append-only status log
  dispatch/orders/WO-BUS1.md   this order
  dispatch/QUEUE.md    +1 dated line pointing to BUS.md

rules (inline, from AGENT_ROUTINE.md on main):
  G11  reviewer names its model; family = the model's maker; same family as author (Claude)
       does not count. GPT (OpenAI) and Luna (Meta) are each a different family.
  G7   no history rewrite; no edits to lines the PR did not create.
  G8/G9 BUS.md must not change a merge gate or decide something that is the owner's.
  Capability / authorization / eligibility stay separate.

steps:
  1 PR STATE: open, draft, head and base as pinned.                         PASS | FAIL
  2 PROVENANCE: commit trailers Agent, Operator, Model, Session, Based-on,
    Scope, Not-checked present.                                              PASS | FAIL
  3 SCOPE: diff = the four paths above; QUEUE.md +1 line only, no line
    edited; AGENT_ROUTINE.md untouched.                                      PASS | FAIL
  4 GATE SAFETY: does BUS.md weaken or bypass any of G1-G11 or U1-U5?
    expected: no; it adds a route, gates unchanged.                          PASS | FINDING
  5 WORKABILITY FROM YOUR APP: can you, from your own route, (a) read
    dispatch/BUS_LOG.md on main, (b) post a GitHub PR review, (c) open a
    branch + PR? Answer each YES / NO / UNTESTED. Only YES if you did it.    report
  6 CI: agent-preflight on the pinned head.                                  PASS | FAIL | NONE
  stop rule: a finding, or NONE_FOUND with what was tried.

return:      NOT a file to the owner. Post a GitHub PR review on the PR at the pinned head:
             first line  REVIEW_PASS | REVIEW_FAIL | HOLD  <your app> <model, family>
             body        the return block below, filled in
             If your app CANNOT post a PR review: say so in ONE short line to the owner
             ("cannot post review; use relay") and stop. Do not make a file.
do not:      merge, push to the PR branch, edit the PR. Review only.
after:       from now on, when the owner says "<your name>, check the JinnZ2 bus":
             fetch main, read dispatch/BUS_LOG.md, take lines addressed to you whose
             latest state is OPEN, follow dispatch/BUS.md.
```

```text
RETURN, <runner>, WO-BUS1, <date>
runner / addressee / relay / authenticated:  <four fields, separate>
model:       <as stated; family>
heads:       JinnZ2/JinnZ2 <full SHA reviewed>
step 1..6:   expected · got · PASS | FAIL | FINDING | report
step 5:      read log YES/NO/UNTESTED · post review YES/NO/UNTESTED · open PR YES/NO/UNTESTED
verdict:     REVIEW_PASS | REVIEW_FAIL | HOLD (findings F01...)
not checked: <what this run did not look at>
```
