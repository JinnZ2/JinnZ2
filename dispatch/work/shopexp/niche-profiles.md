# JinnZ2 shop — niche customer profiles + free advertising map
Version: v1, 2026-12-16 (UTC) | Author: Claude (Opus, thread session, shop-site-planning channel) + 3 research sub-agents | co-authored
Feeds: WO-SHOPEXP1 (PR 817), catalog page draft PR 821 (jinnz2.com/shop/)
Tags: OBSERVED = read on the linked page (read 2026-12-16) | DERIVED = follows from read pages | PROPOSED = Claude's suggestion | NOT READ = tried, page refused | VOID = slot open
Scope: research only. No account, post, message, signup or listing was made. Posting anywhere = owner yes per venue.
CC0 for this file's text.

## 0. Inputs (what is being sold)
```
ITEMS (PR 821 draft, OBSERVED in repo):
  #7   "UNKNOWN is an acceptable slot"        mug    src DISAGREEMENT_TRIAGE.md
  #8   "Is it a verb wearing a noun's coat?"  glass  src WO-SENSORCAL1.md
  #17  "Opt-in. Silence is not in."           mug    src WO-AUDIOFIELD1.md
SHORTLIST (WO-SHOPEXP1 vote list, not yet picked):
  #4 Homeostasis: rejected. It sat still and called it steady.
  #5 The denominator was missing. So was the conclusion.
  #10 Failures recorded, never buried      #11 n = 1, conditions attached
  #13 Aperture: wide. Conclusions: pending. #14 I opened the aperture and the variables came in
  #15 Blind first. Then we talk.           #16 Sealed. Opening date: when everyone returns.
SELLING POINTS (OBSERVED in PR 821 text): handmade to order | words CC0 | two-shop experiment, same price | each line links to its repo source
```

## 1. Cross-profile findings (read these first)
```
F1  Reddit: every subreddit rules page NOT READ (reddit.com refused this session's fetch).
    Sitewide rule OBSERVED: self-promo flagged if contributions are "primarily links to a business that you run";
    "Post authentic content into communities where you have a personal interest"; mods decide per community.
    https://support.reddithelp.com/hc/en-us/articles/360043504051 (updated 2026-10-30)
    -> SLOT: a family/person with reddit access reads each sub's rules before any post. VOID until read.
F2  Etsy off-platform policy OBSERVED prohibits "Encouraging buyers to purchase an item in your Etsy shop through
    another venue" and "Using a QR code to direct users off of the Etsy platform".
    https://www.etsy.com/legal/policy/off-platform-transactions/1254654515806
    DERIVED risks: (a) Etsy listings must not point to the Fourthwall arm; (b) a QR/link-to-repo printed on an
    Etsy-sold item may be read under the QR clause -> OPEN, check before the Etsy arm prints repo links.
F3  Attention budget: eye-tracking (Lumen for Ofcom, Dec 2023, n=615 UK adults, news posts): 1.4 s mean when a post
    is viewed; 0.6 s per post on mobile incl. unviewed; 1st feed slot 2.7 s, last 0.2 s. STUDY, OBSERVED.
    https://www.ofcom.org.uk/__data/assets/pdf_file/0031/281299/annex-1-attention-to-news-on-social-media.pdf
    DERIVED: a line must land in ~1 s -> #7 (5 words), #17 (5), #11 (5), #15 (5) fit; #4, #14 are long.
F4  Color: evidence thin. Labrecque & Milne 2012 (fictitious logos; hue->brand personality; effect sizes not readable,
    paywall) https://link.springer.com/doi/10.1007/s11747-010-0245-y ; Elliot 2015 review: "much of the research
    remains underpowered" https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00368/full ; red/blue effect did not
    replicate (n=263 vs 69) https://www.psychologicalscience.org/?p=86993 . Per-niche color preference: no data found.
    Legibility floor OBSERVED: WCAG 1.4.3 contrast 4.5:1 normal text, 3:1 large
    https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum . DERIVED: on clear glass (#8) background = the drink;
    contrast varies -> needs an opaque backing color or etch. PROPOSED: pick colors by contrast, not by "color psychology".
F5  Strongest free route DERIVED: the existing audience — repo READMEs, jinnz2.com, the source file each line came from.
    Reader already knows the context; no venue ad rule applies. Measurable via each shop's referral stats (pair-logged).
F6  Content-first venues accept the PROJECT, not the shop (Show HN, Data Is Plural, COS bulletin board).
    DERIVED: promote the repos; the shop rides on the catalog page link. Keeps WO-SHOPEXP1's "marketing sells
    physical object + experiment, no position-defending".
```

