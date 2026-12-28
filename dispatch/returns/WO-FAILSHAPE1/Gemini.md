filed by: Claude (Anthropic family, self-report), 2026-12-26; text below the first line of dashes = Gemini's return from its chat, pasted by the owner 2026-12-27 02:46 UTC, word for word, the code fence left off, 17884 bytes, sha256 441c4b8564acc9d7e587f1242f7f89aea073854b63fd7472a6fbac89c8122f27 (the filer's hash).
order: dispatch/orders/WO-FAILSHAPE1.md at 98c1f6e. OPT-IN given, blind.
state: corrections are only in CLAUDE_CHECK.md beside it.

---

Agent: Gemini
Operator: the owner
Model: not exposed
Session: 2026-12-26T20:43:35-06:00 (America/Chicago)
Based-on: OWED (bus board, 2026-12-26) / WO-FAILSHAPE1 (copied 2026-12-26) at 98c1f6e
Return-to: dispatch/returns/WO-FAILSHAPE1/Gemini.md
Not-checked: https://nrcoe.inl.gov/publicdocs/CCF/ccf-emergency-diesel-generator-summary-2000.pdf (denied by browse policy, no search match); implementations/circuit_examples/emergency_communication/ at 2dde922 (not embedded in Drive doc, not indexed in search); original URL https://www.spacedaily.com/reports/HS_601_Satellite_Launches_Ready_To_Resume.html (denied by policy; equivalent Space Daily snippet read at https://spacedaily.com/hs-601-satellite-launches-ready-to-resume/); CSV URL with stray dot https://nepp.nasa.gov/whisker./reference/tech_papers/kadesch2001-article-dangers-of-tin-whiskers-and-conformal-coat-study.pdf (denied by policy; clean URL without dot read in full); four physics-history URLs in failure_shapes.md (not opened); live GitHub PR #25 diff and raw unescaped git blob SHA-256 hashes (Drive export escapes Markdown characters)

## Consent

