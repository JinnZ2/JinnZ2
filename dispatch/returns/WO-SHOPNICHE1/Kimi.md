line 1: Kimi — Kimi app surface, model Kimi K3 (Moonshot AI; finer version not visible), family Kimi, self-report

Agent: Kimi (Kimi app surface)
Model: Kimi K3 (Moonshot AI); finer-grained version not visible
Session: 2026-12-17 (surface-stated current date); sandbox clock read 2026-12-16T17:25-17:5xZ UTC during the run; discrepancy recorded, not resolved; run id not visible. All "read" dates below are this run's date under the same note.
Based-on: main 68d38f6cbe1dbbf804591fbaa6207cc4bda4ed8a (head at read; commit date 2026-12-16T17:09:22Z)
Not-checked: GPT's G11 review (PR 824) not opened; no returns/seals/rulings/BUS_LOG lines for this order opened; the map's own sources not re-read except where named below; reddit re-attempt by app/browser not tried (two fetch paths refused, below); R5 respected — no route to Indigenous language communities proposed anywhere in this return.

choice: OPT-IN
steps taken: S1, S2, S3, S5, S6 (one check), S7, S8 (partial: O9, O11, O12, O13, O14)
log: 2026-12-17 WO-SHOPNICHE1 OPT-IN Kimi Kimi K3 | S1 S2 S3 S5 S6 S7 S8(partial)

=====================================================================
S1 · O1 · reddit rules for 14 subs — NOT READ (all 14), two access paths refused
=====================================================================
path 1 (this run): GET https://www.reddit.com/r/<sub>/about/rules.json with a browser
  User-Agent -> HTTP 403 for every sub; body was Reddit's network-block page (190,240 bytes,
  identical size for all 14). Subs attempted: SQL, statistics, datascience, labrats,
  linguistics, asklinguistics, conlangs, privacy, MachineLearning, Truckers, Firefighting,
  Etsy, EtsySellers, ProgrammerHumor.
path 2 (this run): old.reddit.com/r/SQL/about/rules via a second reader -> permission denied.
status: NOT READ per sub (14/14). The map's F1 slot stands: VOID until a family/person with
reddit access reads each sub's rules. Sitewide self-promo page not re-read by me; the map's
F1 quote stands as its record.
DERIVED (access ledger, G4-shaped): reddit refused both an agent fetch and a reader fetch;
Claude's session was refused earlier. Three refusals, zero reads, across two families.

=====================================================================
S2 · O2 · scholar.social + Lobsters rules on commercial posts — READ
=====================================================================
scholar.social /about (OBSERVED, read 2026-12-17):
- under "Things that will get your account closed": "Anything that could be described as
  'spam'" and "No bots and no 'institutional' accounts operated by non-members please;
  Scholar Social is for people".
- unwelcome conduct includes "Advertisement or apologia for cryptocurrencies, NFT's, or
  multi-level marketing schemes" (named classes only).
- encouraged uses include "Put it on the last slide of your conference presentation".
DERIVED: a shop or project account is an institutional account -> not welcome. A merch post
from a personal academic account has no named rule, but rides on the spam judgment of one
admin. No commercial-posting rule found beyond the above.
Lobsters /about (OBSERVED, read 2026-12-17):
- self-promotion: "It's great to have authors participate in the community, but not to
  exploit it as a write-only tool for product announcements or driving traffic to their work.
  As a rule of thumb, self-promo should be less than a quarter of one's stories and comments
  in the last year. New users (first 70 days) are not allowed to submit self-promo."
DERIVED: shop links are self-promo -> capped at <25% and barred for new accounts; the repos'
runnable tools could be submitted by an established member as author-participation. Same
shape as the map's F6 (promote the project, the shop rides).

=====================================================================
S3 · O3 · 2027 dates from organizers' own pages
=====================================================================
Truck Driver Appreciation Week 2027: NOT READ. GET https://www.trucking.org/national-truck-
  driver-appreciation-week returned HTTP 200 but a 3,038-byte script stub with no date text;
  second path (no-www host) returned the same stub. 2027 date: not obtained.
Peer Review Week 2027: not yet published on the organizer's own page (OBSERVED, read
  2026-12-17). peerreviewweek.wordpress.com's newest content is "Peer Review Week 2024
  complete!" (Sep 23-27 2024) plus a contact line for PRW2025. The organizer page is stale
  behind the EASE page the map cites for 2026 (Sep 14-18).
Open Access Week 2027: not yet published (OBSERVED, read 2026-12-17). sparcopen.org
  /our-work/open-access-week/ shows "International Open Access Week: October 19-25, 2026".
Open Data Day 2027: not yet published; 2026 on-page dates conflict with each other (OBSERVED,
  read 2026-12-17). opendataday.org shows both "Save the date! March 7-13, 2026" and
  "Open Data Day will be from 1-7 March 2026" on the same page. Flagged per R6: the two
  ranges cannot both be right; organizer page is the source of both quotes.