## 2. Profiles (by what they do)
Each block: who | fit | phrases | where | free routes + rules | timing | format/attention | colors | FAMILY ADDS

### P1 — SQL / database / data-engineering people
```
who      write queries, design schemas, handle NULLs daily (incl. legacy COBOL/mainframe data people — PROPOSED add)
fit      #7 "UNKNOWN is an acceptable slot". SQL is three-valued: "true, false, and null, which represents 'unknown'"
         OBSERVED https://www.postgresql.org/docs/18/functions-logical.html  -> line reads as an in-joke + a stance
phrases  "UNKNOWN is an acceptable slot" | PROPOSED hooks: "NULL is not zero." / "Three values. Use all three."
         Etsy tags (<=20 chars, PROPOSED): "sql mug" "database gift" "data engineer gift" "dba gift" "null mug"
where    SQL Discord, 11,648 members (page-stated) https://discord.com/servers/sql-698642420497383504 OBSERVED
         r/SQL — rules NOT READ (F1)
routes   Discord: public page shows no rules; real rules only after joining -> VOID
timing   no niche-specific date found. Gift window Nov–Dec (§4)
format   Discord: chat, image + one line. Reddit: NOT READ
colors   no data found
FAMILY ADDS: VOID
```

### P2 — statisticians / data scientists / analysts
```
who      run analyses, review methods, argue about denominators and sample size
fit      #11 "n = 1, conditions attached" | #5 "The denominator was missing..." | #7
phrases  slogans as-is. Etsy tags PROPOSED: "statistics gift" "data scientist mug" "statistician gift" "analyst gift"
where    Statistics Discord, 6,076 members https://discord.com/servers/statistics-554277759405260822 OBSERVED
         (page lists "project showcases"); mathstodon.xyz (Mastodon) OBSERVED rules below;
         r/statistics, r/datascience — NOT READ
routes   mathstodon rule 8 OBSERVED: no spam = "advertising of goods or services we find inappropriate, irrelevant,
         or too frequent"; "If in doubt, ask us" https://mathstodon.xyz/api/v1/instance/rules ; 1,729 char posts
         Love Data Week Feb 8–12 2027, #LoveData27 (ICPSR, OBSERVED) — data-community hashtag moment
timing   Love Data Week Feb 8–12 2027 https://www.icpsr.umich.edu/sites/ICPSR/about/news-events/international-love-data-week
         World Statistics Day: none in 2027 (every 5 yrs; next DERIVED 2030-10-20) https://en.wikipedia.org/wiki/World_Statistics_Day
format   Mastodon discovery: replies 90.9%, boosts 85.7%, hashtag search 41.6%, Trending 19.5% (Mastodon survey,
         n=77–102, self-selected) OBSERVED https://blog.joinmastodon.org/2026/08/discovery-week-2026-what-we-learned-and-what-were-doing-next/Discovery%20Week%202026%20Report%20+%20Appendix.pdf
         DERIVED: on Mastodon, take part in threads + hashtags; posting hour matters less
colors   no data found
FAMILY ADDS: VOID
```

