# Verification ledger: architecture study pulls of 2026-12-20

```
checks        PULLS_AS_RECEIVED.md (verbatim, unedited)
rows          ledger.jsonl, one row per cited work x pull (106 rows)
counts        python3 tally.py   (stdlib, offline; recomputes everything below)
checked by    Claude (claude-opus-5-5, self-report), 2026-12-21, co-authored with the owner
              pulls 1-3 read by the filing session; pull 4, deep pull, pull 5 read by three
              parallel sub-agents of the same session (same family: Claude). Their rows were
              merged unedited except the pull/section label.
read at       arxiv.org/abs, proceedings.mlr.press, conference pages (neurips/icml/iclr.cc),
              jmlr.org, PMC, arcprize.org, vendor and lab pages; PDFs via alphaXiv full text
not used      searcharxiv.org, arxiv.science (mirrors the pull linked); memory of any model
tags          claim OBSERVED = read at the primary source; DERIVED = secondary page
read depth    SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED (per row)
status        VERIFIED | PARTIAL (some claim VOID) | MISMATCH | MISMATCH_DATE_ONLY | NOT_LOCATED
not checked   independent re-run of any number; anything behind a paywall; a second model
              family's read of the same sources (that is the job of the bus work orders)
```

## Counts (tally.py output, 2026-12-21)

```
pull   VERIFIED  PARTIAL  MISMATCH  DATE_ONLY  NOT_LOCATED   rows
P1        13        3        3          3          2          24
P2        11        3        1          2          0          17
P3        14        3        2          1          0          20
P4         5        1        0          1          0           7
P4D       16        0        4          0          1          21
P5        13        2        0          1          1          17
all       72       12       10          8          4         106
```

- Every arXiv ID the pulls give resolves to the paper they name. The high IDs that looked
  suspicious (2611.36205, 2611.36705, 2612.28819, 2612.16752) are real.
- 7 rows are the same work cited again with a new claim (DA1, DA2, DB1, DB2, DB3, DB7, E2).
  Works cited again with no new claim are listed by tally.py and not re-checked.

## Mismatches (source says something else)

```
P1-01  bitfilter: "frontier norm ~1 attention per 3-8 constant-state layers"
         source: two patterns, not one. Mamba-based (NVIDIA, IBM, AI21) ~1 in 8-12;
         delta-rule (Qwen, Moonshot) 1 in 4
P1-04  Nemotron-H: "~92% Mamba-2, ~8% attention"
         source: ~8% attention; the rest split evenly Mamba-2 / FFN, so Mamba-2 ~46%
         (8B: 4 attention of 52 layers; 56B: 10 of 118)
P1-15  Mixture-of-Mamba "ICLR 2025": an ICLR 2025 workshop (SCOPE), not the main track
P2-10  "Mercury 3 (2026-10-19)": that date is the temperature2 article's own date; the
         article never names Mercury 3; Mercury 3 not located
P3-01  AlphaGeometry link s41586-024-06747-5 is a wrong DOI; correct 10.1038/s41586-023-06747-5
DA1    same wrong DOI repeated in the deep pull
P3-06  Compositional Neuro-Symbolic "TMLR 11/2026": no TMLR record; ICML 2026 workshop poster.
         Its base solver is Grok-4
DA3    AlphaProof "2-3 days test-time RL per problem": DeepMind says one problem in minutes,
         others up to three days, with training on self-made variants during the contest;
         the phrase "test-time RL" is not theirs
DB1    HRM "41% ARC-AGI-1": paper v4 says 40.3%; 41% is the authors' claim as ARC Prize quoted it
DB1    HRM "hidden drivers = augmentation / ensembling / data": ARC Prize names outer-loop
         refinement as the largest driver (~+13 pts), augmentation next, cross-task transfer
         small, hierarchy minimal (plain transformer within ~5 pts); ensembling not named
DC6    MACE "MD17 SOTA, fewer params": abstract names rMD17 / 3BPA / AcAc and "reaching or
         exceeding"; no parameter claim (its claim is 4-10x faster evaluation)
```

Date-only (one day, likely time zone, except E7): P1-14, P1-16, P1-19, P2-14, P2-17, P3-17, GA7;
E7 TopoMamba is 2024-09-18 (arXiv 2409.12033), not 2025.

## Corrected by a deeper read (kept, not overwritten)

