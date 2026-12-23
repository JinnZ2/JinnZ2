# First listings — draft for owner review (WO-SHOPEXP1)

Agent: Claude | v2 2026-12-20 (v1 2026-12-18) | Status: PRICES SET by owner 2026-12-18 10:53 UTC ("Use these prices"):
mugs $24, glass $22, stickers $4, same on both storefronts. Nothing listed yet. Co-authored.

## 0. Inputs checked today

```
mug blanks      2 boxes x 6 (11 oz), both "arrives Fri Dec 18"     OBSERVED: Walmart mail, Dec 17
                box A ordered Dec 15, box B ordered Dec 16
blank cost      box B $20.49 / 6 = $3.42 each                      OBSERVED: Luna plan v2 (order record)
                box A cost                                          UNKNOWN
allocation      Fourthwall arm 6 (3 x #7, 3 x #17), Etsy arm 6     Luna plan v2, owner "1/2 ... 1/2"
                breakage revises split BEFORE printing
shop page       7 items, all "Coming soon"                          OBSERVED: shop/README.md @ a628ca6
Etsy arm        still open with owner                               shop channel, Dec 17
```

## 1. Prices — draft (owner sets the final)

Assumption: shipping charged to the buyer at postage cost, so fees are paid on item + shipping
and postage passes through. Fees as published:

```
Fourthwall, physical item   0% platform + card 2.9% + $0.30        help.fourthwall.com, read 2026-12-18
                            (PayPal 3.49% + $0.49 if buyer picks it)
Etsy, US                    $0.20 listing + 6.5% (item+ship)       third-party summary Jul 2026
                            + 3% + $0.25 processing                 (Etsy's own page NOT read)
postage, 11 oz mug boxed    ~$10 SUPERSEDED, see section 6 (2 lb, Ground Advantage)           DERIVED: Shippo zone-8 2 lb $11.67
postage, 1 sticker          ~$1.50 (letter + stiff card)            ESTIMATE, not checked
```

```
item        draft   ship   FW fee  FW keep*  Etsy fee  Etsy keep*  minus blank
mug-7       $24     $10    $1.29   $22.71    $3.68     $20.32      -$3.42 (box B rate)
mug-17      $24     $10    $1.29   $22.71    $3.68     $20.32      -$3.42
glass-8     $22     $10    $1.23   $20.77    $3.49     $18.51      blank cost UNKNOWN
sticker-7   $4      $1.50  $0.46   $3.54     $0.97     $3.03       sheet cost UNKNOWN
sticker-17  $4      $1.50  $0.46   $3.54     $0.97     $3.03
sticker-11  $4      $1.50  $0.46   $3.54     $0.97     $3.03       HOLD: line origin check owed
sticker-15  $4      $1.50  $0.46   $3.54     $0.97     $3.03       HOLD: line origin check owed
* keep = item price minus fees, postage passed through. Before ink, packing, labor hours.
```

Matched-pair rule: same price on both storefronts, so the fee gap (~$2.39 per mug)
is a measured result, not a price difference the buyer sees.

VOID / UNKNOWN: box A cost; ink + cure cost at the friend's setup; packing material;
labor hours per piece; glass blank (no glass order found in mail); sticker paper cost per
sticker; holiday postage changes (USPS 2026 holiday notice NOT read); comparables NOT checked.

## 2. Count log — one per box, never pooled

```
BOX A (ordered Dec 15)                      BOX B (ordered Dec 16)
received date/time  ________                received date/time  ________
outer box           ok / crushed / wet      outer box           ok / crushed / wet
packing             ________                packing             ________
intact      __ / 6                          intact      __ / 6
chipped     __                              chipped     __
cracked     __                              cracked     __
broken      __                              broken      __
size check  11 oz?  y / n                   size check  11 oz?  y / n
damage photo taken  y / n                   damage photo taken  y / n
```

Allocation after the count (Luna plan v2 rule):

```
intact 12  -> Fourthwall 6 (3 x #7 + 3 x #17), Etsy 6
intact <12 -> split evenly; odd one = shared test/spoilage reserve
              Fourthwall half: #7 and #17 differ by at most 1
first print -> one test piece; spoil comes out of reserve
listing qty -> intact, printed units in hand only
```

## 3. Fourthwall listing text — drafts

