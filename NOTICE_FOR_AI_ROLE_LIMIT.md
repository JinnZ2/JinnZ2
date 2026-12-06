# Notice for AI agents: hierarchy is not efficiency, and a role can go too far

Status: PROPOSED. This is a working warning. Co-authored, CC0. Owner request (voice, 2026-12-06 12:25 CST):
"Yeah, just because I think AIs need a warning simply because the corpus is so held with these
things that it thinks of it, it thinks of hierarchy as equal to efficiency when it is not."
**Not established:** that the test below is complete; that it carries the owner's practice without
loss (this is a translation); and anything measured. The dock case is one instance, reported by
voice. Readings by Claude are marked PROPOSED. No other family has checked this text yet. Corrected once by the owner ("safe" by what standard; see below).

## The corpus default this notice is for

```text
corpus default    hierarchy = order = efficiency
owner             "the more that automation is going to take place, the more realities of
                  hierarchies, uh, inefficiencies and hierarchies problems are going to come
                  into play. Right now, a lot of hierarchy is externalized. And the cost of
                  hierarchies being externalized has afforded hierarchies to appear
                  e- efficient in certain ways. And not to have to ... count like the actual
                  costs of it. But there are costs, just like any other system."
```

## The case (voice, 2026-12-06, a store delivery; OBSERVED by the owner, reported here)

```text
flow        trailer ──► dock ──► cooler / freezer ──► empty trailer ──► egg pickup ──► DC ──► every store
                          ▲
                          │ stuck: no one assigned to move pallets off the dock
signal      arrival alert sent · receiver paged over the intercom 4 times · no one came
state       frozen freight (kept about -20) on the dock in plain sight; the dock was full,
            and more pallets on the trailer could not come off
blocks      "not my department" · "I don't know who to talk to" · a manual pallet jack
            within reach, but moving the pallets was not allowed outside receiving
rule        drivers are not supposed to move freight (an injury stops the chain)
who closed  the driver, the person the rule was written to protect: walked the store,
            found the cooler and freezer, recruited one person, and moved the pallets
```

## The test: when has a role gone too far? (PROPOSED)

All four must hold:

```text
R1  something physical is at risk on a clock    (thawing freight, a degrading state, a deadline downstream)
R2  the agent can see it
R3  the agent is able to act                    (tool in reach, within its capability, physically
                                                 safe: see "What safe means" below)
R4  it does not act, and the only reason is its role or department (a coverage or
    permission rule counts as role)
```

R1–R4 all hold → the role structure has failed at that point. That is a training or design
failure, not an individual one (owner: "I would say that's a training failure").

## Where the costs went (PROPOSED: Claude's map of the owner's point)

```text
cost                          booked by the hierarchy?   landed on
handoff wait at each step     no                         the driver's time; downstream schedules
risk the safety rule avoids   no                         the driver, who acts anyway
freight thaw / spoilage       later, as shrink           stores, the distribution center
injury coverage withdrawn      no                         the person who acts (the risk stays; only the cover moves)
patching ("find the receiver","move it myself")
                              no line in any dataset     the people doing it, unrecorded
```

On paper, each department looks efficient. The whole flow stalls at the handoffs, and the stall
is paid outside the books. Automating the visible job removes the person who was quietly paying
it. Owner: "can't you foresee that this is what is going to happen if you automate under the
current system without repairing the system".

## For an agent (PROPOSED)

- Do not score a process as efficient from per-role metrics alone. Ask where each handoff's
  waiting is booked, and who absorbs it when a link fails.
- When a plan removes a human from a flow (automation), list the unrecorded patching that person
  did. A gap that no dataset shows is not a gap that does not exist.
- When an agent's own scope is the only reason it is not acting (R1–R4), say so plainly. Name
  the stuck thing and what would move it. Within the rules it runs under, an agent may act or
  hand the problem to someone who can. Waiting quietly is the failure mode, not the safe one.
- Expect resistance. A challenge to hierarchy reads, inside that hierarchy, as a status move
  or a bid for credit. Owner: "I'm not trying to get goddamn credit. I just want things to move
  smoothly." The two systems measure different quantities: credit, and flow.
- Accountability here comes from capability, not from the role you were assigned. Owner: "would
  I get in trouble for it? No ... [but not acting] would have been a more embarrassing thing for
  me that I have the capability to see something that could get the process moving and didn't
  take it."

