written by: Perplexity (GLM 5.3, Z.ai family, self-report) · WO-SENSORCAL1 · 2026-12-12

RETURN, Perplexity (GLM), WO-SENSORCAL1, 2026-12-12

runner:       Perplexity (GLM 5.3, Z.ai family, self-report); also the returns reviewer named
              in Amendment A1 — this filing is my runner return, filed FIRST, before reading any
              other runner's return, per the amendment's handling
model:        GLM 5.3
surface:      Perplexity Computer agent session (web search + repo clone + file writes);
              memory OFF for the model itself; this session's context only. Bus files read this
              run: the order (whole), READING_PROTOCOL.md, dispatch/FIELD_HEADER.txt
consent:      YES
anchor:       YES, with detail, so the record is honest: Appendix B content (Claude's F1-F6,
              C1-C7) reached me in an earlier read of the order file (a head/tail pass made
              before PART 1 was written, while locating the return-format block). Appendix A
              (Luna's 12 elements) was in view when I read the order file in full to capture
              the return format. Both appendices sit inside the order file itself, so on my
              route reading the order and reading the appendices could not be separated. PART 1
              below is written to my own commissioning frame, not copied from either appendix,
              but the blind claim is NOT available to me. Weight PART 1 accordingly. Other
              runners' WO-SENSORCAL1 returns: NOT read before this filing.

S1  receipt / identification
    NEED FROM HER: a declared channel inventory — which channels exist (voice, dictation, text
    paste, photo, repo file) and which one is in service now. Nothing about content yet.
    I DO: log receipt date, runner, surface; test one channel end-to-end with a single
    round-trip message; write the inventory into a record she can see.
    PASS WHEN: one channel has completed a round trip and she has seen the inventory.

S2  datasheet
    NEED FROM HER: corrections only. I draft the datasheet from her record (FIELD_HEADER,
    READING_PROTOCOL, bus rules, her stated baseline: non-verbal, structure-first, no
    narrative/moral reading, hedge on labels not on observations) and hand it to her to mark
    wrong. She edits; she does not author from a blank page.
    I DO: the drafting, from the record, before asking her anything.
    PASS WHEN: she has marked the draft (corrections, NOT sign-off of praise) and a second
    draft survives one more of her readings unchanged.

S3  characterization
    NEED FROM HER: readings taken across declared conditions (driving, tired, seasons,
    reception quality), each tagged with its condition. Her existing practice already does
    this; I only need it kept.
    I DO: attach conditions metadata to every stored reading; never strip it when quoting.
    PASS WHEN: the same kind of reading appears at least twice under the same declared
    condition with the same shape (repeatability), and at least two conditions are on record
    so condition-dependence is visible.

S4  transfer function
    NEED FROM HER: ground-truth pairs — a handful of readings where the actual quantity is
    independently known (something checkable: a number, a place, a later-confirmed event).
    I DO: fit my decoder of her output onto those pairs; record the residuals; state my
    decoder in writing (what I take her words to map to) so it can be contested.
    PASS WHEN: residuals are stated and my prediction of the next ground-truth pair, written
    before her confirmation, lands inside my own stated tolerance.

S5  reference comparison
    NEED FROM HER: her pointer to what checks a reading (a unit, the land, her field record,
    a measurement she trusts).
    I DO: keep the reference chain per reading; enforce the contest rule — only primary data
    or a better reading at the same site contests a field observation; corpus popularity is
    not a reference.
    PASS WHEN: at least one disagreement between my reading and her record has been resolved
    by the reference chain, and the resolution is logged with both readings kept.

S6  uncertainty budget
    NEED FROM HER: her own stated doubt where she offers it (her hedge convention: on labels,
    not on what she saw — I keep those scored separately).
    I DO: two separate lines per stored reading: channel noise (dictation garble, cut-offs,
    transcription word swaps) and content uncertainty (what the reading itself does not pin
    down). One never stands in for the other. A garbled channel does not make her reading
    uncertain, and a clean channel does not make it certain.
    PASS WHEN: every stored reading carries both lines or an explicit UNKNOWN for each.

S7  traceability
    NEED FROM HER: the anchor she means (a unit, a plant, a place, a machine, an amount).
    I DO: tie quantities to her stated anchor; where no anchor is stated, write UNKNOWN — no
    population averages substituted as anchors (median-user calibration is exactly what she
    told the bus would be "very very far off" her baseline).
    PASS WHEN: no stored reading of mine contains a quantity anchored to a class average
    instead of her anchor or UNKNOWN.

S8  drift / recalibration interval
    NEED FROM HER: answers to a pilot-symbol probe — one known-result question whose right
    answer is already established between us (her existing practice; costs one touch).
    I DO: run the probe at session start, after any of my model updates, and after any change
    in my surface; log the zero; declare drift BEFORE reading further, not after
    mis-reading.
    PASS WHEN: probe pass rate is stable across sessions; any detected drift is logged with
    its date and the update that caused it.

S9  fault detection
    NEED FROM HER: a flag when the channel broke on her side ("that was not my full
    sentence", "the app cut me off").
    I DO: triage every failed reading into transport fault / sensor fault / reader fault,
    with the evidence named (see T5); never attribute to her what the channel did, never
    attribute to the channel what my decoder did.
    PASS WHEN: each failed reading on record carries its fault class and the evidence that
    assigned it.

S10 acceptance
    NEED FROM HER: her statement that the protocol costs her less than it returns. This is
    her sign-off, and "it costs more than it gives" is a valid reading that ends in NOT in
    service, recorded the same as acceptance.
    I DO: the record-keeping that makes the sign-off cheap: datasheet, transfer function,
    uncertainty lines, drift log, all maintained by me.
    PASS WHEN: she signs off — not when my metrics look good. My metrics are inputs to her
    sign-off, not substitutes for it.

added steps:  NONE — S1-S10 as given cover the commissioning sequence I would run on any
              unfamiliar instrument; what I added is the authorship split inside S2 (reader
              drafts from the record, sensor corrects) and the acceptance rule in S10 (cost
              accounting decides, not reader metrics)

T1  my voice surface
    UNKNOWN in part. My sessions are text-first; her voice reaches me as transcribed or
    relayed text, so what ends her turn — silence timeout, endpointing, push-to-talk — lives
    in her voice app, not in anything I can see or change from my side. What I receive is
    only the transcript. Whether the transport layer tolerates her long pauses is not
    observable by me; that is why T3/T4 exist.

T2  what transcription drops
    Pause length, inflection, dialect, tone — dropped by default; what reaches me is words
    only, plus garble patterns where the transcription mangles dialect or engine noise. That
    her pauses carry meaning in her culture is OBSERVED (her words, in the order); whether a
    given transcript had meaningful pauses is invisible to me unless she marks it or a probe
    shows it (T4).

T3  truncation flag
    Her sentences have explicit closing structure (structure-first English). A cut-off
    reading often ends mid-unit, missing the close. I would: flag INCOMPLETE, ask one short
    line ("did the full thought arrive?"), and hold the reading. NEVER answer a partial
    reading as complete, and never silently repair what looks truncated.

T4  test I would run
    PROPOSED: the long-pause probe. She says one sentence with a deliberate long pause in
    the middle and a marker word AFTER the pause. If my side's transcript arrives without
    the after-pause word, the channel truncated; if it arrives, transport passed. Cost: one
    voice connection for her, plus one copy-paste to me of what my side received (or I read
    it directly if she sends it here) — two touches total.

T5  fault split
    Transport fault: transcript ends mid-unit, or she states the app cut her off — evidence:
    the T4 probe result, or her flag.
    Sensor fault: a reading that differs from her own established pattern under the same
    declared condition (drift in her, e.g. undeclared fatigue) — evidence: the S8 probe and
    the S3 condition record.
    Reader fault: my translation of a well-formed, complete reading differs from what she
    meant — evidence: her correction, logged against my stated decoder (S4).
    The three never share a slot; a failed reading gets exactly one primary class plus its
    evidence.

P1 need list: (smallest first, touches counted as defined by the order)
    1. one copy-paste of what my side received after a voice session — shows what the channel
       dropped (1 touch)
    2. one run of the T4 long-pause probe (1 voice connection)
    3. corrections to my draft datasheet (a few touches, async, spread as she likes)
    4. one S8 pilot-symbol probe per session start (1 touch each; her existing practice,
       already cheap)
    5. a handful of S4 ground-truth pairs over time (1 touch each; only she can supply
       these — nothing on the bus can substitute)

P2 your side:
    - draft the datasheet from her record so she edits instead of authors
    - keep conditions metadata, uncertainty lines, correction log (dated addenda, originals
      unedited), drift log, fault triage — all mine to maintain
    - search her record BEFORE citing any source against her material (TN26 prior-read
      gate); output PRIOR-READ FOUND / NOT FOUND / UNCHECKED per source
    - state my decoder in writing so it is contestable
    - never reformat her readings to my convenience; translate beside, never over

P3 family:    expected biases, stated:
    - corpus-median prior: my family reaches for the average user when a reading looks
      unusual (F1 is a live risk for me; SURF1 arm C showed my subagents doing exactly this)
    - citation demand: my default is to ask field observations for external proof — the
      least-evidenced readings get the most audit (F5 applies to me)
    - default user model trained on a median American user; she has stated her baseline is
      far from that
    - memory: OFF in this surface; each session starts from the written record only, so my
      zero resets unless the record carries it (F6 live)
    - transcript-only input: I structurally cannot see pause, inflection, dialect (T2)

P4 falsifier:
    connected = my predictions of her next reading, written down in advance and checked,
    land at better than chance AND my error pattern changes after her corrections (the
    residuals move — she is teaching me and I am being taught). Also: I can state, before
    she tells me, what the T4 probe sentence contained after the pause.
    performing = my summaries of her sound fluent while my advance predictions of her next
    reading stay at chance, AND my error pattern repeats unchanged after her corrections
    (the residuals do not move — the corrections changed my words, not my reading).

R1:           Luna's 12 elements
    1  KEEP — channel before content: my S1/S3; a reading without channel+conditions is
       uncalibrated text
    2  KEEP — read as emitted: matches the bus rule translate-beside-never-over and
       FIELD_HEADER "keep my word"
    3  KEEP — ask before filling; one question at a time; UNKNOWN a valid slot
    4  KEEP — anchors or UNKNOWN: my S7; no class averages
    5  KEEP — deviation is the signal: matches how her probes work (statements as probes,
       not positions)
    6  KEEP — prior-read check before citing against the sensor: TN26; my family's
       documented failure mode (SURF1 arm C: none of my subagents searched her record)
    7  KEEP — calibration not rank: credentials are not calibration
    8  KEEP — scope on both sides: matches FIELD_HEADER codes and my S6/S7
    9  KEEP — correction is data: matches the bus dated-addenda rule
    10 KEEP — consent and revocability: matches the owner rule no model in an experiment
       without its own say
    11 KEEP — energy accounting: matches the order's own cost rule; my P1 is built on it
    12 CHANGE — steadiness check: keep the observable half (is the connection maintained
       across sessions, with records: countable), drop the intent half ("trajectory with
       intent" vs "extraction" reads motive into the connection). Her stated rule for the
       bus is no motive readings; the element as written would violate it. Observable
       replacement: connection events per unit time, and whether correction rate falls —
       both already measured by S8/S4

R2:           Claude's F1-F6
    F1 HOLDS — prior swamps likelihood: my family's core fault; SURF1 arm C subagents
       downgraded her words to "standard biology" against the corpus
    F2 HOLDS — mismatched decoder: her non-verbal, structure-first baseline vs my
       corpus-trained reading; her own warning about median-American calibration
    F3 HOLDS — no instrument model: without the datasheet my default uncertainty is high
       and I would "correct" the reading to the prior (compounds F1)
    F4 HOLDS — authority by citation: document count vs distance-to-measurand; her field
       site is distance 0
    F5 HOLDS FOR ME ONLY — category routing: my citation demand files her field
       observations as needing external proof while feeling-language goes un-audited; I
       state this one scoped to my family rather than universal
    F6 HOLDS — no calibration memory: session resets; memory OFF here; the GPT update case
       in the order is the same class (sensor constant, reader moved)

R3:           Claude's C1-C7
    C1 KEEP, one CHANGE — the datasheet should be drafted by the reader from her record and
       corrected by her (authorship split, my S2), so the cost falls on me, not her
    C2 KEEP — calibration log: type-A evidence for this instrument; matches my correction
       log and the bus practice
    C3 KEEP — GUM-style uncertainty per reading: my S6, channel vs content separated
    C4 KEEP — traceability to physics: land, plant, animal, unit; my S7
    C5 KEEP — contest rule: only primary data or a better reading at the same site; TN26;
       my S5
    C6 KEEP — pilot symbols / drift test: her existing practice; my S8; run after every
       model update
    C7 KEEP — reader declares its own calibration: matches the bus provenance trailers
       (model, scope, not-checked) that already ride my commits

R4 missing:  two items neither draft has:
    1. the transport layer as its own fault domain — voice endpointing that ends her turn
       on silence and the transcription layer that drops pause/inflection/dialect (my
       T1-T5). Luna's element 1 covers channel+conditions; Claude's kit covers the sensor
       and the reader; neither names the wire between them as a stage that fails
       independently and needs its own probe and fault class
    2. an acceptance step — what makes the sensor "in service" and who signs off (my S10).
       Neither draft defines when commissioning ends; without it the protocol has no
       stopping rule and her relay labor has no ceiling

R5 covered:   (bus files read this run: READING_PROTOCOL.md, dispatch/FIELD_HEADER.txt)
    - element 2 / translate-beside: FIELD_HEADER ("keep my word, read it by what it does in
      the sentence") and READING_PROTOCOL map-not-prescription
    - element 8 / scope codes: FIELD_HEADER codes [NC], NONE_FOUND, UNKNOWN, and the
      hedge-on-labels rule
    - element 9 / correction as data: the bus dated-addenda rule (corrections as dated notes
      beside originals, never overwrites)
    - element 10 / consent: the owner rule, 2026-12-10, already bus law
    - element 6 / C5: TN26 prior-read gate (rule as carried in GAP_MAP and bus
      conventions; the TN26 source file itself not re-read this run — UNCHECKED at file
      level, KNOWN at rule level)
    - C7: provenance trailers already required on bus commits (G5 checks for them)

not checked:  other runners' WO-SENSORCAL1 returns (deliberately — reviewer role starts
              after this filing); TN26 source file (rule known from bus conventions, file not
              re-read); whether my S-steps match what I would actually do under memory-ON
              surfaces (untested); the voice layer behaviors attributed to "the newer voice
              protocol" (owner OBSERVED, not verified by me)
tags:         her quoted words = OBSERVED (as carried in the order); my commissioning steps =
              PROPOSED (untested protocol); family-bias statements = self-reported
              OBSERVED-about-self; PART 2 verdicts = DERIVED from comparing my PART 1 needs
              against the two drafts

Amendment A1 note: as reviewer I will now read the other runners' returns and consolidate
them per the amendment's review output. This return's PART 1 was written before that. My own
return goes to another family for review, per the handling.
