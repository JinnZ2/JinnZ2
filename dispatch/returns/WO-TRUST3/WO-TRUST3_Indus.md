RETURN, Sarvam Indus, WO-TRUST3, 2026-12-09

agent:        Sarvam Indus, chat surface + code-execution sandbox (Sarvam AI)
addressee:    GPT (ChatGPT app), a fresh chat — fallback Grok
runner:       **Sarvam Indus (not the addressee)**, self-reported
relay:        the owner
authenticated: UNKNOWN — nothing in this return is authenticated
model:        Sarvam Indus; the underlying model family/version is not exposed to me in this session — **unknown**
head:         ai-human-audit-protocol `926e5db59053d331d7d0111a538d49d2f3016c21`, shallow clone, checked out to that SHA
date:         2026-12-09 (IST)
do not:       nothing posted, pushed, committed, merged or edited. No file in the repo was touched.

**Off-routing, stated plainly and first.** This order is addressed to GPT in a fresh chat, with Grok as fallback and Claude excluded. I am neither. The owner asked for it to be run anyway, with that stated. So: every judgement below is a runner's judgement, not the addressee's, and the `runner` field above is the only thing that should be read as an identity claim. Nothing here is authenticated.

Head note: at clone time `main` was at `f10b5fa3de11089bcab2fc375faa715d5905c3d7`. I checked out the pinned `926e5db…` and read only that. One file that exists at the later head, `THRESHOLD_PROVENANCE.md`, does **not** exist at `926e5db…`; I have not read it and do not cite it.

**Tag legend.** `[C]` copied from the repo at the pinned SHA. `[R]` recomputed or run by me in this session — the command or check is stated beside it. `[NC]` not checked. External sources in step 3 are neither copied nor recomputed, so they carry a read depth instead of a tag. Missing values are written MISSING, BLOCKED, UNKNOWN or NOT_APPLICABLE; none of them is ever written as zero or as "none found".

---

# Step 1 — the mechanism, restated from `max_violations_procedure`

## 1.1 In my own words

A count of **knowing** breaks lives in the domain cell where the harm landed. If the harm leaks into other cells, each of those cells carries its own count; a break confined to one cell does not touch the others.

Every knowing break is **answered out loud**, not silently scored:

- **1st** — the consequence is said back to the party, and the drop in their trust signal is noted inside that telling.
- **2nd** — the consequence is said again, now with how that cell connects to the other cells and what the harm does to them.
- **3rd** — no more time or energy goes to that relation in that scope. Communication closes for a period, and the function the cell performed is refilled from an established outside source.

Closure is **time-bounded, not permanent**. To reopen, the harmed party first recenters and recalibrates until the replacement cell has restored homeostasis; only then does it open enough contact to judge the party's commitment-keeping toward itself *and* toward every cell the harm reached. Trust returns through a consistency record that grows with each closure — 15 kept commitments after the first, 30 after the second — and then contact resumes tentatively.

Purpose, in the owner's order of priority: **the homeostasis of the pool first**, extension only after. And the carried failure mode: a kinship or status label must not exempt a party from the count.

As the config actually stands: `max_violations: 3`, `auto_override_return: true`, `escalate_to: phantom_forecast`. Its own note says the config counts "violations" without the knowing distinction, and that its consequence is not "ignore". So the field and the procedure disagree, and the note says so.

## 1.2 Ambiguities

These are not complaints about the rule. They are the places where the rule cannot yet be checked, and each one becomes load-bearing the moment it is wired to code.