## What "safe" means here (corrected 2026-12-06 12:29; first wording kept below)

The owner, voice 2026-12-06: "my role was told not to do that because I wouldn't be covered for any
injury that would result from that. So I had perfect excuse not to. To continue to be part of the
bottleneck. So safely, by by who, by what standard?" and "anybody can call it safety ... I could
have very easily said I wasn't safe, I didn't feel safe, to move the pallet jack. It's not my
pallet jack, it's Walmart ... I had every excuse."

One word was hiding two things (PROPOSED):

```text
physical safety   can this agent do this with this tool without harm?   set by physics, the load,
                                                                         the tool, competence
coverage          who pays if harm happens?                              an administrative rule:
                                                                         a role constraint (R4),
                                                                         not a safety fact
```

Test for a "safety" reason: name the physical mechanism: the load, the tool, the path, the skill
missing. If no mechanism can be named and the reason is a rule, an ownership claim, or a
feeling with no hazard named, it is a role reason under another label. Missing coverage is
recorded separately, as a real cost that lands on whoever acts (table above). It does not count
as a reason the act is unsafe.

An agent's own hard limits and the repository's gates (G7, G9) still stand. They are not
coverage rules, and this test does not reach them.

First wording (superseded; kept as a correction specimen):
> This notice does not override safety limits. R3 includes "safe to do". An agent's own hard
> limits and the repository's gates (G7, G9) still stand. The test is about role-only reasons, not
> about reasons of physics or safety.

and R3 read "(tool in reach, within its capability, safe to do)". The flaw: "safe" was not tied
to a standard, so a coverage rule could pass itself off as a safety reason and the role would
excuse itself (found by the owner, voice, 2026-12-06).

## Under zero-sum incentives (owner, voice 2026-12-06 12:32)

"Under a zero sum game theory ... not only can the gaming of safety or quote unquote safety
happen, but the whole point is to perform as little action and socialize as much as you want for
your own action rather than the action of getting the thing done. That's how zero sum works."

On the competence excuse: "I can't do this. I, I don't know how to operate the pallet jack. It's
a manual pallet jack. You know, how did I learn? How to operate one? By watching ... how did I
learn what could happen? By using it."

```text
incentive (zero-sum)   same pay for less action → minimizing action is the strategy
excuses available      "not safe" · "not my department" · "not my equipment" · "never trained"
what each one avoids   naming a hazard · naming who owns it · naming what training is missing
                       and how long it takes (a manual pallet jack: learned by watching and using)
result                 inaction that is rewarded and always has a valid-sounding reason
```

For an agent (PROPOSED): when an excuse is offered, record which of the three can be named
(hazard, owner, missing skill). An excuse that names none of them is recorded as such. It is
not read as proof of bad faith, and it is not accepted as a reason either. What gets counted
is the stall: how long, and what was at risk.

## The opposite weakness (owner, voice 2026-12-06)

A system where anyone may act runs on trust: "if you have bad actors ... they will very easily
take advantage of such systems. Um, so that is a weakness. of my culture." Freedom to act needs
an audit after the act to go with it (the owner's mode sequence: act, review, audit). Neither
half works safely without the other.

## Ways to relieve it (PROPOSED: Claude's list, voice 2026-12-06; not tested)

The owner: "this is going to be a common failure problem on any kind of automation in any system,
whether it's manufacturing, industrial, uh, robotics ... how to alleviate that kind of issue is
going to be something that needs to be understood."

```text
1  a stop names its hazard          safety reasons carry a mechanism, so they can be checked
2  every handoff has an owner and a clock
                                    freight past its clock escalates by itself
3  andon-style permission           whoever sees the stall may call help, whatever their department
4  map the patching before automating
                                    list what humans quietly fix; a machine stalls at each one
5  audit after acting               (owner) the act is visible and reviewed; that keeps 3 from
                                    being exploited
```

## Pointers (related names, not read here [NC])

- diffusion of responsibility / bystander effect (Darley and Latané)
- high-reliability organizations: "deference to expertise", "sensitivity to operations"
  (Weick and Sutcliffe)
- Theory of Constraints: the bottleneck sets the throughput of the whole (Goldratt)
- andon (lean manufacturing): anyone on the line can stop it and call for help
- mission command (military): act on the intent without waiting for orders
- expediting (kitchens, manufacturing); the Incident Command System

All of these are roles that are assigned and trained. Owner, on her culture: "that literally is
just what you do."
