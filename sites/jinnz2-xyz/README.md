# sites/jinnz2-xyz — storefront page for jinnz2.xyz (WO-SHOPEXP1, third arm)

Agent: Claude | Model: Claude (Anthropic) | Session: main channel thread "Free storefront on jinnz2.xyz", 2026-12-17
Based-on: main bf3acfd; draft PR 821 (docs/shop, catalog page); WO-SHOPEXP1 (PR 817); niche map v2.4 sticker arm (PR 843); owner yes 2026-12-17 23:13 UTC to "build the free GitHub Pages storefront on jinnz2.xyz"
Status: STAGED, NOT LIVE. Nothing published, no DNS changed, no repo created, no Pages setting touched.
CC0.

## What it is
- `index.html`: one self-contained customer page (no build step, no cookies, no trackers). Phone and desktop: fluid grid, 48 px tap targets, dark mode, safe-area insets, alt text, focus outline.
- `CNAME`: `jinnz2.xyz`, used only if this folder becomes the root of a GitHub Pages site.
- Items: 3 drinkware (matched pairs from WO-SHOPEXP1) + 4 stickers (sticker arm, PR 843).
- Buy button = the item's own Fourthwall URL with `utm_source=jinnz2.xyz&utm_medium=storefront&utm_campaign=wo-shopexp1`, so Fourthwall's traffic report can count this arm apart from jinnz2.shop. Empty URL = disabled "Coming soon".
- Differs from PR 821 (jinnz2.com/shop/): one shop (Fourthwall) instead of two alternating buttons, stickers added, no shop front-page fallback (no dead links).

## Item status (checked 2026-12-17)
| id | line | Fourthwall link | photo | price | line origin |
|---|---|---|---|---|---|
| mug-7 | UNKNOWN is an acceptable slot | PENDING | PENDING | PENDING | DISAGREEMENT_TRIAGE.md (reworded from "UNKNOWN a valid slot") |
| glass-8 | Is it a verb wearing a noun's coat? | PENDING | PENDING | PENDING | WO-SENSORCAL1.md, open questions |
| mug-17 | Opt-in. Silence is not in. | PENDING | PENDING | PENDING | WO-AUDIOFIELD1.md, consent line |
| sticker-17 | Opt-in. Silence is not in. | PENDING | PENDING | PENDING | as mug-17 |
| sticker-7 | UNKNOWN is an acceptable slot | PENDING | PENDING | PENDING | as mug-7 |
| sticker-11 | n = 1, conditions attached | PENDING | PENDING | PENDING | NOT FOUND as an exact line in this repo; origin check owed |
| sticker-15 | Blind first. Then we talk. | PENDING | PENDING | PENDING | "blind first" in WO-PATTERN1.md and the mode-sequence notes; exact line not found |

Evidence for PENDING: no Fourthwall mail in the owner's inbox (search "fourthwall", 0 threads); Dropbox JinnZ2/shopexp holds designs and print-ready files only; Luna's print-ready README (2026-12-16) says supplies arrive Fri Dec 18 and "nothing here authorizes a listing"; WO-SHOPEXP1 Q2 price amount still open.
Photos: Luna's design mockups in Dropbox are not copied here. Dropbox policy (PR 841) leaves decisions on "the 3 designs" with the owner, and they are mockups, not photos of made pieces.

## Hosting: OPEN, a rule found
- OBSERVED (docs.github.com, "GitHub Pages limits"): Pages "is not intended for or allowed to be used as a free web-hosting service to run your online business", including sites "primarily directed at either facilitating commercial transactions". A page whose only job is selling fits that wording. (PR 821 is one page inside a research site, a weaker case.)
- So GitHub Pages for jinnz2.xyz as a shop-only site is against GitHub's stated use limit. Options, each the owner's pick:
  A. GitHub Pages anyway (new repo, e.g. JinnZ2/jinnz2-xyz, this folder as its root). Free; breaks the stated limit; risk is GitHub disabling the site. Records below.
  B. Another free static host whose terms allow selling (e.g. Cloudflare Pages). Needs an account on that host (owner's act). Apex domain there needs jinnz2.xyz's nameservers moved to that host (OBSERVED, Cloudflare Pages custom-domain docs). Its commercial-use terms: NOT READ.
  C. Fold the .xyz arm into jinnz2.com: keep jinnz2.xyz as a forward, pointed at jinnz2.com/shop/ with the source tag; no new host. URL bar shows jinnz2.com, so the arm is a referral path, not its own site.
  D. Point jinnz2.xyz at the Fourthwall shop itself (Fourthwall custom domain). Then .xyz and .shop are the same storefront and the arm stops being separate.

## DNS records needed (option A only, GoDaddy zone for jinnz2.xyz, nameservers stay NS11/NS12.DOMAINCONTROL.COM)
Remove first: the current 302 forward on jinnz2.xyz to jinnz2.com.
```
@    A     185.199.108.153
@    A     185.199.109.153
@    A     185.199.110.153
@    A     185.199.111.153
@    AAAA  2606:50c0:8000::153
@    AAAA  2606:50c0:8001::153
@    AAAA  2606:50c0:8002::153
@    AAAA  2606:50c0:8003::153
www  CNAME jinnz2.github.io
```
Plus a TXT `_github-pages-challenge-jinnz2` record on jinnz2.xyz if the domain is verified to the account (value comes from GitHub's Pages settings page; jinnz2.com has one already). Source: docs.github.com, "Managing a custom domain for your GitHub Pages site".

## Steps that wait on the owner's yes
1. Pick the host (A, B, C or D above).
2. For A: create the repo JinnZ2/jinnz2-xyz (public) and switch Pages on with custom domain jinnz2.xyz.
3. Point jinnz2.xyz at it: end the forward and enter the records.
4. Before any listing link goes in: Fourthwall item URLs exist, photos of made pieces, price, origin check for #11 and #15.

Not-checked: rendering in a real browser (no browser in this session; script run against a stub DOM: 7 cards, 7 "Coming soon"); Fourthwall's handling of utm tags; Cloudflare's commercial terms.
