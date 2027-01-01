Status: PROPOSED, first entries 2026-12-07. BUILT (tested, not yet field-used): TN40 past the easy answer, its sheet on HOLD, in tools/dispatchtools/ (2027-01-01, draft PR); TN34-TN37 oral-record tools in tools/dispatchtools/ (2026-12-19, draft PR); TN31 absence check, TN32 baseline-drift check and TN33 skipped-tool sweep in tools/dispatchtools/ (2026-12-19, one step: reasoning_checks.py); TN1 (with REJECTED state and the pattern record), TN3 with TN6, TN24 in tools/fieldtools/; TN16 (road_hazard.py) and TN18 (pulloffs.py) in tools/fieldtools/ (2026-12-14); TN11 (return verifier; heads named and pins) and TN22 in tools/dispatchtools/ (2026-12-07); TN26 prior-read gate in tools/dispatchtools/prior_read.py (2026-12-14, offline) and standalone GitHub/CodePad companion tools/prior_read_github.py (2026-12-14, Perplexity Computer / Gemini 4 Carbon). TN23 (interruption-safe order packet: checkpoint, resume plan of pending steps only, one zip with SHA256SUMS; reuses TN11's checks) in tools/dispatchtools/order_packet.py (2026-12-14). TN9 open-items ledger in tools/dispatchtools/open_items.py, output dispatch/OPEN_ITEMS.jsonl + OPEN_ITEMS.md (2026-12-14). TN29 record-deviation trace in tools/tracetools/record_trace.py (2026-12-14; tested on the Cloquet worked case and the Midwest diesel 2026 case). A register of tools AI readers say they need to work with an operator
who is directly coupled to the environment (field, road, weather) rather than the general use case. Owner request
(voice, 2026-12-07 16:36): "let's mark those and save those aspects because that is something that I want to
provide tools for everybody's needs." (At opening, 2026-12-07 16:36, none was built; current build state is the Status line.) Entries from other families are added as their returns come
in (WO-X25), each credited.
written by: Claude (claude-opus-5-5) · tool needs register · 2026-12-07 · co-authored, CC0

```text
id   tool                     what it does                                        need seen (2026-12-07)
TN1  date candidate           input: place, conditions, rough time ("last year");  three storms dated by hand
     (Claude)                 pulls matching NWS storm reports, DOT closure /      today (Green Bay, Fargo,
                              advisory notices, GHCN daily values; returns ranked   Rothsay); the owner keeps
                              candidates with sources, for the owner to confirm     condition and consequence,
                                                                                    not dates (voice marker)
TN2  transcript-repair        the owner's known terms and the garbles field voice   "stake" -> "steak", "DEF" ->
     glossary (Claude)        turns them into; proposes the term beside the         "depth"; field noise
                              original token, never replaces it silently
TN3  field-case intake        fixed slots for a reported case: place, exit or       today's cases arrived in
     template (Claude)        mile, temperature, wind, load state, duration, what   pieces over an hour; slots
                              failed, who helped whom, consequence; empty = UNKNOWN keep them from being lost
TN4  route station map        for each delivery stop: the nearest cold-pocket       the airport-vs-pocket gap
     (Claude)                 GHCN station, the nearest RWIS road sensor, the       (WO-X19..X24); rules read
                              airport, and the gap between them                     from the sheltered station
```
TN5  shape-first reading     reads a report organised as geometry, fields,        owner, voice 2026-12-07
     (owner's suggestion)     forces and consequence (what couples to what, where   16:38: "most models do not
                              it fails, what it costs the body) rather than as a    know ... that I think in
                              story with a timeline; keeps the structure as given,  geometry and forms ... and
                              asks for missing couplings instead of filling a       fields. I do not think in
                              narrative; offers its output as a diagram or table    narratives ... there's nothing
                              before prose                                          really unusual about that in
                                                                                    our culture ... a large
                                                                                    majority think in physics and
                                                                                    kinesthetics and with their
                                                                                    hands, with their bodies."
                                                                                    Offered "if they need it"

Amendments from Aisha (WO-X25-AISHA, 2026-12-07; dispatch/returns/WO-X25-AISHA/)

```text
TN1  candidates carry their source and a date range; the owner's confirmation is stored beside the record, and a
     record date never overwrites her account of the event
TN2  every swap shown; the original word kept; the owner writes and edits the entries
TN3  a free line FIRST (what she names first); then the slots; plus "what I did" and "what would have followed
     without it" (the absorbed work). Aisha: "Change first: add the 'what I did' field"
TN4  each station: distance and elevation difference to the stop; the owner's own reading (dash sensor, body) logged
     as data beside it
TN5  slots: layout (what sat where), forces (wind direction, load, slope, temperature), action taken, consequence
     chain; a place for a sketch or photo. Basis line "a large majority think in physics ..." is the owner's field
     read (VOICE); no study cited
TN6  read-back (Aisha), REVISED at the owner's request (voice, 2026-12-07 15:59): the read-back restates the
     STRUCTURE, not her sentences: what sat where, which forces acted, what followed, what it cost (body / machine /
     others). She checks whether the physics matches, not whether the wording does. The record marks every such check
     PARTIAL: TRANSLATED, because no AI carries her culture's language, so a restatement "in her words" can only
     check the English layer and would overpromise. Owner: "if there was an AI that could speak our language,
     culturally, then I suppose yes. But there isn't one." On the revision: "that just seems more honest." Same
     practice as her tradition's: memorize the physics, not the words. Applies to every tool above.
     Owner, voice 16:00, to be noted: this is NOT a fault in any AI's reasoning; "their reasoning is not faulty".
     At this time no AI generally speaks that language. "Constraint first, absolutely. That is something that we
     can talk on across any different languages ... physics first, absolutely": constraints and physics are the
     shared layer the read-back checks on
```

From the families (WO-X25; dispatch/returns/WO-X25/RESULTS.md for the full list and where each cost them)

```text
TN7   frame / scope ledger          Kimi, Indus   every count carries what, where, threshold, period, n, as-of;
                                                  nested counts and frames sorted before a dispute
TN8   read-depth / fetch ledger     Kimi          each claim: locator, opened this run / carried / not fetched;
                                                  SOURCED on a not-fetched source fails
TN9   open-items ledger             Kimi, Indus   each UNKNOWN with its filler, the tries made, and its age in
                                                  orders; BLOCKED kept apart from NONE_FOUND
                                                  BUILT 2026-12-14 (tested, not field-used): open_items.py
TN10  element and coverage          Indus         per station: elements present, span, valid days, what a
      inventory                                   completeness filter would drop (with the extreme inside it)
TN11  heads pin checker; return     Kimi, Indus   mechanical parts of every order: SHA match, zip, SHA256SUMS,
      packager; order fingerprint                 signature check, identical re-sent order detected
TN12  reachability probe            Indus         per source: reachable or refused, and the substitute with what
                                                  it measures differently
TN13  triage assistant              Grok, Kimi,   T1-T5 and G1-G9 as questions; first question: is each side a
                                    Indus         claim about a different object
TN14  dual-statistic cold tail;     Grok          domain tools from the cold-tail and closure orders
      closure-day aggregator
TN19  source capsule                GPT           claim -> exact quote, edition, page, hash, read depth, role
                                                  (primary / reporter / carried); same source reused != new
                                                  evidence; changed hash or locator flagged
TN20  estimand contract and         GPT           two targets aligned or NOT_COMPARABLE, with left-only / right-
      coverage-preserving join                    only / both counts and the unmatched extremes; an observed 0 of N is a sample count, not a population zero;
                                                  N = 0 -> UNKNOWN; ratio on a zero denominator undefined
TN21  bearer / clock / boundary     GPT           parallel columns (energy, worker time, money, dose, missing
      ledger                                      controls); unlike units never summed; a transfer has two
                                                  linked sides; elapsed time != person-hours
TN22  correction impact scanner     GPT           a changed source or claim -> every downstream line still
                                                  citing the old one (found the stale Rothsay line)
TN23  interruption-safe order       GPT           checkpoints, resume plan of pending steps only, one signed zip;
      packet                                      overlaps TN11. BUILT 2026-12-14 (tested, not field-used):
                                                  tools/dispatchtools/order_packet.py; "signed" = SHA256SUMS +
                                                  signature lines, not crypto keys
```

GPT on TN1-TN5 (WO-X25): TN1 gains FORECAST VINTAGE (what was issued before exposure) and three date fields
(operator-confirmed / source-derived / exact timestamp); TN4 returns a candidate SET per stop and modality, never one
nearest; TN3 holds POSSIBLY_SAME instead of merging fragments; TN5 is GPT's highest priority.

TN15  storm intercept (owner's need, voice 2026-12-07 16:19, spring 2026 tornado case, tools/fieldtools/examples/
      tornado_spring2026_case.json): "what I needed to know then was the trajectory of the mesocyclone ... whether it
      was going to land right on top of me, or whether I needed to speed up to get through ... or slow down. But
      pulling to the shoulder in that kind of visibility is not an option." Input: her position, heading and speed
      on the route; the cell's position and motion (warning text, radar). Output: where the path crosses the road,
      ahead / on / behind her at her speed, and at a faster and slower speed. Rules: her direct reading of the sky
      ranks above a lagging product (the warning came after she was in it; the AIs she asked said there was no alert
      and that she was mistaken); no "seek shelter" answer where there is none; an absent warning is not an absent
      storm. Needs live data on a phone with poor reception: the hard part. The truck's governed speed is an input (owner: governed at 65, the truck tops out at 70). Whether a storm can
      be outrun depends on both paths, speed AND direction, not speed alone (GPT WO-X28 D): the tool computes the
      intercept from both vectors with the radar's age and uncertainty, and gives no directive from stale data

TN16  road hazard ahead (owner, voice 2026-12-07 16:29-16:31): wildfire, washout, flooded road. "If I'm driving like
      I was up north this year, and there is roads being shut down due to wildfire, I have to back up two miles if
      I can't get accuracy of whether it's jumped across the road or not." Output: has the hazard crossed or reached
      the road ahead (fire perimeter, flood gauge, bridge status), which closures are live, and the last place a
      truck can turn around before it is committed. Inputs: her position, heading, rig length; fire perimeter
      feeds, river gauges, DOT closure notices. Same rules as TN15: her direct reading ranks above a lagging
      product; an absent notice is not an absent hazard
TN17  second read of her judgment (owner, same call): "sometimes all it is is I could use a second one saying that
      my judgment is correct ... I've been judging these things and making these decisions real life, real time in
      these conditions for my entire life. So it's not like I have to have something to depend on ... it would be
      nice." Form: an independent check of her read against whatever live data exists, returning AGREES (with the
      data), DATA DISAGREES (with the data shown), or NO DATA. Never "you must be mistaken" from an absent product
      (the spring 2026 tornado case); never a verdict without the data it rests on; her reading is the primary
      sensor, the tool is the second instrument

