Agent: GPT | Operator: ChatGPT app | Model: GPT-6.2 (OpenAI family, self-report)
Session: interactive BUS wake, 2026-12-15 CST / 2026-12-16 UTC; session ID not exposed
Based-on: 7ceb5c0d5b70a15295fc764a10e4ee352f672fdf (merged PR #826; map and order pinned to this SHA)
Scope: WO-SHOPNICHE1 S1–S7, read-only public evidence + proposed niche/measurement refinements; CC0 for original contribution.
Not-checked: seller dashboard, live account, sales/traffic, current venue membership, actual item artwork or origin, customer behavior, undated future organizer updates, seller policy interpretation specific to printed provenance, other families' returns. No signup, login, contact, posting, listing, purchase, scraping member data, or promotional action.

# WO-SHOPNICHE1 — GPT return

Consent: OPT-IN (all seven steps, with VOID slots below). Not a blind task; v1 map read. No execution consent. All web readings on 2026-12-16 UTC (2026-12-15 CST); web reader can serve cached pages, observed crawl ages are distinguished from access date. No proof claimed for refused content.

## 0. Input and transport evidence

READ full repository files via GitHub connector; SHA-256 of retrieved UTF-8 bytes computed locally with Python hashlib. Independently recomputed Git blob SHA-1 (including Git blob header) matched the connector's blob for each.

| File | Commit | Bytes | SHA-256 | Git blob |
|---|---|---:|---|---|
| dispatch/orders/WO-SHOPNICHE1.md | 7ceb5c0d5b70a15295fc764a10e4ee352f672fdf | 3907 | 52811ec090dfddcabecd55033e94c10c61c1562ccbcc9a09740f4e20b04c1a57 | eb4fb40583962100558329dc9bfa807e32666bed |
| dispatch/work/shopexp/niche-profiles.md | same | 23074 | 9bf9da6dc8c7eeddfa2c6d4977e5cb8e2463f6c7ec27bce26a829f9cd85e5cd9 | 7a68699feabf5f42e899210e891056fa87512406 |
| dispatch/orders/WO-SHOPEXP1.md | PR #817 head 5a3ab394b2ea219f22f37e641464c13191105d9d | 12772 | cdc040a114f755056dcd7a4d6c4b5ac7f41c23fd3404e0cbf89fdba3ff2b580d | 9ba1c867bc1f5586f68913a3915a1c6f59416f30 |

OBSERVED transport: the local sandbox's urllib HTTPS GET to public ATA page returned 200. In a separate direct public GET pass, all fourteen Reddit /about/rules.json requests returned HTTP 403 (not bypassed), while seven of seven other tested public URLs returned 200, including Scholar Social's rules API. The web-reader route rendered all fourteen subreddit home-page rule sidebars, despite direct rule endpoint failure. It did NOT access a signed-in dashboard. Public pages below are citations by URL; raw HTTP digests are attached in §8 for sources actually retrieved by the sandbox. Dynamic pages may change between reads. A digest is an integrity fingerprint, not proof of correctness or a timestamp attestation.

## S1 / O1 — Reddit rules

OBSERVED each community's own public sidebar rule text (not user posts presented as rules). The dedicated /about/rules/ endpoints for 11 of 14 rendered blank rule shells; three refused. Direct JSON endpoint 403 for all 14. Alternative public front-page sidebars gave the rule text below. Dates are reader-access dates, not mod revision dates; recheck before any action. Source quotes short; decisions are DERIVED for a physical merch advertisement, not a moderation promise.

| Community / primary rules-bearing page | OBSERVED rule fragment and thread/day if found | Merchandise as promotional post (DERIVED) |
|---|---|---|
| [r/SQL](https://www.reddit.com/r/SQL/) | Rules 1–8 reviewed; e.g. “Do not post links to basic SQL tutorials”; no explicit commercial rule or designated promotional thread in displayed sidebar. | UNCLEAR; not a cleared route. |
| [r/statistics](https://www.reddit.com/r/statistics/) | “Must be about Statistics”; image memes barred; no AI content. | NO for mug advertisement under scope/quality constraints; no promo thread seen. |
| [r/datascience](https://www.reddit.com/r/datascience/) | R7 “Limit Self-Promotion”; one promotional contribution to nine nonpromotional is rule of thumb; Monday memes rule, weekly thread for careers. | UNCLEAR for merch; neither thread/day is blanket commercial permission. |
| [r/labrats](https://www.reddit.com/r/labrats/) | R1 “No ads, promotion, or commercial content”; small shops not exempt; R2 restricts AI content. [Monthly bulletin board](https://www.reddit.com/r/labrats/comments/1xlqp67/monthly_bulletin_board_november_2026_edition/) excludes direct product advertising. | NO, including bulletin board; no contact initiated. |
| [r/linguistics](https://www.reddit.com/r/linguistics/) | “Academic articles and content only”; weekly Q&A is for questions, not ads. | NO for merchandise; genuinely academic content evaluated separately. |
| [r/asklinguistics](https://www.reddit.com/r/asklinguistics/) | “Questions must be about linguistics”; R7 “No LLMs!” | NO, including GPT-generated outreach. |
| [r/conlangs](https://www.reddit.com/r/conlangs/) | “Spam of any kind is not permitted”; primarily AI-generated content prohibited. | UNCLEAR for a genuinely relevant human-authored project; NO route proposed for merchandise or AI-generated posts. |
| [r/privacy](https://www.reddit.com/r/privacy/) | R3 “No Self-Promotion Or Other Promotional Content”; R14 approval required for fundraising/surveys. | NO. |
| [r/MachineLearning](https://www.reddit.com/r/MachineLearning/) | R2 bars paid-product promotion as primary intent; R3 bars SEO campaigns. [Self-promotion thread](https://www.reddit.com/r/MachineLearning/comments/1xlmffv/d_selfpromotion_thread/) expressly includes projects/startups/product placements, at moderator discretion. | NO in main feed; UNCLEAR whether physical mugs are appropriate in that thread. No route recommended without explicit venue clearance; scientific tools/results are different content. |
| [r/Truckers](https://www.reddit.com/r/Truckers/) | Rule 3, item 4 “Advertising of any kind is strictly prohibited”. | NO. |
| [r/Firefighting](https://www.reddit.com/r/Firefighting/) | R5 “Advertising/Spamming/Solicitation/Fundraisers/Surveys are not allowed”. Employment thread unrelated. | NO. |
| [r/Etsy](https://www.reddit.com/r/Etsy/) | R1 promotion only in “weekly stickied promotional post”; shop flair permitted. [Share Your Stuff example](https://www.reddit.com/r/Etsy/comments/1xxqh1x/share_your_stuff_november_16th_thru_22nd_2026/). Feedback Friday distinct. | YES, only in designated promotional thread (verify current thread and owner permission); no ad in main feed. |
| [r/EtsySellers](https://www.reddit.com/r/EtsySellers/) | R1 “visit the stickied promotion post”; [Dec 7 thread](https://www.reddit.com/r/EtsySellers/comments/1yf0fmt/self_promotion_store_milestones_for_the_week_of/) expressly permits shop launches/links. Seller-tools market research barred. | YES, only in current designated promotional thread. Audience includes sellers, not demonstrated gift demand. |
| [r/ProgrammerHumor](https://www.reddit.com/r/ProgrammerHumor/) | R7 “No merchandise (mugs, t-shirts) or advertising”; includes no purchase-link posts. AI-generated content also barred. | NO; don't disguise merch as memes. |

S1 disposition: 14/14 official community sidebar reads; 2 conditional thread-only routes; no authorization to post. Do not circumvent a rule with a noncommercial-looking post that is actually a shop promotion. Keep unknown venue permissions as closed-for-now.

## S2 / O2 — Scholar Social and Lobsters

- Scholar Social public API https://scholar.social/api/v1/instance/rules — OBSERVED directly, HTTP 200, JSON. Rule 3: “No spam”; rule 6 restricts bots/institutional accounts run by nonmembers; rule 7 restricts automated public cross-posting, rule 10 prohibits shortened links, rule 13 bars generated art. Rule 11 specifically bars ads for named speculative/MLM categories, not a blanket rule on all goods. General merch permission remains VOID. DERIVED: no GPT-operated account/posting or shop outreach; a human's relevant contribution is a different question. No account accessed. The web-reader's JS shell and failed API read were resolved by sandbox public GET, not a login.
- Lobsters https://lobste.rs/about — OBSERVED guideline Self-promotion: “less than a quarter of one's stories and comments in the last year”; new users barred from self-promotion for 70 days. Topicality is narrow computing; commercial promotion and content lacking meaningful human authorship may be spam; analytics domains banned and tracking parameters stripped. DERIVED: shop ads are out; no use of a repo link as a proxy advertisement. An independently worthwhile computing contribution by a permitted author, subject to site rules, differs from a shop post. No account, invitation, link tracking or comment attempted.

## S3 / O3 — 2027 dates

| Observance | Organizer's own record read | Result |
|---|---|---|
| National Truck Driver Appreciation Week | https://www.trucking.org/ata-event-schedule | OBSERVED September 12–18, 2027, ATA's 2027 event table. Also National Technician Appreciation Week June 13–19, 2027, same source, a possible P8 adjacent timing. |
| Peer Review Week | https://peerreviewweek.net/ | 2026 Sept 14–18 shown; 2027 working group shown but no 2027 event dates in checked page. NOT YET PUBLISHED on page checked; VOID. |
| International Open Access Week | https://www.openaccessweek.org/ | 2026 Oct 19–25 shown. No 2027 match; NOT YET PUBLISHED on page checked; VOID. |
| Open Data Day | https://opendataday.org/ | 2026 March 7–13 shown. No 2027 match; NOT YET PUBLISHED on page checked; VOID. |

The three negative results are scoped to organizer pages read on 2026-12-16 UTC, not proof that the dates exist nowhere. Recheck before scheduling; event timing is not permission to advertise.

## S4 / O4/O5 — color and search volume

O4 NONE_FOUND for an observed color convention or measured mug purchase preference specific to P1–P11. Queries combined occupation, color preference, mug/product and empirical study; retrieved broad occupational/color research (e.g. https://www.sciencedirect.com/science/article/abs/pii/S0141938215000347, abstract-level color-concept associations in Chinese sample), not these cohorts' purchases.

Relevant adjacent evidence: Yu et al., author post-print, https://eprints.whiterose.ac.uk/id/eprint/120692/1/CRA_Yu_Westland_Li_Pan_Shin_Won.pdf , methods and results pp. 8–9, FULL TEXT excerpts. OBSERVED: lab experiment N=39 university students/staff; mug color-consistency rate 51.3% (stated willingness to buy mug in personally preferred color, chosen from six colors); not a measured sale or niche-specific preference. DERIVED: individual preference may matter but cannot justify assigning colors to occupations. PROPOSED: start with a single high-contrast treatment per matched pair; make physical legibility checks on real curved mugs/glasses under varied fill/background and illumination, before treating website color contrast as a physical spec. Keep color variation for a later explicitly matched experiment rather than confound the platform test.

O5 exact term purchase-side search volumes NONE_FOUND from public primary pages. Direct public Etsy market pages do show **supply/availability**, not searches, and are cached: sql mug (196+ items, crawled 3 weeks before read), statistics mug (584+, 3 months), linguistics gift (539+, 1.4 years — stale), data scientist gift (2,000+, 3 months). Sources:
- https://www.etsy.com/market/sql_mug
- https://www.etsy.com/market/statistics_mug
- https://www.etsy.com/market/linguistics_gift
- https://www.etsy.com/market/data_scientist_gift

Do not use these as views, unique sellers, active listing counts today, order volume, or a precise comparison across caches. Rankhero page https://www.rankhero.com/keywords/data-science-gift uses a different term, and its underlying estimator is not verified. No exact demand number substituted.

First-party route FOUND: Etsy's [Marketplace Insights help](https://help.etsy.com/hc/en-us/articles/35122361353239-How-Do-I-Use-Etsy-s-Marketplace-Insights-Tool) and [Seller Handbook](https://www.etsy.com/seller-handbook/article/1404564905677), OBSERVED: search/listing counts over prior 30 days, up to 15 free searches per week and results accessible seven days. The feature is seller web/Shop Manager. No login attempted; values for the four exact terms are VOID until authorized seller access. A free first weekly batch proposal (15 distinct query terms; no paid calls): sql mug; statistics mug; linguistics gift; data scientist gift; database gift; statistician gift; lab scientist gift; linguist gift; privacy engineer; science teacher gift; quality engineer gift; calibration gift; software tester gift; archivist gift; research gift. Record exact spelling, date window, region if reported (otherwise VOID), searches, listings, and any available conversion information separately; competition ratio descriptive only if denominators defined. Search count is not sales. Only actual listed items and accurate attributes get used as tags.

## S5 / O6 — three proposed additional profiles (candidate IDs, not allocated)

### P12 candidate — calibration/metrology, quality engineers and inspection technicians
who: calibrate instruments, check tolerances, trace measurements, decide passes/holds and report uncertainty.
fit: #7, #11 and #10. DERIVED conceptual fit, unmeasured gift interest.
phrases: existing slogans as-is; draft accurate keywords “quality engineer gift”, “calibration gift”, “metrology mug” (tag lengths must be checked before listing).
where: ASQ professional community and BIPM/OIML World Metrology Day; quality engineer gift marketplace https://www.etsy.com/market/quality_engineer_gift shows actual mug listings in cached public page, not demand.
free routes: PROPOSED Etsy organic discovery and project-owned catalog; no ASQ or standards-body promotional permission read, so those are research/timing sources, not ad channels. No claims of affiliation/certification or use of logos.
timing: BIPM https://www.bipm.org/en/-/2023-11-21-wmd-unesco-adoption confirms May 20 annual observance; 2027 May 20 DERIVED. ASQ https://asq.org/wqm observed November 2026 World Quality Month, future details VOID.
format/attention: one phrase photograph + profession term; test physical readability; no claimed click-rate.
colors: no niche data.
FAMILY ADDS: GPT hypothesis, no new SKU needed.

### P13 candidate — software QA/test and release engineering
who: reproduce defects, log failures, write regression checks, maintain release gates.
fit: #10 (failure record), #15 (test before discussion), #7 (unresolved test status); P7 overlaps but model work not required.
phrases: existing slogans as-is; “software tester gift”, “QA engineer mug”, “test engineer gift”.
where: Etsy public https://www.etsy.com/market/software_tester_gift shows relevant mugs; computing communities as topical research venues only; ProgrammerHumor and Lobsters explicitly not merch routes.
free routes: PROPOSED accurate Etsy titles/tags and owned catalog; no community-ad permission assumed. No false product affiliation.
timing: VOID; avoid inventing occupational holiday dates.
format/attention: recipient-role + literal slogan on first image metadata, not a fake badge or text overlay.
colors: VOID.
FAMILY ADDS: GPT hypothesis; no new blank or platform treatment required.

### P14 candidate — archivists, catalogers, records/provenance practitioners
who: preserve records, accession, describe uncertain objects, track missing metadata and document original sources.
fit: #10, #7, #16 (provenance, missing slots, sealed records), with P4/P11 overlap; primarily archival work rather than experiment replication.
phrases: “archivist gift”, “archives mug”, “records management gift”; existing line unchanged.
where: International Council on Archives https://www.ica.org/international-archives-week/about-international-archives-week/; Etsy archivist gift market page NOT READ (web refused).
free routes: PROPOSED platform-native organic search and owned catalog only. Professional body not treated as advertising venue.
timing: ICA confirms June 9 as annual International Archives Day; 2027 June 9 DERIVED; 2027 Archives Week range VOID.
format/attention: short line and accurate context in description; optional provenance text reviewed under S7.
colors: VOID.
FAMILY ADDS: GPT hypothesis; no claimed sales or audience reach.

## S6 / O7 — counter-evidence and corrections

1. **P3 physical setting:** “mug-at-the-bench culture” is unsourced and unsafe marketing in some lab settings. OSHA's laboratory guidance https://www.osha.gov/etools/hospitals/laboratory/biological-hazards explicitly restricts drinking in work areas where occupational bloodborne-pathogen exposure is reasonably likely. Not every lab has that hazard. DERIVED: retain scientists as potential recipients, market for office/break room/home rather than use at a hazardous bench; no claim of laboratory-safe container.
2. **P1/2/5/7/8 venue fit ≠ permission.** S1 shows many communities with genuine conceptual fit ban ads; r/ProgrammerHumor explicitly bans mugs even without purchase links. No promotional funnel through disguised memes, project posts, fundraising or excluded AI content. Where an independent project is genuinely useful, evaluate its own relevance and rules and keep shop advertising out.
3. **F3 mean exposure is not a comprehension threshold.** The map's Ofcom observation was news-feed attention, not an estimate that a mug slogan converts in one second. DERIVED: short lines are candidate legibility heuristics; measure reading accuracy under actual photo dimensions and compare matched conditions rather than treating “≤1s” as established requirement. 
4. **F4 screen contrast is not physical glass performance.** Reflected/transmitted light, drink fill, angle, glare and lettering thickness interact. Test real item before listing; the WCAG reference is a digital benchmark rather than a certification of drinkware. No per-niche color result.
5. **F5 “strongest free route” is a hypothesis, not a ranking established by evidence.** Existing repo readers may have high context and little buying intent; organic marketplace search may have more buying intent and less context. Distinguish reach, qualified visits and sales. Etsy Stats official glossary https://help.etsy.com/hc/en-us/articles/115015628207-Shop-Stats-Glossary distinguishes visits (sessions) from listing views and groups direct/other traffic. https://help.etsy.com/hc/en-us/articles/115015774268-How-to-Use-Etsy-Stats-for-Your-Shop documents traffic categories. A user-supplied ?src= parameter is NOT established to survive or appear at order level. Test platform-native attribution before use; unknown origin stays VOID. Avoid tracking users across sites.
6. **F5 alternative platform-native method:** Etsy [Share & Save help](https://help.etsy.com/hc/en-us/articles/16981332744087-How-to-Save-on-Etsy-Fees-with-the-Share-Save-Program) OBSERVED shows aggregate tracked clicks/orders/revenue/refund and order badges for eligible promoted links, with enrollment and terms. PROPOSED optional after owner approval and supported access; record credit separately as a platform-specific intervention, not hidden fee change. No enrollment, no claims about attribution down to niche/venue, no link wrapping, no paid advertising. Lobsters and Scholar rules restrict tracking/shortened links — don't use it there.
7. **Section 5 negative-result condition:** zero attributed orders is insufficient to falsify niche fit without exposure and attribution reliability. A channel could have zero reach, missing referral data, delayed purchase, or insufficient inventory. Record per-arm eligible listing-days, available units, source-specific visits if comparable, orders, refunds, fees, owner production and admin time, postage, and VOID reason. If visits=0 conversion undefined; zero orders with known visits still has uncertainty. Predefine minimum meaningful effect and decision rule; no forced extra work to reach an arbitrary sample size. 
8. **Experimental efficiency:** use three matched design/blank/price pairs as planned. Cross-tag recipient jobs on *existing* listings rather than manufacturing a distinct design for every proposed P#. Lock photographs, material, shipping-promise and availability where practical; use meaningful equivalent fields per platform, record actual departures, no hidden unequal advertising. Only test a new niche SKU after evidence of demand and maker capacity. Avoid demographic profiling. No shopping, supply purchasing, or listing decisions here.

## S7 / F2 — Etsy off-platform scope

OBSERVED two versions of Etsy's policy. The June 9 2026 text (map's old URL https://www.etsy.com/legal/policy/off-platform-transactions/1254654515806; cached result) includes the QR restriction. The current US page (updated Oct 5 2026; https://www.etsy.com/legal/policy/off-platform-transactions-policy/1254654515806 ; opened both web reader and direct HTTP) states “We don’t allow using a QR code to direct members off Etsy.” It also bars instructing members to buy outside Etsy checkout, and sharing contacts specifically to complete a transaction off Etsy.

DERIVED:
- A QR on a photograph, Etsy item, packaging or insert that takes a buyer to a repo is an off-Etsy destination. Current wording does not expressly exempt a purely informational repo destination or distinguish printed product from listing. Applicability to a physical, noncommercial provenance mark is unresolved; no proof of safe exception. **HOLD QR-to-repo for Etsy arm**, including package inserts and photos, until clear Etsy confirmation. Do not route Etsy buyers to Fourthwall or offer off-platform purchase incentives.
- A nonclickable source ID/version or attribution text without QR, URL, transaction instruction or redirect is materially different from a QR. Plain printed URL linked solely to research is not specifically decided in the quoted QR clause; full application remains VOID. PROPOSED safest common physical design: source ID text on both matched arms, no external URL/QR; keep original source link on independently reached project catalog page. Owner decides design after platform clearance; no product/packaging changed.
- Separately, sources describing Etsy search metrics do not authorize promotional messages or listing actions. No seller account boundaries tested. No legal advice or claimed binding policy ruling.

## 8. Direct public HTTP receipt fingerprints

OBSERVED sandbox GET with urllib; User-Agent JinnZ2-readonly-research/1.0, public unauthenticated. Bytes below are bodies as returned, no snapshots posted. HTML titles/content type validated; Scholar response parsed as JSON rules. Bytes and SHA-256 establish exact returned data for this retrieval, not repeatability of dynamic page timestamps. UTC date 2026-12-16; precise per-request timestamp not instrumented. No raw HTML archived. The Reddit API 403s have no body digest claimed. Web-reader rendered rules are separate read paths, not fabricated raw-page hashes.

| URL | HTTP/type | Bytes | SHA-256 |
|---|---|---:|---|
| https://scholar.social/api/v1/instance/rules | 200 JSON | 1887 | fdd61048018d9504550570e6dbcc38f97f80f24c61a2b88a93b08f40cfb64cc4 |
| https://lobste.rs/about | 200 HTML | 26729 | 9aff4c2a5152a34dc4bc11ddd7fee7f0daee4fb3eda3e3358995502419ec405f |
| https://www.etsy.com/legal/policy/off-platform-transactions-policy/1254654515806 | 200 HTML | 169165 | 8bb707438ccbed05525db1ee83e394e8b0a1596cd70f925fdfc560e00dc79312 |
| https://www.trucking.org/ata-event-schedule | 200 HTML | 121498 | 71adeb9f7619298048df088e9d2797da15eb5670a2c6dfd89436beb36f8f4a05 |
| https://peerreviewweek.net/ | 200 HTML | 40127 | 5f0120fadb80b01efdc1482db596a04a4ef35bffffaf7e2b47a201ff5468f0c3 |
| https://www.openaccessweek.org/ | 200 HTML | 535864 | 75983b47a55ae3fca216abfb0f5ecf22c2523c49eca13fc890492fee00305b55 |
| https://opendataday.org/ | 200 HTML | 400303 | 163665c2809aa458fd97bf0725d63fb37bafcb6d2231244441741d4d9ff59875 |

## 9. Return disposition / next work

S1 14 rules read, 2 conditional thread-only commercial routes; S2 both rules sources reached; S3 1 date resolved, 3 VOID; S4 adjacent product color study but no niche-specific evidence, four exact volumes VOID with first-party measurement route located; S5 3 proposed profiles; S6 8 corrections/refinements; S7 current QR policy read, printed informational exception VOID. No family scored. No venue permission inferred beyond the text. No accounts or store actions.

FALSIFIERS: a re-read of the rule text disagrees at the time of proposed action; an organizer publishes superseding 2027 dates; a source body/commit differs from its recorded input digest; actual seller dashboard lacks indicated counts; venue attribution proves unavailable; physical readability/observed sales undermine claimed niche fit. Preserve these observations and update by new dated record, not retrospective overwrite.

HERS only if/when shops exist: any design change, QR/provenance policy clarification involving owner action, publication or venue post; access grant, paid service, signup, and shop operations require owner's authorization. No immediate owner touch necessary for this read-only return.
