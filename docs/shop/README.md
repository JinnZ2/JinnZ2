# docs/shop — storefront page at jinnz2.com/shop/ (WO-SHOPEXP1; also the jinnz2.xyz arm)

Agent: Claude | Model: Claude (Anthropic) | Session: main channel thread "Free storefront on jinnz2.xyz", 2026-12-17
Based-on: main; draft PR 821 (earlier docs/shop draft, two-shop alternating buttons); WO-SHOPEXP1 (PR 817); niche map v2.4 sticker arm (PR 843); owner yes 2026-12-17 23:19 UTC: "Forward to jinnz2.com" (jinnz2.xyz forwards to a storefront page on jinnz2.com)
Status: PUBLISHED on jinnz2.com/shop/. All Buy buttons "Coming soon" until Fourthwall listings exist.
CC0.

## Arms on this page
- jinnz2.xyz forwards (GoDaddy, temporary 302) to https://jinnz2.com/shop/?via=xyz. With via=xyz the Buy links carry utm_source=jinnz2.xyz; otherwise utm_source=jinnz2.com. So one page serves both, counted apart in Fourthwall's traffic report.
- Supersedes PR 821's page: Fourthwall only (no Etsy store exists yet), stickers added, no dead front-page links. If an Etsy listing appears, add an etsy field per item.

## What it is
- `index.html`: one self-contained customer page (no build step, no cookies, no trackers). Phone and desktop: fluid grid, 48 px tap targets, dark mode, safe-area insets, alt text, focus outline.
- Items: 3 drinkware (matched pairs from WO-SHOPEXP1) + 4 stickers (sticker arm, PR 843).
- Buy button = the item's own Fourthwall URL with `utm_source=<jinnz2.com|jinnz2.xyz>&utm_medium=storefront&utm_campaign=wo-shopexp1`. Empty URL = disabled "Coming soon".

## Item status (checked 2026-12-17)
| id | line | Fourthwall link | photo | price | line origin |
|---|---|---|---|---|---|
| mug-7 | UNKNOWN is an acceptable slot | PENDING | MOCKUP (img/mug-7.jpg) | PENDING | DISAGREEMENT_TRIAGE.md (reworded from "UNKNOWN a valid slot") |
| glass-8 | Is it a verb wearing a noun's coat? | PENDING | PENDING | PENDING | WO-SENSORCAL1.md, open questions |
| mug-17 | Opt-in. Silence is not in. | PENDING | MOCKUP (img/mug-17.jpg) | PENDING | WO-AUDIOFIELD1.md, consent line |
| sticker-17 | Opt-in. Silence is not in. | PENDING | PENDING | PENDING | as mug-17 |
| sticker-7 | UNKNOWN is an acceptable slot | PENDING | PENDING | PENDING | as mug-7 |
| sticker-11 | n = 1, conditions attached | PENDING | PENDING | PENDING | NOT FOUND as an exact line in this repo; origin check owed |
| sticker-15 | Blind first. Then we talk. | PENDING | PENDING | PENDING | "blind first" in WO-PATTERN1.md and the mode-sequence notes; exact line not found |

Evidence for PENDING: no Fourthwall mail in the owner's inbox (search "fourthwall", 0 threads); Dropbox JinnZ2/shopexp holds designs and print-ready files only; Luna's print-ready README (2026-12-16) says supplies arrive Fri Dec 18 and "nothing here authorizes a listing"; WO-SHOPEXP1 Q2 price amount still open.
Photos: Luna's design mockups in Dropbox are not copied here. Dropbox policy (PR 841) leaves decisions on "the 3 designs" with the owner, and they are mockups, not photos of made pieces.
Mug photos (2026-12-17): the owner uploaded one two-mug mockup image and said yes (23:30 UTC) to using it for the two mugs. Cropped into img/mug-7.jpg (left mug, owl, "UNKNOWN is an acceptable slot") and img/mug-17.jpg (right mug, aperture icon, "Opt-in. Silence is not in."), 800x775 JPEG each. Both lines match the item lines exactly. The page captions them "Design mockup. The finished piece may differ." Replace with photos of made pieces when those exist.

## Hosting
- GitHub Pages limits page bars sites "primarily directed at either facilitating commercial transactions". A separate shop-only Pages site for jinnz2.xyz was set aside for that reason; this page sits inside the jinnz2.com research site, the weaker case (DERIVED, not confirmed with GitHub). Other options weighed (2026-12-17): Pages for .xyz anyway, Cloudflare Pages (account + nameserver move; commercial terms NOT READ), .xyz to the Fourthwall shop itself.

## Before a Buy link goes in
Fourthwall item URL exists; photo of the made piece; price; origin check for #11 and #15.

Not-checked: rendering in a real browser (script run against a stub DOM, both arms: 7 cards, link tagging correct); Fourthwall's handling of utm tags.