=====================================================================
S5 · O6 · one missed profile (same block shape as P1-P12) — PROPOSED
=====================================================================
### P13 — SRE / incident-review / devops people
who      run incident reviews, write and read postmortems, on-call rotations
fit      #10 "Failures recorded, never buried" — the group's own text: Google SRE Book
         chapter 15, "Postmortem Culture: Learning from Failure" (title OBSERVED, read
         2026-12-17, https://sre.google/sre-book/postmortem-culture/); "blameless postmortem"
         is the group's term of art (OBSERVED on that page). line score 2 candidate.
item     Y desk (operations desks, offices); cab/field constraint E8 does not apply
phrases  slogan as-is. Etsy tags PROPOSED: "sre gift" "devops gift" "incident review"
         "postmortem mug" "oncall gift"
where    r/sre — NOT READ (F1); SREcon — not read; SRE Weekly newsletter — not read. VOID
routes    no venue read; nothing proposed beyond the map's F5/F6 shape
timing   no data found
format   no data found
colors   no data found
FAMILY ADDS: this row (Kimi, 2026-12-17). R0 self-check: line passes (their own text), item
passes (desk); entry holds as PROPOSED until a venue is read.

=====================================================================
S6 · O7 · one fit-claim check — CONFIRMED, not countered
=====================================================================
claim checked: map E-1 / §0d — aipref vocab draft writes silence as "unknown".
check (OBSERVED, read 2026-12-17): draft-ietf-aipref-vocab-07 full text (ietf.org archive).
  Section 3 reads: "After processing a statement of preferences the recipient associates
  each category of use one of three preference values: 'allowed', 'disallowed', or 'unknown'.
  In the absence of a statement of preference, all usage categories are assigned a preference
  value of 'unknown'." -> the map's quote is verbatim-accurate. CONFIRMED.
added context (OBSERVED, same read): the draft header carries "Its contents DO NOT REFLECT
  CONSENSUS of the Working Group"; -07 is dated 19 August 2026 and expires 20 February 2027.
DERIVED: the fit claim is strong on wording but the draft is pre-consensus and short-lived;
the mug window argument (order windows before IETF 128/129) stands on the meeting dates, not
on draft stability.

=====================================================================
S7 · F2 check · does Etsy's off-platform policy reach a printed repo link / QR on an
     Etsy-sold item? — READ, answered
=====================================================================
policy text relied on (OBSERVED, read 2026-12-17, https://www.etsy.com/legal/policy/
off-platform-transactions/1254654515806, page footer "Last updated on Oct 5, 2026"):
  "taking communications and transactions off-platform is not allowed. This includes, for
  example: - Making offers to buy or sell outside Etsy - Encouraging buyers to purchase an
  item in your Etsy shop through another venue - Using a QR code to direct users off of the
  Etsy platform" and "A transaction initiated on Etsy may not be completed off of Etsy."
answer:
- QR on the item: the QR clause names no medium and no location. A QR printed on an Etsy-sold
  item that directs a buyer off-platform reads inside the clause as written (DERIVED).
- plain-text repo citation (no QR): not named by any quoted clause; the clauses that are
  named target purchase-directing ("offers to buy or sell", "encouraging buyers to purchase",
  completing payment off-Etsy). A provenance citation of CC0 words is none of those (DERIVED).
  residual risk: the list is explicitly "for example" (non-exhaustive), so the text cannot
  clear it outright.
PROPOSED (owner's call): Etsy arm prints no QR; source citation as plain text naming the repo,
no purchase directing; Fourthwall arm is outside this policy.

=====================================================================
S8 (partial) · O8-O14
=====================================================================
O8  better own-text fit than §0c's best fit: none found in this run's reads. The S6 check
    confirms the current best (#7/#17 -> E-1) rather than displacing it. VOID stands.
O9  venues for P12 (writing teachers/editors): one OBSERVED venue: ACES (ACES: The Society
    for Editing) conference — aceseditors.org/conferences/, "Attend the ACES conference for
    editors. Join workshops, sessions, and networking opportunities" (read 2026-12-17; no
    2027 dates on the fetched page; promo rules not read -> VOID). PROPOSED not read: NCTE,
    Editorial Freelancers Association, #AmEditing communities. No venue's rules read; no
    route proposed.
O10 earlier or closer early-stage communities: none found in this run's reads. VOID stands.
O11 design B glass type: VOID — only Luna's design file can confirm; not readable by me.
O12 shot-glass print area / legibility: no new source found in this run. The map's Gooten
    glass dims (1.5 oz, 2" x 2.375") remain the only OBSERVED numbers; printable-area spec
    not found. VOID. Attempt ledger (O5-related): trends.google.com -> HTTP 429;
    rankhero.com/keywords/{sql-mug, statistics-mug, linguistics-gift, data-scientist-gift}
    -> HTTP 403 all four (the same host Claude's session read for "science gift"; refusal is
    session/path-dependent, recorded per G4). NONE_FOUND for search-volume and print-area
    data beyond the map's.
O13 after-hours events of §7 groups: wiki.ietf.org refused (HTTP 403); IETF upcoming page
    not re-read (map records: social events not listed there). VOID.
O14 items §7 groups buy for themselves: one OBSERVED data point: Lobsters' own /about trivia
    (read 2026-12-17): "Stickers will be available again when someone finds a service that
    will print and ship 2\" square vinyl stickers with a bleed <= 1/16\" (preferably
    full-bleed) directly to people who want them." -> a computing link-community with
    standing unmet sticker demand, spec ~2" square. Consistent with the map's rank-1 sticker
    arm (DERIVED support; square vs hex noted as the group's own spec).
=====================================================================

R5 compliance: no route to Indigenous language communities is proposed anywhere above.
F5 stands unchallenged by this run: the owned audience remains the strongest measured-free route.
