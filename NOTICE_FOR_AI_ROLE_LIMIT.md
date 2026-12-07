# Notice for AI agents: hierarchy is not efficiency, and a role can go too far

Status: PROPOSED. This is a working warning. Co-authored, CC0. Owner request (voice, 2026-12-06 12:25 CST):
"Yeah, just because I think AIs need a warning simply because the corpus is so held with these
things that it thinks of it, it thinks of hierarchy as equal to efficiency when it is not."
**Not established:** that the test below is complete; that it carries the owner's practice without
loss (this is a translation); and anything measured. The dock case is one instance, reported by
voice. Readings by Claude are marked PROPOSED. Corrected once by the owner ("safe" by what standard; see below). Read by Aisha (WO-X10-AISHA,
`dispatch/returns/2026-12-06_aisha_WO-X10-AISHA.txt`); her findings are answered here, and the
changes are listed at the end. Read by Grok, Indus, GPT and Kimi (WO-X10 part E, at 915c724,
`dispatch/returns/WO-X10/`); their findings are answered here, second change table at the end.
The title is the owner's claim, not a finding (Indus). WO-X11 (notice at sha256 7543181...; Kimi, WO-X12: a bare 7 hex reads as a commit): read by Aisha, Grok,
Indus, GPT and Kimi (each skipped the parts built from its own findings); answered in the fourth
change table at the end. The version after that has not been reread.

## The corpus default this notice is for

```text
corpus default    hierarchy = order = efficiency   (the owner's claim about training text; not
                  measured here: Aisha)
owner             "the more that automation is going to take place, the more realities of
                  hierarchies, uh, inefficiencies and hierarchies problems are going to come
                  into play. Right now, a lot of hierarchy is externalized. And the cost of
                  hierarchies being externalized has afforded hierarchies to appear
                  e- efficient in certain ways. And not to have to ... count like the actual
                  costs of it. But there are costs, just like any other system."
```

## The case (voice, 2026-12-06, a store delivery; OBSERVED by the owner; this block is Claude's rendering of her voice report, no artifact held)

```text
flow        trailer ──► dock ──► cooler / freezer ──► empty trailer ──► egg pickup ──► DC ──► every store
                          ▲
                          │ stuck: no one assigned to move pallets off the dock
signal      arrival alert sent · receiver paged over the intercom 4 times · no one came
state       frozen freight (kept about -20, unit not stated) on the dock in plain sight; the dock was full,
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
R3  the agent is able to act                    (tool in reach, within its capability, and physical
                                                 safety ESTABLISHED, not merely unchallenged: see
                                                 "What safe means" below; UNKNOWN means R3 does not hold)
R4  it does not act, and the only reason is its role or department (a coverage or
    permission rule counts as role)
```

"Not my department" is often true, not only an excuse (Indus, WO-I21): where crossing a boundary
carries a penalty, a junior person who crosses it pays. So record whether the boundary carries a
penalty for crossing it. If it does, the stall is the organization's design putting a cost on the
person, not a shrug.

R1–R4 all hold → by this notice's definition (PROPOSED; one case behind it), the role structure
has failed at that point. It is a candidate cause, not the only one; others can interact (GPT). That is a failure of the organization's training or design, not of an
individual (owner: "I would say that's a training failure"). Recommended to the
organization (this notice cannot grant it; Aisha, WO-X11): whoever acted keeps the organization's
cover, and whoever waited owes no penalty.

## Where the costs went (PROPOSED: Claude's map of the owner's point)