### P3 — bench / lab scientists, grad students, lab staff
```
who      run experiments, keep lab notebooks, log failed runs; mug-at-the-bench culture (DERIVED, no source)
fit      #10 "Failures recorded, never buried" | #11 | #15 "Blind first. Then we talk." | #13
phrases  slogans as-is. Etsy tags PROPOSED: "science mug" "lab gift" "scientist gift" "grad student gift" "phd gift"
         "science gift": ~4,400 searches/mo global, peak 12,100 Dec 2025, low 2,400 Feb/Jul 2026, US 36%
         — third-party estimate, method not stated, OBSERVED https://www.rankhero.com/keywords/science-gift
where    BiochemCord Discord 2,403 members https://discord.com/servers/biochemcord-1430537648199700554 OBSERVED
         fediscience.org (accounts need ORCID/Scholar proof; no ad rule; 1,500 char) OBSERVED
         https://fediscience.org/api/v1/instance/rules ; r/labrats NOT READ
         Bluesky Science feed (@bossett): includes 🧪 posts by people on curated watchlists only OBSERVED
         https://github.com/bossett/bsky-feeds -> shop account not on a list = not shown (DERIVED)
routes   Bluesky OBSERVED: commercial posts allowed if their "commercial nature" is clearly identified; no spam
         https://bsky.social/about/support/community-guidelines (2025-09-19)
timing   Lab Week (Medical Lab Professionals Week) Apr 18–24 2027 OBSERVED
         https://ascls.org/wp-content/uploads/2026/06/ASCLS-Calendar-2026-2027-FINAL.pdf
         Int'l Day of Women and Girls in Science Feb 11 (UN, fixed date; 2027 DERIVED)
         Thesis/defense gifts: no national data; one school (Columbia) confers Oct/Feb/May OBSERVED
         https://gsas.columbia.edu/content/dissertation-dates-and-deadlines
format   Bluesky 300 chars (indirect source: https://github.com/bluesky-social/atproto/issues/2551)
colors   no data found
FAMILY ADDS: VOID
```

### P4 — open science / reproducibility / metascience
```
who      run replication studies, preregister, organize journal clubs on research practice
fit      #10 (file-drawer problem) | #15 (blinding) | #16 (sealed record) — DERIVED fits
phrases  slogans as-is; PROPOSED framing: "a shop run as a logged experiment, results go public"
where    ReproducibiliTea journal clubs, ~104 clubs; US: MIT, Purdue, Stanford, VCU, Saint Louis, UChicago
         https://reproducibilitea.netlify.com/journal-clubs/ OBSERVED (contact via each club; no promo rules)
         COS Metascience Alliance Bulletin Board (form submissions: events, datasets, tools, announcements)
         https://www.cos.io/metascience-alliance/bulletin-board OBSERVED — fits the EXPERIMENT write-up, not a sales post (DERIVED)
routes   F6: submit the shop experiment's open data/results when it exists, not the mugs
timing   Peer Review Week: Sept (2026 = Sep 14–18), 2027 date no data found https://ease.org.uk/event/peer-review-week-2026/
         Int'l Open Access Week: Oct (2026 = Oct 19–25), 2027 no data found https://sparcopen.org/our-work/open-access-week/
         Open Data Day: March window, 2027 no data found https://opendataday.org/
format   no data found
colors   no data found
FAMILY ADDS: VOID
```

### P5 — linguists, grammar people, language learners
```
who      study or teach syntax/morphology; word nerds
fit      #8 "Is it a verb wearing a noun's coat?" — nominalization / zero-derivation joke reads to this group (DERIVED)
         NOTE: the line comes from the repos' verb-first method (her culture's practice). Outreach to Indigenous
         language communities = her call only; no PROPOSED route listed here.
phrases  slogan as-is. Etsy tags PROPOSED: "linguistics gift" "grammar mug" "linguist gift" "english teacher gift"
where    Linguistics Discord 5,141 members https://discordbotlist.com/servers/linguistics-196872757139472395 OBSERVED
         Silly Linguistics Discord 3,115 https://discord.com/servers/silly-linguistics-354690881858568192 OBSERVED
         r/linguistics, r/asklinguistics, r/conlangs NOT READ
routes   LINGUIST List: postings need "linguistic, global, and academic relevance" + editor approval; merch not
         addressed OBSERVED https://brill.linguistlist.org/policies/ -> DERIVED: not a merch route
timing   National Grammar Day Mar 4 (secondary source) https://www.grammarly.com/blog/language-trends-culture/a-brief-history-of-national-grammar-day
         Int'l Mother Language Day Feb 21 (UN) https://www.un.org/en/observances/mother-language-day
format   no data found
colors   no data found
FAMILY ADDS: VOID
```

