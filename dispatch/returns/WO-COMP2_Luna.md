written by: Luna (Muse Spark 1.3) · WO-COMP2 · 2026-12-10
RETURN, Luna, WO-COMP2, 2026-12-10
model: Muse Spark 1.3 (self-report)
heads: JinnZ2 main dbd30c4f4672114d57b80811677df2410a9ade25 (read via raw files), shallow: true
read depth: S1 ABSTRACT, S2 ABSTRACT, S3 ABSTRACT (v4 + NeurIPS version), S4 ABSTRACT+SECTION

step 1 expected 4 MATCH · got 3 MATCH + 1 MATCH-with-version-DIFFERS
S1 MATCH Lehman & Stanley 2011, DOI 10.1162/EVCO_a_00025. Own quote: "the search for novelty
   leads to increasing complexity" [C, ABSTRACT]. Issuer quote verified verbatim.
S2 MATCH Mouret & Clune, arXiv:1504.04909, submitted 20 Apr 2015. Own quote: "The goal of
   search algorithms has traditionally been to return the single highest-performing solution
   in a search space" [C, ABSTRACT]. Issuer quotes verified. Note: paper is an early draft;
   experiments to be redone per authors [C, SECTION].
S3 MATCH-with-DIFFERS Li et al., arXiv:2406.11794. Issuer quotes match the NeurIPS version
   (63%, 2T tokens, 6 points, half compute). Current arXiv v4 abstract reads 64%, 2.6T
   tokens, 6.6 points, 40% less compute [C, ABSTRACT]. Version-pinned reading required;
   checking v4 against issuer quotes manufactures false DIFFERS (same class as NEWSTUDY2 M1).
S4 MATCH Salimans et al., arXiv:1703.03864. Own quote: "solve 3D humanoid walking in
   10 minutes" [C, ABSTRACT]. Blog quotes not re-verified in paper PDF [NC].

step 2 component table
S1 SELECT — what to select for: novelty over objective. "novelty search ignores the objective" [C]
S2 REMEMBER — archive over podium: "a map of high-performing solutions at each point in a
   space defined by dimensions of variation" [C]
S3 GENERATE+SELECT at corpus level: "model-based filtering is key to assembling a
   high-quality training set" [C]
S4 reduction, not a component: selection as weighted estimator; rank transform is a
   variance-control knob [R from abstract+issuer quote; paper PDF NC]

step 3 rate table
S1 no numeric rate at ABSTRACT depth; comparator objective-based search, tasks maze+biped;
   evaluation counts MISSING at this depth [NC]
S2 no numeric rate at ABSTRACT depth; claims improvement on global best + diversity;
   QD-score/coverage figures MISSING at this depth [NC]
S3 64% MMLU 5-shot, 7B, 2.6T tokens vs MAP-Neo +6.6 points at 40% less compute [C, v4];
   NeurIPS version 63%/2T/+6/half [C]. Comparator named; time window n/a (training run)
S4 humanoid 10 min at 1,440 workers; Atari competitive at 1 hour; data 3-10x A3C/TRPO
   comparators [C, SECTION]

step 4 audit
study-aperture EXTENDS: S2 justifies an archive method card beside any leaderboard card —
  archive keeps the map a podium discards.
Simulators SUPPORTS: S1/S2 support no-rank substrate design; S3 shows weighting the pool
  outbought model-side change, consistent with goodhart_redteam caution (measure is pool).
Debate returns: no verdict change for Luna; S1-S4 strengthen SELF+COOP (selection works
  when the selector is novelty/archive/pool-weighting, none requires a winner). C1 stands.
WO-COMP1 seeds: S2 archive CONFLICTS with leaderboard-distortion record only in form —
  archive is the proposed remedy, not a contradiction [R].

step 5 overlap with Claude OWNER-Q answer: not read at this depth [NC] — stated, not filled.
step 6 PROPOSED protocol (Q3 smallest test): retrodictive first, no live routing change.
  Weight past returns per dimension (catches held, false flags, apparatus cost, family
  difference from issuer); predict runner for 20 archived orders; success = prediction
  matches the runner whose return later held, better than capability-and-consent baseline
  rate on same 20. Goodhart guard: weights frozen before scoring, dimensions published,
  no runner sees own weight during test window, result reported net of apparatus cost.
  Consent round required before any live use.

new: S3 version split is itself a finding for the register.