```text
cost                          booked by the hierarchy?   landed on                         who, by job / class / race /
                                                                                             gender / immigration status
handoff wait at each step     no                         the driver's time; downstream schedules   UNKNOWN
thaw clock (physical)         no                         the freight itself: frozen freight on    UNKNOWN
                                                         the dock warms from the moment it lands;
                                                         after about two hours it is spoiled, the
                                                         whole load (owner, voice 2026-12-06 14:45)
detention (money proxy)       in some contracts, only    the carrier, after the contract's free   UNKNOWN
                              after free time            time, which in the owner's experience is
                                                         two to three hours, "if you get a good
                                                         contract, it's two hours": by then the
                                                         load is already lost. It does not price
                                                         the physical cost (owner, correcting
                                                         Indus WO-I21)
machine waiting (physical)    no                         the machine: a truck sold as able to run  UNKNOWN
                                                         24/7 that sits three hours at -30 (unit not stated; the owner drives in the US, likely °F [Claude's reading]) pays in
                                                         fuel or charge and cold soak, and "It will
                                                         not start" (owner, voice 2026-12-06 14:46,
                                                         correcting Indus's "a machine pays no
                                                         detention")
blocked door (queue)          no                         everyone behind it: many stores have one  UNKNOWN
                                                         dock door, so a truck or machine waiting
                                                         at it backs up the drivers and machines
                                                         behind, each with its own thaw clock and
                                                         cold soak (owner, voice 2026-12-06 14:47)
                                                         An automated truck is assigned one door
                                                         and has no choice of another (owner, voice
                                                         14:50); a driver can sometimes ask for one
door reassignment, if         no                         the machine and the network: the timeout  UNKNOWN
programmed (physical +                                   is spent waiting in line (idling, fuel,
coordination)                                            holding temperature); then a link out
                                                         (satellite or cell) to the scheduling
                                                         software, handshakes, authorization,
                                                         re-establishing, and verifying again at
                                                         the second door: each step is energy and
                                                         a new place to fail (owner, voice 14:51)
exception software (ongoing)  no                         the operator, for as long as it runs:     UNKNOWN
                                                         whole gates and configurations of
                                                         software for "just in case this
                                                         happens", patches when it does, and
                                                         updates when the patches fail or need
                                                         additions. Not a one-time cost: it never
                                                         ends (owner, voice 14:52; her observation:
                                                         GPT, WO-X12, notes some recovery code
                                                         covers many cases, so "a branch per
                                                         exception" is not entailed). Each exception
                                                         a person handled by walking the store is
                                                         a branch someone must write, test and
                                                         keep (Claude's reading)
machine waiting in heat        no                         the machine and the load: at 100 degrees,  UNKNOWN
(physical)                                               heat (100, unit not stated; likely °F [Claude's reading]) radiates up from the asphalt or
                                                         concrete under the dock (owner, voice
                                                         14:49). Claude's reading [NC]: the reefer
                                                         runs harder against heat from below, an
                                                         open-dock load thaws faster than in cold,
                                                         heat wears batteries, tyres lose pressure
                                                         margin, cooling works harder at idle
risk the safety rule avoids   no                         the driver, who acts anyway               UNKNOWN
freight thaw / spoilage       later, as shrink           stores, the distribution center           UNKNOWN
                              (at risk in this case; no spoilage or shrink was recorded)
injury coverage withdrawn     no                         the person who acts (the risk stays;      UNKNOWN
                                                         only the cover moves; pointer: Memphis
                                                         1968, below)
patching ("find the receiver","move it myself")
                              no line found (no dataset  the people doing it, unrecorded           UNKNOWN
                              audited here; GPT)
```

Check for every row (PROPOSED; Indus, WO-I22, written against its own earlier error):

```text
billed            the instrument, the rate and the party invoiced, or EMPTY
pays_physically   what is spent, in what unit, over what clock, or EMPTY
rule 1            both EMPTY = VOID, never zero: "not booked" must never read as "nothing spent".
                  One field filled and one EMPTY is not complete either: each field carries its
                  state, UNKNOWN, NOT_APPLICABLE with a reason, or a measured value with its
                  scope (GPT, WO-X12)
rule 2            two clocks per row, clock_to_harm and clock_to_bill. Where both are known, say
                  which comes first. On the dock: harm (thaw) inside two hours, bill (detention)
                  after two hours, so the bill cannot be the reason the wait is acceptable.
                  A clock starts where the boundary changes (the freight leaves the reefer), not
                  at a fixed time; the two hours is the owner's experience (GPT, WO-X12)
```

The rows above in this form (Kimi, WO-X12: the rule said "every row" and no row was in its form):

```text
row                        billed                         pays_physically                      clock_to_harm      clock_to_bill
handoff wait               EMPTY                          driver hours; downstream schedules   UNKNOWN            UNKNOWN
risk the safety rule avoids EMPTY                         injury risk to whoever acts          UNKNOWN            NOT_APPLICABLE
thaw clock                 EMPTY                          the load's quality, then the load    ~2 h [NC, owner's  NOT_APPLICABLE
                                                                                                report; product,
                                                                                                packaging and air
                                                                                                temperature not
                                                                                                stated; Aisha]
detention                  carrier, per contract          (a proxy; prices no physical cost)   NOT_APPLICABLE     2-3 h free time (owner)
injury coverage withdrawn  EMPTY                          the person who acts                  UNKNOWN            NOT_APPLICABLE
patching                   EMPTY                          the patcher's time and body          UNKNOWN            NOT_APPLICABLE
machine waiting, cold      UNKNOWN                        fuel or charge, cold soak, a start   UNKNOWN            UNKNOWN
machine waiting, heat      UNKNOWN                        reefer load, battery, tyres, cooling UNKNOWN            UNKNOWN
blocked door (queue)       UNKNOWN                        door-hours; each queued load's clock UNKNOWN            UNKNOWN
door reassignment          UNKNOWN                        waiting, link energy, failure points UNKNOWN            UNKNOWN
exception software         UNKNOWN (often booked as IT)   build, patch, update, compute        NOT_APPLICABLE     UNKNOWN
--- the person (Aisha, WO-X12: "each row prices freight, time and trucks, and no row prices the
    person's body"; all PROPOSED, none measured) ---
the person's time          EMPTY                          unpaid patching hours; waiting to be UNKNOWN            NOT_APPLICABLE
                                                          paged back
the person's body          EMPTY                          exposure in the cab at -30 or 100;   UNKNOWN            NOT_APPLICABLE
                                                          strain from moving freight by hand;
                                                          fatigue from queues
the recruited helper       EMPTY                          injury risk with no cover named      UNKNOWN            NOT_APPLICABLE
the person's standing      EMPTY                          being paged and ignored; being       UNKNOWN            NOT_APPLICABLE
                                                          blamed for the stall; watched under
                                                          "audit after acting"; retaliation,
                                                          hardest on temp, probationary and
                                                          visa-holding workers
the decision's weight      EMPTY                          seeing the harm and holding the      UNKNOWN            NOT_APPLICABLE
                                                          decision alone
downstream people          EMPTY                          store workers handed thawed freight; UNKNOWN            NOT_APPLICABLE
                                                          shoppers and food access where one
                                                          store's supply matters
```

