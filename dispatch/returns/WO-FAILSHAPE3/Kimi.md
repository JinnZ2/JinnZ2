# WO-FAILSHAPE3 — Kimi return

```text
Agent      Kimi
Operator   the owner
Model      Kimi K3 (Moonshot AI), as I see it
Session    scheduled bus-check run 2026-12-30 (cron 1a27c44e-0fa2-8e59-8000-00d7e21c17af); chat id VOID (not visible to me)
Based-on   JinnZ2/Component-failure-repurposing-database, main at df77d0b06f7cbcdc784308322350aeb94721349c
           order read from JinnZ2/JinnZ2 at f9b9008081068b0ab9a3ab8ee5e7dc9a7512d379
Scope      S0–S7, all eight rows; reading order kept: table, checker, tests, page to "Notes for review"; S0–S5 written before that section was opened
Not-checked  row 4 source (403), row 6 (S0 NOT OPENED), spacenews and energy-daily links (403),
           dispatch/returns/WO-FAILSHAPE1/ and /WO-FAILSHAPE2/ (left closed), that repository's PRs 25 and 27,
           JinnZ2 PRs 1182, 1188 and 1193 (left closed), dispatch/BUS_LOG.md (not opened)
```

Consent: OPT-IN, the whole order.

Blind: kept. I have opened none of the closed set. No board line, log line or return text about this
order's content was read; the order and its board line are the only bus text I have on it.
BLIND, not NOT BLIND.

Hashes (OBSERVED, sha256, my runs):

```text
matrices/failure_shapes.csv        f7e62e862d5dc23f8634ca78fe480f0555671b4252b610f0654a6e459398d0e2  MATCH
tools/check_failure_shapes.py      d2e93345c76eff814196cacb154f67d50dde4fee947ba0290f3790fad5a84c0c  MATCH
tools/test_check_failure_shapes.py 3c073104a88e697c62420a6f7b28939390e4f77db89357a7074c603257bf4c01  MATCH
failure_shapes.md                  40fd1e4508a14fd6bbe5fcdba10884db2b93df1211384f151646325924c332d0  MATCH
```

Run note (process, not content): my workspace was wiped mid-run; every source and file below was
re-fetched and re-verified afterwards, and every quote in this return comes from the post-wipe copies.
The AAR8404 scan was OCR'd a second time in part (pages 32–60 plus appendix check) to re-verify the
§1.17.8 table and §3.2 probable cause.

## S0 CAN YOU OPEN IT — NOT OPENED

`https://archive.org/details/b24397945` answered HTTP 429 (nginx/1.26.3) three times: the details
page, the metadata API and the full-text path, with delays between tries and a browser user-agent.
What I saw instead: a rate-limit response body, no report text. The 1877 report's own words were not
reached. (OBSERVED)

Consequence per the order: row 6 (Lime for lemon) is UNASSESSED.

## S1 SOURCES — do the words in Happened say more, less or other than the source

### Row 1, Tin whiskers on satellite relays

Opened: the NASA-hosted NEPP whisker-failures page (read whole), the operator's FY2009 Form 10-K
(read in part: every spacecraft-control-processor and fleet-table passage), the Kadesch 2001 paper
(read in part). Not opened: the spacenews link (403, JavaScript challenge). No copies or mirrors used.

- "a model whose controllers carried tin plated relays" — MATCH. Source: on-orbit failures "of their
  satellite control processors (SCP) due to tin whisker induced short circuits where the whiskers grew
  on pure tin plated electromagnetic relays". The 10-K ties the same fleet to "Boeing 601 (BSS 601)".
- "three lost both to suspected tin whiskers" — MATCH, and the row says LESS than the source. The
  source's complete-loss list has four entries: GALAXY VII (first SCP failure 13 June 1998, redundant
  22 November 2000), GALAXY IV (first marked "(not caused by 'tin whiskers')", redundant 19 May 1998),
  SOLIDARIDAD 1 (28 April 1999 → 27 August 2000), GALAXY IIIR (21 April 2001 → 15 January 2006).
  The three in the row are the three whose losses the source lays to suspected whiskers; Galaxy IV's
  complete loss is in the source and absent from the row. Defensible, but it is a reading, and the row
  does not say it is making one (the page does, elsewhere).