```
P3-02  AG2 "84% IMO geometry 2000-2024": at abstract depth this looked like a scope slip
       (the abstract says "last 25 years"). The full text (DA2) shows 84% = 42 of 50 on
       IMO-AG-50, i.e. IMO 2000-2024. Status MATCH. First reading recorded in the row's note.
```

## VOID (could not be checked at a source)

```
P1-02  ttlab.hopto map: address arrived truncated (166 bytes stripped)
P1-03  gunjandhanuka.github.io: no hybrid-SSM page at root or /learn/ (its 3 papers are checked)
P1-08  HyPIC models (Nemotron-H, Qwen3.5, Kimi Linear, 27B) and LongBench: not on the
       NeurIPS page. Name collision: arXiv 2607.01299 "Hypic" (SIGOPS ATC 2026) is another paper
P1-09  "why hybrids" read-order label: the Mamba-3 abstract does not mention hybrids
P1-23  Titans variant names MAC/MAG/MAL: not read (surprise metric confirmed in the authors' blog)
P2-10  "fails as agent backbone": traces to DiffuAgent arXiv 2601.12979, not read
P2-11  LLaDA2.0 "<200B training tokens": not found in the pages read
P2-12  LLaDA2.0-Uni 16B / ~1B active / 16,384 vocab / 8-step: abstract gives none
P2-16  HRM-Text "H/L, nested": abstract wording is slow-strategic / fast-execution layers
P3-03  GeoSym "symbolic manifolds + visual grounding": only the analytic solver is in the abstract
P3-04  TRM Sudoku-Extreme / Maze-Hard at abstract depth (numbers confirmed in DB2 tables)
P3-07  ERD "geometric reasoning primitive": phrase not in source
GA4    L-GATr "2026 follow-up, SOTA across LHC tasks": none found; the wording fits
       arXiv 2411.00446 (2024, SciPost Phys. 19, 108, 2025)
DB4    "May 2026 snapshot" of test-time-training ranges: no such source. The ranges can be
       rebuilt from ARC Prize 2024 and 2025 reports, mixing years and eval sets; the 24% top
       is NVARC, not one of the three groups named
F4     RWKV-7 G1k "2026-10-01 announcement": not found; weight file dated 2026-09-30.
       61 x 64 x 4096 = 15,990,784 (~16.0M); reading that as the whole state is DERIVED
F7     BDH "AUDIT 2026": no audit document found; the TinyShakespeare reimplementation,
       "undertrained at 25M/100M tokens" and the reproducibility and baseline criticisms
       have no source (the BDH paper says all scaling runs saw 1.2B byte tokens)
F8     BDH-CQ 29.5% pass@2 ARC-AGI-1, $0.00070/task: Pathway's own claim (its two pages say
       29.5% and 29.4%); no ARC Prize verification found
```

## Unsourced items the coordinator asked about

```
DB5  frontier ARC-AGI-2 (semi-private): GPT-5.5 85.0% (2026-04-22), GPT-5.4 Pro 83.3%
     (2026-03-04), Gemini 3.1 Pro (Preview) 77.1% (2026-02-19) -> MATCH on the official
     leaderboard. Not the current top: best ARC-AGI-2 entry on 2026-12-21 is 95.8%.
     Preview rows are unofficial per the page.
DB6  "Small Transformer refresh 2026, 44% ARC-AGI-1, 1.5 h": one undated personal blog
     (Mithil Vakde, "44% on ARC-AGI-1 in 67 cents"); no paper; 1.5 h = one full run
DC8  "Exact equivariance, kept through training": arXiv 2606.03003 (Hongbo Wang, v1
     2026-06-02); all four claimed points match
DC7  EPiC 2612.16752: exists, PDF stamp 2026-12-10; AAAI 2027 template line, no acceptance record
DD3  RiemannInfer: Scientific Reports 16:6636 (2026), DOI 10.1038/s41598-026-37328-x
```

## Check D from the deep pull (descriptive vs causal)

```
DD1 Latent Semantic Manifolds      descriptive only, no intervention
DD2 Geometric Signatures           correlational (AUROC for difficulty); one family, 86 items
DD3 RiemannInfer                   intervention: +1.9 to +3.3 pts GSM8K / MATH500
P3-17 Neural Geometry              intervention: geometry-only supervision ~ fine-tuning
P3-18 Geometric Decomposition      intervention: auxiliary geometric objective, +12.7-35.5% rel.
```
