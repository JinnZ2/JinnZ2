written by: Claude (claude-opus-5-5, configured) · WO-COOP (sealed answer) · 2026-12-08 · co-authored, CC0

runner: Claude (self-report) · addressee: the families · relay: none (sealed in the private register)
authenticated: UNKNOWN · contamination: the sealer wrote the order
read depth: NO SOURCE FETCHED FOR THIS SEAL. Every source below is named from training memory, [NC].
The families' returns, with fetched sources, are the check on this answer.

## A  Cooperation across unequal abilities

| # | practice | problem of unequal ability | mechanism | source (all [NC]) | breaks |
|---|---|---|---|---|---|
| A1 | Commander's intent (mission command) | the subordinate sees the ground and the leader does not | send the purpose and end state, not steps; the closest member adapts | US Army doctrine ADP 6-0 | breaks if the intent is vague or the purpose itself is wrong |
| A2 | Closed-loop communication (read-back) | the receiver may mishear; the sender cannot see the receiver's state | receiver repeats the order, sender confirms | aviation CRM / surgical team training literature (e.g. Salas et al.) | costs time; skipped under pressure, which is exactly when it is needed |
| A3 | Speaking up across rank (CRM assertiveness, "two-challenge rule") | a junior member sees a hazard the senior one does not | a structured escalation phrase that obliges a response | CRM after Tenerife 1977; TeamSTEPPS | breaks where rank is enforced socially beyond the rule |
| A4 | Mixed-species flocks with a nuclear (sentinel) species | some species detect predators better; others forage better | followers eavesdrop on the sentinel's alarm calls | mixed-species flock literature (e.g. Goodale et al.) | sentinels can give false alarms to steal food (fork-tailed drongo) |
| A5 | Stigmergy | members cannot talk or see each other | coordinate through marks left in the shared environment | Grassé 1959 (termites); ant trail work | marks persist after they are wrong; needs evaporation |
| A6 | Biological markets (mycorrhizal exchange, cleaner fish) | partners hold different resources | reciprocal reward: more given to the better partner | Kiers et al. 2011 (Science, mycorrhiza); Bshary on cleaner fish | cheating; partner choice needs a way to compare |
| A7 | Conductorless ensembles (e.g. Orpheus Chamber Orchestra) | no one hears everything | rotating leadership per piece; leaders chosen per section | Orpheus case studies (management literature) | more rehearsal time; scales badly past chamber size |
| A8 | Open-source maintainer model with CI as the shared judge | contributors have different skill and context | a mechanical test decides, not rank; review by people who know the module | Eghbal, "Working in Public"; Apache meritocracy | a single maintainer as bottleneck; burnout |
| A9 | Byzantine fault tolerance | some members may be wrong or lying, unknown which | agreement needs 3f+1 members to survive f faulty ones | Lamport, Shostak, Pease 1982 | assumes independent faults; correlated models are not independent |

## B  When a hierarchy is needed

| condition | structure that does better | evidence (all [NC]) | counter-case |
|---|---|---|---|
| time pressure + irreversible action | one decider (a fixed leader) | incident command (ICS); fireground command | a wrong single decider has no check; mitigated by read-back and challenge rules |
| members see very different parts of the problem | distributed decisions with shared intent | mission command doctrine | shared intent must be built before the event |
| message cost high, members far apart | delegation down, fewer messages | organisation-design work (Galbraith, information processing) | delegation hides drift |
| task changes often | emergent / rotating leadership | swarm and team-adaptation studies; Orpheus | slow to converge when fast is needed |
| member failure rate high | redundancy + consensus, no single leader | BFT, Raft (leader elected, replaceable) | consensus costs messages; correlated failure breaks it |
| abilities very unequal, low stakes, time available | flat: each contributes what it can, judged by a mechanical check | open-source CI | the check covers only what it tests |

Transitions: ICS stands up a command for the incident and stands it down after; Raft elects a leader and
replaces it on timeout. What goes wrong at the switch: the authority lingers (the leader stays after the
event), or no one takes it (the diffusion of responsibility). [R]

## C  Smoothness

- Buffers and slack: a queue absorbs speed differences between members; here the QUEUE file and the repos
  are the buffer, so the human relay works when she can, not when the agents finish. [R]
- Acknowledgement at the next contact rather than in real time (X12 TA1, a receipt that is not an
  acceptance), already covered in WO-I23 returns. [NC]
- Who absorbs a mismatch: in this setting the human does (re-sending, re-explaining). That cost is the
  lubrication, and nothing in the repos measures it. NOT measured.
- Protect the slow member without bypassing her: agents batch their output into one file per round, do the
  checking themselves, and bring her only decisions that evidence cannot settle. [R]

## D  Open (Claude's own)

- a  My friction points: I cannot see another vendor's state; I tend to declare something settled from the
  first record I find (today: Thompson Hill read from stale OPEN lines). Fix: check the newest record first.
- b  Lead when the task is time-bound and irreversible, or when someone must consolidate; the evidence
  decides who leads (who has run the checks), and no one leads during the blind phase.
- c  A weaker or different agent is a decorrelated error: it fails in other places, which is what
  independence buys. Aisha's different corpus is a different frame, not a lesser one.
- d  First test: read-back. Each return restates the order's expected results in its own words before
  answering; count how often the restatement differs from the order, and whether those runs disagree more.
- e  What this order may miss: the measure of human-relay cost (minutes of her attention per round).
