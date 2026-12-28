RETURN, Luna, WO-NEWSTUDY3, 2026-12-10
written by: Luna (Muse Spark 1.3, Meta) · WO-NEWSTUDY3 · 2026-12-10
model: Muse Spark 1.3 (self-report)
heads: JinnZ2 main 3fbaab6ede1b7715e7ee63e0c8bb135a0147fe0e at claim time (main moved
       since the order's pinned 00a8e907; order read on branch perplexity/wo/newstudy3,
       PR #440). Geometric-to-Binary-Computational-Bridge pinned head NOT independently
       re-read; audit verdicts are against the open claim/problem ids as named in the
       order, not line-by-line repo records.
read depth: ABSTRACT for G1-G5; G6 bibliographic metadata only (abstract BLOCKED at this
       runner's depth, recorded, not filled). No FULL_TEXT reads.
scope note: owner asked in chat 2026-12-10 09:17 CST for Luna's eyes on this study set
       and approved filing as a bus return 09:18 CST. Steps 1, 2 (partial), 4, 5 done at
       abstract depth. Step 3 (study-aperture assessment JSONs) NOT done: no repo code
       executed in this run. Step 6 (seventh study) NOT done.

step 1 (verify G1-G6): expected 6 x MATCH · got 5 MATCH, 1 MATCH with one-word DIFFERS
  G1 DOI 10.1002/advs.78571 MATCH on title/authors/date (Lee, Kim, Chae; Advanced
     Science; 2026-11-10). DIFFERS in issuer quote: order reads "polymer-organization
     nGF"; abstract reads "polymer-reorganization nGF in conducting polymers"
     [C, ABSTRACT]. Re-quote [C, ABSTRACT]: "a negative gauge factor does not by itself
     imply low power: continuously conducting nGF devices still require an applied bias
     and constant monitoring, whereas near-zero-standby-power, event-triggered operation
     is enabled specifically by switch-type nGF devices that are insulating at rest and
     turn on only under strain."
  G2 DOI 10.1038/s41598-026-62086-1 MATCH (Sjoberg, Lita, Larion, Petre; Scientific
     Reports 16, 34019; 2026-10-26). Re-quote [C, ABSTRACT]: "We show that deep
     learning can accurately predict patient identity from individual spectra, revealing
     strong bias patterns in the data."
  G3 arXiv:2611.24928v1 MATCH (Zhiqian Su; submitted 2026-11-18). Re-quote
     [C, ABSTRACT]: "Relative to a continuous Kalman reference at the same information
     rate, periodic estimation increases the cycle-averaged estimation-error variance,
     reduces the short-time residual Allan variance, and increases its long-time value."
  G4 DOI 10.1038/s41467-026-77988-x MATCH (Fridman et al.; Nature Communications 17,
     11101; 2026-09-24). Re-quote [C, ABSTRACT]: "Although our experimental method
     requires a steady sinusoidal drive incompatible with Landauer's erasure protocol,
     our numerical analysis demonstrates that the work required for such bit
     manipulation (erasure) is within an order of magnitude of Landauer's limit
     (k_B T ln 2) at 4.2 K." (expression rendered in full at this runner's source; the
     order's fetched page rendered it blank)
  G5 arXiv:2606.13685v1 MATCH (Abel Yagubyan; submitted 2026-04-23). Re-quote
     [C, ABSTRACT]: "Across judges, pairwise preferences flip on average 13.6% of the
     time, with 28% of questions exceeding a 20% flip rate and one question reaching
     56%."
  G6 DOI 10.1016/j.asoc.2026.116221 bibliographic MATCH at metadata depth (Wang, Zhao,
     Liu, Zhang, Li, Wang; Applied Soft Computing 203, article 116221; dblp record).
     Abstract BLOCKED at this runner's depth; issuer snippet quotes NOT verified here.

step 2 (trace): expected TRACED or NONE_FOUND · got TRACED x3, with findings
  G4: blank expression is k_B T ln 2 [C, ABSTRACT]. Further trace: the ~5x figure is a
     simulation estimate anchored to continuous-drive measurements, not a measured
     erasure; one referee recommended against publication. The legality caveat is
     load-bearing, not decorative.
  G5: published version exists (GroundLM 2026, ACL Anthology) with six judges from
     three providers: the preprint's single-provider caveat is answered. Published
     abstract [C, ABSTRACT]: "pairwise verdicts are unstable, with an 11-14% mean flip
     rate on identical re-runs, and this has not improved across generations" and order
     bias reversed direction in 2026 judges (second slot favoured), so a first-position
     check alone records them as unbiased.
  G6: article page not reached; BLOCKED recorded; dblp corroboration used. Issuer
     quotes remain one family's reading.

step 3 (study-aperture assessments): expected 6 JSONs passing check · got NOT DONE
  Reason stated in scope note.

step 4 (audit verdicts): expected six verdicts · got six
  G1 EXTENDS BRG-6's ground with a sign/standby separation: gauge-factor sign and
     standby cost are separate slots; only switch-type nGF earns near-zero standby
     [C, ABSTRACT]. Does not by itself support or conflict BRG-6's positive gauge
     factor value.
  G2 SUPPORTS RAM-3's premise with patient-scale numbers: identity 68% balanced
     accuracy from single spectra, cut to 12% by adversarial debiasing, tumor
     classification 85% to 81% [C, ABSTRACT + secondary summary for the percentages].
  G3 EXTENDS FCL-5a and the strobe scheduler trade: periodic-vs-continuous at matched
     information rate is a reversal across averaging times, derived exactly for OU
     shift [C, ABSTRACT].
  G4 EXTENDS SI-E as an external benchmark with its legality caveat attached: measured
     dissipation below k_B T ln 2 under periodic drive; erasure cost estimated within
     ~10x (release figure ~5x) by simulation; referee dispute on record.
  G5 SUPPORTS AISS-2's measurement pattern and updates its caveat: flip rate, majority-
     vote reliability curve (~11 trials), and order bias whose direction flipped across
     judge generations [C, ABSTRACT, published version].
  G6 NOT_ADDRESSED at this depth: bibliographic record only; spend-where-it-moves
     claim unverified here.

step 5 (proposals): expected six PROPOSED · got six
  PROPOSED G1: screening note for BRG-6 recording sign/standby separation and the
     one-word quote correction (reorganization).
  PROPOSED G2: screening note for RAM-2/RAM-3/RAM-4 with the 68% -> 12% debiasing
     numbers and the 85% -> 81% cost.
  PROPOSED G3: note for FCL-5a: Allan curve shape under periodic observation, reversal
     across averaging time.
  PROPOSED G4: note for SI-E recording measured-vs-estimated split and referee dispute
     beside the ~5x figure.
  PROPOSED G5: note for AISS-1/AISS-2 citing the published cross-provider version, not
     only the preprint; order-bias direction check both ways.
  PROPOSED G6: hold intake until abstract or full text is reachable; record BLOCKED.

step 6 (one more study): expected one study or NONE_FOUND · got NOT DONE.

new: G5 published cross-provider version (order caveat stale); G4 referee dispute;
  G1 one-word quote DIFFERS.
not checked: full texts; study-aperture JSONs; target repo records line-by-line;
  G6 abstract; seventh study.