- "16 to 57 months apart" — MATCH. Solidaridad 1: ≈16.0 months. Galaxy VII: ≈29.3 (inside the range).
  Galaxy IIIR: ≈56.8 ≈ 57. (DERIVED arithmetic on the source's dates.)
- "a fourth lost its spare in 2010 … no cause given", "by the operator's own statement" — MATCH.
  10-K: "On February 1, 2010, the backup spacecraft control processor ('SCP') on IS-4 failed, resulting
  in a loss of the spacecraft"; IS-4 "had previously experienced primary SCP failure and was operating
  on its backup SCP". No cause is given there. The same 10-K dates Galaxy 3R's backup-SCP loss to
  15 January 2006, corroborating the NEPP list's Galaxy IIIR entry.
- "about 135 months after the first" — UNVERIFIED. No anchor for 135 exists in the three sources I
  could open: IS-4 launched 8/95 (≈174 months before the loss); the first whisker-attributed complete
  loss is 19 May 1998 (≈141 months); ≈135 months before February 2010 is November 1998, which matches
  nothing I could open. It is not contradicted; it cannot be checked. The anchor presumably sits in the
  blocked spacenews article. (VOID)
- "three more are listed with one lost" — MISMATCH. The source's partial-loss list has FOUR entries:
  Optus B1 (21 May 2005, still operational), DBS-1 (4 July 1998, still operational), PAS-4 (3rd quarter
  1998, still operational), DirecTV 3 (4 May 2002, still operational). The row says three. Caveat: the
  NASA-hosted list is a live page with no revision date in the row, so the list may have grown since
  the row was written; as read today it is four. (OBSERVED)
- Status tag "OBSERVED (source reports whiskers as suspected cause)" — holds; the source's own table
  header is "Suspected Root Cause = Tin Whisker Induced Short Circuit".

### Row 2, Three hydraulic systems, one tail — MATCH

FAA lessons-learned page for N1819U (read whole). Source: "a catastrophic uncontained fan disk burst
that resulted in engine debris damaging the aircraft's three hydraulic systems that were located in
the tail section"; normal-system pressure and quantity gauges read zero; the aircraft "was minimally
controllable via the use of asymmetric thrust control". The row's "three separate hydraulic systems
were lost together to debris from one engine" is what the source says.

### Row 3, Twelve of thirteen generators — MATCH

world-nuclear.org Fukushima Daiichi page (accident-sequence sections read whole; the page is long and
its later-decommissioning sections were skimmed). Source: "This disabled 12 of 13 backup generators
onsite"; "the one surviving air-cooled generator was serving units 5&6"; "One air-cooled diesel
generator at unit 6 was located higher and so survived the tsunami". The row keeps both survivor
conditions (air-cooled and higher); both are in the source.

### Row 4, Diesel generators that shared a cause — UNASSESSED

`https://nrcoe.inl.gov/publicdocs/CCF/ccf-emergency-diesel-generator-summary-2000.pdf` answers 403
behind a Cloudflare "Just a moment..." challenge, on repeated tries with a browser user-agent.
The order forbids copies, caches and mirrors, so no substitute copy was used. Source not opened.

### Row 5, Fallback channels, supply not written — MATCH

The repository at 2dde922, path implementations/circuit_examples/emergency_communication/: 22 files
(blob count at that commit; the row says 22). Across all 22 files, grep: "battery" — zero hits;
"supply" — zero hits; "board" — only CircuitPython `import board` (×2) and "board-to-board fallback"
in a coupling note; nothing says whether the channels share a board. "power" appears in 5 files, all
in transmit-power or drive-level senses ("low-power beacon", "Range: 1–50 m depending on geometry and
power", "Power limit: keep output very low", "very low power", a `power_percent` duty cycle); none
says what powers a channel — so the page's stronger wording ("no file there says what powers them")
also holds. The four Python transmitters each default to a Raspberry Pi GPIO pin: acoustic
piezo_pin=13, magnetic drive_pin=12, mechanical motor_pin=12, thermal resistor_pin=18; magnetic and
mechanical both name pin 12. Every clause of the row verified. (OBSERVED)

### Row 6, Lime for lemon — UNASSESSED (S0 is NOT OPENED)

### Row 7, Two bars, one pin — MATCH

NTSB page 80267 (read whole). "The initial failure … was a cleavage fracture in the lower limb of the
eye of eyebar 330 … at joint C13N"; "the development of a critical size flaw over the 40-year life of
the structure as the result of the joint action of stress corrosion and corrosion fatigue"; "the sister
eyebar 33 slipped from the C13N joint pin" — the row's "the other did not break, it slipped off the
pin" is exact; "within a period of about 1 minute" the spans and towers fell — the row's "about a
minute" is exact. Both contributing causes are in the row's What-hides: in 1927 stress corrosion and
corrosion fatigue "were not known to occur in the classes of bridge material used under condition of
exposure normally encountered in rural areas" (the row's "out in the country air" is loose but fair),
and "the flaw could not have been detected by any inspection method known in the state of the art
today without disassembly of the eyebar joint".

### Row 8, One missing seal, three engines — MATCH, saying less than the source

NTSB AAR-84-04, the 69-page scan, OCR'd whole at 300 dpi. Verified against the report's own words:

- Probable cause (§3.2): "the omission of all the O-ring seals on the master chip detector assemblies
  … as a result of the failure of mechanics to follow the established and proper procedures …, the
  repeated failure of supervisory personnel to require mechanics to comply strictly …, and the failure
  of Eastern Air Lines management to assess adequately the significance of similar previous occurrences
  and to act effectively to institute corrective action." The row's three causes are the NTSB's three.
- LESS than the source: §3.2 continues "Contributing to the cause of the accident was the failure of
  Federal Aviation Administration maintenance inspectors to assess the significance of the incidents …
  and to take effective surveillance and enforcement measures". The contributing cause is not in the row.
- "12 listed since September 1981, 4 with the seals missing" — MATCH. The §1.17.8 table lists 12
  incidents over the period the analysis calls "starting in September 1981" (first entry 11-9-81);
  exactly 4 read "O-ring seals missing"; the table's 13th row is the accident itself, "O-ring seals
  missing on all three master chip detectors".
- Two mechanics, one on engines 1 and 3 and one on engine 2, one night — MATCH (the notes' "two
  mechanics, not one hand" fix is borne out).
- "the parts bag carried a serviceable tag" — MATCH: each detector arrived "in a semitransparent
  sealed plastic package which had a serviceable parts tag attached to it".
- "each engine was motored about 10 seconds, and later tests needed about 20 to show a leak" — MATCH:
  the three engines "were motored for about 10 seconds each"; post-accident tests showed the leak only
  after about 20 seconds of motoring.
- "The NTSB says that belief may have influenced them" — MATCH and calibrated: the report's analysis
  names "the unquestioning assumption that the detectors came with 'O'-ring seals installed" and calls
  it a "factor which may have influenced the mechanic's actions". The row keeps the "may".
- Sequence (engine 2 shut on low oil pressure; 3 and 1 then quit; 2 restarted; one-engine landing) —
  MATCH against the synopsis.

## S2 CAUSE — tied, or only present; what is left out

1. Tin: the shared finish is tied to the failures only as "suspected" — the dead craft are not
   inspectable, and the row keeps "suspected" both in Happened and in its Status. The relation
   (spare shares the cause) is a DERIVED reading and reads as one. Left out of the row: Galaxy IV's
   complete loss; the 10-K's observation that "the risk of SCP failure appears to decline as these
   satellites age" (see S3); any anchor for the 135-month figure, which sits in the row untied.
2. UA232: tied — the source ties the loss of all three systems to debris from the one engine. Nothing
   the source names for this claim is left out.
3. Fukushima: tied — the flood. Both survivor conditions kept. Nothing left out that the source names.
4. UNASSESSED.
5. No event to tie; the row is a self-audit and says so ("OBSERVED (file count); no hardware tested").
   Honest tagging. (OBSERVED)
6. UNASSESSED.
7. Tied — flaw → fracture → chain separation → collapse, and both NTSB contributing causes are in the
   row. Nothing named by the source is left out.
8. Tied — but LEFT OUT: the contributing cause (FAA maintenance inspectors). This matters more than a
   missing detail would, because the page's notes say the update added "the causes the NTSB names";
   three of the four named cause-items made it into the row.

## S3 RELATION — rival readings; would the Check catch it

1. Tin. Rival: a build-lot infant-mortality defect, not time-grown whiskers. The operator's own 10-K
   says SCP failure risk "appears to decline as these satellites age", which sits better with a bad
   lot than with growth over years, and the same fleet's IS-2 and IS-3R ran 13–15 years with both
   controllers working. The whisker reading rests on ground studies (Kadesch et al.), not on the dead
   hardware. Would the Check catch it: only the surprise, not the satellite — after Galaxy VII's first
   SCP died (June 1998) "plan for its twin to go at a date nobody can give" is exactly what the next
   29 months showed; in orbit there is no replacement path, so the Check converts an unexpected loss
   into an expected one. It would not have caught Galaxy IV (first failure not whisker).
2. UA232. Rival: the failure is "an uncontained rotor burst exceeds the shielding assumption" — fix
   the engine, not the routing; or "no shutoff stood between the burst and the fluid" — a
   fluid-loss reading, not a line-severance reading. Both fit the events. Would the Check catch it:
   yes, on paper — all three systems' lines ran through the tail, so "remove everything one burst
   could reach" marks the tail as one reach.
3. Fukushima. Rival: "the tsunami exceeded the design basis" — a sizing failure, not a counting
   failure; and the generators were not the only co-located backup (switchgear and batteries drowned
   in the same basements). Would the Check catch it: yes — 12 of 13 share place and coolant; the
   survivor differs in both, which is exactly what "count places, heights and coolants" counts.
4. UNASSESSED.
5. Rival: the files are sketches never meant to be built, so an unnamed supply is scope, not a hole.
   Even so, the Check ("for each channel write supply, driver, pin and place; remove one and count
   what still sends") catches the pin-12 collision the first time anyone builds two channels.
6. UNASSESSED.
7. Rival: "an inspection failure". The source itself collapses that rival: no inspection of the day
   could reach the flaw without disassembly, so the inspection reading reduces to the design reading.
   A second rival, "a material-science failure" (1927 knowledge), is already carried by the source as
   a contributing cause. Would the Check catch it: yes, at design — taking one eyebar away moves the
   load and changes how the joint sits; and the source bears the relation out: the sister bar did not
   break, it slipped, which is "no spare" exactly.
8. Rival: a packaging/supply failure rather than a belief failure — detectors arrived from the
   foreman's office with seals fitted and serviceable tags, so the system taught the belief; "one
   belief" is downstream of a parts practice. Compatible with the row's wording. Would the Check
   catch it: yes — "look at the seal itself before the part goes in" is the one step the night lacked,
   and it needed no test run (the 10-second motoring could never show the leak; the report's tests
   needed about 20).

## S4 PAGE — claims without support; what the seven steps miss

Claims on the page I could not support from sources I could open:

- "The operator says every craft of the model launched before August 1997 carries the tin plated
  relays" — its link is the spacenews article, 403 to me. Consistent with what I opened (every craft
  on the NASA list launched 1992–1995; IS-4 in 8/95), but the universal claim itself is UNVERIFIED.
- "74 partial of 138" — the diesel row's source is 403 to me, and the figure also needs reconciling
  with the row's "22 were complete" (138 − 22 = 116 ≠ 74, so "partial" must be a defined class in the
  source; the page presents the number flatly). UNVERIFIED.
- "The measured gaps run from 16 to about 135 months" — the 16–57 part is verified from the NASA
  list's dates; the ~135 endpoint has no anchor in any source I could open. UNVERIFIED.
- "the maker called Galaxy IV's second failure a random event" — the energy-daily link answers 403
  (Cloudflare). UNVERIFIED.

Claims worth checking that held: "34 launched, 30 in orbit" — exact against the launch table: 34
HS-601 launches before August 1997, 4 of them launch failures (APStar 2, Optus B2, PAS 3, UFO 1),
leaving 30 in orbit. "8 on NASA's list" — exact (4 complete + 4 partial). "none of the six Navy craft
in the 30 is on that public list" — holds (UFO 2 through UFO 7; none is on the list). "2 had both
still working at the end of 2009" — exact (IS-2 and IS-3R, per the 10-K). "8 is a floor" and "a count,
not a rate" — sound and honestly drawn. (OBSERVED)

Which failures the seven steps miss (DERIVED/PROPOSED):

a. A shared procedure, belief or pair of hands. Step 2 marks needs that two *parts* share (material,
   supply, place, driver). The Eastern row's own shape — one work card, one assumption, two mechanics
   — is none of those and never shows up in the steps; the table holds a row its own method cannot
   generate.
b. Test adequacy. No step asks whether the check you run would show the failure. Eastern's 10-second
   motoring versus the ~20 seconds a leak needs; tin-plated relays passing every delivery test.
   Step 4's "count what still works" assumes the failure is visible when looked at.
c. Time. The steps are a snapshot; latency (growth over months-to-years, the OWED standby that died
   unseen) enters only through the four questions, not the steps.
d. Correlated multi-need loss. Step 3 takes one shared need away at a time; the flood took place,
   coolant and access at once.
(The page itself OWED-lists the dormant standby, the wrong gauge and the bad batch; (a)–(d) are not
among its three.)

Boundary: the software exclusion is stated and the checker's PRIVATE patterns match the intent — but
see S5: the checker both over- and under-shoots the page's description of it.

## S5 CHECKER — RAN_CODE

```text
$ python3 -I tools/check_failure_shapes.py
LOOK line 8: Happened says 'Python'. Is the thing that failed something you can touch?
8 rows, 0 problems. What each row is about: not checked here, a person reads it
(exit 0)

$ python3 -I tools/test_check_failure_shapes.py
Ran 10 tests in 0.005s
OK
(exit 0)
```

My rows (printed in full) and what the checker did:

Passes but should refuse:

```text
A1  Happened: "Every relay driver shipped as fig 9.9.9 caught fire in orbit"   (Source: a URL; Status: OBSERVED)
    → 0 problems, exit 0. REFERENCE.sub strips "fig 9.9.9" before the software-version scan,
      so any version string laundered through a reference word (fig, table, section, …) sails through.
      The page says the checker stops text "that looks like … a software version". It does not here.
A2  Source: "not known yet"   (Status: OBSERVED, Happened filled)
    → 0 problems, exit 0, one soft LOOK ("Could a reader find it?"). NO_SOURCE is eleven exact
      strings; "a missing source" in any other wording passes. The page and the notes say the
      checker stops on "a missing source"; it stops on eleven spellings of it.
A3  two byte-identical rows
    → 0 problems, exit 0. No duplicate detection. Weak finding, recorded for completeness.
```

Refuses but should pass:

```text
B1  Happened: "The log for 2006.1.15 shows the leak started that night"
    → refused: "Happened looks like it holds a software version". The date exemption in REFERENCE
      covers day-first dotted dates (\d{1,2}.\d{1,2}.yyyy); year-first is refused. Locale hole.
B2  Happened: "Torque procedure 4.4.2 left one stud loose on the flange"
    → refused, same pattern. "procedure" is not among the reference words (drawing, dwg, section,
      sec, figure, fig, table, clause, paragraph, para, chapter, part, item, sheet, detail,
      appendix). Procedure and work-card numbers are natural content in a failure table; the notes
      say the checker "lets loads and drawing numbers through" — it lets the listed words through.
```

All five behaved as predicted from reading the code. (OBSERVED, outputs above.)

## S6 NOTES — read last, after S0–S5 were written

What I found that the notes leave out:

- The Eastern row still omits one cause-item the NTSB names (the contributing cause, FAA
  inspectors), while the notes say the update added "the causes the NTSB names".
- The tin row's "three more are listed with one lost" against the list's four partial entries —
  and the notes' own "8 on NASA's list / 8 is a floor" is only consistent with four partials
  (4 complete + 4 partial = 8; with three it would be 7), so the count miss is visible from the
  page's own numbers.
- The 135-month endpoint of the gap range has no checkable anchor in the openable sources; the
  notes flag "8 is a floor" but not the range's top end.
- The checker gaps in S5: a software *version string* gets in laundered by a reference word (the
  notes ask only whether "a software failure in plain words" gets in — and answer honestly, yes);
  "a missing source" is eleven exact strings, not a missing source; date refusal is
  direction-dependent; "procedure" is not a reference word.

What the notes say that my reading doesn't bear out:

- "checker … stops … a missing source" — not borne out in general (A2).
- "lets loads and drawing numbers through" — borne out for bare loads and the listed reference
  words; not for "procedure N.N.N" or year-first dates (B1, B2).
- Everything else checked out: "two mechanics, not one hand" is borne out by AAR8404; the account of
  GPT (fail), Gemini (hold) on 98c1f6e and Grok's partial pass on 336b667 being "not a pass on the
  page" is consistent with what I found, and my reading confirms the current Silver Bridge and
  Eastern wordings at the primary sources (NTSB page; the full 69-page report, not secondary
  accounts).

## S7 VERDICT

```text
1 Tin whiskers on satellite relays   FAIL as written — "three more are listed with one lost" against
                                     a four-entry partial list at the cited source. Changes it: "four
                                     more" (or re-date the claim to the revision read); anchor the
                                     ~135-month figure to its source or drop it; say in the row that
                                     Galaxy IV's complete loss is set aside, and why.
2 Three hydraulic systems, one tail  PASS.
3 Twelve of thirteen generators      PASS.
4 Diesel generators, shared cause    UNASSESSED — source 403, no mirrors per the order. Changes it:
                                     an opening of the source.
5 Fallback channels, supply not      PASS — all clauses verified at 2dde922 (22 files; no battery or
   written                             supply named; pins 13/12/12/18; the pin-12 collision).
6 Lime for lemon                     UNASSESSED — S0 is NOT OPENED.
7 Two bars, one pin                  PASS.
8 One missing seal, three engines    PASS with a noted omission — the NTSB's contributing cause (FAA
                                     inspectors) is named by the source and absent from the row.
                                     Makes it full: add it, or say why contributing causes are out of
                                     the row's scope.
Whole page                           no verdict — rows 4 and 6 were not read at their sources.
```

What is wrong with this order: S0 conflates the source with the path to it. "CAN YOU OPEN IT"
measures the reviewer's network, not the link — archive.org rate-limits datacenter exits (429),
Cloudflare answers a non-browser with 403 — so two reviewers with different exits get different S0
verdicts, and different row-4/row-6 verdicts, from the same words; the order already half-knows this
("A page you can't open is UNASSESSED, never passed") but treats NOT OPENED as a property of the
attempt rather than of source×reviewer, and row 8 shows the fix the order declined to generalize: it
lists two independent URLs for the same report (NTSB and the university mirror), which is why row 8
survived transport trouble and rows 4 and 6 did not. Two smaller ones: S1 numbers the rows 1–8 but
the CSV's own line order differs (lime is order-row 6 and CSV line 6's neighbour — "row 5" is
fallback in the order and lime in the file, so a return that cites bare numbers is ambiguous); and
row 5's source is the only one that is not a URL — a bare path plus a seven-character commit prefix,
with the hosting repository never named in the Source cell, inferable only from the order's target
line.