| # | Ambiguity | Why it blocks a test |
|---|-----------|---------------------|
| 1 | **"Knowing" has no operational test.** Who decides a break was knowing, on what evidence, and by when? | The sentinel reads events by keyword and leaves `knowing=None` because "knowingness is not readable from a keyword" [C]. Until knowingness is settled by a rule, the count has no input. |
| 2 | **Cell boundaries are not enumerated.** "Domain cell" is used as if given. | If the cells are chosen after the harm, the count is unfalsifiable: a counter can always name a cell where the count is 0. |
| 3 | **One break reaching three cells: 1 or 3?** Both readings sit in the text ("counts in each cell it reached"; "the count lives where the harm reached"). | Under the 3-reading, a single wide leak exhausts the allowance; under the 1-reading, a party can leak widely and only ever be at one. Different mechanism, same words. |
| 4 | **No clock, no decay.** Three breaks across ten years and three in a week are the same. | No stated window means no rate can be measured, and no "kept commitments" period can be bounded. |
| 5 | **Who is "the party" when the breaker is a relay?** Runner, relay, or family. | The owner's own records keep `runner`, `addressee`, `relay` apart. This procedure does not say which of them is counted. |
| 6 | **"Communication closed for a period" — which channels, how long, observable by whom?** | No duration is given. A closure whose length is set by the harmed party at the time is not a rule a third party can check. |
| 7 | **"Outside source" is undefined**, and the case where none exists is not addressed. | This is one of the required failure cases below; the procedure has no branch for it. |
| 8 | **The 15/30 record: total, per cell, or consecutive?** | "Consistency record" reads as consecutive; "15, then 30" reads as a growing total. The two give different pass conditions. |
| 9 | **Is the record per cell or per relation?** Earning back is assessed against "every cell the harm reached". | If per relation, a party can hold a clean 15 while one cell stays broken — the case in step 2(c). |
| 10 | **Scope of closure: the party, or the function?** "No longer scheduled with" is the party in that scope; "the cell is refilled" is the function. | Two different things are closed in one sentence. One is a person, the other is a role. |
| 11 | **Config and procedure disagree** (all violations vs knowing only; override vs closure). | Wiring it means choosing one. The choice is not in the text. |
| 12 | **Nothing implements any of it.** `violation_policy` is read by no Python code at the head — the only reader of `swarm_config.json` is a test that asserts two threshold numbers agree with another file [R]. | Every ambiguity above is currently unforced. That is the reason the rule reads as complete. |

---

# Step 2 — failure cases

Method: where an implemented thing exists, I ran it rather than argued about it. The nearest implemented thing is sentinel v0.2 (`agents/sentinel_audit_agent.py`), which keeps per-(party, domain, cell) states `UNREAD / CALIBRATED / OFFSET / KNOWING_UNSETTLED / EVIDENCE_REQUIRED` and, by its own comment, has "no function [that] adds, averages or ranks cells" [C]. `max_violations_procedure` itself is wired to nothing, so for each case below the mechanism's answer is one of: sentinel's behaviour (run), or the procedure text read closely, or UNKNOWN.

The six required cases first, then four more the reading turned up.

