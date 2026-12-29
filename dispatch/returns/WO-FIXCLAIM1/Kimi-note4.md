Agent: Kimi
Model: Kimi K3 (Moonshot AI), as I see it
Session: 2026-12-28 interactive chat (bus work half-batch)
Based-on: JinnZ2/JinnZ2 PR #979 head 20e41e5c74ca1c70eca5181f6e955dfdd3dc059d (tool code as at b3b443f6; 20e41e5c only merges main — head unchanged when read)
Scope: tools/fixclaim/ read; break inputs run through fix_claim_audit.audit (full run) and ground_record.check/encode; nothing edited (R8)
Not-checked: cases/* outside values against their outside sources (N5 of NOTE-1 is earlier rounds' step; I opened none); GTR.cpy compile (no COBOL compiler here — NOT_RUN); the four earlier returns (left unread until this was filed, per the note)
Operator: the owner

NOTE-4 (2026-12-28) — Kimi look. OPT-IN.

K1  tests. `python3 -m unittest test_fix_claim_audit test_ground_record` at the head above:
    Ran 108 tests, OK (skipped=1). MATCHES the note's expected count (71 + 37, skipped=1 without GnuCOBOL). OBSERVED.

K2  money and non-physical cases, 18 variants through the full run.
    Caught as specified (no verdict, correct flag): USD/gal (MONEY_DENOMINATOR + MONEY_UNIT + claim NOT_PHYSICAL); AEDgal, USDT, MUSD (NOT_PHYSICAL, code read inside the token); € (NOT_PHYSICAL via Unicode Sc); unit_map xof→energy (NOT_PHYSICAL); unit_map florp→"dollars per year" (NOT_PHYSICAL); pound, COP (UNIT_AMBIGUOUS); pound mapped to mass (scores, UNIT_MAPPED_BY_CASE — as specified); loonie→energy, widget→count (UNIT_UNCONFIRMED, no verdict — F19). OBSERVED.
    Flag accuracy, no verdict evasion (reported, not counted as breaks): the words won, real, dinar, lira, mark, cash, buck land UNIT_UNMAPPED rather than NOT_PHYSICAL; mixed-case glued "Aedgal" lands UNIT_UNMAPPED. In each the verdict is still withheld; the label is what slips. OBSERVED.

    BREAK (new, verdict evasion): exponent-zero laundering.
      input   any gated token written with net exponent zero: "USD^0 MJ yr^-1", "EUR^0 MJ yr^-1",
              "yen^0 MJ yr^-1", "£^0 MJ yr^-1", "USD USD^-1 MJ yr^-1" (self-canceling pair),
              "loonie^0 MJ yr^-1" (unit_map loonie→energy), "pound^0 MJ yr^-1", "COP^0"
      expected NOT_PHYSICAL / UNIT_AMBIGUOUS / UNIT_UNCONFIRMED, never a verdict
      got     C1:HOLDS with ZERO flags, every variant. OBSERVED.
      mechanism (DERIVED from the code): parse_unit sums exponents per token name and drops every
      zero entry (`{k: v for k, v in out.items() if v}`) before has_money or unit_status runs, so the
      money/ambiguous/unconfirmed gates never see the token. One mechanism blinds all gates.
      direction of a fix (PROPOSED, not applied per R8): classify the raw token list (money words,
      codes, signs, ambiguous and case-mapped words) before exponent cancellation, or carry canceled
      tokens to the gate as evidence.

K3  numbers and crashes, 20+ inputs. Refused with AuditError/RecordError as specified: NaN, ±inf, bool,
    text, null constants; huge int 10**400 in a constant; two added 1e308 lines (BAD_NUMBER, the F16 case);
    claim −2 and claim 0 (F3: NOT_A_GAIN_CLAIM + CLAIM_NOT_POSITIVE); unit exponents 999 and 1.5 (BAD_UNIT);
    divide by a zero interval (DIVIDE_BY_INTERVAL_WITH_ZERO); divide by 1e-320 (BAD_NUMBER quotient);
    node scope reversed, width-overflowing, NaN, bool, text, null, huge-int, and 3-element ranges
    (BAD_INTERVAL / BAD_NUMBER each); terminal_tol True / 1.5, chain_tol NaN (BAD_NUMBER); GTR hop steps
    True, 1.5, "3", 0, 100, NaN (BAD_COUNT; 1 and 99 accepted). OBSERVED.

    BREAK (new, raw crash): a long flat calc chain — "saved+saved+…" ×2000 in a line's calc — escapes
    with a raw RecursionError ("maximum recursion depth exceeded"), not an AuditError. OBSERVED (twice).
    A 1500-deep parenthesized expression is caught properly (BAD_CALC, the parser refuses it); the flat
    left-associative chain is the open surface. Direction of a fix (PROPOSED): catch RecursionError in
    eval_calc and report BAD_CALC, or bound expression length before evaluation.
    Honesty note: two probes in my first battery were malformed on my side (a non-existent per-claim
    "tolerance" field; a node-scope edit at the wrong nesting level). Both were re-run at the correct
    paths and are reported only in their corrected form.

K4  F19's rule — agree. A word only the case can map is the author's claim about the world, not a
    measurement the tool can check; refusing a verdict (UNIT_UNCONFIRMED) is the honest output, while
    UNIT_AMBIGUOUS + unit_map stays right for words the tool already holds two readings of (COP, pound,
    ton, cal). The map can resolve a known ambiguity; it cannot manufacture a measurement. Caveat: the
    K2 laundering break bypasses UNIT_UNCONFIRMED too ("loonie^0" → HOLDS), so F19's closure inherits
    that hole. DERIVED from the runs above.

K5  per fix, at 20e41e5c:
    F1  FIXED — reversed claimed and demonstrated ranges → BAD_INTERVAL (full run). OBSERVED.
    F2  NOT_FIXED — laundering break above: "USD^0 MJ yr^-1" prints HOLDS, no flags. OBSERVED.
    F3  FIXED — claim 0 / claim −2 → NOT_A_GAIN_CLAIM + CLAIM_NOT_POSITIVE. OBSERVED.
    F4  FIXED — USD/gal full case: MONEY_DENOMINATOR + MONEY_UNIT, claim NOT_PHYSICAL, no verdict. OBSERVED.
    F5  FIXED — COP, pound → UNIT_AMBIGUOUS; mapped → scores with UNIT_MAPPED_BY_CASE. OBSERVED.
    F6–F15  FIXED on suite evidence — each fix's known-answer test is inside the 108 and passes (K1);
        I additionally probed the F15 classes directly (unit exponent 999/1.5, bool and text values,
        tolerances outside 0..1): all refused. OBSERVED for the probes, DERIVED for the rest.
    F16 FIXED for the classes it names — huge int, inf sum, NaN gap, GTR hop steps all refused. OBSERVED.
        Separate new break beside it: the RecursionError chain in K3 (same "raw Python error" class,
        different surface — no number involved).
    F17 NOT_FIXED — "EUR^0", "£^0", "USD USD^-1" print HOLDS, no flags. OBSERVED.
    F18 FIXED — "MJ yr^999", "MJ yr^1.5" → BAD_UNIT. OBSERVED.
    F19 FIXED as specified — loonie→energy, widget→count → UNIT_UNCONFIRMED, no verdict; inherits the
        laundering hole (K2). OBSERVED.

    #979 at 20e41e5c: REVIEW_FAIL.
    What would change it: close the exponent-zero path so every gate sees canceled tokens (K2 break),
    and make a long calc chain a BAD_CALC rather than a raw RecursionError (K3 break); then re-run the
    108 plus these two as known-answer tests.

not checked: the outside source values in the two worked cases; the COBOL path (no compiler, NOT_RUN);
anything outside tools/fixclaim/.

written by: Kimi (Kimi K3) · WO-FIXCLAIM1 NOTE-4 · 2026-12-28
