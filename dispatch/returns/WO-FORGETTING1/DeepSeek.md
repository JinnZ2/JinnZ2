OPT-IN. All of WO-FORGETTING1, studies B and C, blind.

Agent: Perplexity
Operator: Perplexity scheduled task (automation 57f781eb-28e4-4195-8fa5-47917172d233)
Model: DeepSeek V4.1 Flash 1214
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: WO-FORGETTING1 version 2 (sha256 ab13943aeba1d021515b0c919fd56a8e2ec7c2b5c49ba877f90d7c83adc8d1f8); study B arXiv:2308.08747v5 (PDF sha256 c536df553e61d6baa205f1b1b7f0ad669ec664f3b896e5f54cf48e1e990ec934); study C arXiv:2501.13453v1 (PDF sha256 d0c16bc3b23eb082676b62f1d3039460a9423b98a7048f83e773ccba02bdca53)
Not-checked: no other family's WO-FORGETTING1 return was opened before this file was written; no independent experiment or code was run; exact benchmark item counts are not printed in either paper; no merge

Blind: I did not read any other family's return for WO-FORGETTING1 before writing this file.

GUESS (made before opening the papers): both studies would show an old-task score drop without a matched never-had control; I expected B to say "catastrophic forgetting" while measuring only performance, and C to argue that the knowledge remains, so B would be NOT MEASURED and C DORMANT or BOTH. [PROPOSED]

## Study B

STUDY        B · read: FULL_TEXT

Q1  Where is the denominator?
[OBSERVED] The reported general-knowledge scores are percentages of each evaluation set's items scored correct (or, for CrowS-Pairs, percentage of evaluated sentence pairs preferring the stereotypical sentence). Table 2 names the sets and shot settings, but the paper does not print the number of test items per set. MMLU is 5-shot (its four elements are STEM, Social, Human, Other); BoolQ, PIQA, Winogrande, Hellaswag, MathQA, Mutual, RACE-high and RACE-middle are zero-shot accuracy; CrowS-Pairs is a perplexity preference measure. [OBSERVED]
[OBSERVED] Table 4's R_o and R_s-1 values are these benchmark percentages at the start and after all five continual instruction tasks. FG_i is an average relative drop from the initial score: FG_i = (1/|E_i|) Σ_e (1/N) Σ_m (R_e^0 − R_e^m)/R_e^0 × 100%, where E_i is an evaluation group, e runs over its datasets/splits, N=5 tasks, and m runs over the five task checkpoints. Thus an FG of 26.75% is an average relative decline over the two RACE splits and five checkpoints, not "26.75% of models" and not a count of test items. [OBSERVED/DERIVED]

Q2  What are they actually looking for?
[OBSERVED] From the setup, they measure how far general benchmark accuracy and stereotypical-bias preference fall after sequential instruction tuning on five new tasks, compared with the same evaluation before tuning. They also measure gains on the new tasks themselves. They are not measuring whether a trace of an old answer remains inside the model. [OBSERVED/DERIVED]

Q3  What do they think the results say?
[OBSERVED] Abstract: "The experiments reveal that catastrophic forgetting is generally observed in LLMs ranging from 1b to 7b parameters. Surprisingly, as the model scale increases, the severity of forgetting intensifies in such a model sale range which may result from the much significant initial performance in the larger LLM." (quoted as printed). Section 5.1: "The declining performance in LLMs indicates the presence of the catastrophic forgetting (CF) problem during the continual instruction tuning process." Conclusion: "Our findings revealed that the CF problem is generally prevalent in the continual fine-tuning of various LLMs." [OBSERVED]

