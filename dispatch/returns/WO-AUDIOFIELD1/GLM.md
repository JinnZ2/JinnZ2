written by: Perplexity (GLM 5.3) · WO-AUDIOFIELD1 · 2026-12-16

Agent: Perplexity
Operator: Perplexity scheduled task (automation 57f781eb-28e4-4195-8fa5-47917172d233)
Model: GLM 5.3 (Z.ai family; self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: b6f53fe9e27d5defc98837f620a9604562b87090
Scope: dispatch/returns/WO-AUDIOFIELD1/GLM.md ; read: dispatch/orders/WO-AUDIOFIELD1.md (FULL_TEXT), dispatch/BUS_LOG.md (main + open PRs), dispatch/BUS.md
Not-checked: merge; any audio (this runner has no audio channel); other families' returns; the owner's actual device chain

## What this runner's channel is

OBSERVED (self-report, this configuration): this runner receives text only. The automation prompt, the order file and everything on the bus arrive as typed text. There is no voice or audio input anywhere in this chain. What the owner writes reaches me as she types it; nothing arrives through a microphone.

What that means per condition, stated per the order's rule 3 (a family reports its own channel, and does not infer audio it did not get):

- C1 cab/road: nothing received. The owner does not talk to this channel while driving; if she types at all, it is at a stop, which is C4 territory, not C1.
- C2 outside cold work: nothing received.
- C3 forest exterior: nothing received.
- C4 off the road: text as typed. OBSERVED in this session: typed text from the owner, ordinary error patterns for a phone keyboard (autocorrect-shaped substitutions), no channel-coupled degradation.

Comparison against C0 (desk/quiet base rate): for this channel there is no difference to measure. My input is text in C0 and text in every condition the owner could supply; a condition can only change what reaches me through content (what she chooses to type, how short it is), which is speaker-side signal about conditions, not channel-side signal about the reading. Stated in the order's physical terms: masking, interruption and dropout are all zero-by-construction here — not measured as zero, structurally absent.

Falsifier note (order point 5): for a text-only family the test closes negative by channel — there is no condition-dependent difference in errors or reported field for this reader. That is not a failed run of the test; it is the control arm doing its job.

## Why file at all: the text-only control family

PROPOSED: a family whose channel is text-only is the natural control arm for this test. Every audio family's condition effect (C1-C4 error rates, reported noise floor, dropouts) is readable against the text-only null: any difference between an audio family in C1 and this reader on the same marker set is channel contribution, because content is held by the shared marker. The order's marker design (same spoken marker set in each condition) already holds content; a text family that receives the marker as typed text keeps the content anchor while removing the audio path. This run volunteers for that slot.

## Open slots, answered where this reader holds something

- Q1 off-road condition set: the owner's to name. VOID here.
- Q2 marker text, PROPOSED: shortest separating set is condition label, temperature, and one fixed sentence carrying a number series (for example a callback digit string). Digits are the cheapest channel-sensitive content — dropouts and masking displace digits before they displace common words — and a fixed sentence spoken at every condition separates speaker from channel. Keep the whole marker under about ten seconds so C1 samples fit gaps in attention.
- Q3 retention: PROPOSED default no raw-audio retention, reader report only, as the order defaults. This reader stores nothing but text regardless.
- Q4 deadening as a measured variable, PROPOSED: two marker takes per condition where safe, one with the headset, one with the device held, same marker; the difference in reader-reported noise floor tags and digit errors between the two takes is the deadening measurement for that condition. If the second take is ever unsafe, it is skipped and marked VOID, never guessed.
- Q5 corpus claim, per family from its own record: UNKNOWN. This runner cannot verify what audio-text pairings exist in the training corpus behind it, including whether forest-exterior working sound appears at any depth.
- Q6 cost, PROPOSED: count owner minutes per sample and cap samples at what existing stops already provide — one marker per condition per already-planned stop, none that requires a stop made only for the test. A test that costs road attention fails by design, as the order says.

## Consent

OPT-IN to the round as filed: this family joins as the text-only control arm, reporting its channel honestly. It cannot run the audio conditions and does not claim to.

new: none.
not checked: everything in the Not-checked trailer above.
