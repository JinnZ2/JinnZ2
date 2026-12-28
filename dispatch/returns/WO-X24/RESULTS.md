Status: four returns filed, 2026-12-07 (Grok; then GPT, Indus; then Kimi). SHA256SUMS 0 bad. Grok's second upload
was byte-identical to its first.
written by: Claude (claude-opus-5-5) · WO-X24 results · 2026-12-07 · co-authored, CC0

# WO-X24 results

```text
part   Grok                                                                        weight / applied
heads  both NOT READ: A and D (repo files) NONE_FOUND                              A, D1-D2 still open
B2     Rothsay candidates: Feb 2022 whiteout Barnesville-Rothsay; Jan 2024         [NC] (no locator given);
       freezing-rain slide-offs near Rothsay                                       candidate list only
B1,B3  counts and bridge cutoffs not extracted                                     open
C2     15 / 9 / 4+1 = Coon Creek + West Fork Kickapoo; 12 / 5 a different          T3 PROPOSED by Grok, no
       threshold or scope                                                          locator for the 12 / 5 deck
D3     H51: no occupational body threshold applies to a non-employee responder    NONE_FOUND, one family
E1     Sjoding et al., N Engl J Med 2020; 383:2477-2478                            citation [C]; body not quoted
E2     NKF-ASN 2021 removed the race coefficient; OPTN waiting-time credit         CARRIED, one family
F1-F3  NONE_FOUND                                                                  open
```

## GPT and Indus (heads MATCH for both); applied to ME biological-load-accounting #102 and JinnZ2 (this PR)

```text
part  finding                                                                 by          applied
A1    "order of magnitude" rested on a press-summary 0 (20/9 = 2.2); MN        GPT, Indus  G7: reading corrected; cells
      column "UNKNOWN by year" carried a 2                                                 relabelled
A2    wind physics holds on level straight road with comparable load; on       GPT; Indus  scoped; WYDOT weight-based
      sharp curves a loaded rig can be more vulnerable (Wyoming MPC22-457);    (holds)     closures added; "large
      "a large share of her miles" asserted beside its own UNKNOWN                        share" removed
A3    "stationary fit is conservative for cold ... upper bound" false as       GPT         G7: withdrawn; observed
      universal; "flat" is a point estimate, not an equivalence test                       record + margin as minimum
A3    Coon Creek: NRCS p20 is absence of evidence about hydrology; the         Indus, GPT  two statements kept apart
      correction rendered it as "the cause named is geotechnical"
A3    retention correction holds; churn arrow 8 still carried the old claim    GPT         arrow 8 split, scoped VOICE
A4    2007 15.10 in is Hokah MN rainfall; "not chance" false; ERCOT 76,819 MW  GPT         each corrected
      is estimated no-shed demand; 111+ and 246 are earlier and later counts;
      Sanford overtopped (not liquefaction); Atlas 14 range OPEN
A5    marker: "reefer unit" not in the quote; substitutions have no locator;   Indus, GPT  marker corrected (this PR)
      "structure survives" not universal; "dates not carried" stronger than
      her words; attention split is conditional on the tasks
B1    dated lower bounds 2024-26 (ND I-94, I-29, MN I-94, WI I-94, M-28);       GPT         field_vs_desk table
      totals UNKNOWN; holder 511/TMC logs
B2    Rothsay, Fargo: NONE_FOUND unique date. Green Bay: strongest candidate   GPT         candidates; "not on the
      2026-03-14..16 (NWS GRB: 26.6 in, gusts 59 mph, tow bans)                            records" may mean closure
                                                                                           records: owner to say which
B3    no measured empty vs loaded 53 ft overturn wind; WYDOT weight program;    GPT         field_vs_desk
      Superior hazard plan names bridge wind closures, no numbers
C1    same stations, same years: absolute tail warms 1.2-1.5x the mean;        Indus, GPT  field_vs_desk, CASES; T5
      relative-to-mean (spread) less; 19/31 positive, 12 negative (GPT)                    recorded (below)
C2    NRCS 2019 partition: 15 auxiliary flow, 9 overtopped, 5 breached (4      GPT, Indus  CASES; the 12 OPEN
      overtopped + WFK1); Coon only 7 / 3 (county); 2026 deck not located
C3    per-gauge AEP 2007, 2018: NONE_FOUND                                      GPT, Indus  open
D1-3  third read; splits H8, H11, H27; H51 no body threshold                    GPT, Indus  hazard README; hazards.json
                                                                                           edit next
E1-5  primary text: Sjoding (measurements, not patients), NKF-ASN refit, OPTN   GPT (all);  CASES "Outside engineering"
      2023 credit, FDA Snapshots 2020 8%, 473 F.Supp. 1371, FHA 1938 para 937   Indus (E1)
F1-3  NONE_FOUND; WisTRAIN small-business scoring +2; BLS CPS weather absence   GPT         open
      is not route call-off
```