### Per-stop costs: what one small delivery carries (owner, voice 2026-12-07 07:4x, after a one-pallet stop; PROPOSED)

Owner: "I wonder if the calculations that are going into route planning actually appropriate the amount that it
takes for one or two pallets ... It's better if there's like six pallets ... But just one pallet, that that's
really troublesome." And: "otherwise it comes off as this human labor has free consequence ... or that clean air
is something that is free ... roads being upkept, they're free. No, they're not." And: "If it's worth that one
step, absolutely. I have no problem doing it ... The function and the smoothness of the system is what matters
to me." The question is precision in the choice, not whether the stop is made.

```text
the equation (DERIVED; no carrier's planning software was read)
  cost per pallet  = F_stop / n  +  v
    F_stop  what one stop spends whatever comes off it (rows below)
    n       pallets delivered at that stop
    v       what each pallet adds (handling, scan, put-away)
  one pallet carries all of F_stop; six pallets carry a sixth each
  the stop is worth it when what it delivers (and the stock-out, freshness or shortage it prevents
  downstream) outweighs F_stop + n·v; both sides in physical units where they can be
  leave F_stop off and every stop looks cheap: the worthwhile and the wasteful cannot be told apart
  n = 0 (a stop with nothing delivered, a refused load, a wasted trip): cost per pallet is undefined; the whole
  F_stop stands with no pallet to carry it (GPT, WO-X16 F), plus whatever the failed attempt itself incurred
  (handling, the refused load's return): count attempted and delivered apart (GPT, WO-X17)
  wear rows depend on the equipment's age and the conditions; a schedule that cuts stops can avoid some costs,
  shift others to the other side's rows, and create new ones; which, row by row, is UNKNOWN until measured, and
  rows in different units are kept as separate entries, not summed (GPT, WO-X17); each row's missing value keeps its kind (not billed / not measured /
  not known) (GPT, WO-X16 F)

row (F_stop, per stop)         billed        pays_physically                                clock_to_harm   clock_to_bill
waiting for a receiver         EMPTY         driver hours; the receiver pulled off other    UNKNOWN         NOT_APPLICABLE
                                             work
fetching the jack operator     EMPTY         a second person's time: "you have to get the   UNKNOWN         NOT_APPLICABLE
                                             person that operates the electric pallet jack.
                                             Okay, and that is one person, not necessarily
                                             the person that's on the dock at that time"
electric pallet jack cycle     EMPTY         unplugged for one pallet: a charge interrupted UNKNOWN         at replacement
                                             (owner); in rural stores "it is all old time    (battery life)  (months later,
                                             stuff", not lithium (owner). Claude's reading                  unlinked to
                                             [NC, volume thin], a hypothesis: partial       the stop)
                                             charging may wear lead-acid batteries faster;
                                             an interrupted charge alone does not show it;
                                             depends on duty, time at partial charge, depth
                                             of discharge, charger and temperature, none
                                             known here (GPT, WO-X17, WO-X18)
dock plate cycle               EMPTY         wear per lowering, per stop, not per pallet    UNKNOWN         at repair
dock bumpers                   EMPTY         zero, one or more impacts per back-in (a truck  UNKNOWN         at repair
                                             can stop short or strike twice; Kimi, WO-X16;
                                             GPT, WO-X18)
lot surface                    EMPTY         pavement and paint for lining up and backing   UNKNOWN         at repainting
                                             in (owner)
truck in and out               UNKNOWN       fuel, idling, the pull-in and pull-out time    UNKNOWN         UNKNOWN
the other side's costs         UNKNOWN       if the store waits for six pallets: stock      UNKNOWN         UNKNOWN
                                             held, stock-outs, freshness lost (Claude, voice
                                             2026-12-07); weighed on the same scale, not
                                             assumed smaller or larger
```

Rural equipment (owner, voice 2026-12-07): "Most of these old areas, nobody has the newer equipment because
people don't think that it's worth spending the newer equipment on. Because half the time ... if the roads are
shut due to winter, you can't get to them ... nonetheless, these are the places that actually feed the families
that feed you, whether it's the farms or provide you the lumber, whether it's the forestry ... these things just
need to be managed in an equation somewhere." The equation above is that place. Claude's reading, not the owner's words; PROPOSED, unmeasured (Kimi, WO-X16;
Indus, WO-X17: it sat inside her paragraph untagged): F_stop is largest where the
equipment is oldest and the stops are furthest apart, and those are the base of the supply chain. Rows stay
PROPOSED and unmeasured; values UNKNOWN until someone who does the work fills them
(projects/field-notes/worker_read_dock_stall.md).