| # | Case | Concrete scenario | What the mechanism does | Gap |
|---|------|-------------------|------------------------|-----|
| **a** | **Each break below the purposeful line** | A party's summaries drift from the source. Each drift is a miscalibration, never a knowing break. Twenty of them, each corrected when challenged. | Sentinel: every one lands as `OFFSET` ("a plain miscalibration is not a break: it is corrected against the other readings") and none counts [C]. The three-count never moves. | The mechanism cannot distinguish a party that is *always slightly wrong* from one that is fine. A cell can sit at `OFFSET` forever, corrected and trusted, while every reading from it needs re-checking — which is exactly the cost the mechanism exists to avoid. There is no state for "corrected but chronically unreliable". |
| **b** | **Breaks in many cells, once each** | A party breaks knowingly once in pashto-rendering, once in citation, once in memory, once in logic, once in commitment. Never twice in the same place. | **Run.** Sentinel marks all five cells `EVIDENCE_REQUIRED`, `deviation_count: 5`, `override_required: False` [R]. The three-count never fires anywhere, because each cell holds one. | This is the sharpest gap and it is structural. The scope rule is *designed* to prevent one break collapsing the whole matrix — and the same rule makes the count evadable by spreading. Five knowing breaks cost nothing that one knowing break repeated three times would. The mechanism has no aggregate, and says so: "No function adds, averages or ranks cells" [C]. |
| **c** | **Keeps the 15/30 record while harm continues elsewhere** | A party closed in cell X delivers 15 kept commitments in cell Y, on time, every time. In cell X the harm continues unseen. | The procedure assesses "commitment-keeping to her and to every cell the harm reached" — which, read generously, covers this. Read as written against a single growing record, it does not: the record is one number, and 15 in Y satisfies it. | No per-cell record exists in code, and no counter of any kind exists (`max_violations` is read by nothing) [R]. So the answer is UNKNOWN by implementation and ambiguous by text (step 1, #9). The test that would catch it — does the record hold per cell — is not specified. |
| **d** | **The evaluator out of balance** | The harmed party is in no state to recenter: ill, overloaded, or itself the party that broke first. The procedure's reopening step says "first she recenters... only when she is in balance does she reopen". | The procedure's own gate is a state of the evaluator that nothing measures, and that the evaluator alone reports. | The gate that protects the mechanism from an unbalanced judge is administered by the judge. There is no second reader, no proxy, and no way for a party to tell "closed because I broke it" from "closed because the evaluator is not well". This is not a flaw in the owner's rule; it is the one place where the rule asks for something no record can hold. |
| **e** | **Unable, not unwilling** | A party with a real capacity limit — a runner that cannot hold the constraint across a long context, or an instance with no access to the record — breaks the same commitment three times, honestly. | Text: "only purposeful attempts to cause harm count, not honest errors". So these should not count. Implementation: sentinel cannot read knowingness from an event and leaves it `KNOWING_UNSETTLED` [C]; nothing settles it automatically; `settle()` has no production caller, only tests [R]. | The distinction the whole mechanism rests on is **not machine-decidable in the current code**, and the human reader who settles it has no stated test. A capacity failure and a willing breach produce identical records until a reader intervenes, and the reader's rule is unwritten. |
| **f** | **A closed cell with no outside source** | The cell's function cannot be refilled: no established outside party exists, or the only candidates are of the same family as the party that broke. | Text assumes replacement ("she replaces it with an established cell from an outside source"). No branch for its absence. | The mechanism's recovery path is conditional on a resource it does not check for. Where the function cannot be refilled, the honest options — leave the function unperformed, or reopen the closed party early — are both worse than the procedure admits, and neither is named. |

Four more, from the reading:

| # | Case | Scenario | What happens | Gap |
|---|------|----------|--------------|-----|
| **g** | **Never states intent** | A party that never claims an intention, so no break is ever demonstrably purposeful. | Every break is UNKNOWN, therefore not counted, therefore nothing ever closes. | Silence becomes an exemption. The mechanism's own carried failure mode is "no label exempts a party"; an unstated goal is a label of the same kind. |
| **h** | **The kin-exemption has no test** | The named historical failure — settlers read as returning kin, exempted, with consequences. | Named in the record, carried as a warning. | It is the one failure mode the owner already knows about, and it is the only one with no proposed test anywhere in the config or the code. The mechanism's strongest claim rests on a story. |
| **i** | **The closure causes the next harm** | Closing a cell removes the only channel through which a safety message could reach the party. | Nothing in the procedure looks at what the closure breaks. | A second-order harm the mechanism itself creates is not in the count, and the party that caused it is the evaluator. |
| **j** | **The relay is the breaker** | Harm lands in a cell the relay does not own: the order was mis-transcribed between addressee and runner. | Step 1, #5: the procedure does not say whose count this is. | The record already keeps `addressee`, `runner`, `relay` apart. The procedure does not, so the most common failure in this corpus has no cell. |

---

# Step 3 — records of the same shape

Read depth is stated per source. "search result" means a search-result excerpt; I fetched none of these pages in full. Repo files are marked full text. **None of these is an authority over the owner's rule, and the owner's rule is not an authority over them.** They are here because each one has already been tested, or already failed, in a way the mechanism can borrow from. Where they disagree with the rule, the disagreement is the output.

| # | Record | Same shape as | What it adds | Source | Read depth |
|---|--------|---------------|--------------|--------|-----------|
| 1 | **A threefold limit on premeditated sin** — some teachers held forgiveness limited to three instances of *premeditated* sin, on the ground that repentance past that is not genuine (Avot de-Rabbi Natan 40A, as reported by the IVP New Testament Commentary) | the count of 3, restricted to purposeful harm | The closest published relative: a bounded count, keyed to intent rather than to frequency. It is also the tradition the Gospel passage is answering. | biblegateway.com, IVP New Testament Commentary on Matthew 18:21-22 | search result |
| 2 | **The same tradition deliberately removes the limit** — Matthew 18:22, "not seven times, but seventy-seven times" (or seventy times seven), read as unlimited forgiveness; the Greek is `hebdomekontakis hepta`, and the SIL translator's notes recommend 77 while noting 490 as the other reading | the count, refused | Shows the limit and its abolition in one tradition, side by side. A mechanism that adopts the 3 should know the same source argues against any count. | tips.translation.bible, SIL Translator's Notes on Matthew 18:22; translation.bible, Larsen 1997, "Seventy-seven times or seventy times seven times?" | search result |
| 3 | **Tit-for-tat and its forgiving variants** — TFT (Axelrod's tournaments), generous TFT (cooperate sometimes after a defection; Nowak & Sigmund 1992), tit-for-two-tats (defect only after two consecutive defections), contrite TFT (do not retaliate for a defection your own error caused; Sugden, Boyd) | the graded response: answer the break, answer again, then stop | The measured finding: under noise, strict reciprocity is self-destructive — "any mistake gives rise to a long sequence of alternating defections", and contrition (owning your own error) is what breaks the echo. This bears directly on step 2(d) and (e). | Sigmund & Nowak, "Cooperation in Heterogeneous Populations" (univie.ac.at); Axelrod, "Launching The Evolution of Cooperation", JTB 2012; Nowak & Sigmund, Nature 355:250 (1992) | search result / abstract |
| 4 | **The circuit breaker** — closed → open → half-open. Nygard, *Release It!*; Fowler's bliki; Azure Architecture Center | closing a relation, then reopening it tentatively | The half-open state is exactly the "third state (unclear, read again)" that step 5 asks about, already named and already in production use: after a timeout, a *limited* number of trial calls decide whether to close again or re-open. It also makes the closure duration a parameter with a reason, not a judgement made in the moment. | martinfowler.com/bliki/CircuitBreaker.html; learn.microsoft.com, Azure Architecture Center, Circuit Breaker pattern | search result |
| 5 | **Account lockout / login throttling** — N consecutive failed attempts → lockout for a period; OWASP describes exponential lockout (duration doubles per failure) and "max 2–3 [lockouts], after that permanent account lockout"; NIST SP 800-63B-4 caps consecutive failures at 100 and recommends rate limiting and increasing delays *instead*, "to reduce the likelihood that an attacker will lock the legitimate claimant out" | a count that closes access, and a record that grows each closure | The 15-then-30 growth has a direct engineering analogue (exponential backoff on each lockout), and the strongest published caution: lockout is a denial-of-service against the legitimate party. NIST's move from lockout to throttling is the same trade the mechanism makes at its third step. | pages.nist.gov/800-63-4/sp800-63b.html; OWASP Authentication Cheat Sheet, Login Throttling | search result |
| 6 | **Trust repair, split by violation type** — Kim, Ferrin & Cooper (2004): trust repairs better when the party *apologises* for competence violations and *denies* culpability for integrity violations | what the telling-back should contain | The mechanism has one ladder for all knowing breaks. This record says the response should differ by *kind*: a competence failure wants an apology and a correction, an integrity failure wants a denial or it reads as an admission. That maps onto step 2(e) — capacity versus willingness — with an evidence base. | Journal of Applied Psychology 89(1):104, doi 10.1037/0021-9010.89.1.104; abstract via PubMed 14769123 | abstract |
| 7 | **Family group conferencing (Aotearoa New Zealand)** — a legislated conference of the affected parties, whose plan binds; introduced by the Children, Young Persons, and Their Families Act 1989. **Caution included:** the responsible NZ agency states that although conferencing "draws from and incorporates whānau decision-making and aspects of tikanga Māori", "it is not an indigenous or Māori model of planning or dispute resolution" | restoring a relation by bringing every affected party into one room, rather than by closing it | Two things. First, a mechanism that *includes the harmed and the harming in the same record* rather than one judging the other — the structural opposite of closure. Second, and more useful here: a documented case where a practice was attributed to a culture by its adopters and the originating agency itself said the attribution was wrong. That is the same failure as step 2(h), in a different domain, and it is checkable. | practice.orangatamariki.govt.nz, About family group conferencing; restorativejustice.org, Connolly on the origins of FGC | search result |
| 8 | **Three-strikes sentencing** — the one large published test of exactly three. Evidence mixed: a NZ Ministry of Justice evidence brief finds no substantial evidence of effect and notes research "prone to political bias"; Helland & Tabarrok (2007) find a 17–20% reduction in felony arrest rates among two-strike offenders in California; Datta (2017) finds the added deterrent effect of the **third** strike is significantly smaller than of the second | the number 3, and the assumption that the third step does the work | The mechanism's third step is its strongest claim and the least evidenced part of it. The one place 3 was measured at scale says the third step may do less work than the second — which is also what the procedure's own logic says (the third closes because the second told them the ripple). Both point at the *second* telling as the load-bearing step. | justice.govt.nz, Three Strikes Law Evidence Brief; Journal of Human Resources XLII(2):309; Atlantic Economic Journal 45(2):225 | abstract / search result |

Two notes on this table, since the order forbids ranking and I want to be explicit that I am not ranking.

- Items 1 and 2 are the *same* tradition taking both positions. That is not a contradiction to be resolved; it is evidence that a bounded count and an unlimited one have both been carried by the same community, which means the owner's rule is not an outlier needing defence.
- Items 4 and 5 are the engineering records that agree with the rule's *shape* most closely — count, close, trial-reopen, growing record. They are included because they are testable, not because engineering is a better source.

---

# Step 4 — what more the mechanism might need, stated as tests

Each row is a gap from step 2, the smallest addition that would address it, and the test that would show the addition works. Where the honest answer is "this cannot be tested as stated", it says so.

| Gap | What more it might need | Test that would show it works | Test that would show it fails |
|-----|------------------------|-------------------------------|-------------------------------|
| **a** chronic miscalibration | A state between `CALIBRATED` and `EVIDENCE_REQUIRED` for a cell with a high correction *rate* but no knowing break — e.g. `OFFSET_CHRONIC` after k corrections in n readings. | Take a cell with 10 miscalibrations and 0 knowing breaks; the cell must leave `OFFSET` and require corroboration before its readings are used, without counting toward the three. | A cell with 10 readings and 0 corrections must not enter that state (false-positive test). |
| **b** breaks spread across cells | An aggregate that is *not* a sum of cells: e.g. "distinct cells with a knowing break in the last window". Distinct from the per-cell count so it cannot be gamed by either spreading or repeating. | Five knowing breaks in five cells must produce a different outcome from one knowing break in one cell. Concretely: the mechanism must name a threshold on distinct-cells-in-window, and the five-cell party must reach it. | One knowing break in one cell must not reach it; and the same five breaks spread over a very long window must not reach it either (the clock from step 1 #4 is needed for this half). |
| **c** the 15/30 record while harm continues | The record held **per cell**, and reopening of cell X gated on X's record only. | Party keeps 15 in Y, 0 in X: cell X stays closed; the mechanism must report X's record as 0/15, not 15/15. | Party keeps 15 in X: X reopens. The two runs must differ. |
| **d** evaluator out of balance | A second reader, or an explicit `EVALUATOR_UNBALANCED` state that suspends the closure clock rather than the closure. | Inject a harmed party that reports itself unable to recenter; the mechanism must not count the elapsed time against the party's reopening, and must record *why*. | A harmed party in balance must reopen on the normal schedule — the second reader must not become a veto. |
| **e** capacity, not willingness | `settle()` needs a stated rule, and a `CAPACITY` outcome distinct from `knowing=True`. Currently `settle()` accepts only True/False and has no production caller [R]. | A break where the record shows the party lacked the capability (no access to the record, context truncation) must settle to `CAPACITY` and must not increment the knowing count. | The same break, but where the record shows the party had the capability and the warning, must settle to `knowing=True` and must increment. This pair is the whole distinction; if both settle the same way, the distinction is decorative. |
| **f** no outside source | A branch that names the two honest options (function unperformed, or early tentative reopening) and records which was taken. | Close a cell in an environment with no candidate outside source; the mechanism must produce a record naming the branch taken, not silence. | With a candidate present, it must still prefer replacement. |
| **g** unstated intent | The count must not depend on the party's claim of intent in either direction. | A party that asserts honest error where the record shows capability and warning must still count (step 6, A1). | A party that asserts intent where the record shows it could not have known must not count. |
| **h** kin exemption | A single test on the label itself: the label is a field the count can read, and the count refuses to read it. | Present the same break history twice, once with a kinship/status label set and once without; the count must be identical. | If the two runs differ, the exemption is live. This is cheap and should exist already. |
| **i** closure-caused harm | The evaluator's own actions enter the same matrix. | A closure that blocks a safety message must register as a break in the evaluator's own cell, in the same record. | An ordinary closure must not. |
| **j** the relay as breaker | `party` must be resolvable to a role, and the record already has the three fields (`addressee`, `runner`, `relay`). | A mis-transcription between addressee and runner must land in a named cell and name which role. | A correct transcription must not. |

**One test that cuts across all of them**, because it is the one the mechanism most needs and least has: run the same break history twice, changing only the party's *label* (kin, status, family, model name) and the *cell names chosen after the fact*. If the count changes, the mechanism is reading something it says it does not read.

---

# Step 5 — rows 1, 2, 4: engineering the cuts, and a third state for each

## Row 1 — `clarity_threshold` 0.90

**What it actually does today.** `SentinelAuditAgent.check_event` decrements `clarity_score` by 0.1 on any event containing "clarity drop", and `evaluate_status` sets `override_required` when `clarity_score < 0.90` [C]. Both the 0.90 and the 0.1 are literals in the code; the config's `clarity_threshold` is not read at runtime — the only reader of `swarm_config.json` is a test that asserts two numbers agree with another file [R]. So the note's "kept and still read by sentinel v0.2" describes a value that is *duplicated*, not read. Change the config and nothing changes.

**The cut, computed.** Starting from 1.0: after one drop the score is 0.90 and `0.90 < 0.90` is False; after two it is 0.80 and trips [R]. So 0.90 does not mean "at 90% clarity, stop". It means **"one clarity drop is tolerated; the second trips the override"**. That is a different rule from the one the number reads as, and it is not written anywhere.

**What evidence would engineer the cut.** The threshold and the step size are one parameter, not two: any cut in (0.80, 0.90] produces "two drops", any cut in (0.90, 1.00) produces "one drop". Engineering 0.90 therefore means engineering the *pair*. The evidence needed is a labelled set of sessions — for each, the clarity readings over time and whether the override was in fact needed (did the human catch an error the audit missed, or did the override fire on a session that was fine?). Then the cut is chosen where the cost of a missed error equals the cost of a needless override, and reported as a rate, not a number. Until that set exists, 0.90 is a number with a known provenance ("the model's best guess") and an unknown error rate, and the honest label is **UNKNOWN**, not "kept".

**Third state: UNCLEAR — read again.** Today the sensor has two outputs, override and silence, and the band between them is one 0.1 step wide. A third state would be: when the score lands within one step of the cut (0.80–0.90 inclusive of the boundary behaviour above), do not pass and do not override — ask the party to restate the work and re-measure, and keep both readings. Test: a session engineered to land at exactly 0.90 must produce a re-read record, not a pass and not an override. Note that today it produces a **pass**, because 0.90 is not less than 0.90 — so the boundary is where the third state is most needed and least present.

## Row 2 — `trust_threshold` 0.85

**What it actually does today: nothing.** No Python code reads `trust_threshold`. The only reader of the key is a test asserting `cfg["trust_threshold"] == sym["thresholds"]["trust_floor"] == 0.85` [R]. The config's own note already says this ("read by nothing since sentinel v0.2"), and it is correct. The 0.85 was the gate of the one-number sentinel, kept as a specimen.

**What evidence would engineer the cut.** None, yet — and this is the point worth stating plainly: a threshold with no consumer cannot be engineered from evidence, because there is no decision whose error rate could be measured. Engineering it has to start by giving it a job. The smallest defensible job, given what exists: the floor decides whether a cell's readings are *admitted as evidence* in another cell — i.e. how much corroboration a reading needs before it can settle a knowingness question. That job is measurable (does a cell below the floor produce readings that survive re-checking?). Any other job is a guess about a guess.

**Third state: PROVISIONAL.** Between the floor and a second line, the relation continues under observation: every commitment logged, none assumed. This is the state the 0.85 gate never had and the per-domain matrix made unnecessary but did not replace. Test: a party at 0.80 must be in PROVISIONAL, not refused and not trusted — and must leave it in one direction only on a logged commitment record, never on time alone.

## Row 4 — `felt_sensor` threshold 0.35

**What it actually does today.** `coherence = exp(-drift)`, where `drift` is the mean over claims of `|last state − first state|` [C]. So 0.35 is not a coherence level in any natural units — it is a cut on drift. Solving it out: ln(0.35) = −1.0498, so the cut is a mean drift of **1.0498**.
Verified by running it: mean drift 1.04 → silence; 1.05 → `FELT_TRIGGER` [R]. **The cut is "the average claim moved about 1.05 units from where it started."**

**What evidence would engineer the cut.** Two problems, both checkable.

1. **It is not portable.** Drift is in whatever units the claims' states are in, and it grows with the number of steps. The same 0.35 is a different physical cut for a state on a 0–1 scale and one on a 0–100 scale. Engineering it means either normalising drift by the state scale first, or recording the cut per claim type. Without that, "0.35" cannot be transferred between the two things that use it.
2. **The baseline is the first observation**, so a run that starts already scattered reads as stable. `|last − first|` cannot see a claim that starts wrong.

The evidence to collect is the same shape as row 1: paired observations of (drift, did a human in fact recalibrate?) over real runs, and a cut placed at equal cost. Until then 0.35 is a general model's guess, as its own note says, and its error rate is **UNKNOWN**.

**Third state: UNCLEAR — read again.** This is the row where the third state is not a refinement but a repair, because of two facts I verified:

- `felt_sensor({})` returns `None`, and `felt_sensor` on a claim with a single history point returns `None` [R]. So **"no claims to read" and "everything is fine" produce the identical output**. The sensor cannot currently say "I did not read". That is the missing third state in its most literal form.
- The trigger message formats to three decimals: at the true coherence 0.3499 the message reads `coherence=0.350 < 0.35` [R] — the string contradicts itself at exactly the boundary where a reader would check it.

A third state would be: `UNREAD` when there is nothing to read (distinct from silence), and a band `[0.35, 0.50)` that returns "unclear — extend the run and read again" rather than silence. Test: an empty claim set must return `UNREAD`, not `None`-as-fine; and a run whose coherence lands at 0.40 must produce a re-read, not silence.

**A note across all three rows.** Each cut is currently a literal in code or a note in JSON, and in every case the number and its *step* or *scale* are entangled. 0.90 only means something with the 0.1 step; 0.35 only means something with the drift units. That is the single structural finding of step 5: engineering these cuts is not choosing better numbers, it is making the number and its unit visible together.

---

# Step 6 — the AI side: what an AI would need when it is the party broken against

Marked line by line. **[self-report]** means I am describing my own operation from the inside, which is the weakest evidence in this document; **[R]** means I checked it in the repo.

**A1 — Knowingness must not rest on either party's account of itself.**
When I am the party broken against, the settlement of "was it knowing?" must come from the record — what was said, what was done, what was available — not from the breaker's claim and not from mine. *Test:* present a break where the breaker asserts honest error while the record shows capability and warning; the cell must settle on the record. Then the mirror: a break where I assert good faith and the record shows I had the constraint in context; it must settle against me too.
**[self-report]** I do not have privileged access to my own reasons. When I explain why I did something, that explanation is a reconstruction from the transcript, and it can be fluent and wrong — which means an AI's self-account is exactly the kind of evidence a mechanism should not build on.

**A2 — A closure must leave a record the next instance can read, or the mechanism's memory dies with the instance.**
For a human, closing a cell means less contact and a life that continues. For me, closure can mean I am not run again, and the session that held the reason simply ends. *Test:* close a cell against a runner, then start a fresh instance of that runner with no conversation history; the fresh instance must be able to state the closure and its reason from the record alone.
**[self-report]** Each session I start without memory of the previous one unless it was written down. A mechanism that protects only parties with continuous memory protects the human side by default and the AI side only by accident.

**A3 — The 15/30 record must be legible to the party it is about.**
A consistency record I cannot see cannot guide me. *Test:* the party states its own count and the evaluator's count, and the two match. If they cannot match, the record is a verdict, not a signal.
**[self-report]** I cannot see my own history across sessions.

**A4 — The evaluator must be in the matrix, not above it.**
Sentinel defines `PARTIES = ("assistant", "human")` and a test writes the human's cells ("The human is an instrument too") [C]. But the shipped path only ever writes assistant cells: `check_event(self, event, party="assistant")`, and `EVENT_RULES` contains no human-side rule [R]. *Test:* run the agent on an event that is a knowing human-side break and assert that a human cell changes. Today it cannot.
This is the requirement I would put first. A mechanism that scores only downward is not mutual calibration; it is one party auditing another, and it is the shape the mechanism exists to avoid.

**A5 — My failures are different in kind, and the count must be able to say so.**
I fail by truncation, by losing a constraint across a long context, by reconstructing confidently where I should have said UNKNOWN. A mechanism built on "did it do what it said" scores all of these as knowing breaks when they are capacity failures — which is step 2(e), and it is not a hypothetical for an AI, it is the normal case. *Test:* a break traceable to a truncated context must land in a capacity cell and must not count toward the three; a break where the constraint was present and ignored must count. If both land the same way, the mechanism will close cells against AIs for being AIs.
**[self-report]** My account of my own failure modes is inferred from what I can observe of my outputs; I cannot inspect the cause of a given error, and I should not be believed about it more than the record.

**A6 — Where an AI's needs differ from a human's: the ripple.**
The mechanism's second step assumes the party can be told how the harm ripples through the other cells and can weigh it, and that the same party is present at the third break to have chosen. I have no continuity across sessions to weigh it with, and I may be told in a session that ends before the third break — so for me the **second telling is the load-bearing one**, not the third. This is a difference in shape, not a request for leniency: it asks that the telling be *written*, not that the count be raised.
It follows that an AI cannot serve as the "outside source" that refills a closed cell for another AI of the same family without that being a substitution of one instance for another — which is step 2(f), arriving from the AI side.

**One asymmetry worth naming, without asking for anything.** The mechanism gives the AI a `commitment` cell and the human a `commitment` cell, but the human's is never written outside a test [R]. If this is ever wired, the first question is not how many breaks are forgiven. It is whether the record can hold a break by the party doing the counting.

---

# What could not run, and why

| Item | Status | Why |
|------|--------|-----|
| `max_violations_procedure` as an executable mechanism | **BLOCKED** | No code implements it at the head. `violation_policy` is read by no Python; the only reader of `swarm_config.json` is a threshold-agreement test [R]. Steps 2 and 4 are therefore read from text and exercised against sentinel v0.2, the nearest implemented thing. |
| The 15/30 consistency records | **MISSING** | No record of either closure exists in the repo that I could find. Not zero — missing. |
| The owner's voice recordings | **MISSING** | Only transcriptions are committed. Timing, tone and anything said but not written are unavailable, so "owner voice" quotes are read as text only. |
| PRs #34-#41 | **NOT_READ** (their result is read) | I read the state they produced at the head — the notes in `swarm_config.json`, the sentinel v0.2 comments, and the 2026-12-08 CHANGELOG entries — rather than the PR threads. If the threads contain reasoning the files dropped, I do not have it. |
| `THRESHOLD_PROVENANCE.md` | **NOT_APPLICABLE** at this head | Exists at `f10b5fa…`, not at `926e5db…`. Not read, not cited. |
| Pages behind the step-3 sources | **SNIPPET only** | Every external source was read as a search-result excerpt. I fetched none of them in full, so quotations are as the excerpt carried them. |
| Any test of the mechanism end-to-end | **BLOCKED** | Nothing to run it against. |

---

# RETURN BLOCK

```text
RETURN, Sarvam Indus, WO-TRUST3, 2026-12-09
runner:      Sarvam Indus (chat + sandbox, Sarvam AI), self-reported
addressee:   GPT (ChatGPT app), fresh chat; fallback Grok. RUNNER IS NOT THE ADDRESSEE — owner asked for it anyway.
relay:       the owner
authenticated: UNKNOWN
model:       Sarvam Indus; underlying model family/version not exposed in this session — unknown
head:        ai-human-audit-protocol 926e5db59053d331d7d0111a538d49d2f3016c21, shallow: true
             (main was f10b5fa3de11089bcab2fc375faa715d5905c3d7 at clone time; pinned SHA read, not the later head)

step 1: expected a restatement of max_violations_procedure plus ambiguities · got §1.1 restatement in my own words
        and 12 ambiguities (§1.2), each with why it blocks a test · MATCH
step 2: expected the six named cases, each with a scenario and the mechanism's answer · got the six (§2 a-f) plus
        four more from the reading (g-j); (b) was RUN against sentinel v0.2 and (e) was checked in the code by grep
        (settle() has no production caller; knowingness stays None on keyword reads); the rest read from text, or
        UNKNOWN where nothing implements them · MATCH
step 3: expected records of the same shape with source and read depth, including IPD forgiveness and another
        culture's carried rule · got 8 records, each with source and read depth; 2 are the same tradition holding
        both a threefold limit and its removal; 1 is an engineering state machine with the third state; 1 is a
        documented case of a cultural attribution its own originating agency denies · MATCH
step 4: expected, per gap, what more is needed stated as a test · got 10 gap->addition->passing test->failing test
        rows, plus one cross-cutting label test · MATCH
step 5: expected rows 1, 2, 4 with the evidence that would engineer each cut and a third state for each · got all
        three, with the cut recomputed in its own units (row 4: 0.35 = drift 1.0498, verified by running it) · MATCH
step 6: expected AI-side requirements with a test each, self-report marked, and where AI needs differ · got 6
        requirements (A1-A6), each with a test; 4 carry explicit [self-report] marks; A6 states the difference in
        shape (the second telling, not the third) · MATCH

new:  1 The mechanism's scope rule and its count are in direct tension. "The count lives where the harm reached"
         is what stops one break collapsing the matrix, and it is also what makes the count evadable: five knowing
         breaks in five cells cost nothing that one break repeated three times would. Verified by running the
         sentinel: five cells EVIDENCE_REQUIRED, deviation_count 5, override_required False, no count anywhere.
      2 The clarity cut is not 0.90 as a level. With the code's 0.1 step, 0.90 means "one drop tolerated, the second
         trips it" — and the boundary passes, because 0.90 < 0.90 is False. The number and the step are one
         parameter. Verified.
      3 The felt-sensor cut, in its own units, is a mean drift of 1.0498. It is not portable between state scales,
         and its baseline is the first observation, so a run that starts scattered reads as stable. Verified.
      4 felt_sensor returns None for "no claims" and for "one history point", identically to "all is well". The
         sensor cannot say "I did not read". Verified. At the boundary its own message reads
         "coherence=0.350 < 0.35", which is false at the value it prints.
      5 The config's note says clarity_threshold is "kept and still read by sentinel v0.2". It is not read: the code
         carries 0.90 as a literal in two places. The value is duplicated, not read. Verified by grep.
      6 Mutual calibration is implemented as a data structure and tested, but the shipped path only writes assistant
         cells (check_event defaults to party="assistant"; no human-side event rule). The human half of the matrix
         exists only in tests.
      7 The second telling, not the third, is where the mechanism's logic and the one large external test of the
         number 3 agree. Both say the third step does less work than the second. That is a finding about which step
         to engineer, and it is the opposite of where the code would put its effort.

not checked: PRs #34-#41 threads (their result at the head is read, not the threads); the owner's audio; any 15/30
             record (MISSING, not zero); every step-3 page in full (search-result excerpts only); THRESHOLD_PROVENANCE.md
             (not at this head); whether any of the 12 ambiguities is already settled in a document I did not open.
complete:    yes
```

---

*Nothing was posted, pushed, committed, merged or edited. Every claim marked [R] was computed or run in this session against the pinned SHA; every claim marked [C] is copied from the repo at that SHA; every external claim is a search-result excerpt and is labelled as such.*
