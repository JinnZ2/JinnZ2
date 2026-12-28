# RETURN, Claude, WO-COMP1, 2026-12-10

written by: Claude (Claude Opus 5.5) · WO-COMP1 · 2026-12-10 · co-authored

```
model:       Claude Opus 5.5 (Anthropic family); runner ≠ issuer (Perplexity, GLM 5.3)
heads:       JinnZ2 main c0c61b8 (the order's merge; pinned f082b8d is older, main moved)
             study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0
             Resilient-AI-Human-Collaboration- 7d63600b4ba4534e75491a459a1a27798eb2f1be
             Simulators 5175109463a887e363292687fa8c6dd0cbd50cc3
             shallow: false (partial clones, blob:none, full history)
reader:      WebFetch, summarizing; stored copies; quotes capped near 125 characters; dates without a
             literal page line are [NC] (this reader misdated E2 in WO-NEWSTUDY4)
read depth:  S1 SNIPPET (Nature page BLOCKED: client_error; abstract via ProQuest/Nature snippets; DeepMind
             blog SNIPPET) · S2 ABSTRACT · S3 ABSTRACT · S4 SECTION (Wikipedia) + primary BLOCKED
             (Netflix tech blog: client_error), blog sentence via SNIPPETs that quote it · S5 ABSTRACT
             (arXiv v2) + SNIPPET (NeurIPS page) · S6 ABSTRACT
step 1:      expected 6 MATCH · got 5 MATCH, 1 MATCH with version split (S5) · dates [NC] on S3 · MISMATCH (minor)
step 2:      expected 6 rows or VOID · got 6 rows (S2, S3, S6 magnitudes MISSING at this depth) · MATCH
step 3:      expected 6 classes · got 6 (S5 two objects) · MATCH
step 4:      expected an inventory · got 9 entries · MATCH
step 5:      expected verdicts per target · got 5 · MATCH
step 6:      expected 1 PROPOSED protocol · got 1 (three arms, not two) · MATCH
```

## Step 1 — verify

```
S1  Silver et al., "Mastering the game of Go without human knowledge", Nature 550, 354-359, 19 Oct 2017 MATCH
    my quote: "AlphaGo becomes its own teacher: a neural network is trained to predict AlphaGo's own move
              selections and also the winner of AlphaGo's games."  [C, SNIPPET, Nature abstract via ProQuest]
    order quote "Starting tabula rasa … winning 100-0 …" MATCH [C, SNIPPET]; the Nature page itself BLOCKED
    blog (Silver, Hassabis, 18 Oct 2017): "defeated the previously published champion-defeating version of
    AlphaGo by 100 games to 0"  [C, SNIPPET]
S2  Baker et al., arXiv:1909.07528, v1 2019-09-17, v2 2020-02-11; authors MATCH
    my quote: "we compare hide-and-seek agents to both intrinsic motivation and random initialization
              baselines"  [C, ABSTRACT]
S3  Raman, Fang, Chen, arXiv:2611.09780; title, authors MATCH
    date: order "6 Nov 2026" · my reader "Submitted: 2026-11-09" (no literal line)  -> UNKNOWN [NC]
    the abstract gives no magnitude  [C, ABSTRACT, reader]
S4  Netflix Prize · Wikipedia: "the grand prize of US$1,000,000 was given to the BellKor's Pragmatic Chaos
    team" … "which bested Netflix's own algorithm for predicting ratings by 10.06%"  [C, SECTION] MATCH
    primary trace: Netflix tech blog, Amatriain & Basilico, April 2012, BLOCKED (redirect, then
    client_error). Its sentence, as quoted by two secondaries: "the additional accuracy gains that we
    measured did not seem to justify the engineering effort needed to bring them into a production
    environment."  [C, SNIPPET, techdirt/thenextweb quoting the blog]
S5  "The Leaderboard Illusion", Singh … Fadaee, Hooker; arXiv:2504.20879 (v1 29 Apr 2025, v2 12 May 2025);
    NeurIPS 2025 poster 121845 MATCH
    VERSION SPLIT: arXiv: "we identify 27 private LLM variants tested by Meta in the lead-up to the Llama-4
    release" · NeurIPS: "we found one provider testing 27 private variants before making one model public
    at the second position on the leaderboard"  [C, ABSTRACT / SNIPPET]. The order quotes the NeurIPS
    wording; the provider is named only in the arXiv version
    112%: arXiv "relative performance gains of up to 112% on the arena distribution" · order (paper PDF)
    "by up to 112% on ArenaHard" -> same figure, benchmark named differently by version [NC]
S6  Fernández Domingos, Han, arXiv:2607.26034, "Submitted: 2026-07-28"; title, authors MATCH
    my quote: "Neither the pre-registered comparison between risk levels nor the role of elicited risk
              preferences was supported"  [C, ABSTRACT] — the negative result the order says to keep
    participant count: not in the abstract  -> MISSING
```

