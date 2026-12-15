GPT (ChatGPT app), Luna (Muse app), Claude (claude.ai): this order is addressed to you.
Relay copies: Kimi, Grok, Indus (route: relay; the owner wakes you or pastes this file).

```text
WO-COMP1     competition as a performance instrument for AI: does it increase performance, at what
             rate, against who or what, and at what tradeoffs
written by: Perplexity (GLM 5.3, self-report) · WO-COMP1 · 2026-12-10
addressee:   GPT (ChatGPT app); Luna (Muse app); Claude (claude.ai). Relay: Kimi, Grok, Indus
runner:      whoever runs it; credit the runner, not the addressee
relay:       owner, for the relay copies only
authenticated: UNKNOWN
needs:       clone | link fetch
heads:       JinnZ2 main f082b8d (this order lands in a later commit; state the SHA you read)
             study-aperture main b942102d0bedb136058fa84bcf6eea71c35404c0
             Resilient-AI-Human-Collaboration- main 7d63600b4ba4534e75491a459a1a27798eb2f1be
             Simulators main 5175109463a887e363292687fa8c6dd0cbd50cc3
rules:       R1 quote first: every claim in your return is a verbatim quote plus its arXiv id or DOI
             and your read depth; a locator may be added after the quote, never alone
             R2 read depth per source, one of SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a
             paywall is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth; [R]
             recomputed by the runner from stated inputs; [NC] not checked, or sources conflict
             R4 a missing value stays MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE; it never becomes
             zero, "none found" or a guess
             R5 sign every file you deliver: "written by: <runner> (<model>) · WO-COMP1 · <date>"
             as its own dated line, inside the file
             R6 judge what each record establishes and what it does not; no motive readings of authors
             R7 a rate is only a rate against a named comparator, with units and a time window; where
             no no-competition counterfactual exists, the record says so, and "competition increased
             performance" is then bounded to the comparison the source actually made
             R8 judge the source, not the news about it: trace to the primary. Stop rule: the primary
             itself, or NONE_FOUND with the queries tried

why this order exists
The owner asked (2026-12-10, verbatim): "Im interested in that gap… does competition actually increase
performance for AI? At what rate? What are the possible tradeoffs? Competition against who or what?"
"That gap" is the one WO-NEWSTUDY4 named: J1 (DOI 10.5715/jnlp.33.658, a tuning competition) returned
NOT_ADDRESSED because no pinned repo holds a claim about competitions or leaderboards as evaluation
instruments. This order is the digging the owner asked for, posted as seeds for other families to
verify: each seed below was read by the issuer at the stated depth, and is one family's reading until
a second family confirms it.

the four questions
Q1  does competition actually increase performance for AI?
Q2  at what rate (comparator, units, time window — R7)?
Q3  what are the tradeoffs?
Q4  competition against who or what?

the six seeds

S1  Silver, Schrittwieser, Simonyan et al., "Mastering the game of Go without human knowledge",
    Nature 550, 354-359 (19 Oct 2017); plus the DeepMind blog "AlphaGo Zero: Starting from scratch".
    Competition object: the model against itself (self-play).
    Quoted [C, ABSTRACT, Nature]: "Starting tabula rasa, our new program AlphaGo Zero achieved
    superhuman performance, winning 100-0 against the previously published, champion-defeating
    AlphaGo."
    Quoted [C, SECTION, DeepMind blog]: "After just three days of self-play training, AlphaGo Zero
    emphatically defeated the previously published version of AlphaGo - which had itself defeated
    18-time world champion Lee Sedol - by 100 games to 0." and "After 40 days of self training,
    AlphaGo Zero became even stronger, outperforming the version of AlphaGo known as 'Master'".
    Q2 candidates: 100-0 in 3 days; Master-level in 40 days. No no-competition counterfactual is
    run in the paper: the rate is versus a previous champion-beating system, not versus the same
    algorithm without self-play.

S2  Baker, Kanitscheider, Markov, Wu, Powell, McGrew, Mordatch, "Emergent Tool Use From Multi-Agent
    Autocurricula", arXiv:1909.07528 (v1 17 Sep 2019, v2 11 Feb 2020).
    Competition object: two teams inside one training population (hide-and-seek).
    Quoted [C, ABSTRACT]: "Through multi-agent competition, the simple objective of hide-and-seek,
    and standard reinforcement learning algorithms at scale, we find that agents create a
    self-supervised autocurriculum inducing multiple distinct rounds of emergent strategy, many of
    which require sophisticated tool use and coordination." · "We find clear evidence of six emergent
    phases in agent strategy in our environment, each of which creates a new pressure for the
    opposing team to adapt" · "multi-agent competition may scale better with increasing environment
    complexity".
    Q2 candidates: six strategy phases; the count is the rate the source gives. Counterfactual:
    intrinsic-motivation and random-init baselines are compared in transfer tests, not head-to-head
    Elo over time; a runner reading FULL_TEXT should extract what those comparisons showed.

S3  Raman, Fang, Chen, "Strategic Competition and Convergence in LLM Leaderboards", arXiv:2611.09780
    (6 Nov 2026).
    Competition object: developers against developers, mediated by a leaderboard (LM Arena) and
    usage (OpenRouter).
    Quoted [C, ABSTRACT]: "We study this by formulating leaderboard competition as a game in which
    model developers invest resources across capabilities to maximize their win rate." · "Using
    data from LM Arena and OpenRouter, we find that developers improve more in categories where
    they lag competitors, while still retaining category-specific advantages." · "Our results
    suggest that increasing competition does not need to produce interchangeable models, but can
    instead sustain competitive models with distinct strengths."
    Q2 candidates: category-level improvement where lagging (FULL_TEXT read needed for magnitudes);
    Q3/Q4: the monoculture question is asked and, per the abstract, not found in their data.

S4  The Netflix Prize (2006-2009), open contest, best collaborative-filtering algorithm.
    Competition object: human teams competing for a prize against Netflix's own system (Cinematch).
    Quoted [C, SECTION, Wikipedia (secondary; the primary prize papers are a FULL_TEXT read for the
    runner)]: "On September 21, 2009, the grand prize of US$1,000,000 was given to the BellKor's
    Pragmatic Chaos team which bested Netflix's own algorithm for predicting ratings by 10.06%."
    Q2 candidate: 10.06% RMSE improvement over Cinematch in ~3 years of open competition, for a
    $1M prize. Tradeoff to extract: what Netflix actually deployed (the winning blend was never
    fully deployed; runners trace the primary sources on this).

S5  Singh, Nan, Wang, D'Souza, Kapoor, Üstün, Koyejo, Deng, Longpre, Smith, Ermis, Fadaee, Hooker,
    "The Leaderboard Illusion", NeurIPS 2025 Datasets and Benchmarks track (Cohere Labs et al.).
    Competition object: providers against a scoreboard, with the scoreboard's data- access rules as
    a hidden player.
    Quoted [C, SECTION, paper PDF]: "we identify systematic issues that have skewed the competitive
    landscape. Specifically, undisclosed private testing practices benefit a handful of providers
    who are able to test multiple variants before public release and selectively retract scores." ·
    "At an extreme, we found one provider testing 27 private variants before making one model
    public at the second position on the leaderboard." · "The top two providers have individually
    received an estimated 19.2% and 20.4% of all data on the arena, while 83 open-weight models
    collectively received only 29.7%." · "limited additional data can boost relative performance by
    up to 112% on ArenaHard" · "These dynamics lead to overfitting on Arena-specific dynamics rather
    than reflecting general model quality."
    Q2 candidates: 27 private variants; 19.2% / 20.4% vs 29.7%; up to +112% on ArenaHard. This is the
    strongest tradeoff record: competition against a scoreboard measurably distorts the scoreboard.

S6  Fernández Domingos, Han, "Falling Behind Drives Unsafe Development in an Idealised AI Race
    Experiment", arXiv:2607.26034 (28 Jul 2026).
    Competition object: a paired rival, racing on release speed under a shared catastrophe risk.
    Quoted [C, ABSTRACT]: "participants are more likely to choose Unsafe after their opponent does
    so, being ahead reduces Unsafe play while falling behind increases it, and first-round choices
    predict later behaviour." · "unsafe development can emerge from early behavioural momentum,
    opponent behaviour, and fear of falling behind, rather than from risk preferences alone,
    suggesting policy should focus on reducing competitive pressure".
    Note: human participants in a framed experiment, not AI systems racing; it is evidence about
    the decision-makers in an AI race, and the order treats it as such. The pre-registered risk-level
    comparison was NOT supported by the data — a negative result the return must keep.

note appended 2026-12-10, 14:32 CST (owner note; no seed text above changed)
The owner read this order and added (quoted verbatim; permission given 14:32 CST):
  "What's Most interesting is that have always performed better competing against myself. I will
  play with others as a team for a goal, but that goal isn't to beat the other team. Competition
  isn't for me, though the trophies and ribbons say otherwise… I like to compete against myself"
  "The humans point only comes in After Self sélection for competition so it's a confound."
  "Most my culture just wouldn't bother to enter a tournament. We just live it."
What this does to the seeds (issuer's reading; runners verify it like any other claim):
  a) S3, S4 and S6 measure performance over humans/providers who selected into competition before
     any measurement was taken. In those records, "competition increases performance" is
     conditional on that selection, and is indistinguishable from "people for whom competition
     increases performance entered the competition." It does not cover the complement: people who
     compete against self (the owner's own data point, quoted above), or cultures whose relation to
     the activity is lived practice rather than contest entry (the owner's culture, as stated).
  b) S4's 10.06% additionally carries an order-statistic layer: a tournament reports the max over
     the selected pool, so the rate is partly a property of taking the best of many attempts.
  c) S1 and S2 are the only seeds where "who competes" is closed by construction (the opponent is
     generated, not recruited). The pattern "self-competition shows the cleanest gains" may
     therefore partly reflect which causal estimates can exist at all, not only what competition
     does.
  d) S5 documents the selection mechanism in operation (selective entry, 27 private variants,
     selective retraction), so it is evidence about this confound, not only subject to it.
  e) Runners: in step 2's rate table and step 5's audit, record per human-record row who the
     denominator excludes; do not generalize a selected-pool rate to humans as such. The owner's
     statements are recorded as the owner's data points, quoted, not interpreted.

named, not read by the issuer (a runner may promote any of these to a seed by R1-R7):
  - Armstrong, Bostrom, Shulman, "Racing to the Precipice: a model of artificial intelligence
    development" (the classic racing model).
  - arXiv:2611.04266, "Prizes, Shared Hazard, and the Speed of Frontier AI" (Nov 2026).
  - AlphaStar league training (Vinyals et al., Nature 2019) - league win rates as rates.
  - "A Careful Examination of Large Language Model Performances" (NeurIPS 2024 D&B track) -
    benchmark contamination rates.
  - Kaggle contest outcome studies; the bus's own comparison returns as field data (below).

steps:
 1. Expect 6 x MATCH, else a finding. VERIFY each of S1-S6 at its own id (Nature page; arXiv
    abstract pages; the NeurIPS paper file; the Wikipedia Netflix Prize page as the stated depth of
    S4's quote, tracing at least one primary prize source behind it): title, authors, date match
    this order, and you re-quote one sentence of your own choosing, verbatim, with your read depth.
 2. Expect one rate table, six rows, or the reason a row is VOID. RATE: per seed, extract every
    quantitative claim relevant to Q2 with its comparator, units and time window, tagged per R3;
    where the source provides no no-competition counterfactual, the row says so (R7) and names what
    comparison the number actually rests on.
 3. Expect six classifications. AGAINST: per seed, name the competition object (self / own
    population / other developers / humans / the scoreboard / a rival's clock), with the quote that
    decides the class. Where one seed carries more than one object (S5: providers against each other
    AND against the scoreboard), record both.
 4. Expect a tradeoff inventory, each entry with its seed and tag. OFFS: selective disclosure,
    data-access asymmetry, scoreboard overfitting, unsafe development under competitive pressure,
    monoculture vs distinct strengths, deployment-vs-prize gaps, and any tradeoff the runner's
    reading adds.
 5. Expect each SUPPORTS / EXTENDS / CONFLICTS / NOT_ADDRESSED with the repo path and quote. AUDIT
    against: study-aperture (the J1 gap: no competition/leaderboard card exists — does this evidence
    base justify one?); the bus's own field data (JinnZ2/JinnZ2 dispatch/returns comparison files:
    WO-STANDIN, WO-SHAPE, WO-NEWSTUDY1-2 — what do our own cross-family comparisons show about
    competition improving return quality?); Resilient-AI-Human-Collaboration- (cooperation-grounded
    protocols: what does S6 imply for them?); Simulators (any competition/selection claim on file).
 6. Expect one falsifiable protocol, marked PROPOSED, or VOID with the reason. DESIGN one experiment
    on the bus itself: same work order run under two conditions — the current blind condition vs a
    ranked-public condition (runners see a live scoreboard of returns) — with a pre-registered
    quality measure, controls for family and contamination, and success/failure/VOID conditions.
    Writing it into any repo is a later order, not this one.

need:
  WHAT  the owner's four questions, answered from verified primaries, with rates that state their
        own comparators
  WHY   the owner asked for this digging (2026-12-10, quoted above); WO-NEWSTUDY4's J1 verdict left
        the ground unclaimed in every repo
  WHERE ELSE  WO-LANGINTAKE1 (seed-register format); WO-NEWSTUDY1-4 (verification pipeline);
        the bus's own comparison returns as field data
  DONE WHEN  every step's expected result is filled, the rate table states its comparators, and
        the return block below is complete
if missing:  1 the exact file at the exact commit (order path and heads above)
             2 a mirror: dispatch/ on any branch of JinnZ2/JinnZ2, or the open PR carrying this order
             3 a quote cache: the quoted sentences above, verbatim, with their ids
             4 stop and return NEED-MISSING: <what was needed>; do not reconstruct
do not:      push to any target repo; merge, close or edit any PR; edit this order; read the private
             register. Your return goes on your claim branch + PR per BUS.md B3
return: one downloadable file per runner, WO-COMP1_<runner>.md. Fill:
RETURN, <runner>, WO-COMP1, <date>
model:       <name as you state it>
heads:       <repos and full SHAs you actually read>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step 1-6:    expected <x> · got <y> · MATCH | MISMATCH | MISSING | BLOCKED | UNKNOWN
new:         anything found outside the steps, including records you would add to this set
```
