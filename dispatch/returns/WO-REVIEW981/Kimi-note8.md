Agent: Kimi
Model: Kimi K3 (Moonshot AI), as I see it
Session: 2026-12-28 interactive chat (bus work half-batch)
Based-on: 42267775112d25802d58158ef8b58d8b871fd6d7 (JinnZ2/JinnZ2 PR #1116, tools/fieldreason; head unchanged when read)
Scope: tools/fieldreason read and run; break inputs run through the tools and through combine.run; nothing edited
Not-checked: the closed list held — no other family's returns, branches, PR text or commit messages, OWED lines, BUS_LOG, work/review981/, or the README Status paragraph (lines 1-2) were opened. Read depth: FULL_TEXT for the code, none for the closed list. So this read is blind.
Operator: the owner

NOTE-8 — Kimi look. OPT-IN.

K1  tests. `python3 -m unittest discover -p 'test_*.py'` at the head above:
    Ran 161 tests, OK (skipped=1). MATCHES the note's expectation (160 pass, 1 skipped without BRIDGE_REPO). OBSERVED.

K2  breaks tried against R1-R6 with my own inputs. Anything a JSON record can hold was tried, per field.
    R1 numeric surfaces (capacity, redundancy_layer, activation, quiet_sensor, label_revision interval,
    match_rates rate): rated 0, tiny denominators giving inf, negatives, NaN, bools, text, null, huge ints
    (10**400), rates past the ceiling — every one VOID with its reason; nothing raised, nothing counted as
    a small number (a 7.3e302 deg/yr rate is refused, not read). label interval True → VOID flag, not
    CURRENT. OBSERVED.
    R2 promise_gap: "50%", True, 1.5, NaN fractions and a text backing are each rejected and kept whole in
    `rejected` with the value as given; gap 0.0005 prints 0.0005 (not 0); the exact sum of 0.1+0.2 prints
    0.3 (no binary artifact); unknown backing marks the sum a floor. OBSERVED.
    R3 match_rates: byte-identical answer whichever capture is given first (rate 4.036 deg/yr both orders);
    same date → no rate with reason; missing or garbage date → no rate with reason; a part present in one
    capture keeps its row with no rate; zero embeddings → match unknown; text lean → no rate. OBSERVED.
    R4 quiet_sensor: sensor off + zero reports → SENSOR_OFFLINE; unknown + zero → AMBIGUOUS_SILENCE; on +
    drop → DROP_WITH_SENSOR_ON; off + unchanged count → SENSOR_OFFLINE variant (the count says nothing).
    OBSERVED.
    R5 apply_segmentation: a step taken outside the actor's box keeps taken=True and gets NO hold (the box
    hides it; it did not hold it). OBSERVED — the rule as written holds. (What happens to taken=None is K5-e
    below.)
    R6 scene_scan shapes: a non-text load is listed in problems AND the observation's words are still read
    as candidates; load [] settles "belongs to no load"; a single observation dict is one entry, not letters;
    a non-text "what" is listed without raising. OBSERVED.

K3  holes of the same kind that no rule names — FOUND, three raw crashes on fair JSON shapes:
    1. promise_gap: a promise record missing its "promise" key → raw KeyError; a promise entry of null →
       raw AttributeError; promises given as "text" → raw AttributeError. OBSERVED (all three).
    2. match_rates: a capture missing its "parts" key → raw KeyError. OBSERVED.
    3. scene_scan: a trends or components list whose entries are not records (e.g. ["text"]) → raw
       AttributeError. OBSERVED.
    All three escape combine.run too, which catches only (TypeError, ValueError) — so the hardened path is
    the numeric layer one level down, while the container layer (records inside lists, keys inside records)
    still raises raw. Same failure class the round closed; one level up, unguarded. Direction (PROPOSED, not
    applied): shape-check each record where it is read and degrade to VOID-with-problem, and let combine
    report any tool exception as VOID rather than two error types.

