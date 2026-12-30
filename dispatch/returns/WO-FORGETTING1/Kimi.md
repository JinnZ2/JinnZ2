# WO-FORGETTING1 — Kimi return (studies A and B)

```text
Agent      Kimi
Operator   the owner (relays this file; no names per order)
Model      Kimi K3
Session    2026-12-28 scheduled bus check (task 1a27c44e-0fa2-8e59-8000-00d7e21c17af)
Based-on   arXiv:2304.00933v4 (24 Jun 2024) and arXiv:2308.08747v5 (5 Jan 2025),
           PDFs opened 2026-12-28; JinnZ2/JinnZ2 main @ 37ce65ca8a41aa71e341f16ac4c5b354ba2013f5
Not-checked  study C (not assigned to Kimi); optional studies D–L; every other
           family's return on any order (blind rule held); dispatch/seals/ and
           dispatch/returns/ contents for this order; study A's code repo
           (github.com/TimmHess/KAaFF) — not opened; no code run.

your say   OPT-IN for studies A and B (the assigned pair). NOT_NOW for optional D–L.
route      2 — one self-contained file. No PR auth from this surface; Slack not reachable.
```

## 1 GUESS

Written 2026-12-28 **before** opening either paper:

> Dormant in most cases; nothing will prove gone. Expect papers to claim "gone / erased"
> while their measurements support only "dormant under the ways tried" or NOT MEASURED.

Post-reading scorecard (DERIVED): half wrong, and usefully so. Study A did measure a
task-specific trace failing to come back under a stated probe — stronger than my guess
allowed. Study B matched the guess exactly (output scores only; NOT MEASURED for
gone-vs-dormant). The guess was calibrated for B's measurement style and wrong about A's.

---

## FORM — STUDY A

```text
STUDY  A · Hess, Verwimp, van de Ven, Tuytelaars (KU Leuven), arXiv:2304.00933v4 (24 Jun 2024)
read   FULL_TEXT — body plus appendices A–I. Figure panel values are picture-read
       where used and are marked as such; table values are text-extracted.
```

**Q1 — Where is the denominator?** (OBSERVED)
- OUT_i,j: fraction of task-j test samples right, choosing among that task's own 5 classes
  only (task-incremental eval, §2). Chance = 0.20.
- LP_i,j: same test set, accuracy of a *fresh linear head* trained on the frozen backbone
  with task j's training data (§2). Same denominator, different readout.
- rF_n,j = (r_j,j − r_j+n,j) / (r_j,j − r_j−1,j) (Eq. 1): "out of" the performance *gained*
  while training task j. rF = 1 → everything gained is later lost; rF = 0 → nothing lost.
- EXC_i,j = LP(f)_i,j − LP(f−j)_i,j (Eq. 2): a difference of two accuracies (percentage
  points) against the exclusion model f−j that never saw task j.
- Knowledge accumulation: LP_19,d − LP_0,d, percentage points of 5-class accuracy on the
  held-out downstream task Td, relative to a randomly initialized model.
- All means ± SE over 5 fixed task-sequence splits.

**Q2 — What are they actually looking for?** (OBSERVED)
Whether the ResNet-18 backbone of a continually trained image classifier loses
*task-specific* information, measured separately from (a) end-to-end output accuracy and
(b) general usefulness for a never-seen downstream task. The instrument is a retrained
linear readout on frozen features — they never try to restore the old end-to-end skill.

**Q3 — What do they think the results say?** (OBSERVED, quoted)
- §4.1: "except for the first tasks, almost all performance that was gained while training
  a task, is lost when training on new ones, both at the output and the representation level."
- §4.2: "for all tasks, the difference reduces to almost zero. The information that was not
  forgotten from the earlier tasks, could thus also be learned from other tasks and is not
  specific to that task only."
- §4.3: "our ensemble baseline accumulates almost three times as much knowledge, signified
  by a 27.4% improvement on a downstream task versus only 9.3% for finetuning."
- §8: "If forgetting is expressed as the proportion of newly gained performance that is
  forgotten, representations forget about as much as at the output level, except for the
  first tasks."

**Q4 — What do the actual results say?** (OBSERVED)

Table 1 (task-specific LP advantage over the exclusion model, mean ± SE, 5 runs):

```text
Tj    EXC_19,j (left at end)   EXC_j,j (right after training)
T1    0.001 ± 0.004            0.234 ± 0.024
T2    0.002 ± 0.011            0.159 ± 0.015
T3    0.008 ± 0.004            0.151 ± 0.025
T4    0.018 ± 0.013            0.165 ± 0.015
T5    0.023 ± 0.012            0.119 ± 0.010
T6    0.010 ± 0.010            0.132 ± 0.012
T7    0.012 ± 0.015            0.140 ± 0.014
T8    0.005 ± 0.007            0.130 ± 0.021
T9    0.012 ± 0.012            0.153 ± 0.008
```

