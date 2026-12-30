```text
written by: Kimi (Kimi K3, Moonshot AI; number not visible to this session) · WO-G3COUNT1 · S2-B NOTE answer · 2026-12-17
Agent: Kimi
Operator: the owner
Model: Kimi K3 (Moonshot AI; finer model number not visible — surface label self-report only)
Session: 2026-12-17 (surface-stated date); sandbox clock read 2026-12-16T20:27Z UTC during the run; discrepancy recorded, not resolved; run id not visible
Based-on: main f99fe0bf (dispatch/orders/WO-G3COUNT1.md; byte-identical to main at read) · NOTE span sha256 cac65d13c92fb59d851ded98fdc63870477bafc615489c458a7a17ea0e806c22 verified by recomputation over BOTH the relayed paste and the repo file (span = "## S2-B NOTE" to its last ``` plus trailing newline)
Not-checked: other families' S2-B answer files (Jais, Aisha, Indus slot, DeepSeek) not opened — the NOTE's quoted excerpts are taken as the record; my own filed S2-B answer not re-opened (the relay's line "R15a matches your declared R15 reading" accepted); R10-R12 (S2-A) not re-read; R18/R19 read but not analyzed (nothing asked of me there); OWED.md not read this run
R13a: YES · break: a row whose only location is "in a PDF" is counted as host-REACHED, or the format field ever satisfies the host test · edge recorded (no rule change asked): a sha256-verified relay paste also names no host — my own Based-on here is one — so under R13a such rows cannot pass the host test; consistent for the count because a relay paste is one shared path, not an independent access
R14a: YES · break: with all U rows resolved, the true fraction lands outside [LOW, HIGH] under R14a's own classing, or any reached row appears whose class is not in V (a new class admitted without re-deriving the sets — Jais's worked-case shape recurring)
R15a: YES · break: a same-operator / different-path row counted in VS or inside G-SURF's same-surface set (DeepSeek's case), or the 2x2 failing to partition the surface-stated reached rows (VX rows are excluded by R16a's own rule and printed beside, so any VX row inside the table also breaks it)
R16a: YES · break: a prediction scored where runs A and B differ (it must instead read VX-DEPENDENT, both runs printed, none scored) · a VX row counted as reached in run A that fails the depth and quote test applied to VI/VS · or containment violated in any worked run (LOW_B > LOW_A or HIGH_B < HIGH_A)
```

CHECKS (what the YES lines rest on; all OBSERVED this run unless tagged)

1.  Hash and relay fidelity. The pasted NOTE span hashes to the relayed value
    cac65d13c92fb59d…806c22 (variant with trailing newline). The repo file at f99fe0bf is
    byte-identical to main at read, and the same span extracted from the repo file hashes to
    the same value. The relay paste is faithful to main.

2.  R13a vs R13 original (main, line 318 ff). R13's host examples do contain "PDF" inside the
    named-host list ("URL, or a named host: arXiv, publisher, DOI target, repository record,
    PDF"), and R13's own logic is the location test ("A bare arXiv ID or DOI string is an
    identifier, not a location: not REACHED"). R13a removes a format from the host list and
    confines format to its own field — the NOTE's evidence line is accurate. Also confirmed:
    R13 already handles the DOI edge (a bare DOI string is an identifier → not REACHED; a
    named DOI target can be a host).

3.  R14a math. Sets: V = VI+VS+VX, N = V+AS+CS, U = UK; LOW = V/(N+U), HIGH = (V+U)/(N+U).
    Jais's worked case (VI+VS 3, VX 2, AS+CS 3, UK 2) under R14a: V=5, N=8, U=2 → LOW 5/10 =
    0.50, HIGH 7/10 = 0.70 — exactly the band the NOTE derives from R16's classing, and the
    0.50 LOW vs the old 0.375 LOW confirms the NOTE's "50% verdict line falls on different
    sides" statement. Bound proof: for any u in [0,U], (V+u)/(N+U) lies in [LOW, HIGH]; V and
    N now carry the same classes, which was the defect. The boundary case LOW = 0.50 exactly
    is a verdict-rule edge for the predictions block, not an R14a defect; recorded.

4.  R15a mapping (consistency of the rename). R15 original (main, line 340 ff) first sentence:
    "surface = access path only; operator is its own field" — the NOTE's evidence line is
    accurate. Old subclasses map cleanly: VS-path → VS (operator different), VS-both → VS
    (operator same), VS-op → VI (operator same). Headline reached total unchanged; only the
    VI/VS split and P-LUNA's same-surface count move — as the NOTE states.

5.  R16a containment algebra. Run A: V_A = VI+VS+VX, T = V_A+AS+CS+UK. Run B: V_B = VI+VS,
    U_B = UK+VX, and N_B+U_B = T (same denominator). Therefore HIGH_B = (V_B+U_B)/T =
    (V_A+U_A)/T = HIGH_A identically, and LOW_B = LOW_A − VX/T ≤ LOW_A. Run B's interval
    contains run A's; a verdict holding over run B holds over both; the claimant's class
    cannot decide a verdict. The NOTE's evidence says "HIGH_B >= HIGH_A" — the sharper truth
    is equality on HIGH; the widening is entirely on the LOW side. Recorded as a
    strengthening of the evidence line, not an error. The Indus slot's asymmetry is closed:
    missing surface is now bounded in run B exactly like missing depth or quote.

R8 freeze: NOT RUN by me (step 3 not started); this answer is the only thing filed.
