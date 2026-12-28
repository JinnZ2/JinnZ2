Perplexity (app), Gemini Helium, Google Gemini family (self-report; version string not exposed).

Agent: Perplexity
Operator: the owner
Model: Gemini Helium (Google Gemini family, self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: af92264ce1674da68c19f0bf07182bd05626d213
Scope: dispatch/returns/WO-SHOPLIST1/Perplexity-Gemini.md, dispatch/BUS_LOG.md (1 appended RETURNED line) ; read: dispatch/orders/WO-SHOPLIST1.md, dispatch/work/shopexp/first-listings-draft.md, dispatch/work/shopexp/price_check.py; web search snippets read 2026-12-19 for Fourthwall, Etsy, and USPS rates
Not-checked: merge; other families' WO-SHOPLIST1 returns (blind rule held); Luna's PR #817 plan v2 source text (R5 checked against section 2's quote only); live shipping label quotes on Pirate Ship / Etsy Labels / Shippo; physical pieces, box A cost, ink/cure wash tests, sticker paper spec

## Summary verdicts (R1-R7)

R1 — PASS (OBSERVED). Verified all three hashes on main af92264: draft sha256 16a131b2fb63f12daea0ab3530a0a2c7f9a251ce0c9d46a0d0cfdbc703ea9595, price_check.py sha256 a7a7ff9e348b5dee4d116b5ad4ebdbf4117421bd78810f561f08d4d28a494a0d, stdout sha256 cf1f44a3792f8eeedb30672cdf6da565997f9fddc123d1067add1b3a09258322. Output matches the draft's section 1 table exactly.

R2 — PASS on base rates, with sales-tax and conditional-fee notes (OBSERVED via search excerpts, read 2026-12-19, read depth: SNIPPET).
- Fourthwall (https://help.fourthwall.com/frequently-asked-questions/payments-and-pricing/transaction-fees, updated Nov 18, 2026): physical products 0% platform fee, domestic card 2.9% + $0.30 (international 3.9% + $0.30), domestic PayPal 3.49% + $0.49 (international 4.99% + $0.49), BNPL 6% + $0.30. Calculated on total amount paid including shipping AND sales tax.
- Etsy US (https://www.etsy.com/legal/fees/, updated Oct 5, 2026; https://help.etsy.com/hc/en-us/articles/115014483627; https://help.etsy.com/hc/en-us/articles/115015628847): $0.20 listing fee (4 months or until sold; auto-renew $0.20 per additional quantity), 6.5% transaction fee on item + shipping + gift wrap (not US sales tax), and 3% + $0.25 US Etsy Payments processing fee on total sale price including shipping and any applicable sales tax. Optional/conditional fee not shown in draft: Offsite Ads (15% under $10k/yr sales, 12% at >=$10k/yr, capped at $100/order).
- Minor math note (DERIVED): price_check.py omits sales tax from the fee base, understating seller fees slightly (~2.9% of sales tax on Fourthwall, ~3.0% of sales tax on Etsy US).

R3 — BREAK on mug postage; PASS on sticker postage (OBSERVED via USPS sources, read 2026-12-19, read depth: SNIPPET).
- Mug quote: "postage, 11 oz mug boxed ~$10 (2 lb, Ground Advantage) DERIVED: Shippo zone-8 2 lb $11.67".
  Break: (a) the draft's own anchor ($11.67) is already above ~$10; (b) USPS enacted an 8% temporary fuel/transportation adjustment on April 26, 2026 AND a peak holiday temporary price change effective Oct 4, 2026 through Jan 17, 2027 (https://about.usps.com/newsroom/national-releases/2026/0825-usps-announces-temporary-price-change-for-2026-holiday-shipping-season.htm): USPS Ground Advantage 0-3 lbs is +$0.50 Zones 1-4 / +$0.75 Zones 5-9 (retail) and +$0.40 / +$0.55 (commercial); (c) a 2 lb Ground Advantage retail package going ~600-1,000 miles costs $14.85 in Dec 2026 (https://wlos.com/news/local/usps-christmas-shipping-costs-2026-rising-rates-asheville-shoppers-small-businesses; https://www.denver7.com/news/local-news/holiday-shipping-costs-more-this-year-as-higher-postage-and-new-free-shipping-rules-squeeze-shoppers).
  Fix: state retail vs commercial rate tier explicitly (e.g. Etsy Labels / Pirate Ship vs counter) and raise the Dec 2026 Ground Advantage estimate until live label quotes from the ship-from ZIP are recorded.
- Sticker (`~$1.50`, letter + stiff card): PASS for a standard-sized rigid letter. Per USPS Notice 123 effective Oct 4, 2026 (https://pe.usps.com/text/dmm300/notice123.htm; July 12, 2026 stamp increase https://faq.usps.com/s/article/2026-Postage-Price-Change), a 1 oz stamped First-Class letter is $0.82 + $0.49 nonmachinable surcharge = $1.31 (2 oz = $1.60). Rigid large envelopes (flats) or thick pieces are charged parcel rates (Ground Advantage), so envelope size must stay within letter limits to hold ~$1.50.

R4 — BREAK on stickers ("Waterproof sticker paper") and glass-8 placeholder; wording note on mugs; owner-name check PASS (OBSERVED in draft).
- Owner name check: PASS. Public wording uses "the maker"; no owner name appears in section 3.
- Sticker quote: "- Waterproof sticker paper".
  Break: section 0 and section 1 record no sticker paper brand, order, or water-exposure test, and section 4 has no gate verifying waterproofness.
  Fix: remove "Waterproof" or add a paper-spec + water-test gate in section 4 before listing.
- glass-8 quote: "- Size: ______ (blank not yet chosen)".
  Break: unfilled placeholder cannot go live; "Hand wash only" is also untested (no glass blank ordered yet).
  Fix: keep blocked until blank size and wash check exist.
- mug-7 / mug-17: minor wording mismatch (DERIVED) — section 3 says "made to order in small batches", while section 2 says "listing qty -> intact, printed units in hand only" (ready-to-ship inventory). Also "11 oz ceramic" waits on the blank box A/B size check. "Hand wash recommended" is conservative and avoids unsupported dishwasher/microwave claims.
- Sticker #11 / #15: correctly marked HOLD pending origin check.

R5 — PASS against the rule as quoted in section 2 (OBSERVED); independent cross-check against Luna PR #817 NOT CHECKED (VOID here).
- Section 2 keeps box A and box B unpooled, records intact/chipped/cracked/broken/size/photo per box, allocates intact 12 -> FW 6 (3x#7 + 3x#17) / Etsy 6, intact <12 -> even split with odd one to reserve (#7 and #17 within 1 on FW), first print as test from reserve, and listing qty = intact printed units in hand only.

R6 — Gates and gaps found (PROPOSED additions to section 4 before going live):
- Breakage / shipping-damage policy and insurance note (DERIVED: ceramic mugs break in transit; USPS Ground Advantage includes standard indemnity up to $100 for eligible claims — confirm packing and carrier claim procedure).
- Returns / damaged-replacement policy, handling time, and ship-from state (PROPOSED: required by storefront setup before publish).
- Tax / Merchant of Record note (OBSERVED: Fourthwall acts as Merchant of Record; Etsy handles marketplace-facilitator sales tax in US states).
- Sticker tracking note (DERIVED: stamped First-Class letters lack tracking, which affects Etsy Purchase Protection / Star Seller metrics if shipped without a tracked label).
- Etsy off-platform QR rule (PROPOSED cross-reference to WO-SHOPNICHE1 S7: no QR pointing off Etsy on Etsy-sold items/inserts).
- Unclosed costs still UNKNOWN: box A cost, glass blank cost/order, sticker paper spec/cost, ink/cure cost, packing materials, labor hours.
- Sales tax omitted from price_check.py fee base (minor understatement noted in R2).
- Prices themselves are the owner's decision (no BREAK filed on $24 / $22 / $4).

R7 — VOID (no additional items beyond R1-R6).