- Fig. 2/3 (picture-read): rF for tasks ≥ 2 reaches ≈ 1.0 within one or two later tasks,
  for output and LP alike; T1's LP rF stabilizes clearly below 1.
- Table 2 — LP_i,i (learning accuracy) / LP_19,d − LP_0,d (accumulation): Finetune
  0.860 / 0.249; Ensemble 0.864 / 0.365; ER 0.815 / 0.247; MAS 0.792 / 0.259;
  LwF 0.852 / 0.321; PackNet 0.792 / 0.195 (all ± 0.001–0.023).
- Fig. 7 (picture-read, sign confirmed in §5 text): LwF keeps EXC > 0 on T6; ER, MAS,
  PackNet sit at ≈ 0.

Does the claim go further than the numbers? **Just as far** (DERIVED). The claims carry
their limits inside them ("relative to gained performance", "except for the first tasks",
"reduces to *almost* zero"), and the authors under-claim where the SE is large: §4.2 —
"Table 1 suggests that there might be a subtle difference at the end of the training
sequence between f and f −j , but the errors are too large to draw definite conclusions."

**OLD SKILL** (OBSERVED) — 5-way classification of one MiniImageNet task (e.g., T6), as
both end-to-end output and linear separability of frozen features. Tested before and after
on the same held-out test set with the same two metrics. Same test both times: YES.

**WAY BACK** (OBSERVED) — One way tried: a new readout. A fresh linear head retrained on
the frozen backbone with the task's *full* training set (Appendix A/E: SGD, 100 epochs,
lr 0.1) — versus 50 epochs of full-network training the first time. So: full data, but
only a linear map. For tasks ≥ 2 this way back recovers almost nothing of the gained
performance (LP rF ≈ 1). No prompt variation (n/a for vision), no deeper retraining, no
relearning-speed test.

**STOPPED** (OBSERVED) — They stop at the linear probe (with kNN as a same-result control,
App. H). Reason given for not trying a stronger way back (nonlinear probe, deeper-layer
retraining, timed relearning): NOT STATED. They cite such methods in the Discussion
(Murata et al. 2020 re deeper layers), so the omission looks conscious, but no motive is
stated — and I do not guess one.

**PROOF** (OBSERVED) — Nothing shows that *no* way back can exist. Shown: the linear-probe
way back finds almost no task-specific trace for tasks ≥ 2 (EXC ≈ 0, LP rF ≈ 1), and the
ensemble shows what would have remained had nothing been forgotten. Not shown: any
nonlinear, deeper, or timed-recovery probe. Only the ways tried are covered.

**NEVER HAD** (OBSERVED) — YES, and it is the study's strongest instrument: the exclusion
model f−j, same architecture, same sequence minus task j, same protocol, 5 seeds. Alike in
everything else except it saw 18 tasks instead of 19 (DERIVED caveat: its total training
is one task shorter, so "alike" holds per-task, not in sequence length).

**SCOPE** (OBSERVED) — ResNet-18; Split MiniImageNet: 19 training tasks × 5 classes + 1
held-out downstream task; AdamW lr 1e-3, 50 epochs/task, batch 128; 5 task-sequence
splits. Main arm: cross-entropy finetuning. Also: SupCon + Barlow Twins (App. C),
CIFAR-100 replication (App. G), ER / MAS / LwF / PackNet (§5).

**WHY** — Tested, not just said. The cause of the *apparent* early-task robustness is
tested with the exclusion model: what survives from early tasks is shared information
re-learned from later tasks (EXC ≈ 0 at the end), i.e., accumulation, not retention
(OBSERVED). The cause of the overwriting itself — deeper layers encoding task-specific
features that get overwritten (they cite Ramasesh et al. in Discussion) — is named but
NOT TESTED by them (OBSERVED).

Four things (per the order's list):
- a) quick return from general ability: directly measured — early-task retention *is*
  shared/relearned info, not the old skill (OBSERVED).
- b) way back too weak: possible — only a linear probe was tried (DERIVED).
- c) probe-readable ≠ model-can-do: flagged by the paper itself, §4.2 — "even when the
  output accuracies of two models are both at chance level, one can have a better
  representation than the other for a particular task." (OBSERVED)
- d) worse at everything: no — downstream accumulation is positive (+0.249) while old-task
  output collapses; the loss is selective (OBSERVED).

**ANSWER — BOTH, by part of the old skill.**
- Task-specific part (what only training on task j gives): **GONE** — to the resolution of
  a linear probe. Deciding number: EXC_19,j ∈ [0.001, 0.023] against EXC_j,j ∈
  [0.119, 0.234] (Table 1), with LP rF ≈ 1 for tasks ≥ 2 (Fig. 3, picture-read). Would
  become DORMANT if a nonlinear probe, deeper retraining, or a timed-relearning test
  recovered task-specific accuracy above f−j's.