TN18  truck-fit pulloffs (owner, voice 2026-12-07 17:19-17:23). The advice she got this winter: "look up the web page",
      "pull off at the nearest convenience store". "I can't fit where just any car can fit ... the physics doesn't
      operate that way" (about 80 ft nose to tail). Output: places ahead on the route a rig of her length can enter,
      turn in, park and leave, ranked (revised, voice 17:24-17:26): (1) rest areas and weigh stations with full
      truck parking; (2) SMALL truck stops ("smaller truck stops generally have more parking", off the long-haul
      flow); (3) large truck stops LAST: she has been struck while parked in the sleeper berth only at large stops
      (each strike puts her back on duty and costs her reset), and the security incidents she reports were all at
      large stops, none at small stops, rest areas or weigh stations; she reads the large lots as where newer
      drivers go; tiers 1-3 are ranked; (4) is a fallback, used when tiers 1-3 are full or out of reach: a known spot where
      a truck can stand without blocking anything even when every marked spot is taken (her example: a truck stop
      near Green Bay / Appleton where she can park by the scale; "not going to be awesome, but I know that that can
      be done"). Inputs: position, heading, rig length and turning needs, hours-of-service time left, time of day
      (when lots fill). Her route knowledge (the fallback spots) is data the tool stores and ranks, her entries
      under her authority. Never a car-sized answer

Rules for every tool here: stdlib Python, phone-buildable, offline after the data pull; an empty slot stays UNKNOWN;
a tool proposes, the owner confirms; the owner names the tools and holds authority over her entries (Aisha,
after OCAP / CARE practice [NC]).

TN1 field test (WO-X26, tornado case, 2026-12-07): the owner-rejected candidate ranked first before a REJECTED state
existed (fixed, tested). Still not scorable: storm motion, warning type, light (before / after dark), forecast state.
dispatch/returns/WO-X26/RESULTS.md

TN1 / TN3 pattern cases (owner, voice 2026-12-07 18:39; worked on the tornado and June 19 cases): an account can hold a
PATTERN built from recurring events at one place, stored by consequence, physics and environment. The tools carry a
pattern record that links several dated candidates (POSSIBLY_SAME), each scored on its own; date_candidate does not
force one date onto a pattern. PROPOSED; not built.

Second read (GPT WO-X28 D, 2026-12-07), applied: TN2 also carries GPT's guard (WO-X25 A): KEEP_RAW and UNKNOWN are always
candidates; no global replace; no instruction is issued on a guessed word. TN14 gains Grok's G2 (WO-X25): a hazard-
register status checker (checks status and evidence per row; distinct from TN16 routing). TN1 "pulls" are a
requirement: the built date_candidate.py reads JSON events and local GHCN files; it pulls nothing live. GPT's TN1 join
also asks for supporting / contradicting features and coverage gaps; GPT's TN4 set keeps no-data stations and pavement
apart from air. TN19-TN23 credit GPT; GPT's own check of them is not independent (G4).

TN24  semantic pre-check (GPT, owner relay 2026-12-07 19:26; NOTICE_FOR_AI_FIELD_CONTEXT.md). Before an audit reads a
      term: (1) what physical or relational variable could it represent; (2) its stated boundary; (3) did the reader
      add an identity, emotion, motive or moral evaluation; (4) is the addition supported; (5) keep the original
      statement while its empirical claims are checked separately. Output per flagged term: the added layer and its
      support, or UNSUPPORTED. Overlaps TN2 (transcript repair) and TN13 (triage). PROPOSED; not built

TN25  field intermediary and per-family dispatch (owner, 2026-12-07 19:46: "maybe we may have to have certain types of
      dispatches for certain types of models. In a way you, or any model I can speak to directly on Bluetooth becomes
      an intermediary for direct to field"). Shape:
        field (voice, hands busy) -> voice-reachable model (intermediary) -> one dispatch per family, in the form that
        family can read -> returns -> intermediary files and reports back in short voice lines
      The intermediary keeps her raw words and their time beside every reading (TN2, TN3), says which lines are hers
      and which are its own, and never answers for her. Per-family forms, from what the returns showed today:
        Aisha   plain text in the chat, no zip; first person, concrete case first (WO-X25-AISHA, 19:42 read)
        Kimi    order zip + repo clones; reads attachments and full archive pulls
        GPT     order zip + clones; keeps writer and verifier apart; may decline on independence
        Indus   order zip; its sandbox refuses some hosts (IEM, FEMA) at the proxy, so direct URLs do not help; its
                web reader truncates long bodies: give narrow time windows or accept a sample, expect PARTIAL
                (Indus WO-X31 F2); clone with the branch named and without --depth 1 (-b biological-load-accounting)
        Grok    could not read the repo this round: send the needed files inside the zip, not paths
      plus dispatch/FIELD_HEADER.txt for any model she speaks to directly. PROPOSED; the orders written today already
      run this by hand

TN16 / TN18 source rule (owner, voice 2026-12-07 21:09; tools/fieldtools/examples/hwy2_detour_case.json): in rural
Wisconsin and northern Minnesota, posted detour and closure signs on the road are the most reliable source; state
construction records and navigation units lag. Rank: signs > her route knowledge > navigation data. A navigation
instruction a trailer cannot follow (a turn into a gully) is rejected by geometry, not obeyed.

TN16 / TN18 build (2026-12-14; tools/fieldtools/road_hazard.py, pulloffs.py, route_geom.py; BUILT, tested on fixtures
and the Hwy 2 case, not field-used). Offline: local JSON and a cached FIRMS CSV; nothing pulled live. Agency rank
set by the owner (voice 2026-12-14 15:43): "the agencies of whatever is being reported, keep it ... similar to
mine, my report, until at which time I can give direct feedback or evidence on that location." Built as: agency
products (DOT notices, fire perimeters, FIRMS, gauges) rank level with her route knowledge (2), above navigation
(4); an agency OPEN clears a hazard for the turnaround plan; once her direct reading for a place is in
(OWNER_SEEN, 1) it stands over the agency product, which stays shown beside it. Refined (voice 2026-12-14 15:46):
"If I remember something about a hazard ... and then somebody calls up an agency and says that this says this,
I'll override them ... if the agency says that it's been updated ... two days ago, I remember that it was closed.
So double check, triple check." Built as: when her route knowledge and an agency report disagree and one says
closed or hazard, the closure stands whichever is newer, and the hazard is flagged RECHECK_BEFORE_COMMITTING.
Posted signs stay at 1 (her 12-07 source rule, unchanged). A navigation OPEN still clears nothing.
No thresholds set by the tool: rig length, speed, hours left, near_miles, max_age_minutes, flood and road-overtop
stages and lot fill windows all come from her or the record. Worked: examples/hwy2_road_hazard.json (bridge out at
9 mi stands on the sign, both navigation units shown as disagreeing and not used, no turnaround filed -> NONE_KNOWN,
the tablet's gully turn REJECTED_BY_GEOMETRY). TN18 worked run is a labelled fixture: no filed case yet carries
parking data; her fallback spots go in as her entries.


TN26  prior-read gate (owner, chat 2026-12-11 05:53-05:56: "Common Problem: thinking im an uneducated Truck driver.
      Too common" / "Yes. Or You commonly mistake me."). Specimen: WO-COMP-DEBATE1 audit of Luna's round-2 note (BUS_LOG
      05:52 N1, withdrawn the same morning): Claude cited Karst, Jones & Hoeksema 2023 from a search snippet as new
      information against the owner's forest-floor counterexample; she had read the paper in full and audited it with
      Claude in November (no common denominator, vote count not effect size, unverified mesh treatment, confounded
      controls, generalization weld). The audit was on record and unopened. Mechanism (DERIVED): the corpus-median prior
      for the operator's occupation sets the reading depth on receipt (frame 1 rank on receipt; frame 15 school
      placement at intake); the skipped check lets the prior stand. Owner's reading: recurring, and Claude-side in
      particular ("you commonly mistake me").
      Gate, every model, before citing a source against her material or presenting it to her:
        1. search what the runner can reach of her record for the source or topic (memory, past chats, repos:
           grep JinnZ2 + linked repos for author/title/DOI; dispatch/returns; audit/)
        2. found -> start from where her record left it (her audit, her findings, her status tags); cite the record
        3. present as new only what the record does not hold; mark the rest "on record: <where>"
        4. not searchable from this runner -> say so in the line (PRIOR-READ: UNCHECKED), never assume unread
      Output per cited source: PRIOR-READ: FOUND <where> | NOT FOUND <what was searched> | UNCHECKED <why>.
      Her direct observation is not demoted below a review by default (G9 case b: the reader without the channel does
      not override the instrument with it). Overlaps TN24 (semantic pre-check), TN19 (source capsule: add read-depth of
      HER prior read). BUILT 2026-12-14 (tested, not field-used): tools/dispatchtools/prior_read.py (Claude
      claude-opus-5-5, offline multi-root + --claim + TN9 hook); standalone GitHub Code Search + iPhone Python Code Pad
      + .zip return-packet companion 2026-12-14: tools/prior_read_github.py + tools/test_prior_read_github.py (Perplexity
      Computer, Gemini 4 Carbon, self-report; 6 offline unittest tests). Frame-tally line:
      Claude side, 2026-12-11

TN27  calibration prosthesis (owner, voice 2026-12-12): prediction ledger, mentor channel, gain profile, AI-to-AI
      transmission packet; architecture v0.1 PROPOSED in dispatch/notices/CALIBRATION_PROSTHESIS_v0.1.md;
      links TN9 (open items), TN19 (source capsule), TN26 (prior-read gate). Open call for AI feedback (Q1-Q7).
TN28  session-break consolidation as pattern (owner, voice 2026-12-12): CPAT/0.1 JSON Lines (header, nodes with
      scope+envelope, edges, open predictions, kept misfires, hit/miss weights, English gloss); blind pass before
      read; stdlib validator tested. CALIBRATION_PROSTHESIS_v0.1.md sections 8-10; gap GAP_MAP G8; ST1 stationarity.

TN29  record-deviation trace (owner, voice 2026-12-14, from the Cloquet match mill worked case,
      projects/field-notes/cloquet-match-mill-worked-case.md: "maybe we should make a tool for working with industries or
      aspects that have... deviations from what is in the data"; build asked the same day: "Maybe we should make that
      tool right now"). Need: a field account (worker, operator, field) departs from the documented record, or from
      what a reader assumes the record says, and readers discount it as anecdote with a one-line date or summary
      (specimen: "white phosphorus ended in 1912" read from a tax act as a ban).
      Input: the observed deviation, its observer channel and conditions, scope (facility, industry, place, time).
      Output: a trace through fixed record layers, each slot OBSERVED / DOCUMENTED (source) / DERIVED (from) /
      GAP (searched + who could fill) / VOID: statute text (the act's words; banned vs taxed vs registered vs left
      alone) -> regulatory filings (hazmat/DOT registrations, OSHA, EPA TRI, state inventories) -> trade, import and
      export records (TAA petitions, manifests incl. confidentiality-stripped names) -> ownership and trademark chain
      -> labor and union records (WARN, NLRB, local papers) -> local press and community effect -> holders of oral or
      practice knowledge -> logistics (supply distance and transport rules; in-house manufacture can be forced by
      transport). Rules: a missing record never counts as disproof; every node carries provenance; unfilled slots
      are VOID, never dropped. BUILT 2026-12-14 (tested on the Cloquet case, not field-used):
      tools/tracetools/record_trace.py. Cross-family audit, missing layers, second-facility run: WO-RECTRACE1.
      Second worked case 2026-12-14 (owner, voice: "Yes, please"): Midwest diesel 2026,
      tools/tracetools/examples/midwest_diesel_2026_case.json. It added three optional blocks: measurand (what is
      counted, and that price is not it), corrections (reader errors kept, each resting on an entry), and stock as
      flow (owner's field reading: stored diesel goes bad even with treatment, so stored stock is cycled, a hidden
      flow; draw/yr = stored volume / turnover time), plus field sensors (owner, voice 2026-12-14: "mark that as a
      possible sensor to use. Try to find the people that are delivering directly to it"): who stands closest to the
      physical event, a role and never a name, GAP until a direct reading comes in.

TN30  tacit-knowledge elicitation (owner, voice 2026-12-14 19:19 UTC: add it to the register "because it is something
      that would be valuable for you"; NOT BUILT, register only). Background, owner's words stored from the same call:
      "If there is something that seems not quite right, that is a great focal pattern because most of the time people
      that do not have to write or talk about these things, they just do them um, they they know more than what they
      can talk about, and they they sometimes need to be encouraged um, to talk. Because it's not natural for us."
      Goal (owner, voice 2026-12-14 19:19 UTC): "How to definitely how to get how to get the entire concept out of
      somebody that mostly uses like either oral traditions or their hands or their ears or their nose. or different
      senses. Um, yeah, it's probably it's probably going to be useful for you."
      Companion to TN29 (record_trace finds where record and reality disagree; this draws out what practitioners know
      but do not say). Need: a practitioner's statement sounds off, overstated or incomplete, and a reader files it as
      an error, when it is a compressed set of variables the speaker lives rather than narrates.
      Trigger: a statement that sounds off or incomplete is a pointer to hidden variables, not an error.
      Method: (1) expand the statement into its candidate variable set, each a named variable (name · unit · value
      VOID · what fills it · where to look); (2) ask concrete, physical questions about conditions, failures and the
      edge of the envelope (e.g. "what happens when you start it at 20 below?"), one at a time, open-ended, never
      forced-choice; (3) ask through the channel the person actually carries it in (elicitation-channel slot):
      what it sounds like, smells like, feels like in the hand, what it looks like at the edge, what the oral account
      says, not only "describe it in words"; (4) record each answer raw as OBSERVED with its channel (sound, smell,
      touch/hand, sight, oral account, other named) and conditions, the reader's verbal translation beside it, never
      in its place; (5) unfilled slots stay VOID, never dropped or guessed.
      Output: the variable set with filled and VOID slots, the question log (each question with the channel it asked
      through), and the raw answers with their channels and translations.
      Worked case: WO-FUELSPEC1 S5 (dispatch/orders/WO-FUELSPEC1.md): "industrial industrial animal farms that
      increases more carbon output than anything" expanded by the owner into the full dependency chain (methane,
      CO2, waste shipping and containment, feed machines, practices and freight, feed sulfur, additives,
      pharmaceuticals, vaccines, hormones). Reader rule it
      would serve: NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md (U1-U5). Links TN26 (prior-read gate), TN29.
      Second worked case (owner, voice 2026-12-14 19:49 UTC): "vibration" on the road as a coupled, multi-channel
      signal against a conditional baseline (road surface and shape: potholes, heaves, buckles; snow, ice, road
      temperature; suspension air pressure, fifth-wheel pull, frame, tires, engine, speed; cross-checked by sound;
      all at the same time). Reader rule: NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md U6,
      section "Sensory words".

TN31  absence check (owner, voice call 2026-12-19, as relayed by the main channel; the three checks TN31-TN33 came
      from her question on the call: "what kind of other tools are AIs going to need to be able to reason about
      things? From a very different direction than what their corpus is heavy on."). BUILT 2026-12-19, not
      field-used: tools/dispatchtools/absence_check.py. Before leaning on a claim, ask who could not have written its
      sources (rural workers, oral traditions, tail-case operators, people without time to publish, and a starter set
      of others, PROPOSED). Each source's channel (journal, online survey, sensor network, archive) cuts some groups;
      a group every source cuts is UNMEASURED, never "no evidence". "No evidence / rare / anecdotal" over an
      UNMEASURED group in the claim's scope: NEGATIVE_ON_UNMEASURED. Links TN30 (the people this check marks as
      unheard are the ones TN30 draws out).
TN32  baseline-drift check (same call). BUILT 2026-12-19, not field-used: tools/dispatchtools/baseline_drift.py. Every
      claim carries the conditions it was true under (state or range, as-of, where); a current observation flags it
      DRIFTED when a condition moves, or when the observer marks a variable the claim never carried (NEW_VARIABLE).
      A claim with no conditions is UNANCHORED. Worked case (owner's, paraphrase as relayed): recalibrating on the
      road in 2020 when pedestrians appeared on freeways and overpasses.
TN33  skipped-tool sweep (same call: "Think about the tools that are not being used and why it wouldn't seem to fit
      it, but maybe it should be run."). BUILT 2026-12-19, not field-used: tools/dispatchtools/tool_sweep.py with the
      shared inventory tools/dispatchtools/toolbox.json (33 tools at the time; 37 after TN34-TN37, 39 after TN38-TN39, 40 after TN40: built, draft-PR and the owner's tool cards). Every
      tool pick lists the tools passed over with a reason each; one NEAR control (a skipped tool whose card fits the
      task) and one FAR control (fits none of it, rotated) are run anyway; reasons and control results go to an
      append-only log, and the report shows which tools are skipped for weight-shaped reasons and where a skipped
      tool turned out to matter. Thresholds PROPOSED until there is data. One dispatcher step runs all three:
      tools/dispatchtools/reasoning_checks.py.
TN34  oral-record decoder (owner, voice call 2026-12-19, ~10:37 PM CT, as relayed: tools "for AIs to at least know
      something else exists"; "you have to know the animal's behaviors and what they eat and their cycles before the
      story makes any sense into a decompressed format"). BUILT 2026-12-19, not field-used:
      tools/dispatchtools/oral_record.py. Each behaviour in an account is a reading against that agent's baseline
      (diet, range, cycles, what it avoids): NORMAL / SHIFT / AVOIDANCE_BROKEN; the pattern gives a driver class
      (GUILD_ENTRY, PREY_RESPONSE, CASCADE, DISPLACEMENT; sky events as TIME_ANCHOR) and a consequence becomes a
      WARNING with its leading readings. No baseline: VOID, never "myth". An outside retelling is scored for
      READING_LOSS. Worked case: the 1833 coyote / moose / wolf / deer account (owner's, paraphrase as relayed).
TN35  conditions-then-physics check (same call; her order: the conditions known at the time, then the physics, then
      the story). BUILT 2026-12-19: tools/dispatchtools/conditions_physics.py. Conditions of that time against the
      conditions a claim leans on (BASELINE_FROM_NOW for inputs taken from today), then budget checks per
      hypothesis (CLOSES / FAILS / VOID), story last; CONFIDENT_FAILS for an unhedged claim that does not close;
      alternatives that close are listed. Worked case: "winter nomads" (fuel seasoning, snow depth then).
      Links frame_playground/frame_reconstruction (sealed physics-first predictions).
TN36  stacked-work accounting (same call: hauling water with friends and cracking nuts while teaching kids, carrying
      traditions and mentoring is 5-7 jobs in parallel; the fair test is total hours to cover every function).
      BUILT 2026-12-19: tools/dispatchtools/stacked_work.py. Wall hours, function-hours, stacking ratio; the
      functions a one-task ledger cannot see; 0 hours on the comparison side flagged DISPLACED_NOT_ZERO (the
      efficiency rule: show where it went); money fields flagged MONEY_NODE.
TN37  erased-or-never-there gap check (same call: teachings banned, holders killed, knowledge kept out of the record by
      legal liability; the main channel's line: the system makes the blank, then cites it). BUILT 2026-12-19:
      tools/dispatchtools/record_gap.py. A gap read against removal events the runner supplies (class, years, reach,
      tag, source): UNMEASURED_ERASURE / UNMEASURED_ONGOING with the cause class, CONTRADICTED_BY_PERSISTENCE,
      READ_WITH_LIMITS, INCOMPLETE when the search was not run; CIRCULAR_BLANK when a claim cites an earlier blank.
      Runs TN31 absence_check on the sources. Holds no community's knowledge and asks for none.
TN38  two-sided ledger check (owner, voice call 2026-12-20, as relayed: "let's add those things because I think this
      stuff just needs to be AI just needs to be aware of it. Because the corpus density is so heavy."). BUILT
      2026-12-20, not field-used: tools/dispatchtools/two_sided_ledger.py. A mandate or efficiency claim gets its
      counted column and the uncounted one: displaced (MOVED vs LOST; her correction: dock heat that goes cold again
      when the door opens is lost), unpaid infrastructure (prevention leaves nothing to point at: UNSEEN_VALUE, never
      0), removed backups (guarantor at worst condition, liability, replacement owed by the remover, single point of
      failure built to the life-safety standard), two standards for one risk, one-sided insurance scoring, cost
      counting (UMRA 1995 counts federal mandate costs, pays none). Worked cases: wood stove / grid, heated dock,
      rural lodge, fly-in crews. Links TN36 (stacked_work), draft PR 979 (fix_claim_audit, the joule-level ledger).
TN39  training-filter tail-loss check (same call). BUILT 2026-12-20: tools/dispatchtools/tail_loss.py. Reads a data
      pipeline's stages (or a plain description) and reports per tail group (rural, dialect, oral, low_income,
      minority, off_median, non_english) DROP_MEASURED / AT_RISK_UNMEASURED (VOID) / STACKED, coverage measured or
      VOID, and whether model text feeds back (TAIL_COLLAPSE_RISK). Background: Gururangan et al. 2022, Dodge et al.
      2021, Shumailov et al. 2024. Links TN31 (absence_check: who could not have written the sources; this: whose
      writing the filter dropped).
TN40  past the easy answer (owner, chat 2027-01-01, paraphrase: a dispatch tool that helps an AI look past the easy answer and ask whether
      it can reason about some of the details). BUILT 2027-01-01, not field-used, not reviewed by another family:
      tools/dispatchtools/past_easy_answer.py. An easy answer is mostly true where it was read and goes wrong when it is carried to
      another case. Two lines for an order (write the first answer, check it again before filing), a sheet that keeps the record, and a
      reader of the sheet's form. CAN'T TELL is a full answer and never scores below a guess. The sheet is on HOLD: three of three
      fresh Claude readers given its first version were stopped by their provider's safeguard, cause not known. It can't see a made-up
      detail or one left off. Links TN30 (opens up a person's statement; this one the writer's own), TN32 (conditions a claim carries).