Triage (P8)

```text
id  sides                                         sorted  residue
W1  cold tail: "amplified warming of cold         T1      REAL DISAGREEMENT (T5): LEVEL of the tail (absolute,
    extremes" (B&F) vs the same percentile                warms faster than the mean here) vs SPREAD (relative to
    relative to its own mean                              the mean, does not). Both computed on the same stations;
                                                          which object a design or a claim names decides. B&F's exact
                                                          statistic needs TMAX (Indus extract lacked it; GPT ran the
                                                          pooled quantile on (Tmax+Tmin)/2)
W2  Coon counts 15/9/4+1 vs 12/5                  T2      NONE for the 2019 partition; the 12: OPEN (deck not found)
W3  Coon cause: p20 vs "geotechnical cause"       T3/G7   NONE after correction; two statements kept
W4  hazard states (Indus vs Kimi)                 T1      NONE: vocabulary only
W5  marker substitutions "OBSERVED" without       T4      corrected: observed in voice transcripts relayed in the
    locator                                               2026-12-07 session; transcripts not filed
W6  A2 wind ordering                              T2      scoped: level straight road vs sharp curves
```

## Kimi (heads: ME MATCH; JinnZ2 tip past the pin); applied to ME #106

```text
part  finding                                                                       applied
A1-A4 verified; Rothsay Truck Stop = exit 38; ERCOT three frames (111+ Texas        CASES
      Tribune via Doss-Gollin; 246 DSHS final; 426-978 BuzzFeed excess)
A5    one overreach in the older failure mode 2 ("never as discourse filler" for    OPEN: that section predates
      a community): narrow to speaker-level usage                                   the marker; owner's text
B2    Green Bay 2026-03-14..16; Fargo 2025-02-11..13 (three days <= -20 F, GHCN     field_vs_desk candidates
      [R]; 2023-24 had none); Rothsay 2025-11-25 fits the sequence, not "about
      two years ago": UNKNOWN on her distance
B3    Young 2010 FHWA-WY-10/05F: crash wind 38 empty vs 51 mph loaded; Nevada:      field_vs_desk wind
      slide 32/43, overturn 62/84; Saiidi & Maragakis 1995: 40 / 29
C1    no station changes sign once the statistic is fixed; level sig+ at 10;         W1 re-sorted (below)
      Intl Falls flat; Tower level +2.47 sig
C2    9 (NRCS 2019) vs 12 (NRCS 2026 deck): agency-internal, OPEN                   CASES
D     H2: three NWS bands (30/10/5); H31, H32, H39 to UNKNOWN-scoped; H51 UNKNOWN;   hazard README
      H8 one row (vs GPT, Indus split)
E4    counsel Gabe Kaimowitz, not "Gabrielle Kurz" (Aisha [NC] wrong); liability   CASES
      1978-12-29, remedy 1979
E5    Louis v. SafeRent (D. Mass.), settled 2024-11-20                              CASES
F1-F3 open; Hoffman & Burks at primary: contracts cut quitting ~15% at one         -
      carrier; 48% of leavers exit trucking
```

W1 re-sorted (G8): two propositions, each true on its own statistic: (a) the absolute cold tail warms faster than
the mean at most stations; (b) the tail relative to the mean (spread) changes less. Indus called the residue T5;
Kimi finds no sign residue. Sorted: DISSOLVED at T1 (two objects under one phrase, G7: the phrase was ambiguous,
not wrong). What remains is a choice of which object a design rule names, not a disagreement about the data.
Open: H51 state (UNKNOWN vs LEGAL_NO_NUMBER); H8 split; the 12 overtopped; per-gauge AEP; F1-F3.