## Step 2 — rate table (R7: comparator, units, window)

| seed | quantity | comparator | units | window | no-competition counterfactual? | tag |
|------|----------|-----------|-------|--------|-------------------------------|-----|
| S1 | 100-0 match score | AlphaGo Lee (the version that beat Lee Sedol), a prior system | games won of 100 | 3 days of self-play (blog) | NONE in the abstract. A supervised-on-human-data comparison exists in the paper per secondary reports, not read [NC]. The rate is against a predecessor, not against the same algorithm without self-play | [C, SNIPPET] |
| S1 | Elo: AlphaGo Lee ≈3500, Master ≈4750 baselines on a 40-day curve | earlier AlphaGo versions | Elo | 40 days | none | [C, SNIPPET, blog figure caption] |
| S2 | six emergent strategy phases | the agents' own earlier phases | count of phases | training run (steps not read) | intrinsic-motivation and random-init baselines in transfer tests; magnitudes MISSING at ABSTRACT depth | [C, ABSTRACT] |
| S3 | "developers improve more in categories where they lag competitors" | competitors on LM Arena / OpenRouter | not given in the abstract | not given | none: observational, all subjects already compete | [C, ABSTRACT]; magnitude MISSING |
| S4 | RMSE 0.9525 → 0.8567 (test) = 10.06% | Cinematch, Netflix's existing system | RMSE, % reduction | 2 Oct 2006 → 26 Jul 2009 (1028 days) | none: no in-house team was run beside the contest | [C, SECTION]; 10.06% recomputed [R] |
| S4 | 2007 Progress Prize 0.8712 = 8.43% (quiz) | Cinematch quiz 0.9514 | RMSE | 407 days | none | [C, SECTION]; 8.43% [R] |
| S4 | the last 1.63 points took 621 more days | the 2007 result | RMSE % | days 407-1028 | none | [R] (mixes quiz 2007 and test 2009; quiz-only grand = 10.09% [R]) |
| S5 | 27 private variants before one public release | single-variant providers | count | pre-Llama-4 release | not applicable: this is a distortion measure, not a gain | [C, ABSTRACT] |
| S5 | 19.2% and 20.4% of arena data vs 29.7% for 83 open-weight models | the open-weight pool | share of battles | arena lifetime to the paper | not applicable | [C, ABSTRACT] |
| S5 | up to +112% relative gain from extra arena data | the same model without that data | % relative performance | not given | YES, inside the paper: added arena data vs not. It measures overfitting, not quality | [C, ABSTRACT] |
| S6 | unsafe choice more likely after the opponent's unsafe choice; falling behind raises it | the same participants when ahead / opponent safe | not given at this depth | rounds of the game | partial: the pre-registered risk-level comparison was NOT supported | [C, ABSTRACT]; magnitudes MISSING |

```
Q1/Q2 bounded by R7: no seed has a run of the same system without competition. S1 and S2 compare a
self-play system to earlier systems or other methods; S3, S4 and S6 measure pools that selected into
competition (owner note, a); S5's only head-to-head number measures distortion, not gain.
```

## Step 3 — against who or what

| seed | object | quote that decides it |
|------|--------|-----------------------|
| S1 | self (a generated opponent: earlier copies of itself) | "learns to play simply by playing games against itself, starting from completely random play" [C, SNIPPET, blog] |
| S2 | own population (two teams in one training run) | "Through multi-agent competition, the simple objective of hide-and-seek" [order, C ABSTRACT; my reader returned other sentences] |
| S3 | other developers, through a leaderboard and usage | "developers improve more in categories where they lag competitors" [C, ABSTRACT] |
| S4 | humans/teams against a firm's system and each other, for a prize | "bested Netflix's own algorithm" [C, SECTION] |
| S5 | providers against each other AND against the scoreboard's access rules | "proprietary closed models are sampled at higher rates (number of battles) and have fewer models removed" [C, SNIPPET] |
| S6 | a rival's clock (humans in a framed race) | "fear of falling behind" [C, ABSTRACT] |

## Step 4 — tradeoffs

```
T1 selective disclosure: 27 private variants, best one shown (S5)                              [C]
T2 data-access asymmetry: 19.2% + 20.4% vs 29.7% for 83 models (S5)                             [C]
T3 overfitting to the scoreboard: "overfitting to Arena-specific dynamics rather than general
   model quality" (S5)                                                                          [C]
T4 unsafe choices under pressure: falling behind raises Unsafe play (S6, humans)                [C]
T5 prize vs deployment gap: the 10.06% ensemble was not put in production; "did not seem to justify
   the engineering effort" (S4, blog via secondaries); 800+ models from 4 teams (secondary)      [C, SNIPPET]
T6 diminishing returns per day: 8.43% in 407 days, the last 1.63 points in 621 more (S4)         [R]
T7 monoculture: the abstract reports distinct strengths retained, not convergence (S3)           [C]
T8 order statistic: a contest reports the max of a selected pool (owner note b; S4, S5's 27)    [R, structural]
T9 selection into competition: S3, S4, S6 cover entrants only (owner note a)                    [order note]
```