Public wording uses "the maker". No dishwasher or microwave claim until wash
durability and ink cure are tested (both UNKNOWN in Luna's plan).

### mug-7
Title: UNKNOWN is an acceptable slot — 11 oz mug
```
A white 11 oz ceramic mug, printed by hand with one line from the JinnZ2 research:
"UNKNOWN is an acceptable slot."

For the desk of anyone who would rather leave a field marked UNKNOWN than fill it with a guess.

- 11 oz ceramic, white
- Printed by hand by the maker in small batches; ships from pieces in hand
- Hand wash recommended
- The words are CC0: free for anyone to use. What you buy is the made object.
```

### mug-17
Title: Opt-in. Silence is not in. — 11 oz mug
```
A white 11 oz ceramic mug, printed by hand with one line from the JinnZ2 research:
"Opt-in. Silence is not in."

A consent rule short enough to sit beside the keyboard: no answer is not a yes.

- 11 oz ceramic, white
- Printed by hand by the maker in small batches; ships from pieces in hand
- Hand wash recommended
- The words are CC0: free for anyone to use. What you buy is the made object.
```

### glass-8
Title: Is it a verb wearing a noun's coat? — glass
```
A glass printed by hand with one line from the JinnZ2 research:
"Is it a verb wearing a noun's coat?"

For after hours, and for anyone who has watched a process get frozen into a thing.

- Size: ______ (blank not yet chosen)
- Printed by hand by the maker in small batches; ships from pieces in hand
- Hand wash only
- The words are CC0. What you buy is the made object.
```

### stickers (one template, four lines)
Title: <line> — laptop sticker
```
A hexagon laptop sticker, about 2 inches tall, with one line from the JinnZ2 research:
"<line>"

- Printed and cut by the maker
- Printable sticker sheet; water resistance not yet tested
- The words are CC0. What you buy is the made object.
```
Lines: #7 "UNKNOWN is an acceptable slot" | #17 "Opt-in. Silence is not in." |
#11 "n = 1, conditions attached" (HOLD) | #15 "Blind first. Then we talk." (HOLD)

## 4. Gates before any listing goes live

```
[x] owner yes on prices (2026-12-18)
[ ] intact count logged, allocation applied
[ ] test print passes (ink holds on these blanks)
[ ] photo of the made piece
[ ] Fourthwall payout active (was "setup in progress" Dec 16)
[ ] origin check for sticker lines 11 and 15
[ ] sticker soak and rub test before any water claim
[x] postage basis chosen: calculated at checkout (owner 2026-12-20 15:52 UTC); set the same way on both storefronts, log postage charged and label cost per order
[ ] GATE: postage by zone on BOTH storefronts (owner 2026-12-20 15:54 UTC "Yes, by zone"); Fourthwall's weight
    estimate must be shown zone-aware in its settings before any listing goes live there
[ ] packed mug weighed (1 lb or 2 lb postage tier)
[ ] returns and breakage policy, handling time, ship-from state set in each shop
[ ] Etsy arm: owner decision
```

## 5. v2 changes (2026-12-20), from the family reviews on the bus

```
source       Gemini (Perplexity, Gemini Helium) return, Dec 19 · Luna (Muse Spark 1.3) return, Dec 19
             GPT return still owed; Kimi's seat dropped (offline)
both found   mug postage ~$10 too low for Dec 2026 (BREAK) · "waterproof" sticker claim untested (BREAK)
             glass-8 size placeholder cannot list · "made to order" vs "units in hand" conflict
fixed here   "waterproof" removed (soak test gate added) · wording now "ships from pieces in hand"
             gates added: postage basis, packed weight, returns/breakage policy
open         postage basis (owner) · glass blank · sales tax raises fee base slightly (Gemini R2)
```

## 6. Mug postage, checked at source

DECIDED 2026-12-20 15:52 UTC (owner: "Calculated at checkout"): Option A.

USPS Notice 123, effective 2026-10-04 (holiday prices run to 2027-01-17), read 2026-12-20:

```
Ground Advantage, not over 2 lb   commercial (label tools)   retail (counter)
zone 1-2  (<=150 mi)              $8.39-8.48                 $11.30-12.00
zone 3    (151-300 mi)            $8.66                      $12.70
zone 4    (301-600 mi)            $8.91                      $13.50
zone 5    (601-1000 mi)           $10.50                     $14.85
zone 6    (1001-1400 mi)          $12.13                     $15.85
zone 7    (1401-1800 mi)          $12.55                     $17.20
zone 8    (1801+ mi)              $13.42                     $19.80
not over 1 lb, commercial         $8.01 (z1) to $11.22 (z8)
```
Packed mug weight UNKNOWN: weigh one boxed mug to pick the 1 lb or 2 lb tier.
Zones are USPS distance bands from the ship-from ZIP; no per-ZIP lookup run.

### Option A: postage calculated at checkout (buyer pays the label cost)
```
Etsy        calculated shipping by buyer ZIP (Etsy offers it; setup page not read in full)
Fourthwall  self-fulfilled default = estimate from the order weight you set; whether it uses zones
            is NOT stated on Fourthwall's help page (UNKNOWN) · alternative there is fixed rates
            (local and domestic only)
labels      bought outside Fourthwall (ShipStation, USPS, other tools); Etsy sells its own labels
keep/mug    Fourthwall $22.61-22.76 · Etsy $20.00-20.47 (zone 8 to zone 1)
fee gap     $2.27-2.29 per mug at every zone: postage passes through, so the storefront
            comparison holds as long as each order logs postage charged and label cost
```

### Option B: one flat rate, same on both storefronts ($13.50 covers zone 8 at commercial)
```
postage left over   $5.11 (zone 1) down to $0.08 (zone 8)
keep/mug            Fourthwall $22.69-27.72 · Etsy $20.07-25.10
buyer pays          $37.50 for one mug anywhere in the US
risk                near buyers pay ~$5 over the label; retail-counter labels exceed $13.50 in zones 4-8
```