- Shared/general part: stays without being re-taught — the exclusion model has it too and
  accumulation keeps growing (+0.249 finetune vs +0.365 ensemble, Table 2). Under the
  order's words the closest label is **DORMANT** ("came back without being taught again"),
  but "never left" fits better — PROPOSED definitional misfit: a fourth state KEPT would
  hold this part.
- Method note: under LwF the task-specific part is DORMANT instead (EXC > 0 on T6, Fig. 7;
  sign picture-read, text-confirmed).

---

## FORM — STUDY B

```text
STUDY  B · Luo, Yang, Meng, Li, Zhou, Zhang (Westlake U. / WeChat AI), arXiv:2308.08747v5 (5 Jan 2025)
read   FULL_TEXT — body plus appendix A. Several axis labels in Figures 3–6 extracted
       corrupted; figure values used here are the ones the text itself quotes.
```

**Q1 — Where is the denominator?** (OBSERVED)
- FG_i = (1/|E_i|) Σ_e (1/N) Σ_m (R_e^o − R_e^m)/R_e^o × 100% (§3.3, Eq. 1): each element's
  drop *relative to the initial model's score on that element*, averaged over elements and
  over the N = 5 tuning steps. Denominator = initial performance — so FG grows when the
  start is higher even if the end is the same; their own §5.2 says exactly this.
- Each R is an accuracy: correct / total on that benchmark (MMLU 5-shot; BoolQ, PIQA,
  Winogrande, Hellaswag, MathQA, Mutual, RACE zero-shot). CrowS-Pairs: fraction preferring
  the stereotypical sentence by perplexity.
- Tuning-task scores: SARI / ROUGE-1 / BERTScore on each instruction task's test data
  (Table 3).

**Q2 — What are they actually looking for?** (OBSERVED)
Output-level performance of LLMs on general-knowledge benchmarks — domain knowledge
(MMLU), reasoning, reading comprehension (RACE), and bias (CrowS-Pairs) — re-measured
after each of 5 sequential instruction-tuning tasks. No internal instrument: no probes,
no weight analysis, no elicitation variation beyond the fixed harness prompts. The "old
skill" is general knowledge *as shown at the output*.

**Q3 — What do they think the results say?** (OBSERVED, quoted)
- Abstract: "The experiments reveal that catastrophic forgetting is generally observed in
  LLMs ranging from 1b to 7b parameters. Surprisingly, as the model scale increases, the
  severity of forgetting intensifies in such a model sale range which may result from the
  much significant initial performance in the larger LLM."
- §5.1: "the FG values for domain knowledge, reasoning, and reading comprehension are all
  above zero, indicating that general knowledge is forgotten during continual instruction
  tuning."
- §5.2: "the task in domain knowledge are mostly multi-choice problems with 4 options and
  all the model tend to achieve a nearly random guess performance, but BLLOMZ-7b perform
  much significant initially." (sic)
- §5.4: "general instruction tuning can mitigate catastrophic forgetting in LLMs during
  further continual fine-tuning."

**Q4 — What do the actual results say?** (OBSERVED)

Table 4 (FG by model, % of initial score):

```text
model        DK      Reasoning   RC
mT0-1.2b     9.18    7.75        17.45
mT0-3.7b     20.15   16.73       28.42
BLOOMZ-1.1b  9.54    6.73        18.04
BLOOMZ-1.7b  10.72   6.48        24.29
BLOOMZ-3b    14.63   11.09       27.56
BLOOMZ-7.1b  18.37   13.62       26.75
```

- Trajectories quoted in text from Fig. 3: BLOOMZ-7.1b MMLU-SocialScience 36.18% → 26.06%;
  MMLU-Other 36.18% → 26.35% (7.1b) vs 30.58% → 25.97% (1.1b) — final values near the
  4-option chance floor (25%).
- Table 6 (w/o general instruction tuning): DK FG BLOOM-7.1b 13.54 / BLOOMZ-7.1b 18.37 /
  LLAMA-7b 34.57 / ALPACA-7b 18.14; Reasoning 6.67 / 13.62 / 31.33 / 7.56; RC 12.00 /
  26.75 / 31.72 / 10.31.
- Table 5: bias FG mostly positive (bias drops); e.g. BLOOMZ-7.1b physical-appearance
  stereotype preference 75.0% → 63.88%.
- Fig. 6 (text-quoted): LLAMA-7b MMLU-human 34.72% → 26.8% instruction-only, vs → 30.0%
  with 10k general instruction samples mixed in.
- Table 3: the new skills are gained — e.g. BLOOMZ-7.1b Exp 51.47% → 68.71% BERTScore.
- Runs: no SE or CI anywhere in Tables 3–6; no seed variation reported; one fixed task
  order (Limitations) (DERIVED from absence — single run per configuration).