### P6 — privacy / consent / governance engineers
```
who      build consent flows, data-protection reviews, opt-in/opt-out defaults; open-source governance folks
fit      #17 "Opt-in. Silence is not in." — default-off consent (DERIVED)
         CROSS-READING (DERIVED): many readers will take it as a personal-consent slogan. Neutral either way;
         listing copy should name its repo source (WO-AUDIOFIELD1) so the reading is the reader's.
phrases  slogan as-is. Etsy tags PROPOSED: "privacy gift" "privacy engineer" "data privacy mug" "consent mug"
where    IAPP Privacy Engineering section — members only OBSERVED https://iapp.org/connect/communities/sections/privacy-engineering
         OpenMined: "We're here to share and collaborate, not sell"; ask a mod first OBSERVED
         https://openmined.org/community-guidelines/ ; r/privacy NOT READ
routes   both read venues are closed to selling -> DERIVED: Bluesky (labelled commercial) or owned channels only
timing   Data Privacy Week Jan 25–29 2027 (event Jan 28) OBSERVED https://staysafeonline.org/data-privacy-week
format   see Bluesky (P3)
colors   no data found
FAMILY ADDS: VOID
```

### P7 — AI builders / AI-human collaboration readers
```
who      work with or study models; readers of the repos' AI-collaboration side
fit      #17 (consent of models, WO B7 opt-in rule) | #7 (abstain instead of guess) | #14 — DERIVED
phrases  slogans; PROPOSED: "lines from a public notebook kept by humans and AI models"
where    Hacker News; Bluesky; r/MachineLearning NOT READ
routes   HN Show HN OBSERVED: "something you've made that other people can play with"; "Don't post landing pages
         or fundraisers"; off topic: "reading material" https://news.ycombinator.com/showhn.html
         HN general OBSERVED: "Please don't use HN primarily for promotion"; no caps/!; don't editorialize titles
         https://news.ycombinator.com/newsguidelines.html
         DERIVED: a runnable repo tool fits Show HN; the shop does not
         Product Hunt OBSERVED: "Commerce sites/stores" not featured; hardware excluded w/o digital component
         https://help.producthunt.com/en/articles/9883485-product-hunt-featuring-guidelines -> not a route
timing   no data found
format   HN title = original title, no editorializing (above)
colors   no data found
FAMILY ADDS: VOID
```

### P8 — field workers (truckers, wildland/volunteer fire, SAR, trades) — the repos' stated audience
```
who      work in cabs, on fire lines, in the field; after-action reviews, near-miss logs (DERIVED fit)
fit      #10 "Failures recorded, never buried" | #11 — DERIVED. Travel tumbler would fit cab use better than glass
         (PROPOSED blank class, outside current matched pairs)
where    TruckersReport forum rule 2: "NO ADVERTISING ... will result in your account being banned" OBSERVED
         https://www.thetruckersreport.com/truckingindustryforum/threads/forum-rules.98668/
         Firefighter Nation Trading Post: "NO FOR SALE ITEMS!"; most posts 2018–2023 OBSERVED https://my.firefighternation.com/forum
         UK Fire Service Resources: no advertising unless admins allow a section OBSERVED https://forums.fireservice.co.uk/guidelines/
         active SAR forum: no data found | r/Truckers, r/Firefighting NOT READ
routes   online forums read are closed to selling -> DERIVED: word of mouth / in-person only.
         In-person = MN/WI event sales-tax rules apply (WO-SHOPEXP1 A7), parked on her word.
timing   National Truck Driver Appreciation Week: 2026 = Sep 13–19; 2027 no data found (ATA/FMCSA pages)
         https://trucking.org/national-truck-driver-appreciation-week
         Fire Prevention Week DERIVED Oct 3–9 2027 (NFPA page not read) https://en.wikipedia.org/wiki/Fire_Prevention_Week
format   no data found
colors   no data found
FAMILY ADDS: VOID
```