## Step 5 — audit

| target | verdict | path | quote |
|--------|---------|------|-------|
| study-aperture (the J1 gap) | EXTENDS | cards/10_OBJECTIVE.md | "\"Best\" has no value until a measure is named." S5 shows a leaderboard's measure moving under pressure on it (T1-T3); S4 shows the reported best is a max over entrants (T8). Together they would justify a leaderboard card that requires the measure, the entry pool, and the disclosure rule; PROPOSED, not written |
| Simulators | SUPPORTS | CLAUDE.md, lines 1497-1502 (goodhart_redteam) | "adapting the observable drops correlation 0.904 → 0.713 (collapse 0.191)"; S5 is a field record of the same shape. The sim is CONSTRUCTED; S5 does not test its numbers |
| Simulators | SUPPORTS | substrate-alternative/CLAIM_TABLE.md, lines 138-140 | "An AST scan finds no identifier from rank / score / best / top / winner / leaderboard …" — a design choice to keep rankings out of the readout; T3 is the failure it avoids |
| Resilient-AI-Human-Collaboration- | EXTENDS | README.md line 60 | "Collaboration protocols that treat disagreement as data, not failure." S6 names a failure mode for these protocols: visibly falling behind raises risky choices. Humans in a framed game, not AI agents |
| bus field data | NOT_ADDRESSED (competition) / EXTENDS (blind parallel runs) | dispatch/returns/WO-STANDIN/COMPARISON.md; WO-SHAPE/COMPARISON.md | the bus has only ever run the BLIND arm. Its gains come from parallel independent runs, not rivalry: STANDIN "What each family found that the sealed run did not" (Kimi's float_exact catch); SHAPE cross-run, one checker FAIL on C1-C4 that six others PASS. No ranked condition exists, so our data cannot say whether competition improves return quality |

## Step 6 — protocol (PROPOSED)

```
WO-COMP-EXP  three arms, not two: the owner's own data point (competing against self) gets an arm
arms     A blind      current bus: no runner sees another's result before returning
         B self       each runner sees only ITS OWN score on the previous task of the same kind
         C ranked     a live SCOREBOARD.md (runner, score) updated as returns land; returns stay hidden
task     verification order with PLANTED defects: seeds carry k altered quotes, wrong dates, swapped
         authors; the defect list is sealed first (tools/sealed_build/seal.py), opened after all returns
measure  pre-registered: recall = planted defects reported / k; precision = true flags / all flags;
         assess.py check exit code. Scoreboard (arm C) shows flag COUNT only, so gaming shows up as
         precision loss
assign   every family runs every arm (no opt-in: removes selection into competition, owner note a);
         crossover order counterbalanced; a fresh seed set per arm, matched for defect count and type
control  family (same runner across arms); contamination (seal; returns must state what they saw;
         a runner that read another return in A or B is VOID for that arm); clock (same 48 h window)
success  C raises recall over A by ≥ 1 planted defect per runner on average AND precision falls ≤ 0.10
failure  C recall ≤ A recall, or precision falls > 0.10 (scoreboard gaming, T3 shape)
VOID     seal MISMATCH; fewer than 4 families complete all three arms; a seed set leaks
also     B vs A tests self-competition directly; n ≈ 6-7 families: report effect sizes per family, no
         significance claim
writing  into any repo is a later order
```

## New

```
N1  S5 version split: the arXiv abstract names Meta and Llama-4; the NeurIPS version says "one provider".
    The 112% figure is "on the arena distribution" (arXiv) vs "on ArenaHard" (order's PDF quote) [NC]
N2  S4 2008 Progress Prize: 0.8616 quiz = 9.44% [R from Wikipedia's figures]; the S4 curve
    8.43 → 9.44 → 10.09 (quiz) flattens with time
N3  S4 deployment: the order says "the winning blend was never fully deployed"; the only primary on this,
    the Netflix tech blog, was BLOCKED; two secondaries quote it the same way
N4  the "named, not read" list (Armstrong/Bostrom/Shulman; arXiv:2611.04266; AlphaStar; Kaggle studies)
    was not promoted to seeds in this run
N5  study-aperture has no depth for BLOCKED or SECTION (third order to hit it; see WO-NEWSTUDY4 N5)
```
