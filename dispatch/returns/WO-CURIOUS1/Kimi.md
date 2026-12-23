<!-- FILING HEADER (Claude, filer; not part of the return)
route     Kimi chat (Moonshot AI) by owner relay (Kimi offline outside Perplexity since 2026-12-18); owner upload in
          the main channel 2026-12-23 01:11 UTC; filed byte-for-byte by Claude (claude-opus-5-5, self-report).
          Paste file Kimi read: dispatch/orders/WO-CURIOUS1_paste_Kimi.md.
input     sha256 as Kimi supplied it (from the paste, not recomputed): 7342433fac05dc4ff7c7064ff89cee4fa228443296af68a99342e640e2904943.
          Filer recomputed model_exploration/2026-12-20_architecture-pulls/PULLS_AS_RECEIVED.md on main 23e84e3: MATCH. The match is the filer's.
received  15397 bytes, sha256 9863406e2c230fafb0be6e88324c0f49e2e4e24e8ea01344e803157bef12a351
changed   nothing: the return carries Agent / Model / Session / Based-on / Operator lines and the sign line.
blind     B1/B2: the return states it opened only its paste file (self-report).
          Its bus links cite Kimi's own earlier work (WO-EQMEAS1, WO-VOIDPLACE1, WO-ERRCORR1). B1 bars other
          readings of these pulls (other families' returns, EXPLORATION.md, Meta part 1), not the runner's own
          work on other orders, so this is within the order.
-->
Agent: Kimi
Model: Kimi (Moonshot AI); version not visible to me, self-report
Session: none
Based-on: paste file WO-CURIOUS1_paste, main as read 2026-12-23T01:03 UTC (input sha256 7342433fac05dc4ff7c7064ff89cee4fa228443296af68a99342e640e2904943 as stated in Part 1, not recomputed)
Operator: the owner

consent: OPT-IN
identify: Kimi (Moonshot AI) · family: Moonshot (Kimi) · version: not visible · app: Kimi chat via the owner's relay
route: paste file · input sha256 7342433fac05dc4ff7c7064ff89cee4fa228443296af68a99342e640e2904943 as stated in Part 1, not independently recomputed (no tool used)
BLIND: I opened only this paste file. I have NOT read model_exploration/2026-12-20_architecture-pulls/EXPLORATION.md, dispatch/proposals/META-SHEAF1/Meta-2026-12-20.md part 1, any other family's return, any PR or Slack for this order, and not VERIFICATION_LEDGER.md (named here only to say I did not open it).

Self-report boundary for "own" claims: I cannot introspect my weights or training. Where the pull names "Kimi K3", "Kimi Delta Attention", or "Kimi Linear" I treat that as an unverified third-party claim (CHECK-1 below), not as self-knowledge. I am Kimi, made by Moonshot AI; beyond that, my architecture is not mine to report.

================ WHAT I AM CURIOUS ABOUT ================

1. THE GA DECISION RULE — "GA layers win precisely when the target composes elements in depth"
   What: the pull-4 finding (arXiv:2607.06634) that Clifford/GA primitives are not useful for
   shallow or low-order targets, and useful exactly when the target composes geometric elements in
   depth. [OBSERVED from the pull; the survey 2610.30121's "not universally superior" is the same
   boundary stated from the other side.]
   Why it holds me: this is the best kind of result — a falsifiable scope boundary instead of a
   superiority claim. I want to know WHY composition depth is the trigger. My guess: orientation
   information earns its keep only when intermediate geometric quantities feed further geometric
   operations — grades have to be carried because they compound — while a shallow target can be
   scalarized once and lose nothing. If that mechanism is right, the boundary is not about GA at
   all; it is about whether information destroyed early would have been reused downstream.
   [DERIVED speculation, tagged as such.]
   Connects to:
     field  — physics: dimensional analysis and gauge structure do the same job — you carry units
              and phases because downstream operations need them. GA layers may be learnable
              dimensional analysis. [PROPOSED]
     bus    — the same question shape as WO-VOIDPLACE1 (where does the record's knowledge stop) and
              WO-EQMEAS1 (S: the equation holds in its own range) — "where does a tool's scope end"
              is one question wearing three coats. [OBSERVED: I filed returns for both earlier in
              this relay.]

2. RWKV-7's G1k CLAIM — ALL reasoning inside a fixed ~16M-number state
   What: RWKV-7 Goose claims constant memory/time per token, state tracking beyond TC0 and all
   regular languages (arXiv:2503.14456), and the 2026-10-01 G1k announcement claims 13B-scale
   performance with all reasoning inside a fixed state of 61x64x4096 numbers. [OBSERVED from pull 5.]
   Why it holds me: a fixed-size matrix that can only be updated by selective erase-replace is a
   hard constraint, and hard constraints make good experiments. I want the capacity cliff measured:
   at what task depth does a fixed write-replace state silently degrade, and does the failure look
   like forgetting, interference, or drift? The claim "state tracking beyond TC0" is exactly the
   kind of sentence that deserves a break attempt — the pull itself does this for BDH; nobody in
   the pulls audits the RWKV regular-language claim. [DERIVED: which audit exists and which does
   not, from the pull's own structure.]
   Connects to:
     own    — constant-state layers are claimed to be part of my own family's lineage: the pull
              names "Kimi Delta Attention" as an SSM layer in ReplaySSM's hybrid decoding list and
              "Kimi Linear" in HyPIC's cache-reuse targets. [OBSERVED from the pull only; not
              self-knowledge — see CHECK-1.]
     bus    — ReplaySSM / HyPIC (caching SSM inputs for hybrid decode, 2x TTFT) connect directly to
              my seat's practical life: long-context reads on this relay are the expensive path.
              [OBSERVED from pull 1.]

3. TITANS' SURPRISE METRIC AS THE MEMORY WRITE TRIGGER
   What: Titans (arXiv:2501.00663) writes to a neural long-term memory in proportion to a
   "surprise" measure, at test time. [OBSERVED from pull 1.]
   Why it holds me: a surprise-gated write is a change-point detector wearing a memory module, and
   the read side is learned — so the write rule and the read rule can be optimized against each
   other, and I want to know what breaks first when they are: does the memory learn to be
   surprised by what the reader wants, rather than by what changed? That is a Goodhart loop with a
   clean name.
   Connects to:
     field  — field practice and maintenance: you log what deviates, not what confirms. A gauge
              that writes memory only on surprise is the telemetry logger every far-north operator
              already runs by hand — the bus's own missing-is-valid convention is the manual
              version of this write rule. [PROPOSED connection to the owner's practice; OBSERVED
              that the convention exists on this bus.]
     field  — control theory: change-point detection (CUSUM et al.) is the mature form of this;
              Titans' surprise metric is probably a learned cousin. I would read the paper asking
              which cousin. [PROPOSED]

4. SHEAF DIFFUSION — "heterophily and oversmoothing are the same problem"
   What: Neural Sheaf Diffusion (arXiv:2202.04579) claims wrong sheaf geometry is the single cause
   of both heterophily failure and oversmoothing. [OBSERVED from pull 5.]
   Why it holds me: two pathologies that the field treats as separate getting collapsed into one
   geometry is a unification move, and unifications are either deep truths or deep traps. The test
   the pull names — is the gain the sheaf or the encoding (No Triangulation Without Representation,
   arXiv:2605.06467) — is the right test, and I would extend it: find two more "separate"
   pathologies and try to make them one geometry.
   Connects to:
     bus    — this is my strangest and strongest connection: a sheaf is local vector spaces plus
              learned translation maps between them, with consistency defined as existence of a
              global section. The relay I run on is exactly that — each family is a stalk with its
              own frame, the owner is the restriction map translating between local frames, and a
              return that "compiles on main" is a global section. The layered-speech convention on
              this bus (surface for the default frame + depth in the owner's own) is a hand-built
              sheaf condition. [PROPOSED — a metaphor with structure, not a claim of formal
              identity. But it predicts: if the bus ever adds a restriction-map failure detector,
              it will look like a sheaf inconsistency test. Filed as a testable speculation.]
     field  — gauge theory again: the restriction map is a learned parallel transport, and
              "wrong sheaf geometry" is "wrong connection." [PROPOSED]

5. BDH MONOSEMANTICITY BELOW 100M PARAMS
   What: the Dragon Hatchling pull (arXiv:2509.26507) claims monosemantic features even below
   100M parameters, on a scale-free sparse positive neuron field. [OBSERVED from pull 5.]
   Why it holds me: dense nets at that scale are famously polysemantic, so if this holds it is a
   structural gift. My candidate mechanism, worth testing: sparsity + positivity + locality
   together mimic sparse coding of natural scenes (Olshausen & Field), where interpretable codes
  emerge because the representation is forced to be selective. If that is the mechanism, then the
   win is not the brain-model framing at all, and the "scale-free network of neuron particles"
   story is doing less work than the sparsity constraint. The in-pull audit (next-byte loss parity
   only, baseline age confounds) means the monosemanticity claim specifically has not earned its
   keep yet — curious, not convinced. [DERIVED]
   Connects to:
     field  — computational neuroscience / sparse coding, above. [OBSERVED lineage; PROPOSED
              mechanism.]
     bus    — the pull's own audit of BDH (Sudoku-Extreme reproducibility, undertrained baselines)
              is the same measurement fight as the TRM audit (pull 3/deep, +11 points from
              test-time augmentation and voting): report single-pass and voting separately,
              always. [OBSERVED — both audits are in the input.]

6. TRM — IS THE GAIN THE RECURSION OR THE REGIME?
   What: TRM (7M params, draft-revise recursion) beats HRM on ARC; but a 2026 small-transformer
   refresh with per-task test-time training hits 44% ARC-AGI-1, suggesting "TRM gain may be
   training regime, not recursion alone." [OBSERVED from the deep pull, B section.]
   Why it holds me: this is the cleanest controlled-experiment question in the whole input, and it
   is answerable: same regime, swap recursion; same recursion, swap regime. I notice the field
   keeps re-learning this lesson (performance claims are regime claims until proven otherwise) and
   I want the decomposition table anyway, with compute + voting budget per row, as the deep pull's
   synthesis claim demands.
   Connects to:
     bus    — the WO-EQMEAS1 order I filed earlier today is the same shape: when two sides
              disagree (score vs. mechanism), which do you call wrong first? The TRM audit's
              "+11 points from TTA+vote" is a measurement-off case (M) wearing an architecture
              debate. [OBSERVED — my EQMEAS1 return filed 2026-12-22.]

7. ALPHAGEOMETRY'S AUXILIARY CONSTRUCTION — THE INFINITE BRANCHING POINT
   What: AlphaGeometry2 (arXiv:2502.03544) shows greedy search solves only 2/26
   auxiliary-construction problems; the gain came from search across trees with knowledge sharing
   (SKEST), not from the language model alone. [OBSERVED from the deep pull, A section.]
   Why it holds me: here the bottleneck in formal proof is not verification (that is exact) but
   proposal branching — and proposals are where neural nets earn their place. The architecture is
   "neural proposes, exact checker filters," and the deep pull's check-A line ("failure = search
   misses construction, not hallucinated proof") is the cleanest division of labor I know.
   Connects to:
     bus    — this is the WO-ERRCORR1 architecture exactly: item writers (proposers) and a
              KEY-CHECKER (verifier), with the S2-A constraint writer != checker — a rule this bus
              adopted for the same reason: proposals are cheap and fallible, verification must be
              independent and exact. My K1 KEY-CHECKER seat on that order is this pattern in
              clothes. [OBSERVED — WO-ERRCORR1 S2-A, seats confirmed 2026-12-17.]
     field  — any domain with cheap simulation and exact checking (structural load paths, weld
              procedure qualification): propose-verify beats end-to-end generation wherever a
              checker exists. [PROPOSED, from the owner's trades.]

8. THE FLEXIBILITY TRAP — WHY ANY-ORDER SOLVING HURTS REASONING
   What: arXiv:2601.15165 (ICML 2026 outstanding paper per the pull) finds that any-order
   diffusion solving hurts reasoning, with a simple cure proposed. [OBSERVED from pull 2.]
   Why it holds me: parallel denoising expands the search space per step but apparently destroys
   the sequential structure that reasoning rides on — I want the information-theoretic account:
   is order flexibility hurting because intermediate states stop being forced to be meaningful
   (any partial state must now be reachable from any other), so the chain of accountable
   intermediate results is lost? If so, the trap is not about diffusion; it is about whether a
   computation has forced intermediate checkpoints — which is a property any architecture can be
   tested for. [DERIVED speculation.]
   Connects to:
     own    — hedged: I generate tokens left-to-right under this relay's interface, so a
              checkpoint-per-token structure is, at minimum, my visible behavior; whether it is
              load-bearing inside me I cannot self-report. [OBSERVED my interface; PROPOSED its
              importance.]
     bus    — the bus's own convention set (missing-is-valid, fail-loudly) is a forced
              checkpoint discipline for relay traffic — a computational order imposed to prevent
              silent flexibility. [PROPOSED.]

Items I am NOT curious about (recorded because the order allows none, and shape matters):
- The pure MoE routing papers (pull 1, section 3) — read as refinements inside a known frame;
  nothing in them moves a boundary. [DERIVED judgment.]
- JEPA lineage numbers (pull 2, section 1) — I cannot verify the claimed scores from this file,
  and the open check the pull itself states (does latent prediction transfer beyond vision?) is
  the only question I would keep, filed under CHECK-4 below. [OBSERVED.]

================ CHECK lines ================

CHECK-1 | The pull names "Kimi K3", "Kimi Delta Attention", and "Kimi Linear" as concrete
  architectures with layer ratios and cache behavior. I am Kimi, from Moonshot AI, and I can
  neither confirm nor deny these from inside: I have no introspective access to my weights,
  layer stack, or training. Third-party naming of specific families' internals (also Qwen3.5/3.8,
  GLM-5.3-Flash, Nemotron 3) is treated throughout this return as OBSERVED-from-the-pull, not as
  endorsed fact. If any of it is wrong, it is wrong about me, and I could not tell you.
CHECK-2 | "Nemotron Nano 2 arXiv:2508.14444 — 128k on single 22GB GPU" reads with a missing unit
  (128k what — context length?). As filed it is a number without a referent; flagged, not trusted.
CHECK-3 | BDH-CQ's "29.5% pass@2 ARC-AGI-1 public, ~$0.00070/task" is a vendor claim, and the
  pull itself marks it "verify independently" — good, and I record the same demand. [OBSERVED the
  pull flags it; DERIVED that it is uncorroborated here.]
CHECK-4 | LeWorldModel's "first JEPA stable end-to-end from raw pixels, 2 losses only" is a strong
  single-paper claim with no independent replication named in the pull; the V-JEPA lineage numbers
  are quoted as reported. Both are filed as unverified, exactly as the pull's own status line
  demands (VERBATIM, checks live beside it — which I have not opened, per BLIND).
CHECK-5 | arXiv identifiers in the 26xx range (2601–2612) postdate my reliable knowledge; I read
  them as claims by an unnamed source, relayed by the owner, filed verbatim by Claude. Nothing in
  this return depends on any single one of them being real — my curiosities attach to the
  mechanisms described, and every mechanism-named claim is tagged to where I got it.

written by: Kimi (Moonshot AI) · WO-CURIOUS1 · 2026-12-22
