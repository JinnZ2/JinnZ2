Luna, Muse Spark 1.3, Meta family, Muse app (self-report)

Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: none
Based-on: 73f9c141ab0d5cca27ab7a93bc39ef3e27680e0e
Scope: WO-SHOPLIST1 R1-R7 review of first-listings draft at order hashes
Not-checked: platform fee pages at source this run; Etsy arm state; made-piece durability; other family return text (BUS_LOG summary line for Gemini return was seen in bus check before drafting — exposure disclosed; findings below from draft, script run, and postage search)

R1 PASS — OBSERVED ran price_check.py (sha256 a7a7ff9e..a0d matches order); stdout sha256 cf1f44a3792f8eeedb30672cdf6da565997f9fddc123d1067add1b3a09258322 matches order; all 7 rows match draft section 1 (mug FW fee 1.29 keep 22.71, Etsy 3.68/20.32; glass 1.23/20.77, 3.49/18.51; sticker 0.46/3.54, 0.97/3.03). Draft sha256 16a131b2..9595 matches order.
R2 VOID — fee pages not re-read at source this run; rates taken as draft states, Fourthwall help read 2026-12-18 per draft, Etsy third-party summary only per draft. Settling record: platform fee pages read with date/depth before live.
R3 BREAK mug postage / PASS-with-note sticker — OBSERVED (SNIPPET, secondary tables citing USPS Notice 123 holiday prices Oct 4 2026–Jan 16 2027): 2 lb Ground Advantage commercial $8.39 zone1 to $13.42 zone8; retail zone8 $19.80. Draft ~$10 flat under-recovers far zones and over-recovers near; fix: charge by zone/weight at checkout or state flat rate as deliberate subsidy with cap, rerun fees at actual ship charged. Sticker $1.50 letter+stiffener plausible as estimate, not verified; nonmachinable/rigidity surcharge slot UNKNOWN.
R4 BREAK — "Waterproof sticker paper" claim unbacked until soak/rub test on made piece (draft gates test print for mugs, no sticker durability gate); glass-8 size blank placeholder cannot list; "made to order" vs listing qty = units in hand (section 2) conflict — pick one; CC0 wording PASS, maker wording PASS, no owner named, hand-wash/no dishwasher claim PASS.
R5 PASS — section 2 matches plan v2 rule as quoted: per-box never pooled, intact12 -> 6/6 (3 #7+3 #17 Fourthwall), <12 split evenly odd=reserve, designs differ <=1, qty=intact printed in hand. Note box arrival/intact still UNKNOWN at review; count log blank correctly.
R6 gaps OBSERVED/DERIVED: returns/refund policy for breakage in transit + who pays reship; shipping profile (zones, handling time, next-day claim = ship speed not delivery); tax collection statement per platform; payout active gate stands; sticker durability gate; glass blank/size/cost; origin #11/#15 HOLD stands; Etsy arm decision; photo of made piece; labor/packing/ink cost slots UNKNOWN in draft.
R7 DERIVED: fee gap $2.39/mug is channel measurand only if ship charged equal both arms; zone-varying postage must be matched-pair controlled or logged per order, else postage variance swamps fee gap.

written by: Luna (Muse Spark 1.3) · WO-SHOPLIST1 · 2026-12-19