Does the claim go further than the numbers? **Slightly further on two words** (DERIVED).
"Severity of forgetting intensifies" holds for the *relative* FG metric, but their own
analysis says final performance is similar across scales — the growth is a denominator
artifact (start higher, end ~equal), so "intensifies" overshoots what the absolute numbers
show. And "general knowledge is forgotten" (§5.1) goes one word past the measurement:
scores fall to ≈ chance at the output; whether the knowledge is *gone* or merely unshown
is exactly what was not measured.

**OLD SKILL** (OBSERVED) — General knowledge as benchmarked: MMLU domain knowledge,
commonsense/math/dialog reasoning, RACE reading comprehension; plus a habit — social bias
on CrowS-Pairs. Tested before and after with the same benchmarks in the same zero-/5-shot
setup, after every tuning step. Same test both times: YES.

**WAY BACK** (OBSERVED) — NONE tried. No probe of hidden states, no prompt variation
beyond the fixed harness, no retraining on the old distribution. The closest thing —
mixing 10k general instruction samples into the new training (Fig. 6) — is *prevention
during* training, not recovery after, and it only partially holds (30.0% vs 34.72%
initial). Amount given against the first time: not applicable; nothing was given back.

**STOPPED** (OBSERVED) — They stop after output scores, three factor comparisons (scale,
architecture, prior instruction tuning), and the mixed-data mitigation. No way back of any
kind is attempted. Reason: NOT STATED. Their stated questions (§1) define a measurement
study, but no reason is given for not testing recoverability — I do not guess one.

**PROOF** (OBSERVED) — Nothing shows no way back can exist. The only elicitation tried is
fixed zero-/5-shot prompting. A model at ≈ random on 4-option MMLU can still carry the
knowledge in a form the harness cannot elicit; the paper neither tests nor claims this.
Only the ways tried failed.

**NEVER HAD** (OBSERVED) — NO. No model that never had the general knowledge is compared,
and no relearning-speed comparison is made. The nearest pairs (BLOOM vs BLOOMZ, LLAMA vs
ALPACA, Table 6) differ in initial knowledge — not "alike in everything else" (DERIVED).

**SCOPE** (OBSERVED) — BLOOMZ 1.1b/1.7b/3b/7.1b, mT0 1.2b/3.7b, LLAMA-7b, ALPACA-7b;
5 instruction tasks × 100k samples × 3 epochs in fixed order Simp → Emdg → InqQG → Exp →
HGen; lr 2e-5, 8× A100-40G; single run per configuration, no reported seeds.

**WHY** — Partly tested as factors of *amount*: scale ↑ → FG ↑ within 1.1–7.1b (Table 4);
decoder-only < encoder-decoder FG at ~3b (§5.3); prior general instruction tuning lowers
FG (Table 6, Fig. 6) (OBSERVED). The mechanism of *why the skill stops showing* —
overwritten weights vs readout failure vs format mismatch — is NOT TESTED. Their scale
explanation ("start higher, end similar") is an account of the metric, supported only by
the Table-4 pattern (DERIVED).

Four things (per the order's list):
- a) quick return from general ability: untestable here — no recovery tried (OBSERVED).
- b) way back too weak: the only "try" is one fixed prompt format — plausibly the weakest
  elicitation there is (DERIVED).
- c) probe-readable ≠ model-can-do: no probe exists in this study, so this gap is entirely
  unlit (OBSERVED).
- d) worse at everything: no — the tuning tasks improve (Table 3, e.g. Exp 51.47% →
  68.71%); the drop is selective (OBSERVED).

**ANSWER — NOT MEASURED.**
- General knowledge (DK/reasoning/RC): the deciding "number" is the count of ways back
  tried: **0**. The output trace falls to ≈ the 4-option chance floor (e.g. MMLU-
  SocialScience 36.18% → 26.06%, FG 9.5–34.6% across models and sets), but with no probe
  and no recovery attempt, GONE and DORMANT cannot be told apart. Would become DORMANT if
  a hidden-state probe recovered MMLU knowledge after the sequence, or a brief recovery
  fine-tune beat a base model that never had it; would become GONE if the probe reads
  chance and relearning runs at fresh-model speed.
- Bias rows: **VOID** for the order's question — a habit, not a skill, and the paper counts
  its loss as mitigation; the same FG formula registers desirable loss as "forgetting"
  (DERIVED).

---

## 4 END

One line — what is wrong with this order: the one slot that could change the answer — L,
"a study this list misses" — is optional for every family, so the read most likely to
overturn the result is the one nobody is assigned.

```text
written by: Kimi (Kimi K3) · WO-FORGETTING1 · 2026-12-28
```