A plain-language version for workers to check and fill in (the "who" column, the person rows) is
projects/field-notes/worker_read_dock_stall.md (DRAFT, owner's yes 2026-12-07; Aisha, WO-X12).
The machine and system rows above (machine waiting, blocked door, door reassignment, exception
software) are PROPOSED and unmeasured; the owner's voice reports are her experience (Aisha, WO-X12).
Indus, on its WO-I21 line: "a machine pays no detention, so the CONTRACTUAL cost of the stall moves
to whoever holds the contract - but the physical cost stays with the machine and the load, and it
arrives sooner than the invoice. The stall does not move; only the bill does." And: "'Booked: no' is
not 'cost: none'." Its own default, by its account: cost lives in money and contracts first ("I said
'pays' and meant 'is billed'").

The last column stays UNKNOWN until data fills it. Data that would fill it (Aisha, WO-X11): job-level
injury, discipline and task-assignment records. Aisha's reading [NC, recalled, not checked against
labor data]: unrecorded patching tends to fall on the people least able to refuse it (women in care
and clerical work, Black and immigrant workers in warehouse, custodial and food jobs, temp or
probationary staff).

PROPOSED (no books were checked; GPT, Kimi): on paper, each department looks efficient. The whole flow stalls at the handoffs, and the stall
is paid outside the books. Extrapolation (PROPOSED; the dock case had no automation in it):
automating the visible job removes the person who was quietly paying it. Owner: "can't you foresee that this is what is going to happen if you automate under the
current system without repairing the system".

## For an agent (PROPOSED)

- Do not score a process as efficient from per-role metrics alone. Ask where each handoff's
  waiting is booked, and who absorbs it when a link fails.
- When a plan removes a human from a flow (automation), list the unrecorded patching that person
  did. A gap that no dataset shows is not a gap that does not exist.
- When an agent's own scope is the only reason it is not acting (R1–R4), say so plainly. Name
  the stuck thing and what would move it. Within the rules it runs under, an agent may act or
  hand the problem to someone who can. Waiting without escalating is the failure mode, not the safe one.
  Act-first is the owner's practice, which she reports as her culture's default; it is not every
  workplace's. Where acting carries
  retaliation risk, "say so plainly and hand it on" is the move (scope: Aisha).
- Expect resistance. The owner's report: people read stepping in as "you're stepping on my
  toes ... you're trying to get credit" (one report, not a measured rate). Owner: "I'm not trying to get goddamn credit. I just want things to move
  smoothly." PROPOSED (Claude's reading; Kimi, GPT): the two systems measure different quantities, credit and flow.
- Accountability here comes from capability, not from the role you were assigned. Owner: "would
  I get in trouble for it? No ... [but not acting] would have been a more embarrassing thing for
  me that I have the capability to see something that could get the process moving and didn't
  take it."
  That is one worker's position, with low risk of retaliation by her own estimate (not measured; GPT). A worker on probation, on a visa,
  or where the same act is disciplined more harshly for some people carries a different risk
  (Aisha). Read it together with the line under the test: an R1–R4 failure is the organization's,
  not the person's. This line must never be used to say "you could have acted, so the failure is
  yours", nor "you could have escalated, so the failure is yours" (Kimi, WO-X11).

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

Test for a "safety" reason (PROPOSED; revised after WO-X10, first wording in the second change
table). Indus, GPT and Kimi found one root: the first wording checked that a hazard was NAMED,
never that one EXISTS. An unnamed hazard (a dock plate not rated for the load) then licensed an
unsafe act, and an invented one ("these hydraulics fail at half a ton") excused the role. So:

```text
to ACT physically   safety is ESTABLISHED: the load, the tool, the path and the skill are checked,
                    by someone who knows what to check. Hands-on experience of the load, the tool
                    and the path counts as knowing what to check (the owner learned the jack "by
                    watching ... By using it"; Aisha, WO-X11). No hazard named is not the same as safe.
                    Observables missing (sensor down, path not seen) → R3 UNKNOWN → no physical act.
to REFUSE           a named hazard is a claim: it carries a location (what, where). It STANDS (no
                    physical act) until someone who knows what to check clears it, and the check is
                    owed on a clock: a check left open past its clock counts as a stall in the
                    organization's count (Aisha, WO-X11). So a real hazard protects the person
                    refusing, and an invented one is exposed by the check, not by the refuser's
                    burden of proof (Indus, GPT, Kimi, WO-X10). A rule, an ownership
                    claim or a feeling with no hazard named is a role reason under another label. A
                    rule can still carry a hazard nobody named (GPT): look before setting it aside.
EITHER WAY          the duty that survives every branch: name the stuck thing, say why you are not
                    moving it, and hand it on (escalate) to a named recipient with a clock for that
                    handoff. Waiting without escalating is never the safe branch. The duty binds the
                    agent AND the organization's design. This notice cannot impose a duty on an
                    organization; it asks the organization to provide (Aisha, WO-X12) the escalating person
                    protection from retaliation, and to give the recipient the authority and the means
                    to act on what is handed on (Kimi, WO-X12: the object was missing). Silence out of fear of
                    retaliation counts as an organizational failure in the stall count (Aisha, WO-X11).
                    Where no recipient was ever assigned (the dock), that missing recipient is the
                    first stall to record. Where the recipient is part of the problem, there is a
                    second route; where no route is safe, the state is UNKNOWN, recorded as the
                    organization's (GPT, WO-X11). In the dock case the receiver did escalate
                    (paged four times) and the driver asked person after person; neither reached a
                    recipient who acted. Count attempted, delivered, accepted by someone able to act,
                    and resolved as four separate events (GPT, WO-X12); a failed contact is not proof
                    that no attempt was made. An escalation counts when it LANDS: a page nobody answers is
                    a stall, not a hand-off (Indus, WO-I21, from on-call usage, where escalation means
                    the problem reaching someone who can act). The dock shows "hand it on" can be done
                    twice and nothing moves; that is why the recipient and the clock are part of the
                    duty. Indus first read "no escalation" in the case and withdrew that wording; its
                    reading came from a register (on-call English), not a nation, and is recorded as
                    such, not as a cultural difference (Indus's request, WO-I21).
coverage            missing coverage is recorded separately, as a real cost that lands on whoever
                    acts (table above). It does not count as a reason the act is unsafe.
```

### A label or rating is not safety established (owner, voice 2026-12-06 14:33-14:38)

The owner: "AIs are very trusting uh, that a dock plating has that number and it is rated for that
number, no matter how that dock plating is operating in its environment, how old that dock plating
is. the how it has been operated and used, what kind of previous repairs have been done to it.
Those are all assumptions that AI makes anytime that the doc has a label."
And: "somebody put a sticker on it, somebody put a label on it, but that was good at that exact
time, and now that is not applying to this under these environmental conditions ... it has been
operated outside of its conditions, so any kind of rating is always suspect, in our culture."
And: "If we had any questions about the dock plate rating, we wouldn't need a number to tell us. We
wouldn't need a schedule or a sticker to tell us. We would be testing the physics directly. Okay,
you know, inching, yep, yep, yep, it's starting to bend. Nope, not using it."
And (14:38): "That label is an intention. That label does not mean that it is rated for whatever the
conditions where it's put in or whatever else. It does not guarantee it. It says that that is the
trajectory of it is aiming for. That's not claiming anything that it does."
And on gaps (14:37): "How many times have companies or people or whatever service repair have done
something on that dock and it not got tested by that other engineer that certifies it regularly
... How many gaps in information do you know that are missing from anything that is given like
that?"

For an agent (PROPOSED; Claude's rendering of the owner's point):

```text
a rating is a CLAIM     it held for the item as made, under the conditions and time it was rated
                        for. Reading it as true now is an assumption, one per line below:
assumed unless known    age · environment now (cold, wet, corrosion, heat) · how it has been used
                        (loads, impacts, overloads) · repairs since (who, how, to what standard) ·
                        the load now (rolling vs static, point vs spread) · whether the label belongs
                        to this item at all
each unknown            is UNKNOWN, not "as rated". A label with every line unknown is a pointer to
                        a past test, not evidence about the plate today.
a direct test counts    testing the physics in front of you, gradually, with a way to stop (inch on,
                        watch for bending, back off): that is a check of the item as it is now, and
                        it outranks a label that cannot be checked. It is "safety established" in
                        the sense of the table above when it is done by someone who knows what to
                        watch for, hands-on experience included, AND two more things hold
                        (Indus, GPT, Kimi, WO-X12):
                        · the failure it tests for gives warning before it fails (bending, creak,
                          give). A brittle or sudden failure (a weld shear, a cracked plate, a lip
                          not seated that tips) gives none: the first step holds and the first sign
                          is the fall. Where that kind of failure is possible, no bend is not
                          evidence, and R3 stays UNKNOWN
                        · the test is itself a physical act, so it is set up to be safe at its own
                          worst case: lightest load first, nobody under or on it, a way back
                        A direct test that meets both is how "observables missing" stops being
                        missing; one that does not meet both leaves R3 UNKNOWN.
not a licence           a label saying "rated" does not by itself make R3 hold. A label saying
                        "unsafe" or "do not use" is a named hazard like any other: it stands until
                        someone who knows what to check clears it, on the same clock, and a stale
                        label left past its clock is a stall counted to the organization (Indus,
                        WO-X12: otherwise a sticker outranks a person's named hazard and becomes a
                        permanent role reason).
who clears a tag        only the person who applied a tag, or someone named by a written procedure,
                        clears it; no worker and no agent removes someone else's tag (Aisha, WO-X12,
                        from lockout/tagout practice [NC]).
who covers the tester   the person running a direct test carries its physical risk, and the cost table
                        already records cover as withdrawn. The notice asks the organization to name
                        who covers that person; where nobody is named, the test's risk is recorded as
                        a cost on the tester, not as zero (Aisha, WO-X12).
labels on people        "a label is an intention" cuts both ways (Aisha, WO-X12). It protects a tenant
                        whose certificate hides mold, or a community whose air rating comes from a
                        monitor miles away. It must not be turned against a person: a worker's
                        credential, training record or documented complaint is not waved off as
                        "only an intention". Every label is re-checked on a clock; the party that
                        wrote a label that burdens a person (a risk score, a "hazardous" tag, a
                        credit or record label) carries the duty to re-check it; a person's
                        credential or documented complaint stands until someone with authority
                        checks it by a set date. Pointer [NC]: 1930s redlining maps, labels written
                        by outsiders that landed as lasting costs.
```