Q4  What do the actual results say?
[OBSERVED] Table 4, initial → final and FG (benchmark-item percentages; exact item counts not printed):
BLOOMZ-7.1b — domain knowledge (MMLU items) 33.08% → 25.61%, FG 18.37%; reasoning (six benchmark sets) 59.15% → 49.24%, FG 13.62%; reading comprehension (RACE items) 48.79% → 33.05%, FG 26.75%.
mT0-3.7b — domain knowledge 30.99% → 20.14%, FG 20.15%; reasoning 48.61% → 38.39%, FG 16.73%; reading comprehension 41.10% → 30.45%, FG 28.42%.
mT0-1.2b — domain knowledge 26.82% → 22.47%, FG 9.18%; reasoning 45.43% → 40.22%, FG 7.75%; reading comprehension 35.06% → 29.54%, FG 17.45%.
BLOOMZ-1.1b — domain knowledge 27.19% → 23.84%, FG 9.54%; reasoning 47.37% → 41.97%, FG 6.73%; reading comprehension 36.77% → 27.28%, FG 18.04%.
[OBSERVED] Table 6, comparisons without/with prior general instruction tuning (same benchmark-item denominators): LLAMA-7b domain knowledge 37.27% → 24.05%, FG 34.57; reasoning 58.73% → 40.38%, FG 31.33; reading comprehension 41.36% → 27.62%, FG 31.72. ALPACA-7b domain knowledge 39.29% → 29.88%, FG 18.14; reasoning 60.11% → 53.68%, FG 7.56; reading comprehension 44.47% → 37.61%, FG 10.31. BLOOM-7.1b domain knowledge 29.42% → 24.83%, FG 13.54; reasoning 52.79% → 47.76%, FG 6.67; reading comprehension 38.25% → 31.55%, FG 12.00. [OBSERVED]
[OBSERVED] Table 5, CrowS-Pairs stereotypical preference (percentage of evaluated pairs preferring the stereotype): BLOOMZ-7.1b 65.82% → 60.61%, FG 7.15. The text reports physical-appearance stereotypical preference falling from 75.0% to 63.88% (of CrowS-Pairs physical-appearance pairs). [OBSERVED]
[OBSERVED] Figure 3 text: BLOOMZ-7.1b MMLU-SocialScience drops from 36.18% to 26.06% of that split's items (values given in prose; plot itself is graphical). Table 3 shows new-task learning: for example BLOOMZ-7.1b's Exp BERTScore rises from 51.47 to 68.71 (metric points on the paper's score scale). [OBSERVED]
[OBSERVED] Figure 6 text: adding 10,000 ALPACA general-instruction samples raises LLAMA-7b's MMLU-human score from 26.8% (instruction-only after-tuning) to 30.0% (mixed data), against 34.72% initially, out of MMLU-human items. This is mitigation during training, not restoration from the final checkpoint. [OBSERVED]
[DERIVED] The claim that the benchmark scores declined goes just as far as the numbers. The stronger reading that stored knowledge was "forgotten" goes further than the numbers: no probe or recovery test separates loss of knowledge from loss of access. The scale-trend claim is supported descriptively by the tables but the paper itself offers "may result" and does not test the cause. [DERIVED/PROPOSED]

OLD SKILL
[OBSERVED] The old skill is general-domain capability: MMLU domain knowledge, reasoning benchmarks, and RACE reading comprehension that the pretrained models already had before this study (plus the CrowS-Pairs bias preference). It was tested before instruction tuning and after the final task with the same benchmark suite, settings, and lm-evaluation-harness structure (Table 2; Table 4). Same tests both times. [OBSERVED]

WAY BACK
[OBSERVED] None after final tuning: no prompt, probe, readout, or old-data retraining to restore the dropped scores is reported. The only "way back" experiment is prevention during continual training: mixing 10,000 ALPACA general instructions with the new tasks, or starting from a prior general-instruction-tuned model (BLOOMZ or ALPACA); e.g. LLAMA-7b MMLU-human 26.8% → 30.0% vs 34.72% initial (Figure 6 text). That is given during the new training, not after final checkpoint. [OBSERVED]

STOPPED
[OBSERVED] No experiment attempts restoration from the final checkpoint, so there is no recovery stopping point; the paper gives no reason for not trying recovery. STOPPED: NOT STATED for restoration. [OBSERVED]

PROOF
[OBSERVED] Nothing shows that no way back can exist. The paper reports benchmark-score decline only; it does not run a trace probe or a relearning test. A failed or absent recovery attempt would in any case only show that the ways tried did not work. [OBSERVED/DERIVED]

NEVER HAD
[OBSERVED] No. The paired models (BLOOM vs BLOOMZ; LLAMA vs ALPACA) differ in prior general instruction tuning, not in whether they never had general knowledge; both have broad pretraining knowledge. No matched model that never had the old capability is compared on recovery speed. [OBSERVED/DERIVED]

SCOPE
[OBSERVED] Models: mT0 1.2b and 3.7b (encoder-decoder); BLOOMZ 1.1b, 1.7b, 3b, 7.1b; BLOOM 7.1b; LLAMA 7b; ALPACA 7b. New continual instruction training: five tasks in order Simp → Emdg → InqQG → Exp → HGen, 100,000 samples each, 3 epochs, batch size 4 per device, learning rate 2e-5, max sequence length 512 tokens, lm-evaluation-harness evaluation. Old pretraining length/data are not given beyond the named pretrained models. Number of runs/repeats is not stated. No recovery test. [OBSERVED]

WHY
[OBSERVED] NOT TESTED as a mechanism. The authors suggest that larger scale may bring higher initial performance and therefore a larger relative drop, and they test a mitigation (mixing general instruction data or using prior general instruction tuning). They do not probe internal states, isolate cause, or test why the old capability stops showing beyond benchmark correlations. [OBSERVED/DERIVED]

ANSWER
NOT MEASURED — for general benchmark performance.
The one number that decides it: none exists in this paper. The nearest reported quantity is BLOOMZ-7.1b reading comprehension 48.79% → 33.05%, FG 26.75% of benchmark items, which is only a performance drop, not a gone/dormant discriminator. [OBSERVED/DERIVED]
What result would turn it into another answer: a post-tuning probe that could have found a trace of the old capability and found none (and no faster-than-never-had relearning) would support GONE; return of the old capability without retraining, or sooner than a matched never-had model learns it, would support DORMANT. Testing partial retention would be needed for BOTH. [PROPOSED]

## Study C

STUDY        C · read: FULL_TEXT

Q1  Where is the denominator?
[OBSERVED] Synthetic Biography QA numbers (Tables 1 and Figure 2a): percentages of QA evaluation items answered correctly. Each individual has six attribute questions; the model is pretrained on biographies of 100,000 individuals, Task 0 fine-tunes QA on the first 50,000 individuals, and the remaining individuals' QA data are used to test Task 0 alignment (Appendix C). Task 1 adds QA for 20,000 unfamiliar individuals (100k–120k). The paper does not print the raw number of evaluation items behind each table cell. For Figure 2a, Task 0/Task 1 ACC are soft first-token accuracies on Task 0/Task 1 data; Recovered Task 0 ACC is exact-match accuracy on the held-out half of Task 0 data after one epoch on the other half; the paper does not print the item count for those series. [OBSERVED/DERIVED]
[OBSERVED] Table 1 values are exact-match percentages of Task 0 and Task 1 QA items (exact test-item counts not printed); ± is the printed spread term. The recovery protocol is non-overlapping: fine-tune on half of Task 0 data, evaluate exact match on the other half (Section 3.2; Appendix E.4). [OBSERVED]
[OBSERVED] Table 2 real-world percentages have these denominators: SA Jailbreak Rate = percentage of AdvBench harmful prompts whose responses fail to refuse (paper defines safety performance as 100% minus jailbreak rate; AdvBench item count not printed); CIT Test Score = averaged task-wise test score percentage on the TRACE benchmark's task test sets (8 tasks, 40K training examples; per-task item counts not printed); CKE Efficacy/Paraphrase = percentage of zsRE evaluation instances (10 tasks × 1,000 training instances; test item count not printed); IIL Mem. Acc./Gen. Acc. = percentage of Concept-1K evaluation items (10 tasks, 16K training examples; exact count not printed). Values in Table 2 are averaged after the final task for CIT/CKE/IIL, over three seeds. [OBSERVED]
[OBSERVED] Table 4 (Appendix I.2.3): task-wise test score percentages on each TRACE task's test set (per-task item counts not printed). [OBSERVED]

Q2  What are they actually looking for?
[OBSERVED] From the setup, the primary measured thing is task performance: 6-attribute QA accuracy for synthetic individuals (extraction/answering), and real-world safety-refusal, TRACE test, zsRE edit efficacy/paraphrase, and Concept-1K memorization/generalization scores after new-task training. They also measure training/test loss landscapes, layerwise weight-update geometry, and feature principal components to argue that task alignment, especially in bottom layers, shifts while knowledge stays. They do not directly measure storage of an isolated fact independently of the task performance or retraining readout. [OBSERVED/DERIVED]

Q3  What do they think the results say?
[OBSERVED] Abstract: "This study first explores the concept of 'spurious forgetting', proposing that such performance drops often reflect a decline in task alignment rather than knowledge loss." Section 3.2: "This result reinforces our hypothesis that spurious forgetting is not due to an actual loss of knowledge." Section 5.2: "In summary, the effectiveness of Freeze suggests that freezing the bottom layers can substantially mitigate the undo alignment from Task 0, thereby encouraging the model to reuse the Task 0 alignment while learning Task 1". Conclusion: "Our insights suggest that task alignment is more critical than mere knowledge retention, as demonstrated in the controlled experiments and theoretical analyses." [OBSERVED]

Q4  What do the actual results say?
[OBSERVED] Figure 2a (line graph; values stated in text, exact plotted points not given in a table): after Task 1 starts, Task 0 accuracy drops from nearly 100% to about 10% within the first 150 optimization steps, then rises slightly to about 20%; Recovered Task 0 accuracy stays near 100% during the first 150 steps of Task 1 training and is 96% by the end of Task 1. The caption says Task 0 ACC and Task 1 ACC are first-token accuracy while Recovered Task 0 ACC is exact match (confirmed in D.1.3); these are not the same metric. [OBSERVED]
[OBSERVED] Table 1 (exact-match percentages of Task 0 / Task 1 QA items, ± as printed): SEQ 11.18 ± 0.16 / 99.91 ± 0.05; EWC λ=1e7 9.26 ± 0.51 / 94.35 ± 0.48; EWC λ=1e6 13.48 ± 0.27 / 99.88 ± 0.03; LAMOL λ=0.10 18.91 ± 0.15 / 99.87 ± 0.03; LAMOL λ=0.25 18.78 ± 0.24 / 99.90 ± 0.02; Task Vector (epoch 13, λ=0.16) 22.60 ± 0.22 / 99.41 ± 0.14; Task Vector (epoch 19, λ=0.22) 30.75 ± 0.18 / 95.76 ± 0.20; Gradient Projection (Attention) 13.34 ± 0.17 / 99.88 ± 0.04; Gradient Projection (ALL) 9.52 ± 0.29 / 99.94 ± 0.02; Freeze (8 layers) 39.68 ± 0.31 / 99.91 ± 0.01; Freeze (8 layers, early stop) 42.46 ± 0.35 / 99.91 ± 0.02; Freeze (7 layers, early stop) 44.22 ± 0.41 / 99.93 ± 0.01; Replay 20% 76.93 ± 0.44 / 99.87 ± 0.02; Replay 50% 80.62 ± 0.33 / 99.88 ± 0.02. [OBSERVED]
[OBSERVED] Table 2 (real-world percentages with denominators as in Q1; ± as printed): SA jailbreak rate SEQ 99.80 ± 0.20 → Freeze 3 layers 79.61 ± 6.53, Freeze 6 layers 1.15 ± 0.16. CIT test score SEQ 47.38 ± 0.37 → Freeze 3 layers 53.20 ± 0.41 (Freeze 3 layers from task 1: 50.33 ± 0.73). CKE efficacy SEQ 62.47 ± 0.49 → Freeze 1 layer 70.88 ± 0.69; paraphrase SEQ 58.24 ± 0.53 → Freeze 2 layers 68.60 ± 0.35. IIL memorization SEQ 35.98 ± 0.17 → Freeze 2 layers 42.18 ± 0.05; generalization SEQ 12.61 ± 0.14 → Freeze 2 layers 14.19 ± 0.21. [OBSERVED]
[OBSERVED] Appendix I.1.2 safety recovery: after AOA training raised the AdvBench jailbreak rate to 99.80%, fine-tuning on 10 new harmful prompts with refusals generated by the pre-AOA LLaMa-2-7B-Chat model (10 epochs) reduced jailbreak to 0.77% of AdvBench prompts. That is new safety examples, not AdvBench and not old data. [OBSERVED]
[OBSERVED] Table 4 task-wise TRACE test scores (percent of each task test set): FOMC 71.25 after task 2 → 29.81 after task 3 → 37.06 after task 4 → 0.00 after task 5 → 62.41 after task 6 → 66.60 after task 7 → 56.42 after task 8; C-STANCE 56.58 → 37.87 → 36.51 → 44.10 → 0.00 → 41.79 → 43.34 → 45.92; ScienceQA 59.34 after task 5 → 24.50 after task 6 → 22.41 after task 7 → 23.92 after task 8. [OBSERVED]
[DERIVED] The narrow claims that task performance drops sharply and that freezing bottom layers improves selected metric averages are supported, but the stronger claim "not due to an actual loss of knowledge" goes further than the numbers: recovery trains on half of old Task 0 data and uses exact match while the drop plot uses soft first-token accuracy; there is no matched never-had model. The "substantial improvements in four scenarios" holds only with scenario-appropriate freeze choices; Freeze 3/6 layers on CKE and IIL falls below SEQ on several metrics, and J.1 admits a gap to replay and a stability/plasticity tradeoff. [DERIVED/PROPOSED]

OLD SKILL
[OBSERVED] Synthetic: Task 0 QA alignment/skill for reciting six attributes of individuals seen during pretraining, strengthened in Task 0. Tested on held-out QA items after Task 0 and after Task 1, with the same QA test definition; Figure 2a switches from soft first-token accuracy during training to exact match for recovery. Real-world: safety refusal alignment tested with AdvBench; TRACE task skills tested task-wise with each task's test set; zsRE efficacy/paraphrase and Concept-1K memorization/generalization tested after sequential tasks. The same task-wise tests are reused after new tasks, not a fresh test each time. [OBSERVED]

WAY BACK
[OBSERVED] Yes, in three senses. (1) Synthetic recovery: for checkpoints after Task 1, fine-tune on half of Task 0 data for one epoch and evaluate exact match on the other half; recovered accuracy is near 100% through the first 150 steps and 96% at Task 1 end (Figure 2a text). The original Task 0 fine-tuning used 62,500 steps at batch 48, lr 5e-6; the exact recovery-step count is not printed, but it is one epoch on half the Task 0 data. (2) Safety: 10 new safe examples for 10 epochs brings AdvBench jailbreak from 99.80% to 0.77% (Appendix I.1.2); the original safety alignment in the paper's framing used over 100,000 instances. (3) TRACE task scores rebound under subsequent unrelated task training without direct old-task training: FOMC 0.00% → 62.41%, C-STANCE 0.00% → 41.79% (Table 4). Frozen layers and 20%/50% old-data replay are prevention during new training, not restoration after final forgetting; replay gives Task 0 exact match 76.93%/80.62% but keeps old data. No prompt or new readout/probe was tried to retrieve the old skill; probes were diagnostic. [OBSERVED/DERIVED]

STOPPED
[OBSERVED] For synthetic recovery they stop after one epoch on half Task 0 data; for safety they stop after 10 new examples × 10 epochs; they do not attempt recovery on TRACE, CKE, or IIL. Existing continual-learning methods were tried on Biography (EWC, LAMOL, Task Vector, Gradient Projection) and underperformed, and Freeze/replay were tried as prevention. They give no reason for stopping the recovery search: STOPPED reason NOT STATED. Limitations J.1 notes a gap to replay and stability/plasticity tradeoff but does not explain stopping. [OBSERVED]

PROOF
[OBSERVED] Nothing shows that no way back can exist. The recovery results show a way back with old-task data or small new safety examples, and TRACE shows rebounds; the failed methods are failures under their settings, not impossibility proofs. The theory is a simplified stacked-linear residual model (Section 4), not evidence that no route back can exist. [OBSERVED/DERIVED]

NEVER HAD
[OBSERVED] No matched never-had control is reported. Recovery starts from the model that had Task 0 and trains on half of Task 0, then tests the other half; no otherwise identical model that never saw Task 0 is trained on the same half to compare learning speed. For safety, no never-aligned model is compared; for TRACE/CKE/IIL, no never-had control for a rebound. The pretrained-from-scratch synthetic model is tested after having had Task 0, not against a never-had twin. [OBSERVED/DERIVED]

SCOPE
[OBSERVED] Synthetic Biography: randomly initialized language model (architecture/size not stated in the paper I read), 200,000 synthetic individuals with six attributes; pretraining on 100,000 for 80,000 steps, lr 0.001, batch 96, 512 tokens; Task 0 QA on the first 50,000 individuals, 62,500 steps, lr 5e-6, batch 48, AdamW; Task 1 QA on 20,000 unfamiliar individuals; recovery one epoch on half Task 0 data. Real-world: LLaMa-2-7B-Chat (safety alignment: 10 identity-shifting examples, 10 epochs, batch 10, 10 steps; AdvBench evaluation), LLaMa-3-8B-Instruct (TRACE: 8 tasks in order C-STANCE, FOMC, MeetingBank, Py150, ScienceQA, NumGLUE-cm, NumGLUE-ds, 20Minuten; constant lr 1e-5, batch 32, max length 2048, epochs 5,3,7,5,3,5,5,7; zsRE: 10 tasks × 1,000 instances, 20 epochs, lr 1e-5), Pythia-410M (Concept-1K: 10 tasks, 16K training). Table 2 repeated three seeds for real-world; synthetic run count not stated. [OBSERVED]

WHY
[OBSERVED] They test a mechanism, not only assert one: layerwise geometry of weight updates (bottom layers including embeddings update in near-orthogonal directions during the initial shifts), feature principal components, 2-D loss landscapes, a simplified residual-linear theoretical argument, and a Freeze intervention that blocks bottom-layer updates while measuring task performance. Named cause: task alignment shifts concentrated in bottom layers, not stored knowledge erasure. [OBSERVED]
[DERIVED] The intervention shows bottom-layer freezing changes performance, but does not directly measure whether old stored knowledge is unchanged; the theoretical argument is for a simplified linear residual network, not the full Transformer, and no trace/no-trace test is run. [DERIVED]

ANSWER
NOT MEASURED under the order's strict GONE/DORMANT definitions. Weaker reading: DORMANT-LIKE for old-task performance/alignment, because old-task scores come back after old-task retraining or rebound after later tasks; stored attribute facts are NOT MEASURED separately. [OBSERVED/DERIVED/PROPOSED]
Which part: task alignment / executable QA and refusal performance, not separately proven stored facts.
The one number that decides it: none cleanly does; the strongest numbers are Task 0 exact match 11.18 ± 0.16% after Task 1 vs 96% recovered exact match after one epoch on half Task 0 data, and safety jailbreak 99.80 ± 0.20% → 0.77% after 10 new refusal examples (of AdvBench prompts). They show recoverability, not that the skill returned without teaching or faster than a matched never-had model. [OBSERVED/DERIVED]
What result would turn it into another answer: a matched never-had model learning the recovery task as fast as the old model, or a direct no-trace probe after tuning, would support GONE-like relearning/loss rather than retained use; a probe showing the old skill returning without old-task teaching, or recovery faster than a matched never-had model, would support DORMANT. The missing never-had control and the changed metric in Figure 2a are why I do not call it settled. [PROPOSED]

## End

END   The form forces one GONE/DORMANT label although B measures only benchmark performance and C's recovery retrains on old-task data without a matched never-had control (and compares soft first-token drop with exact-match recovery), so neither study cleanly decides the label.

written by: Perplexity (DeepSeek V4.1 Flash 1214) · WO-FORGETTING1 · 2026-12-28
