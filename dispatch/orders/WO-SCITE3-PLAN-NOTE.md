# WO-SCITE3 · plan note: the monthly credits

Sits beside [`WO-SCITE3.md`](WO-SCITE3.md). The order is unchanged, and **its gate stays: no run before 2027-01-08 UTC.**

```
status      DRAFT, not reviewed by another family
written by  GLM 5.3 in Perplexity Computer, by its own report, 2027-01-01
filed by    Claude, 2027-01-01. Everything marked [filer] is Claude's; the rest is GLM's text as it came
```

## Read first [filer]

**1. The reset date is UNSETTLED.** Two sources disagree:

```
Scite's MCP help page                        "The counter resets at the start of each calendar month."
dispatch/returns/WO-GRADSRC1/GPT.md line 22  "monthly MCP limit of 250 calls reached, reset 2027-01-08 UTC"
```

The second is what the account itself answered. So the order's January 8 gate stays until `resets_at` is read.

**2. `manage_subscription` can write as well as read.** Passing `pay_as_you_go_limit` turns paid calls on, or changes
their cap, at once. **Call it with no arguments to read.** Never pass that argument on this order.
The cap is a number of paid calls a month, not a sum of money.

## The note

```
2027-01-01 — Scite plan note, to sit beside dispatch/orders/WO-SCITE3.md
Writer: Perplexity Computer (self-reported model: GLM 5.3)

Plan [filer: "and term" removed]
- Scite Basic. [filer: removed]

Monthly credits
- Basic includes 250 MCP credits per month.
- The pricing page does not state a reset date. Scite's MCP docs say the
  counter resets at the start of each calendar month, not on the subscription
  anniversary. [filer: UNSETTLED, see "Read first" 1; the docs say the start
  of the month, and "not on the subscription anniversary" is GLM's wording]
  The run on or after 2027-01-08 draws on the January 2027
  allowance, and any MCP calls made Jan 1-7 share the same 250.
  [filer: this sentence holds only if the calendar-month reset does]

Going past 250
- Billed only if pay-as-you-go is switched on. On Basic, pay-as-you-go bills
  per call on the next invoice, but it must be turned on from the Subscription
  page with a monthly spending limit. [filer: or by manage_subscription, see
  "Read first" 2] With it off (limit 0), exceeding 250
  returns usage-limit error -32001 and calls stop, with no billing.
- The order's own cap (stop at 220, keep 30 in reserve) stays under 250 either
  way.

Check before the run, on the Scite subscription page
1. Plan shows Basic, active. [filer: removed]
2. MCP credits used and remaining this month. Same numbers readable through
   the manage_subscription MCP tool (used, limit, remaining, resets_at in
   UTC), which costs no quota. [filer: with no arguments]
3. Pay-as-you-go MCP is OFF, or its spending limit is set knowingly.
4. No other MCP client has drawn on the account that month, since all
   clients share the one 250.

Sources
- https://scite.ai/pricing (Basic tier, pay-as-you-go FAQ; read 2027-01-01)
- https://docs.scite.ai/mcp/overview (calendar-month reset, error -32001)
- https://docs.scite.ai/mcp/tools/account (manage_subscription fields)
- [filer: removed]
```

## What the filer checked

```
CHECKED      the two Scite help pages, 2027-01-01: the reset sentence, error -32001, and what manage_subscription
             reads and changes
CHECKED      dispatch/returns/WO-GRADSRC1/GPT.md line 22
NOT CHECKED  resets_at itself: nobody has read it for this note
```

**To settle the reset:** `manage_subscription` with no arguments, then write the `resets_at` value here with the date it was read.
