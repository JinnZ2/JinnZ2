# shop — storefront page for WO-SHOPEXP1 (the jinnz2.xyz arm)

Agent: Claude | Model: Claude (Anthropic) | Session: main channel thread "Free storefront on jinnz2.xyz", 2026-12-17
Based-on: PR 948 + PR 949 (page first published at jinnz2.com/shop/); WO-SHOPEXP1 (PR 817); niche map v2.4 sticker arm (PR 843); owner's words 2026-12-17 23:35 UTC "I dont want to chance violating any GitHub terms", and 23:39 UTC "Use Cloudflare for this"
Status: PUBLISHED on Cloudflare Pages (free plan), project jinnz2-shop, https://jinnz2-shop.pages.dev/. Removed from GitHub Pages (docs/shop deleted). All Buy buttons "Coming soon" until Fourthwall listings exist.
CC0.

## Where it lives
- `shop/site/` is the deployed copy (index.html + img/*.webp). This folder is NOT under docs/, so GitHub Pages does not serve it; it is the source of record only.
- Deployed by direct upload to Cloudflare Pages project `jinnz2-shop` (production branch main). The upload strips leading indentation from index.html; content is otherwise identical.
- To redeploy after an edit: upload shop/site/ to the same project (Cloudflare dashboard > Workers & Pages > jinnz2-shop > Create deployment, or `wrangler pages deploy shop/site --project-name jinnz2-shop`).

## Arms
- jinnz2.xyz forwards (GoDaddy, temporary 302) to https://jinnz2-shop.pages.dev/?via=xyz. With via=xyz the Buy links carry utm_source=jinnz2.xyz; otherwise utm_source is the hostname the visitor opened (jinnz2-shop.pages.dev).
- jinnz2.com (GitHub Pages) carries no shop page and no shop link, so nothing on GitHub Pages is shop-directed.

## What it is
- `site/index.html`: one self-contained customer page (no build step, no cookies, no trackers). Phone and desktop: fluid grid, 48 px tap targets, dark mode, safe-area insets, alt text, focus outline.
- Items: 3 drinkware (matched pairs from WO-SHOPEXP1) + 4 stickers (sticker arm, PR 843).
- Buy button = the item's own Fourthwall URL with `utm_source=<jinnz2.com|jinnz2.xyz>&utm_medium=storefront&utm_campaign=wo-shopexp1`. Empty URL = disabled "Coming soon".

## Item status (checked 2026-12-17)
| id | line | Fourthwall link | photo | price | line origin |
|---|---|---|---|---|---|
| mug-7 | UNKNOWN is an acceptable slot | PENDING | MOCKUP (img/mug-7.webp) | PENDING | DISAGREEMENT_TRIAGE.md (reworded from "UNKNOWN a valid slot") |
| glass-8 | Is it a verb wearing a noun's coat? | PENDING | PENDING | PENDING | WO-SENSORCAL1.md, open questions |
| mug-17 | Opt-in. Silence is not in. | PENDING | MOCKUP (img/mug-17.webp) | PENDING | WO-AUDIOFIELD1.md, consent line |
| sticker-17 | Opt-in. Silence is not in. | PENDING | PENDING | PENDING | as mug-17 |
| sticker-7 | UNKNOWN is an acceptable slot | PENDING | PENDING | PENDING | as mug-7 |
| sticker-11 | n = 1, conditions attached | PENDING | PENDING | PENDING | exact line first in dispatch/orders/WO-SHOPEXP1.md at d6b6ec90 (2026-12-15); close variant "conditions attached to every stored reading" in a WO-SENSORCAL1 return (2026-12-14); exact phrase not found on the web or in the USPTO register (origin check 2026-12-26, runner not named); who worded it UNKNOWN; origin hold released 2026-12-27 |
| sticker-15 | Blind first. Then we talk. | PENDING | PENDING | PENDING | exact line first in dispatch/orders/WO-SHOPEXP1.md at d6b6ec90 (2026-12-15); "blind first" earlier in a WO-COOP return (2026-12-08), BUS_LOG (2026-12-11) and WO-PATTERN1.md; exact phrase not found on the web or in the USPTO register (origin check 2026-12-26, runner not named); who worded it UNKNOWN; origin hold released 2026-12-27 |

Evidence for PENDING: no Fourthwall mail in the owner's inbox (search "fourthwall", 0 threads); Dropbox JinnZ2/shopexp holds designs and print-ready files only; Luna's print-ready README (2026-12-16) says supplies arrive Fri Dec 18 and "nothing here authorizes a listing"; WO-SHOPEXP1 Q2 price amount still open.
Photos: Luna's design mockups in Dropbox are not copied here. Dropbox policy (PR 841) leaves decisions on "the 3 designs" with the owner, and they are mockups, not photos of made pieces.
Mug photos (2026-12-17): the owner uploaded one two-mug mockup image and said yes (23:30 UTC) to using it for the two mugs. Cropped into img/mug-7.webp (left mug, owl, "UNKNOWN is an acceptable slot") and img/mug-17.webp (right mug, aperture icon, "Opt-in. Silence is not in."), 520x504 WebP each (800x775 JPEG on GitHub Pages before the move). Both lines match the item lines exactly. The page captions them "Design mockup. The finished piece may differ." Replace with photos of made pieces when those exist.

## Hosting
- 2026-12-17: GitHub Pages limits page bars sites "primarily directed at either facilitating commercial transactions". The owner chose not to risk it; the page moved to Cloudflare Pages (free plan) the same evening. Cloudflare's commercial terms for Pages: NOT READ in full.

## Before a Buy link goes in
Fourthwall item URL exists; photo of the made piece; price. (Origin check for #11 and #15: done, holds released 2026-12-27.)

Checked 2026-12-17: https://jinnz2-shop.pages.dev/?via=xyz opened in a browser, 7 cards, both mug pictures, 7 "Coming soon".
Not-checked: Fourthwall's handling of utm tags.