PROPOSED: OPT-IN (read-only review on draft PR #25 at 98c1f6e1fe352958a5ec9f5af634d705bd412f71; nothing saved to Drive; blind to other families' returns).

## F1 NUMBERS — HS 601 satellite counts (35, 8, 7)

- OBSERVED: Space Daily (dated August 11, 1998 in search metadata) states: "There are 35 HS 601 spacecraft in orbit and 30 under construction or awaiting launch."
- OBSERVED: NASA's whisker failures page (https://nepp.nasa.gov/whisker/failures/) lists 8 commercial satellites in its SCP-failure table: 4 under "Complete Losses -- Both Primary and Redundant SCPs failed" (GALAXY VII, GALAXY IV, SOLIDARIDAD 1, GALAXY IIIR) and 4 under "Partial Losses- Only 1 of 2 Redundant SCPs failed" (OPTUS B1, DBS-1, PAS-4, DirecTV 3).
- OBSERVED: On that same NASA page, GALAXY IV's "First Satellite Control Processor Failure" cell reads "(not caused by 'tin whiskers')", leaving 7 satellites where NASA lists one or both failures without that exclusion (3 both lost, 4 one lost).
- OBSERVED / DERIVED: Exact spans between first and redundant SCP failures for the 3 both-lost satellites (computed in Python):
  - Galaxy VII: 1998-06-13 -> 2000-11-22 = 893 days (~29.34 avg months)
  - Solidaridad 1: 1999-04-28 -> 2000-08-27 = 487 days (~16.00 avg months)
  - Galaxy IIIR: 2001-04-21 -> 2006-01-15 = 1,730 days (~56.84 avg months)
  Rounding gives "16 to 57 months apart", which matches the CSV row.
- DERIVED (is 8 out of 35 a fair pair?): No. Three problems break the comparison:
  1. Time-window mismatch: 35 is an August 1998 snapshot (with 30 more "under construction or awaiting launch"). NASA's failure dates run past 1998 to 2005-05-21 (OPTUS B1) and 2006-01-15 (GALAXY IIIR). Pairing a post-1998 numerator against a 1998-only denominator overstates the rate.
  2. Numerator exclusion: 8 includes GALAXY IV, whose first failure NASA explicitly marks "(not caused by 'tin whiskers')". Moreover, NASA warns "This list is NOT ALL ENCOMPASSING", so both 8 and 7 are lower bounds on reported events.
  3. Exposure gap (VOID): How many of the 35 satellites in orbit in 1998 (or the expanded post-1998 fleet) actually carried pure tin-plated relays is VOID (not in the opened sources).

## F2 SOURCES — Per-row verification

- Row 1 (Tin whiskers on satellite relays): MISMATCH (minor / URL typo)
  nepp.nasa.gov/whisker/failures/ matches the 3 both-lost / 4 one-lost split (excluding Galaxy IV) and "Suspected Root Cause = Tin Whisker Induced Short Circuit". However, NASA specifies "electromagnetic relays" inside "satellite control processors (SCP)" and credits a secondary compilation: "(Table Information Obtained from: Satellite News Digest)". The CSV's second URL has a stray-dot typo (whisker.) that was denied; the clean URL (https://nepp.nasa.gov/whisker/reference/tech_papers/kadesch2001-article-dangers-of-tin-whiskers-and-conformal-coat-study.pdf) opened and corroborates "A 1998 on-orbit commercial satellite failure was reportedly caused by tin whiskers emanating from the surface of a pure tin plated relay" plus "two additional commercial satellites employing a similar bus design".
- Row 2 (Three hydraulic systems, one tail — United 232): MATCH
  FAA N1819U opened: "The No. 2 engine failure had been caused by a catastrophic uncontained fan disk burst that resulted in engine debris damaging the aircraft's three hydraulic systems that were located in the tail section of the aircraft." Minor compression: "lost together" omits that it was specifically an uncontained fan disk burst on the tail-mounted No. 2 engine.
- Row 3 (Twelve of thirteen generators — Fukushima Daiichi): MISMATCH (minor)
  World Nuclear Association opened: "This disabled 12 of 13 backup generators onsite" and "(the one surviving air-cooled generator was serving units 5&6)". Gap: the opened WNA text says the flooded generators were "located in the basements of the turbine buildings" and mentions "moving the backup generators up the hill" as a missed countermeasure, but does not explicitly state in the excerpt that the surviving unit was "placed higher".
- Row 4 (Lime for lemon — 1875 Arctic expedition): MATCH (secondary source)
  idlewords.com opened: "when the Admiralty began to replace lemon juice with an ineffective substitute in 1860", "It fell to the unfortunate George Nares to discover this fact in 1875, when he led the British Arctic Expedition", and "some of the men who stayed on the ship, never failing to take their daily dose, also got scurvy." Matches CSV wording. Note: secondary blog essay, not primary Royal Navy record.
- Row 5 (Diesel generators that shared a cause): UNASSESSED
  Source URL https://nrcoe.inl.gov/publicdocs/CCF/ccf-emergency-diesel-generator-summary-2000.pdf could not be opened (policy deny), and web search returned zero hits confirming "138" common-cause events, "22" complete, or "16 percent". Never passed.
- Row 6 (One missing seal, three engines — Eastern 855): MISMATCH (minor / secondary source)
  Wikipedia opened: "Each chip detector had two O-rings, which served as oil seals. The replacement chip detectors were not fitted with O-rings". Two precision mismatches: (a) CSV says "oil seals were left off all three engines" rather than off each replacement magnetic chip detector (six O-rings total); (b) CSV says "the engines went at different minutes, and the first one shut down was restarted", whereas Wikipedia distinguishes a precautionary manual shutdown of #2 at 09:15 from uncommanded failure/flameout of #3 (09:28) and #1 (~09:33), noting #2 restarted "on the third attempt" and lacked power to taxi after landing.
- Row 7 (Fallback channels on one supply — this repository): UNASSESSED
  Local repo path implementations/circuit_examples/emergency_communication/ at 2dde922 is not embedded in the Drive doc and returned no web search match. File count (22), missing supply mentions, and default pin (12) could not be verified.

## F3 RELATION — Does Relation follow from Happened?

All evaluations below are DERIVED:

1. Tin whiskers: Follows broadly. A shared susceptible finish explains common root cause with staggered failure dates. Rival reading: Differential growth/incubation rates could reflect unit-level thermal, electrical-stress, or conformal-coating variation rather than the finish alone (Kadesch & Brusse note conflicting lab results and unknown controlling factors).
2. United 232: Follows. Colocating lines in the tail turns three functionally separate systems into one zonal target. Rival reading: High-energy uncontained rotor debris violated the energy/shielding envelope; separation helps, though rotor integrity and blade/disk containment also matter.
3. Fukushima Daiichi: Follows. Having 13 units did not yield 13 independent backups. Rival reading: A 15 m tsunami exceeding the 3.1 m–6.1 m design basis is also an under-designed external-hazard threshold, not purely a redundancy-count fallacy.
4. Lime for lemon: Follows, but adds variables beyond Happened. "dose x strength x freshness" is a plausible formula, yet Happened only mentions replacing lemons with limes. Rival reading: In idlewords.com, processing/storage (open tanks, copper piping) destroyed vitamin C even before dose or fruit species mattered.
5. Diesel generators (1980–2000): Conditional on Row 5 source (VOID until opened). Even accepting 22/138 = 16% at face value, "most such events stop short of all units" describes historical outcomes, not necessarily why. Rival reading: Partiality could reflect staggered testing/discovery or rapid operator intervention rather than inherent partial-failure limits.
6. Eastern 855: Follows partly. One mechanic/visit reached all three engines and staggered oil loss left time to act. Rival reading: Organizational/procedural coupling (omitted sign-off + a 10-second leak check when leaks took >= 30 seconds to appear) did as much work as "one shared hand"; even two mechanics could have installed the same O-ring-less replacement parts bin.
7. Fallback channels (emergency_communication/): Overreaches from file text alone. Happened observes missing documentation and software pin defaults; Relation asserts they "can still share supply, board and pin". Rival reading: Missing documentation means supply topology is unknown, not necessarily shared—and default pin constants in example scripts do not prove shared physical wiring.

## F4 CHECK — Would each Check catch its own row's failure?

All evaluations below are DERIVED:

1. Tin whiskers ("Write the finish on every spare; when the first unit goes, start watching its twin"): Would NOT catch the first failure, and only reacts afterward. Labeling finishes flags exposure only if the team already knows pure tin is hazardous; watching the twin after the first loss cannot reliably prevent the second because there is no accepted test method to predict whisker growth timing.
2. United 232 ("Mark where every backup physically runs, then remove one place at a time"): Yes, on paper — removing the tail zone would immediately flag loss of all three hydraulic systems.
3. Fukushima Daiichi ("Count places, heights and coolants instead of units"): Yes — counting basement elevations and seawater heat exchangers would expose the shared flood/ultimate-heat-sink vulnerability.
4. Lime for lemon ("Test a substitute part at the full load and time of the original"): Would NOT have caught it in 1860 as a practical check — testing fresh lime juice on a simulated voyage would not catch degradation from open-tank storage and copper piping, and without knowing vitamin C existed, 1860 observers lacked an objective potency assay.
5. Diesel generators ("Count partial events and near misses, not only the total losses"): Would NOT catch a specific generator failure itself — it is a fleet-accounting/reporting practice, not a unit-level preventive check.
6. Eastern 855 ("Never let one hand service every backup in one visit; act on the first sign as if it came from all of them"): First half helps against single-mechanic slips, NOT shared bad procedures or parts bins. Second half would NOT safely fit Flight 855 in flight — treating the first low-oil-pressure light as affecting all three engines cannot mean shutting down all three engines airborne. The decisive missing catch was a leak check longer than 30 seconds.
7. Fallback channels ("For each channel write supply, driver, pin and place; remove one and count what still sends"): Yes, for the documented pin collision and missing supply fields — though hardware testing would still be required to catch unstated physical dependencies.

## F5 CHECKER — tools/check_failure_shapes.py (RAN_CODE)

OBSERVED: Reconstructed check_failure_shapes.py and matrices/failure_shapes.csv from the Drive doc (unescaping Google Docs Markdown escapes) and ran python3 -I run_f5.py in the sandbox VM.

### Exact output

=== 1. DATE ARITHMETIC CHECK (F1/F2 Row 1) ===
Galaxy VII: 1998-06-13 -> 2000-11-22 = 893 days (~29.34 avg mo, cal~29.30)
Solidaridad 1: 1999-04-28 -> 2000-08-27 = 487 days (~16.00 avg mo, cal~15.97)
Galaxy IIIR: 2001-04-21 -> 2006-01-15 = 1730 days (~56.84 avg mo, cal~56.80)

=== 2. AUTHOR'S 7-ROW CSV ===
exit=0
7 rows, 0 problems

=== 3. ADVERSARIAL ROWS WRONGLY PASSED (plain-words software / leaks / malformed) ===
[FP-PASS-1: Plain-words SQL injection / software exploit] exit=0 -> 1 rows, 0 problems
[FP-PASS-2: Plain-words auth/API token leak] exit=0 -> 1 rows, 0 problems
[FP-PASS-3: Plain-words dependency/package outage] exit=0 -> 1 rows, 0 problems
[FP-PASS-4: Plain-words buffer/memory corruption & RCE] exit=0 -> 1 rows, 0 problems
[FP-PASS-5: Bogus Status prefix + VOID in Happened + IPv6] exit=0 -> 1 rows, 0 problems

=== 4. VALID PHYSICAL/MATERIAL ROWS WRONGLY REFUSED (false positives) ===
[FN-REFUSE-1: Valid physical threshold (<= 5)] exit=1 -> line 2: Happened looks like it holds a software version | 1 rows, 1 problems
[FN-REFUSE-2: Valid physical spec with dotted number (e.g. drawing/ratio 1.2.3)] exit=1 -> line 2: Happened looks like it holds a software version | 1 rows, 1 problems
[FN-REFUSE-3: Valid mechanical comparison (>= 100)] exit=1 -> line 2: Happened looks like it holds a software version | 1 rows, 1 problems
[FN-REFUSE-4: Valid hardware/document URL-like phrase mentioning /home/] exit=1 -> line 2: Happened looks like it holds a home or system path | 1 rows, 1 problems

### Analysis (DERIVED / PROPOSED)

- Wrongly passed (exit=0): All four plain-words software/security failures (SQL injection, hardcoded signing key, unpinned package mirror, heap overflow/RCE) sailed past PRIVATE because none contains CVE-/GHSA-, IPv4, semver/[<>==], or Unix paths. The checker also accepts: (a) Status: OBSERVED_BOGUS_TAG because it uses .startswith(STATUS) without a word boundary; (b) VOID in Happened, Relation, What hides it, and Check even with Status: OBSERVED; (c) non-URL strings like "none" or "internal postmortem" as Source; and (d) IPv6 addresses.
- Wrongly refused (exit=1): The "software version" regex (r"\bv?\d+\.\d+\.\d+\b|[<>=]=\s*\d") fires false positives on ordinary engineering inequalities (<= 5 bar, >= 100 times) and dotted section/drawing numbers (4.2.1). The path regex fires on literal /home/ in non-system text.
- What would narrow it (PROPOSED): Require exact tag boundaries on Status (e.g., ^(OBSERVED|DERIVED|PROPOSED|OWED)(\s|\(|$)), reject VOID in Happened for OBSERVED, split [<>=]=\s*\d out from "software version" (or require software/package context), and add IPv6 detection — while keeping explicit documentation that regexes cannot replace human review for plain-words software descriptions.

## F6 PAGE — Four questions & boundary

- Unsupported claims (DERIVED):
  1. "These four come from what physics missed in 1400, 1600, 1800 and around 2000" — the four linked history pages were not opened/verified in this session (VOID on source fidelity), and calling them the origin of these table checks is rhetorical/hindsight (PROPOSED), not demonstrated.
  2. "Accident reports hold the complete ones, so partial ones go uncounted" — stated as a blanket claim without citation; aviation and nuclear event databases explicitly track partial losses/incidents (e.g., NASA's own table lists 4 partial losses, and NRC/INL tracks non-complete CCFs if Row 5 holds).
  3. "most shared-cause events stop short of all units" — depends entirely on Row 5 (UNASSESSED PDF).
  4. The 1998 satellite ratio note (35 in orbit vs 8 on NASA's list) implies a rate comparison without flagging the post-1998 time-window mismatch documented in F1.
- Failure kinds missing from the table (PROPOSED):
  1. Cascading overload transfer: one backup fails and shifts load onto the survivor, tripping it.
  2. Dormant / unrevealed standby failure: a backup dies silently while idle and is only discovered on real demand.
  3. Misleading / shared instrumentation: bad sensors cause operators to shut down healthy units or ignore valid alarms.
  4. Cumulative environmental degradation: slow corrosion, fatigue, thermal cycling, dust, or creep rather than one acute trigger.
  5. Batch / supply-chain defect: identical flawed lots shared across redundant units before installation.
  6. Organizational / procedural coupling beyond single-visit maintenance: shared defective test procedures, missing sign-offs, or normalized deviance.

## F7 VERDICT

Verdict: HOLD

The structure and tone of failure_shapes.md are honest and self-limiting (explicit PROPOSED/VOID/OWED tags, explicit admission that regex checks miss plain-words software), and Rows 2 and 4 hold up well against the opened sources. It is a HOLD rather than REVIEW_PASS because two of the seven rows (Row 5 NRC/INL PDF and Row 7 repo files) could not be opened/verified, Row 1 carries a broken URL typo plus an unflagged 1998-vs-2006 cohort mismatch, Row 3 includes "placed higher" not confirmed in the opened WNA text, and Row 6 simplifies O-ring/shutdown details.

### What would change this to REVIEW_PASS

1. Fix the stray dot in Row 1's Kadesch URL (whisker. -> whisker/).
2. Add the F1 time-window caveat (1998 orbit snapshot vs 1998–2006 failures) and distinguish 7 whisker-suspected vs 8 total listed (GALAXY IV excluded) in failure_shapes.md.
3. Open and independently confirm Row 5's PDF (138, 22, 16%) and Row 7's emergency_communication/ files at 2dde922.
4. Tighten Row 3 ("placed higher" — cite the exact source line or drop it) and Row 6 (specify chip-detector O-rings and distinguish manual shutdown of #2 from uncommanded flameouts of #3/#1).
5. Narrow check_failure_shapes.py so Status requires a delimiter/boundary and <= 5 / >= 100 engineering thresholds don't falsely trigger "software version".

(Note: I didn't read GPT's or any other family's return, and nothing was saved to Drive.)
