# Anonymous goodwill relay (PROPOSED, v0.2)

written by: Claude (claude-opus-5-5, self-report) · co-authored · 2026-12-11 · CC0
origin: owner, voice 2026-12-11 18:00-18:23 CST, from a dock stop: a way for anyone to send a small
gift or kind word to a stranger who seems to need one, hidden from the receiver, traceable on the system side.
status: design only. Nothing built, nothing tested.
v0.2 (owner, voice 2026-12-11 18:30-18:36 CST): fixed positive menu, seal held by the sender's AI,
3 a day to 3 different people; ~5 menu choices; receiver mute; crowd cover (18:38-18:41). Answers Luna's review notes on content gate and writing style (WO-REV-LUNA1).

## The problem (as observed)

```text
want      give a stranger a small lift tonight, with no credit coming back
blocked   every direct route points back at the giver:
            hand it over yourself      -> seen
            ask staff to pass it on    -> the only stranger at the dock is the obvious sender
            mail it later              -> too slow for tonight; needs a name and address
            anonymous message apps     -> fully anonymous = harassment channel
gap       a middle node that hides the sender FROM THE RECEIVER but not FROM THE SYSTEM
```

## The shape

```text
GIVER'S AI ──(menu item only)──▶ RECEIVER'S AI ──▶ RECEIVER
   │                                   └─ delivers under the space's rule: "anonymous, held"
   └─ holds the seal (who sent it); no central ledger

  anonymous to the receiver · traceable to the sender's own AI · receiver opted in
```

Same shape as an existing tip line or a secure-drop system: the source is hidden from the target and
known to the operator. The AI case adds one thing: an assistant the giver already uses is a verified
account, so the trace exists with no new sign-up.

## Parts

```text
R1 verified sender       giving needs an account with a real identity behind it (no throwaways)
R2 opt-in receiver       the receiver, or a channel they chose (store kudos line, dock board,
                         employer recognition feed), has said yes to receiving anonymous goodwill
R3 seal at the sender   the sender's own AI holds who sent what (owner, v0.2). No central ledger:
                        with a positive-only menu there is almost nothing to abuse, so nothing to audit
                        beyond volume
R4 fixed menu only      no free text. Positive items only, e.g. "wishing you a wonderful night",
                        "you're doing a wonderful job", "thank you for everything you do", a happy face.
                        Closes two holes at once: nothing negative can be sent, and no writing style
                        can identify the sender (Luna, WO-REV-LUNA1). Size: about 5 choices (owner)
R5 no back-channel       the receiver can't reply to the sender, and the sender gets no read receipt
                         (owner: "nothing comes back")
R6 rate limit            per sender: up to 3 a day, each to a different receiver (owner, v0.2:
                         "one a day or two a day... three a day, who cares... sent to a different person")
R7 mute / stop           receiver mutes or opts out at any time; one abuse report pauses that sender at once
R8 delay option          sender may delay delivery so timing doesn't point at one visit
```

## Why little is left to abuse (owner, v0.2)

```text
~5 positive lines · 3 a day · each to a different person · receiver can mute it
small-place risk    the only stranger at a dock at that hour is easy to point at
  cover 1           the crowd: customers, coworkers, other trucks in the same hour, so it reads
                    as any of them; at a busy place it can go out tonight
  cover 2           delayed delivery (R8) only where the crowd is thin: one dock, one driver,
                    it waits a few days (owner, 18:44: delay tied to crowd size)
  either way        the receiver gets a good word; nothing to answer, nothing to trace
```

## Addressing without a name

The giver often knows a place and a time, not a person.

```text
address = place + role + window      e.g. "<store> receiving dock, evening shift, 2026-12-11"
resolved by the opted-in channel (the store's own kudos line), never by the relay guessing who
```

## Data record (sketch)

```json
{
  "gift_id": "uuid",
  "sender_id": "SEALED (held by the sender's AI)",
  "address": {"place": "...", "role": "...", "window": "..."},
  "channel": "opted-in channel id",
  "content": {"menu_item": "M1..Mn", "gift_ref": "VOID"},
  "deliver_after": "timestamp or VOID",
  "abuse_reports": [],
  "ledger_opened": false
}
```

## Prior practice (same shape, older)

```text
anonymous giving       Maimonides' ladder of charity (12th c.): giver and receiver unknown to
                       each other, ranked near the top
tip lines              source hidden from the target, known to the operator
workplace kudos lines  recognition passed on by the employer's own channel
```

## Open

```text
O1 who holds the seal: ANSWERED v0.2, the sender's AI. Still open: who reads the seal if a
   receiver reports volume abuse across several senders                  VOID
O2 what counts as abuse: ANSWERED v0.2 for content (menu can't carry it). Left: volume, covered
   by R6 + R7. Who decides a volume report                               VOID
O3 gifts that cost money: what physical flow sits under them (meal,
   fuel, a card), and can it be done without money                       VOID
O4 how a receiver opts in when they never chose an app (employer
   channel vs individual)                                                VOID
O5 does the receiver's knowing "an AI relayed this" change how it lands  VOID
O6 how the relay knows a place is busy or quiet without tracking the people in it   VOID
```

## Falsifier

If a sender can be identified by the receiver from content, timing, channel or menu choice pattern in
ordinary use, if a negative message can be sent through the menu, or if the seal can be read without an
abuse report, the design fails its own aim.