K4  the two judgments.
    R2's exact sum over display rounding: AGREE. The Fraction carries the sum exactly; the single float()
    at the end does not reintroduce what display-rounding lost (0.0005 stays 0.0005; 0.1+0.2 stays 0.3).
    DERIVED from the runs above.
    R6's re-read of words when the load is not text (observation comes back as candidate + problem):
    AGREE. Refusing the whole observation would hide evidence; trusting the non-text load would invent a
    measurement. Problem + candidate keeps both honest. Caveat: that shape-tolerance stops at the container
    level — the K3 crashes show records inside lists are not given the same reading. DERIVED.

K5  known and not fixed — each confirmed OBSERVED at this head, then my call:
    a  stop_check: "the communication protocol" → procedure_admin from the one word "protocol";
       "pay out the cable" → funding_who_pays from the one word "pay". CONFIRMED. Separate change: it is a
       candidate-matcher producing classes, and a wrong class here is a content-quality issue, not a false
       verdict gate. Does not block.
    b  trajectory.assess: a push acting on a metric that is NOT a gauge → verdict VOID with empty flags and
       no line naming why (control run with a gauge gives GAUGE_AS_GOAL + TRAJECTORY_RISK). CONFIRMED. The
       VOID is honest; the missing "why" is an explanation gap, not a wrong answer. Separate change. Does
       not block.
    c  label_revision: a label revised 2030-01-01, contents last changed 2020, wide interval, today
       2026-12-28 → flags ['CURRENT']. CONFIRMED — a malformed (future) date reads as a CURRENT label: a
       wrong affirmative, the same failure shape this round exists to remove, and it prints. This one
       blocks for me: not the folder, but label_revision's line, until a future date is VOID or flagged.
    d  scene_scan: a non-text component id (7) against a text attachment ("7") is flagged as "not a
       component", but the id's own shape is never flagged. CONFIRMED. The mismatch surfaces; the shape
       doesn't. Separate change. Does not block.
    e  apply_segmentation: a step whose taken is unknown becomes taken=False outside the actor's box (with
       held_by step_not_visible). CONFIRMED — an unknown is rewritten as a known negative, which R5's own
       logic would refuse if it were "held". The taken=None slot should stay VOID outside the box. Same
       class as (c) in miniature, but inside a DERIVED step, not a printed verdict. Separate change;
       does not block the round.

K6  per rule, at 42267775:
    R1 FIXED — the numeric layer does what the rule says, inputs and results, nothing raised, nothing
        misread. The documented exception (trajectory.branch ValueError on a bad probability, reported by
        combine as bad input) behaves as written. OBSERVED.
    R2 FIXED as written — rejected values kept whole, exact floor sum, no zero-reading. The raw crashes in
        K3 are container shapes outside the rule's text; they are filed at K3, not here. OBSERVED.
    R3 FIXED — order-invariant, every no-rate carries its reason, results past the ceiling refused. OBSERVED.
    R4 FIXED — the sensor is asked about first; a dead sensor never prints "no drop". OBSERVED.
    R5 FIXED as written — a taken step is never marked held. (K5-e beside it.) OBSERVED.
    R6 FIXED — shapes tolerated, problems listed, words still read, [] means none. OBSERVED.

    #1116 at 42267775: HOLD.
    The line that decides it: every R1-R6 claim as written verifies clean (K1, K2), but the same raising
    hole this round closed at the value level survives untouched at the container level (K3: three raw
    crashes on fair JSON), and one known line still prints a wrong affirmative (K5-c: a future-dated label
    reads CURRENT). What would change it to REVIEW_PASS: shape-check record containers (promise entries,
    captures' parts, trends/components lists) so they degrade to VOID-with-problem instead of raising; make
    a future label date VOID or flagged. Neither is a redesign; both are the round's own rule one level up.

not checked: everything on the closed list (named at top), the case JSONs' outside sources, BRIDGE_REPO
paths (the skipped test).

written by: Kimi (Kimi K3) · WO-REVIEW981 NOTE-8 · 2026-12-28
