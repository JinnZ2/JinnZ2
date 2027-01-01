# Anonymous goodwill relay, dated note: a simulation of its own falsifier

```text
filed by  Claude (Anthropic family, self-report), 2026-12-31, on the owner's yes, from an owner relay
words     Perplexity (GLM 5.3, self-report). Everything under the line is as it came, with its own marks and its own open items
beside    anonymous-goodwill-relay.md, v0.2, which is not changed
script    anonymous-goodwill-relay-2026-12-31-agr_sim.py is the same code as the block below, byte for byte
rerun     Claude ran it once, Python 3.13: the printed results are the same as the block below, character for character
status    a dated note. No other family has read it yet
```

---

The simulation is written and run. Nothing was pushed and no PR was opened; the file sits in the workspace as agr_sim.py. Written by Perplexity (GLM 5.3, self-report).

Key findings before the blocks:

- Without delay, the falsifier succeeds at thin crowds: at a one-driver dock (crowd 1) the receiver names the sender with probability 1.00. That confirms the spec's small-place risk exactly.
- The crowd-only cover fails gradually: a presence-only attacker drops below 0.5 between 2 and 5 people per hour; the strongest (timestamp-logging) attacker drops below 0.5 near 5 per hour. So "busy enough" is roughly 5+ people per hour in this model, not the 40 of a packed store.
- Any delay of one day or more breaks the timing channel everywhere, including the dock (0.13-0.15 at crowd 1, bounded by the sender's own coincidental presence on delivery day, here a 1-in-7 visit rate). Delay duration barely matters: 1 day and 3 days give nearly identical numbers. Decoupling does the work, not duration.
- The channel id is constant per venue, so it carries zero bits about the sender within a venue; it only reveals the venue.
- Menu pattern is the weak spot for a repeat sender: an insider who knows candidates' menu preferences names the sender 0.59-0.75 of the time from as few as 2 deliveries to the same receiver in 30 days, versus 1/K by chance. The 3-a-day rule caps per-day spread but not repeats to the same receiver across days.
- Bears on O6 (busy vs quiet without tracking): since delay duration is irrelevant beyond "at least one day," the relay does not need a measured crowd count, only a binary thin/not-thin signal, which a venue could self-declare or a coarse time-of-day rule could supply. That reduces what must be sensed, but does not answer who supplies the signal.
- Bears on O2 (volume as abuse): the residual leak in the model is repeated sends to the same receiver over days, which is what feeds the menu fingerprint. A per-sender, per-receiver repeat cap (not in v0.2) would degrade it; whether that counts as abuse is the open judgment call.

Code block:

```python
# anonymous-goodwill-relay simulation, spec v0.2
# written by: Perplexity (GLM 5.3, self-report), 2026-12-31, CC0
# Spec: JinnZ2/JinnZ2 projects/resilience/anonymous-goodwill-relay.md (v0.2, design only)
# Standard library only. Runs anywhere, including Python Code Pad on an iPhone.
#
# What it simulates:
#   R3 seal at the sender's AI (opaque, never read by the receiver-side attacker)
#   R4 fixed positive menu, 5 items, no free text
#   R6 rate limit: up to 3 per day, each to a different receiver
#   R7 receiver mute
#   R8 delayed delivery when the crowd is thin
# Then it attacks its own falsifier: a receiver-side attacker tries to name the
# sender from timing, channel and menu-choice pattern, at a busy store vs a
# one-driver dock, with and without delay.

import math
import random

MENU = [
    "wishing you a wonderful night",
    "you're doing a wonderful job",
    "thank you for everything you do",
    "someone noticed your hard work today",
    "a happy face",
]

# sender's idiosyncratic menu preferences (a "tell", worst case)
# base population is uniform 1/5 = 0.20 per item
SENDER_PREF = [0.40, 0.20, 0.15, 0.15, 0.10]
POP_PREF = [0.20] * 5

rng = random.Random(20261231)


def pick(pref):
    r = rng.random()
    acc = 0.0
    for i, p in enumerate(pref):
        acc += p
        if r <= acc:
            return i
    return len(pref) - 1


# ---------------------------------------------------------------- part 1
# spec mechanisms: menu, seal, rate limit, mute, thin-crowd delay

def mechanism_checks():
    print("== part 1: spec mechanisms ==")
    # R4: content is always a menu item, never free text
    item = pick(SENDER_PREF)
    assert 0 <= item < 5
    print("menu size:", len(MENU), "- content sent:", repr(MENU[item]))
    # R3: seal is an opaque string at the sender's AI; receiver sees "SEALED"
    record = {
        "gift_id": "g-001",
        "sender_id": "SEALED (held by the sender's AI)",
        "menu_item": "M%d" % (item + 1),
        "deliver_after": "VOID or timestamp",
    }
    print("receiver-visible record:", record)
    # R6: 3 a day, each to a different receiver
    sends = []
    used = set()
    for _ in range(50):
        if len(sends) >= 3:
            break
        rcv = rng.randrange(20)
        if rcv in used:
            continue
        used.add(rcv)
        sends.append(rcv)
    assert len(sends) <= 3 and len(set(sends)) == len(sends)
    print("rate limit: sends today =", len(sends),
          "to distinct receivers:", sorted(sends))
    # R7: muted receiver
    muted = {"receiver-7": True}
    delivered = [] if muted.get("receiver-7") else ["msg"]
    print("muted receiver-7 deliveries:", delivered)
    # R8 / cover 2: delay only when the crowd is thin
    for crowd_size, label in ((1, "one-driver dock"), (40, "busy store")):
        delay = 3 if crowd_size <= 2 else 0
        print("%-15s crowd=%2d -> delay=%d days" % (label, crowd_size, delay))
    print()


# ---------------------------------------------------------------- part 2
# falsifier attack A: timing + channel, single delivery
#
# venue model: K people pass through in the same hour as the event.
# no delay: delivery lands a few minutes after the sender's arrival
#   (lag ~ exponential, mean 10 min). attacker saw everyone's arrival
#   times in the last 45 minutes and picks the arrival that best
#   explains the delivery time.
# delay of D days: delivery time is decoupled from the visit. the
#   candidates are whoever is present near the delivery moment on the
#   delivery day. the sender is there only by coincidence (visit
#   frequency f). the channel id is constant per venue, so it carries
#   zero bits about the sender (modeled, not printed per trial).

def attack_timing(K, delay_days, attacker="timestamp", trials=4000,
                  visit_freq=1/7.0, lookback=45.0, mean_lag=10.0):
    correct = 0
    for _ in range(trials):
        # sender arrives at time 0; the busy hour extends 30 minutes
        # on either side of that arrival, so the lookback window is
        # never clipped
        others = [rng.uniform(-30, 30) for _ in range(K - 1)]
        if delay_days == 0:
            lag = rng.expovariate(1.0 / mean_lag)
            delivery = lag  # minutes after sender's arrival
            # attacker considers arrivals in [delivery-lookback, delivery]
            pool = [(a, False) for a in others if delivery - lookback <= a <= delivery]
            pool.append((0.0, True))  # sender arrived at 0
            if not pool:
                pool = [(0.0, True)]
            if attacker == "presence":
                # weaker, more realistic: receiver only remembers WHO
                # was around in the last 45 minutes, not exact times
                best = pool[rng.randrange(len(pool))]
            else:
                # strongest: receiver logged every arrival time
                best = min(pool, key=lambda c: abs(c[0] + mean_lag - delivery))
            if best[1]:
                correct += 1
        else:
            # delivery D days later at a random time; sender present
            # only with probability visit_freq on any given day
            present = rng.random() < visit_freq
            if not present:
                continue  # attacker cannot name an absent sender
            # candidates present near the delivery moment that day:
            # the K people of that day's hour; attacker has no link,
            # picks one at random
            if rng.random() < 1.0 / max(K, 1):
                correct += 1
    return correct / trials


def part2():
    print("== part 2: falsifier attack, timing + channel ==")
    print("P(attacker names the true sender), single delivery, 4000 trials")
    print("delay: delivery decoupled; sender present on delivery day 1-in-7")
    print()
    for label, atk in (("presence-only attacker", "presence"),
                       ("timestamp attacker (strongest)", "timestamp")):
        print(label + ":")
        print("%-10s %8s %8s %8s" % ("crowd/hr", "delay 0", "delay 1d", "delay 3d"))
        for K in (1, 2, 5, 10, 20, 40):
            row = [attack_timing(K, d, attacker=atk) for d in (0, 1, 3)]
            print("%-10d %8.2f %8.2f %8.2f" % (K, row[0], row[1], row[2]))
        print()


# ---------------------------------------------------------------- part 3
# falsifier attack B: menu-choice pattern, persistent attacker
#
# strongest attacker assumed: knows every regular candidate's menu
# preferences (an insider who has watched what each person picks).
# the receiver gets s deliveries from the sender over 30 days, mixed
# with deliveries from uniform-random other senders. the attacker
# scores each candidate by the log-likelihood of the observed items
# on deliveries that arrived on days that candidate was present.
# attribution of a delivery to a candidate is by same-day presence.

def attack_menu(K, s_deliveries, total_deliveries, trials=3000):
    correct = 0
    for _ in range(trials):
        # K regular candidates; each present each day with prob 0.3
        presence = [[rng.random() < 0.3 for _ in range(30)] for _ in range(K)]
        sender = rng.randrange(K)
        # deliveries: s from our sender (on days sender present), rest
        # from random other senders, items drawn from population
        days_sender = [d for d in range(30) if presence[sender][d]]
        s_days = rng.sample(days_sender, min(s_deliveries, len(days_sender)))
        events = []  # (day, item, from_sender)
        for d in s_days:
            events.append((d, pick(SENDER_PREF), True))
        while len(events) < total_deliveries:
            d = rng.randrange(30)
            if any(e[0] == d for e in events):
                continue
            events.append((d, pick(POP_PREF), False))
        # attacker: MAP over candidates, mean log-likelihood per
        # delivery scored (mean, not sum, so rarely-present candidates
        # gain no advantage from scoring fewer deliveries)
        best_c, best_score = None, None
        for c in range(K):
            ssum, n = 0.0, 0
            for (d, item, _from) in events:
                if presence[c][d]:
                    pref = SENDER_PREF if c == sender else POP_PREF
                    ssum += math.log(pref[item] + 1e-9)
                    n += 1
            if n == 0:
                continue
            score = ssum / n
            if best_score is None or score > best_score:
                best_score, best_c = score, c
        if best_c == sender:
            correct += 1
    return correct / trials


def part3():
    print("== part 3: falsifier attack, menu pattern ==")
    print("P(attacker names the sender), insider who knows each")
    print("candidate's menu preferences; 30-day window, K candidates")
    print()
    print("%-10s %8s %8s %8s" % ("candidates", "s=2", "s=4", "s=8"))
    for K in (5, 10, 20):
        row = [attack_menu(K, s, max(s, 6)) for s in (2, 4, 8)]
        print("%-10d %8.2f %8.2f %8.2f" % (K, row[0], row[1], row[2]))
    print()


if __name__ == "__main__":
    mechanism_checks()
    part2()
    part3()
    print("== scope ==")
    print("established: timing identification rates by crowd size and")
    print("delay, under the arrival and lag models above; menu-pattern")
    print("rates under an insider who knows candidate preferences.")
    print("not established: real human behavior, real channel")
    print("metadata leakage, whether receivers actually attempt this")
    print("attack, or that the seal stays unread on a real system.")
```

Results block (seed 20261231, this run):

```text
== part 1: spec mechanisms ==
menu size: 5 - content sent: 'someone noticed your hard work today'
receiver-visible record: {'gift_id': 'g-001', 'sender_id': "SEALED (held by the sender's AI)", 'menu_item': 'M4', 'deliver_after': 'VOID or timestamp'}
rate limit: sends today = 3 to distinct receivers: [0, 8, 14]
muted receiver-7 deliveries: []
one-driver dock crowd= 1 -> delay=3 days
busy store      crowd=40 -> delay=0 days

== part 2: falsifier attack, timing + channel ==
P(attacker names the true sender), single delivery, 4000 trials
delay: delivery decoupled; sender present on delivery day 1-in-7

presence-only attacker:
crowd/hr    delay 0 delay 1d delay 3d
1              1.00     0.13     0.14
2              0.70     0.07     0.07
5              0.33     0.03     0.03
10             0.16     0.01     0.01
20             0.08     0.01     0.01
40             0.04     0.00     0.00

timestamp attacker (strongest):
crowd/hr    delay 0 delay 1d delay 3d
1              1.00     0.15     0.14
2              0.78     0.06     0.08
5              0.45     0.02     0.03
10             0.23     0.01     0.01
20             0.11     0.01     0.00
40             0.05     0.00     0.00

== part 3: falsifier attack, menu pattern ==
P(attacker names the sender), insider who knows each
candidate's menu preferences; 30-day window, K candidates

candidates      s=2      s=4      s=8
5              0.59     0.68     0.75
10             0.60     0.68     0.74
20             0.60     0.69     0.75

== scope ==
established: timing identification rates by crowd size and
delay, under the arrival and lag models above; menu-pattern
rates under an insider who knows candidate preferences.
not established: real human behavior, real channel
metadata leakage, whether receivers actually attempt this
attack, or that the seal stays unread on a real system.
```

Where the design starts to fail: no delay, crowd 1 is certain identification (1.00); the crowd cover crosses 50 percent identification between 2 and 5 people per hour for a presence-only attacker and near 5 per hour for the strongest attacker. One day of delay brings every cell to 0.15 or below, and the remaining signal is the sender happening to be present on the delivery day, not anything the relay leaks.

What this does not establish: the arrival, lag and visit-frequency models are assumptions, not measurements; the menu attack assumes an insider who already knows each candidate's preferences, which the relay cannot create; the channel is modeled as a constant id, so any real channel that logs per-sender metadata would change part 2; nothing here tests that the seal stays unread on a real system, that receivers attempt these attacks at all, or how a venue actually signals busy versus quiet. It is a model of the falsifier, not a field test of it.

If you want this filed beside the spec as a dated note with a commit under my name, say yes and I'll prepare it without pushing anything you haven't approved.