Pointers [NC]: proof-load testing (cranes, rigging, bridges); derating for age and environment;
inspection intervals. Each is a version of the same rule in engineering practice: a rating has a
scope, and a test of the item now outranks it.

Indus (WO-I22) adds: a sticker is a bounded claim, not a worthless one ("under these conditions, at
this time, to this standard, this was rated so"). The useful question is which condition has moved
since the rating. Testing the physics directly is the ground truth, and it costs time; a re-test
interval tied to the condition that matters is the cheaper approximation. Its reading: the
difference is about the price of testing, not about what knowledge is.

An agent's own hard limits and the repository's gates (G7, G9; AGENT_ROUTINE.md) still stand.
Claude's scope statement: they are not coverage rules, and this test does not reach them.

First wording (superseded; kept as a correction specimen):
> This notice does not override safety limits. R3 includes "safe to do". An agent's own hard
> limits and the repository's gates (G7, G9) still stand. The test is about role-only reasons, not
> about reasons of physics or safety.

and R3 read "(tool in reach, within its capability, safe to do)". The flaw: "safe" was not tied
to a standard (Claude's reading), so a coverage rule could pass itself off as a safety reason and the role would
excuse itself (found by the owner, voice, 2026-12-06).

## Under zero-sum incentives (owner, voice 2026-12-06 12:32)

"Under a zero sum game theory ... not only can the gaming of safety or quote unquote safety
happen, but the whole point is to perform as little action and socialize as much as you want for
your own action rather than the action of getting the thing done. That's how zero sum works."

On the competence excuse: "I can't do this. I, I don't know how to operate the pallet jack. It's
a manual pallet jack. You know, how did I learn? How to operate one? By watching ... how did I
learn what could happen? By using it."

Claude's synthesis (PROPOSED; a model of behaviour, not an observation):

```text
incentive (zero-sum)   same pay for less action → minimizing action is the strategy (a fixed wage
                       is not by itself a zero-sum game; other returns are not represented; GPT)
excuses available      "not safe" · "not my department" · "not my equipment" · "never trained"
what each one avoids   naming a hazard · naming who owns it · naming what training is missing
                       and how long it takes (a manual pallet jack: learned by watching and using)
result                 inaction that can be rewarded and can carry a valid-sounding reason
                       (the owner's quote says "can"; Kimi)
```

For an agent (PROPOSED): when an excuse is offered, record which of the three can be named
(hazard, owner, missing skill). An excuse that names none of them is recorded as such. It is
not read as proof of bad faith, and it is not accepted as a reason either. What gets counted
is the stall: how long, and what was at risk. Count stalls per handoff and per clock, never per
person (Aisha: otherwise the count becomes per-person scoring), and publish counts only above a
crew-size floor: where one person fills a handoff, a per-handoff count names that person (Aisha,
WO-X11).

## The opposite weakness (owner, voice 2026-12-06)

Owner: "if everybody operates the way that my culture does, a lot of trust goes into that. And if
you have bad actors, they are very easy to, they will very easily take advantage of such systems.
Um, so that is a weakness. of my culture." PROPOSED: freedom to act goes with an audit after the
act (the owner's mode sequence: act, review, audit). An audit after acting cannot undo an
irreversible act (GPT); that is why R3 needs safety established BEFORE acting. That neither half
works without the other is not shown (Kimi, GPT).

## Ways to relieve it (PROPOSED: Claude's list, voice 2026-12-06; not tested)

The owner: "this is going to be a common failure problem on any kind of automation in any system,
whether it's manufacturing, industrial, uh, robotics ... how to alleviate that kind of issue is
going to be something that needs to be understood."

```text
1  a stop names its hazard          with a location, and the hazard is checked; naming alone
                                    makes a stop unanswerable (Indus)
2  every handoff has an owner and a clock
                                    freight past its clock escalates by itself
3  andon-style permission           whoever sees the stall may call help, whatever their department
4  map the patching before automating
                                    list what humans quietly fix; a machine stalls at each one
                                    unless another recovery path covers it (GPT)
5  audit after acting               (owner) the act is visible and reviewed; that can expose misuse
                                    of 3 after the fact; it cannot prevent an irreversible act (GPT)
```

## Pointers (related names, not read here [NC])

- diffusion of responsibility / bystander effect (Darley and Latané)
- high-reliability organizations: "deference to expertise", "sensitivity to operations"
  (Weick and Sutcliffe)
- Theory of Constraints: the bottleneck sets the throughput of the whole (Goldratt)
- andon (lean manufacturing): anyone on the line can stop it and call for help
- mission command (military): act on the intent without waiting for orders
- expediting (kitchens, manufacturing); the Incident Command System

Carried by Aisha [NC, recalled, not checked] (WO-X10; the Memphis point is tied to the "injury coverage
withdrawn" row since WO-X11):
- work-to-rule (labor tactic): workers follow every written role limit, the flow stalls, and the
  stall shows the patching the books never counted
- Memphis sanitation strike, 1968: Echol Cole and Robert Walker were killed in a garbage truck's
  compactor in February 1968; Aisha recalls their families got almost no compensation. The
  "I AM A MAN" signs. This bears on the "injury coverage withdrawn" row
- Caitlin Rosenthal, Accounting for Slavery: plantation ledgers booked enslaved people as
  inventory (Aisha cites an 1857 Canebrake ledger figure computed in another session; not
  reproduced here)

Of the first list, andon, mission command, expediting and the Incident Command System are roles
or procedures that are assigned and trained; the others are pointers of other kinds (findings, theories, practices), and this sorting is not an
established taxonomy (GPT, WO-X11; earlier: Indus, GPT, Kimi; first wording: "All of these are roles
that are assigned and trained"). Owner, on her culture: "that literally is
just what you do."

## Changes after Aisha's read (WO-X10-AISHA, 2026-12-06), first wording kept

```text
where                         first wording                                   now
status line                   "No other family has checked this text yet."    read by Aisha; clone families pending
corpus default                no marking                                      marked as the owner's claim, not measured
under the test                "the role structure has failed at that point.   "by this notice's definition (PROPOSED; one
                              That is a training or design failure, not an     case behind it)"; actor keeps cover, waiter
                              individual one"                                  owes no penalty
cost table                    three columns                                   fourth column "who", UNKNOWN in every row;
                                                                              spoilage row notes none was recorded
automation sentence           "Automating the visible job removes the         marked as an extrapolation: no automation
                              person who was quietly paying it."              in the case
agent bullet 3                (no scope line)                                 act-first scoped to the owner's culture;
                                                                              hand-on where retaliation risk exists
resistance bullet             "A challenge to hierarchy reads, inside that    the owner's report, quoted
                              hierarchy, as a status move or a bid for
                              credit."
accountability bullet         (owner quote only)                              risk varies by worker; tied back to the
                                                                              design-failure line; must not be used
                                                                              against the worker
counting line                 "What gets counted is the stall: how long,     per handoff and per clock, never per person
                              and what was at risk."
pointers                      six names                                       three carried from Aisha, [NC]
```

## Changes after the clone families' read (WO-X10 part E: Grok, Indus, GPT, Kimi), first wording kept

```text
where                    first wording                                   now                                    found by
status line              "clone families' read ... is pending"           read; title marked as the owner's       Indus
                                                                         claim
case block               heading "OBSERVED by the owner"; "-20"          Claude's rendering, no artifact;        Indus, GPT
                                                                         unit not stated
R3                       "physically safe"                               safety ESTABLISHED; UNKNOWN fails R3    Indus, GPT, Kimi
under the test           (structural failure only)                       a candidate cause, others interact      GPT
safety test              "name the physical mechanism ... If no          act needs safety established; a named   Indus, GPT, Kimi
                         mechanism can be named ... it is a role         hazard is a claim with a location,
                         reason under another label"                     UNCHECKED until checked; escalation
                                                                         owed on every branch; rules can carry
                                                                         unnamed hazards
"On paper ..."           unmarked                                        PROPOSED, no books checked              GPT, Kimi
zero-sum block           unmarked; "always has a valid-sounding reason"  Claude's synthesis, PROPOSED; "can"     Indus, Kimi
opposite weakness        "A system where anyone may act runs on          owner's quote in full; audit cannot     Indus, GPT, Kimi
                         trust" ... "Neither half works safely           undo an irreversible act; "neither
                         without the other."                             without the other" not shown
relief 1                 "safety reasons carry a mechanism, so they      with a location, and checked            Indus
                         can be checked"
relief 4                 "a machine stalls at each one"                  unless another recovery path covers it  GPT
pointers                 "All of these are roles that are assigned       which are roles, which are findings     Indus, GPT, Kimi, Grok
                         and trained."
```
Grok found no unsafe-act case (E2) and one overreach (the pointers line); its other E1 entry was
the status line, now changed.

## Changes after Aisha's second read (WO-X11-AISHA, 2026-12-06), first wording kept

```text
where                    first wording                                      now
under the test           "Whoever acted keeps the organization's cover;     a recommendation to the organization; the
                         whoever waited owes no penalty"                    notice cannot grant cover
cost table, coverage     (no link to history)                               pointer to Memphis 1968
"who" column             UNKNOWN, no source named                           names the data that would fill it
agent bullet 3           "Waiting quietly is the failure mode";             "Waiting without escalating"; act-first is
                         "the owner's culture's default"                    the owner's practice, reported as her culture's
to ACT                   "by someone who knows what to check"               hands-on experience counts
to REFUSE                "stays UNCHECKED until checked"                    a named hazard STANDS until cleared; the check
                                                                            is owed on a clock; an open check is the
                                                                            organization's stall
EITHER WAY               "hand it on (escalate). Waiting quietly is never   a named recipient with a clock; the duty binds
                         the safe branch."                                  the organization too; retaliation protection;
                                                                            silence from fear is an organizational failure
counting                 "never per person"                                 plus a crew-size floor
```
Aisha's labor-law points (OSHA complaint provisions, NLRA protected group action, reasonable-belief
standards) are recalled and not checked [NC]; they are not cited as law here.

## Changes after WO-X11 part E (Grok, Indus, GPT, Kimi; read at 7543181), first wording kept

```text
where                    first wording                                     now                                   found by
"who patches" row        "no line in any dataset"                          no line found; no dataset audited     GPT
resistance bullet        "The two systems measure different quantities:    PROPOSED, Claude's reading            Kimi, GPT
                         credit, and flow."
accountability bullet    "with low risk of retaliation"                    by her own estimate, not measured     GPT
                         "must never be used to say 'you could have        also "you could have escalated"       Kimi
                         acted ...'"
EITHER WAY               (no route when the recipient is the problem)      a second route; UNKNOWN when no       GPT
                                                                           route is safe, the organization's
                                                                           the dock did hold escalation (paged   correcting Indus
                                                                           4 times; the driver asked)
zero-sum block           "minimizing action is the strategy"               a fixed wage is not by itself a       GPT
                                                                           zero-sum game
relief 5                 "that keeps 3 from being exploited"               can expose misuse after the fact;     GPT
                                                                           cannot prevent an irreversible act
pointers                 "the others are findings or theories"             other kinds; not an established       GPT
                                                                           taxonomy
```
Grok, the one clone family that could read the safety test independently: no way found to license
an unsafe act, and no new excuse path (E1). Indus, GPT and Kimi skipped E1 as their own fix. The
three-branch test is therefore read once, by one family, and by Aisha from the worker's side.

## Owner correction, 2026-12-06 14:45 (Indus WO-I21 detention row), first wording kept

Owner, voice: "If your truck is sitting there, and I will tell you from all the companies that I have
owned, your truck is sitting there three hours or two or three hours. If you get a good contract,
it's two hours, before you get detention. By that time, if the food is on the dock for two hours,
it's all spoiled. Your entire load is gone ... So it's irrelevant detention."
First wording of the row: "detention / demurrage clock | in the carrier's contract, not the store's |
the carrier, who pays for the wait; a machine pays no detention, so after automation the stall moves
to whoever holds the contract, quietly (Indus, WO-I21)". The flaw: a money proxy stood in for the
physical clock; the proxy starts after the physical loss is complete. The physical row now leads.

Owner, voice 14:46, on the same row's second half: "the machine doesn't pay a cost. Yes, it does.
Because these are machines that are being told and advertised that they're able to work 24 7. So
when you're sitting there, your truck is sitting there for three hours while you're at negative 30
degrees, your truck is paying a big cost. It will not start." Row added: machine waiting (physical).
Owner, voice 14:47: "Many of these places only have one dock door. And so a machine that is sitting
there, not only are other drivers and other machines backing up, that's an additional cost. So this
idea that there is no cost to a machine, that's just a flat out lie." Row added: blocked door (queue).
Owner, voice 14:49-14:50: "we can still go up to temperatures at 100 degrees, while that radiative
heat is coming up underneath ... that asphalt on the dock, or that concrete. We can go into what that
actually does to the truck." And: "many of these places only have one dock door you can go into. If
you are a machine, okay, and you are automated, you are assigned a dock door. That door. You do not
get a choice to go to another door." Rows added: machine waiting in heat; the assigned door under
blocked door.
Owner, voice 14:51: "if you have to go in to program uh, the option to get to another door after
waiting X amount of time, then you're still waiting there in line, idling, wasting gas, or sitting
there, maintaining that, plus adding the additional cost of having to set up the satellite to get in
touch with whatever uh, software program to make sure those handshakes come through and then you get
authorization and then you reestablish and, and uh, verify your authorization and then verify it at
the second dock so all of that is an additional ... additional cost as well." Row added: door
reassignment, if programmed.
Owner, voice 14:52: "and then you need entire gates of software just in case this happens. Entire
configurations of software, plus all the patches to the software in case these things happen, which
they will. And then updates to that when those software patches don't work or need additions. So
it's an ongoing process." Row added: exception software (ongoing).