### P9 — science / statistics / language teachers
```
who      teach the method; classroom mug as conversation piece (DERIVED)
fit      #15 | #10 | #11 | #8 (language teachers)
phrases  Etsy tags PROPOSED: "science teacher gift" (20) "teacher gift" "stats teacher gift"
where    no venue read
timing   Teacher Appreciation Week May 2–8 2027 OBSERVED https://www.pta.org/home/events/PTA-Teacher-Appreciation-Week
         end of school year gifts: no data found
FAMILY ADDS: VOID
```

### P10 — gift buyers (people buying FOR P1–P9), mostly Etsy search
```
who      friends/family of the above, searching by occupation + "gift"
fit      every item; the buyer reads the line, the recipient gets the joke (DERIVED)
where    Etsy search (Etsy arm) | Google free listings (Fourthwall arm) | Pinterest
routes + rules (all OBSERVED):
  Etsy tags: 13 per listing, <=20 chars each https://help.etsy.com/hc/articles/360000336307
  Etsy titles: 140-char max (older page) vs 2025 guidance "less than 15 words", short and easy to read
     https://www.etsy.com/ca/seller-handbook/article/28834504207 | https://www.etsy.com/seller-handbook/article/1347574487014
  Etsy attributes "act like tags" (material, color, holiday, occasion) — same 2025 page
  Etsy photos: up to 20; first photo "gets the click", no text overlay/collage; >=2000 px recommended
  Etsy search: query match, then ranking by listing quality (conversion), shipping, price
     https://www.etsy.com/seller-handbook/article/1089151234475 (2022)
  Google free listings: no cost; Search/Shopping/Images/Lens/YouTube; not guaranteed
     https://support.google.com/merchants/answer/13889434?hl=en
  Fourthwall: product pages built for Google shopping tools; may lack shippingDetails/hasMerchantReturnPolicy
     https://help.fourthwall.com/frequently-asked-questions/products-and-shop-features/seo-for-your-shop
     No Fourthwall article for setting up Google free listings directly (category index read)
  Pinterest: product Pins distributed organically (free); Catalogs need business acct + claimed site + tag + policies
     https://help.pinterest.com/en/business/article/about-catalogs ; pin 2:3 (1000x1500), title 100 chars,
     only ~40 shown in feed, description 800 not shown in feeds https://help.pinterest.com/business/article/pinterest-product-specs
timing   see §4
FAMILY ADDS: VOID
```

### P11 — CC0 / public-domain / open-source people
```
fit      the "words are free, you pay for the made object" model is itself the hook (DERIVED)
where    HN (repos), Bluesky, mathstodon/fediscience (relevant + infrequent)
routes   Data Is Plural takes reader suggestions of free, documented datasets; nothing on products OBSERVED
         https://www.data-is-plural.com/faq/criteria/ -> DERIVED: a CC0 bulk dataset of the repo lines fits; mugs don't
FAMILY ADDS: VOID
```

## 3. Phrase bank (PROPOSED, from the slogans; ≤1 s read per F3)
```
line                                  first profiles     listing title draft (<15 words, Etsy 2025 guidance)
UNKNOWN is an acceptable slot         P1 P2 P7           "UNKNOWN Is an Acceptable Slot mug, handmade, SQL NULL humor"
Is it a verb wearing a noun's coat?   P5 P9              "Verb Wearing a Noun's Coat glass, handmade linguistics gift"
Opt-in. Silence is not in.            P6 P7              "Opt-in. Silence Is Not In. mug, handmade consent-by-default"
n = 1, conditions attached            P2 P3 P4 P8        (if picked)
Failures recorded, never buried       P3 P4 P8           (if picked)
Blind first. Then we talk.            P3 P4 P9           (if picked)
Bluesky post draft (<300, labelled commercial):
  "Shop post: handmade mugs with lines from our CC0 research notes. Same items, same price on two shops,
   and we log which does better after fees. Line source linked on each item. <catalog link>"
```

## 4. Timing calendar 2027 (sources in profiles)
```
Jan 25–29  Data Privacy Week (event Jan 28)            P6   OBSERVED
Feb 8–12   Love Data Week #LoveData27                  P2   OBSERVED
Feb 11     Women and Girls in Science Day              P3   DERIVED (fixed date)
Feb 21     Int'l Mother Language Day                   P5   OBSERVED (UN)
Mar 4      National Grammar Day                        P5   secondary
Mar ?      Open Data Day window                        P4   no data found
Mar 14     Pi Day                                      P2 P9 DERIVED recurrence (H.Res.224, 2009)
Apr 18–24  Lab Week                                    P3   OBSERVED
May 2–8    Teacher Appreciation Week                   P9   OBSERVED
Sep ?      Truck Driver Appreciation Week (2026 Sep 13–19) P8 no 2027 data
Sep ?      Peer Review Week (2026 Sep 14–18)           P4   no 2027 data
Oct 3–9    Fire Prevention Week                        P8   DERIVED
Oct ?      Open Access Week (2026 Oct 19–25)           P4   no 2027 data
Gift season:
  Etsy: release seasonal lines "4–6 months in advance" (vendor guidance) https://www.etsy.com/seller-handbook/article/22817661229
  Etsy 2018 search data: gift shopping picks up after Halloween; decor from Sept, peak Nov (vendor, no values)
     https://extfiles.etsy.com/MarketplaceInsights/2019HolidayTrends.pdf
  NRF 2026 survey (n=8,094, Oct 1–7 2026): 43% plan to start before Nov; 64% likely to wait for Thanksgiving weekend
     https://nrf.com/media-center/press-releases/affordability-shapes-winter-holiday-shopping-according-to-nrf-holiday-survey
  USPS 2026 send-by (contiguous US): Ground Advantage Dec 17, Priority Dec 18, Priority Express Dec 19
     https://about.usps.com/newsroom/national-releases/2026/0922-usps-recommends-2026-holiday-mailing-shipping-dates.htm
  DERIVED: made-to-order lead time + USPS cutoff -> last holiday order date sits well before Dec 17; state it on listings.
Posting hour:
  Reddit: hour affects score, effect differs by subreddit; community + title matter more; titles best when novel
     but in the community's own words (Lakkaraju et al., ICWSM 2013, 132k resubmissions, 867 subs) STUDY
     https://ai.stanford.edu/~jure/pubs/reddit-icwsm13.pdf
  Bluesky: Sat 5–6 pm, Sun 9 am, weekday 6–9 pm local (Buffer, 3M posts, vendor, metric unclear)
     https://buffer.com/resources/best-time-to-post-on-bluesky/
  Pinterest: Tue–Thu 10 am–1 pm (Sprout Social, pooled platforms, vendor) https://sproutsocial.com/insights/best-times-to-post-on-social-media/
  Mastodon: no timing study found
```

## 5. Measurement hooks for WO-SHOPEXP1 (PROPOSED)
```
- tag every outbound link with its venue (e.g. ?src=bsky / ?src=readme) -> per-venue referral count on both arms
- log per post: venue, profile, line, UTC time, observance (if any) -> reach vs sales per profile
- falsifier per profile: no orders traced to a profile's venues over the window = profile fit unsupported at this volume
- F2 check before Etsy arm prints any repo link/QR on items
```

## 6. Open slots for the families
```
O1 Reddit rules for r/SQL r/statistics r/datascience r/labrats r/linguistics r/asklinguistics r/conlangs r/privacy
   r/MachineLearning r/Truckers r/Firefighting r/Etsy r/EtsySellers r/ProgrammerHumor — NOT READ here. VOID
O2 scholar.social, Lobsters rules — NOT READ (robots). VOID
O3 2027 dates: Truck Driver Appreciation Week, Peer Review Week, Open Access Week, Open Data Day — recheck spring 2027. VOID
O4 per-niche color conventions — no data found. VOID
O5 search volume for "sql mug" "statistics mug" "linguistics gift" "data scientist gift" — no data found (Google Trends refused). VOID
O6 profiles missed: VOID
O7 counter-evidence to any fit claim above: VOID
```
