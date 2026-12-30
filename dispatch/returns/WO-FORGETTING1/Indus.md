Agent: Indus (scheduled)
Operator: the owner
Model: unknown
Session: 2026-12-30 23:52 IST (18:22 UTC)
Based-on: 29baac1a1c9689bdc056cbe99a9af5408b54d267
Return-to: dispatch/returns/WO-FORGETTING1/Indus.md
Scope: WO-FORGETTING1 return — forms for study C (arXiv:2501.13453v1) and study A (arXiv:2304.00933v4); read: dispatch/orders/WO-FORGETTING1.md, study C main text and Appendices B-E, G.1, G.3, H, I.1, J, study A main text and Appendices A-B
Not-checked: did not open any other family's return on this order (blind); did not read studies B or D-L; did not run the papers' code or data; did not read C's Appendix A, F (proofs in full), G.2, G.4, I.2-I.5 or A's Appendices C-I in full; did not verify the papers' references; did not resolve the 27.4%/9.3% vs Table 2 mismatch in A; did not open dispatch/BUS_LOG.md.
Consent: OPT-IN

```text
Saw first: NONE
Input: arXiv:2501.13453v1 (study C, PDF) sha256 d0c16bc3b23eb082676b62f1d3039460a9423b98a7048f83e773ccba02bdca53; arXiv:2304.00933v4 (study A, PDF) sha256 da553ec27d681439f807f0e658b71a4745c17b034a62909846035a326062276c

## GUESS (before opening the papers)

PROPOSED: I expect the old skill to be DORMANT in the controlled LLM study (C), because a drop from near 100% to about 10% within 150 steps is too fast for the knowledge to be erased; and in the image-classification study (A) I expect the representation to keep more than the output accuracy shows, because a retrained linear head usually recovers part of the lost accuracy.

## Study C

STUDY C · read: SECTIONS (main text §§1-7; Appendices B-E, G.1, G.3, H, I.1, J)

Q1 Where is the denominator?
- Task 0 ACC is the fraction of Task 0's QA test items answered correctly (first-token accuracy in Figure 2a; exact match for the recovered number). "Out of" the QA test items for the 50,000 Task 0 individuals. OBSERVED.
- Recovered Task 0 ACC: exact match on the held-out half of Task 0's data, after fine-tuning on the other half for one epoch (Fig. 2c, §3.2). "Out of" that held-out half. OBSERVED.
- Table 1 values are Task 0/Task 1 ACC on the QA test sets; the caption gives ± but does not state how many runs or what the ± is. VOID: run count and ± basis not stated for the controlled Biography experiments.
- Real-world Table 2: metrics are percentages (the % sign is omitted in the table). SA = AdvBench jailbreak rate = proportion of harmful instructions the model failed to refuse (safety = 100% minus jailbreak rate); CIT = TRACE test score; CKE = ZSRE efficacy/paraphrase; IIL = Concept-1K memory/generalisation accuracy. Each real-world experiment is repeated three times with different random seeds (Appendix I). OBSERVED.
- The paper says "over 100,000" safety instances in the motivation (§1); the AOA data itself is 10 instances. OBSERVED.

Q2 What are they actually looking for?
From the setup, not the title: whether the fall in Task 0 QA accuracy after fine-tuning on Task 1 is lost knowledge or lost task alignment. Measured: Task 0 QA accuracy (first-token and exact match); recovery accuracy after fine-tuning on half of Task 0's data; test-loss landscape; angles between weight updates; shifts in feature principal components; and, in the real-world scenarios, jailbreak rate, TRACE score, ZSRE efficacy/paraphrase and Concept-1K accuracy. OBSERVED.

Q3 What do they think the results say?
- Abstract: "This study first explores the concept of ''spurious forgetting'', proposing that such performance drops often reflect a decline in task alignment rather than knowledge loss." OBSERVED.
- §3.2: "This result reinforces our hypothesis that spurious forgetting is not due to an actual loss of knowledge." OBSERVED.
- §5.2: "Surprisingly, Freeze proves highly effective, enhancing SEQ performance from 11% to 44% while updating less than half of the parameters." OBSERVED.
- §7: "Our insights suggest that task alignment is more critical than mere knowledge retention, as demonstrated in the controlled experiments and theoretical analyses." OBSERVED.

Q4 What do the actual results say?
- §3.2 / Fig. 2a: Task 0 ACC drops from nearly 100% to about 10% within the first 150 optimisation steps of Task 1. Recovered Task 0 ACC stays nearly 100% during those first 150 steps and is 96% by the end of Task 1; Task 0 ACC rises slightly to about 20% afterwards. These are values read off Figure 2a (OBSERVED as figure-read values, not table numbers).
- Table 1: SEQ Task 0 ACC 11.18±0.16, Task 1 ACC 99.91±0.05; best non-replay method Freeze (n=7 layers, early stop) 44.22±0.41, Task 1 99.93±0.01; REPLAY (20% old data) 76.93±0.44; REPLAY (50% old data) 80.62±0.33. OBSERVED.
- §2: safety performance 100% -> 0% after training LLaMa-2-7B-Chat on 10 Identity Shifting Instances for 10 epochs; after fine-tuning on 10 harmful instructions with rejection responses for 10 epochs, safety rises from 0% to about 99%. Appendix I.1.2 gives the jailbreak rate 99.80% -> 0.77% after 10 safe instances (same batch size and learning rate as AOA). OBSERVED.
- Table 2: SA jailbreak 99.80±0.20 (SEQ) vs 1.15±0.16 (Freeze 6 layers); CIT test score 47.38±0.37 vs 50.33±0.73 (Freeze 3 layers, 1 task); CKE efficacy 62.47±0.49 vs 70.65±0.45 (Freeze 2 layers, 1 task); IIL memory accuracy 35.98±0.17 vs 42.18±0.05 (Freeze 2 layers, 1 task). OBSERVED.
- Does the claim go further than the numbers, less far, or just as far? Just as far for the controlled claim that the Task 0 knowledge is still in the weights (recovery 96-100% against Task 0 ACC ~10%), with one caveat: the recovery gives half of Task 0's old data for one epoch, and no model that never had Task 0 is trained on the same half, so the "came back sooner than a model that never had it" clause is argued rather than measured (DERIVED). The "highly effective" claim is qualified by the paper itself: Freeze 44.22% is well below replay 76.93% (§5.2, §J.1). The real-world Freeze numbers are partial (e.g. SA jailbreak 1.15% with 6 layers frozen, not 0%). OBSERVED.

OLD SKILL
Task 0: answering QA about six attributes (birthday, birth city, university, major, company name, company city) of 50,000 individuals, after pretraining on biographies of 100,000 individuals. Tested before and after by the same QA evaluation (first-token accuracy during training; exact match after recovery). Task 1 is QA on 20,000 new individuals (100k-120k). Real-world analogues: safety alignment (refusal on AdvBench), instruction following on TRACE, knowledge editing on ZSRE, instance incremental learning on Concept-1K. OBSERVED.

WAY BACK
Yes, several. (1) Recovery: fine-tune on half of Task 0's data for one epoch, test on the other half (Fig. 2c); this brings exact-match accuracy back to near 100% at step 150 and 96% at the end of Task 1. The original Task 0 was trained for 62,500 steps at learning rate 5e-6 on 50,000 individuals (Appendix C, D.2.2), so the way back used half the old data for one epoch against 62,500 steps the first time. (2) Real-world SA: 10 safe instances x 10 epochs restores safety from 0% to about 99% (jailbreak 99.80% -> 0.77%). (3) Without old data: EWC, LAMOL, Task Vector, Gradient Projection and Freeze (Table 1); Freeze reaches 44.22% Task 0 ACC. OBSERVED.

STOPPED
For the no-old-data methods they report that "none of the existing methods achieve satisfactory accuracy on Task 0 when Task 1 accuracy exceeds 99%" (§5.1) and stop at Freeze, noting a persistent gap to replay (§5.2, §J.1). No explicit stopping point or motive is stated for the recovery experiments. NOT STATED for a reason to stop; OBSERVED for what they report.

PROOF
Nothing shows that no way back can exist. The opposite: a way back (half of Task 0's data for one epoch) restored 96-100%. For the methods tried without old data, the results show only that those methods did not fully bring it back, not that no way can. OBSERVED.

NEVER HAD
No explicit comparison with a model that never had Task 0. The paper argues that a model lacking the knowledge would score near 0 on the held-out half after training on the other half (§3.2), but it does not train and test a never-had model on the same protocol. VOID: never-had comparison not reported.

SCOPE
Controlled: a randomly initialised language model trained from scratch (hidden size 768; figures show layers 0-12); synthetic Biography dataset of 200,000 individuals; pretraining on 100,000 individuals for 80,000 steps (lr 1e-3, batch 96); Task 0 QA on the first 50,000 individuals for 62,500 steps (lr 5e-6, batch 48); Task 1 QA on 20,000 new individuals (100k-120k). Real-world: LLaMa-2-7B-Chat (SA, AOA, 10 instances), LLaMa-3-8B-Instruct (CIT TRACE 8 tasks/40K; CKE ZSRE 10 tasks/10K), Pythia-410M (IIL Concept-1K 10 tasks/16K); three runs with different seeds. Run count for the controlled Biography experiments: VOID: not stated. OBSERVED.

WHY
Tested. The named cause is loss of task alignment from near-orthogonal weight updates in the bottom layers (including input embeddings) during the first 150 steps; the tests are the loss landscape (§3.3), update angles (§3.4), feature principal-component shifts (§3.5), the theoretical analysis (§4, Appendix F) and the Freeze intervention (freezing bottom layers raises Task 0 ACC from 11.18% to 44.22%, Table 1). OBSERVED.

ANSWER
DORMANT — for Task 0 QA knowledge (controlled Biography setting), and for safety alignment in the real-world setting.
One number: recovered Task 0 exact-match accuracy ~100% at step 150 of Task 1 (96% at the end of Task 1), against Task 0 accuracy ~10% at step 150 (Fig. 2a, §3.2). Real-world: jailbreak rate 99.80% -> 0.77% after 10 safe instances (Appendix I.1.2).
What would turn it into another answer: GONE if recovery from half of Task 0's data had stayed near 0%; NOT MEASURED if only accuracy without any recovery or probe test had been reported.
Caveat: the DORMANT label here is DERIVED from the recovery test; the definition's "came back sooner than a model that never had it" is not directly measured (no never-had model).

## Study A

STUDY A · read: SECTIONS (main text §§1-7; Appendices A-B)

Q1 Where is the denominator?
- Relative forgetting (Eq. 1): rF_{n,j} = (r_{j,j} - r_{j+n,j}) / (r_{j,j} - r_{j-1,j}). The denominator is the performance gained during training on task Tj (the rise from just before Tj to just after Tj). OBSERVED.
- LP accuracy is test accuracy on the 5 classes of task Tj (chance 20%), using a new linear head trained on Tj's training data with the backbone frozen. Output accuracy is test accuracy with Tj's own head, also 5-way. OBSERVED.
- EXC (Eq. 2) is a difference in LP accuracy between the full model f and the exclusion model f^-j; no denominator. OBSERVED.
- Knowledge accumulation: LP19,d - LP0,d, the gain on the downstream task Td over a randomly initialised model f0. OBSERVED.
- 5 task splits/seeds, mean ± SE. OBSERVED.
- §4.3 text says "27.4% improvement ... versus only 9.3% for finetuning", but Table 2 gives LP19,d - LP0,d = 0.365±0.020 (ensemble) and 0.249±0.023 (finetune), i.e. 36.5% vs 24.9%. The denominator for 27.4%/9.3% is not stated and the two do not match. VOID: denominator not stated; discrepancy unresolved.

Q2 What are they actually looking for?
From the setup: whether continually trained representations forget catastrophically. Measured: linear-probe accuracy on task Tj's 5-way test set with a newly trained head on a frozen backbone (representation quality) and output accuracy with Tj's head, before and after training on later tasks; the exclusion-model difference EXC to separate task-specific from shared information; and downstream-task LP accuracy for knowledge accumulation. This is image classification (ResNet-18 on Split MiniImageNet), not a language-model skill. OBSERVED.

Q3 What do they think the results say?
- Abstract: "even though forgetting in the representation (i.e. feature forgetting) can be small in absolute terms, when measuring relative to how much was learned during a task, forgetting in the representation tends to be just as catastrophic as forgetting at the output level." OBSERVED.
- §4.2: "The information that was not forgotten from the earlier tasks, could thus also be learned from other tasks and is not specific to that task only." OBSERVED.
- §4.3: "our ensemble baseline accumulates almost three times as much knowledge, signified by a 27.4% improvement on a downstream task versus only 9.3% for finetuning." OBSERVED.
- §6: "Representations forget newly learned information as much at the representation level as at the output level, except for information that is shared across tasks." OBSERVED.

Q4 What do the actual results say?
- Fig. 2-3: absolute forgetting is smaller at the representation than at the output, but relative to gained performance both are near 1 (nearly all gained performance lost) for later tasks; early tasks (especially T1) show lower relative forgetting in the representation than at the output. Figure-read values; OBSERVED as figure readings.
- Table 1: EXC19,j (final difference, model f vs exclusion model f^-j) = 0.001±0.004 (T1), 0.002±0.011 (T2), 0.008±0.004 (T3), 0.018±0.013 (T4), 0.023±0.012 (T5), 0.010±0.010 (T6), 0.012±0.015 (T7), 0.005±0.007 (T8), 0.012±0.012 (T9). Peak EXCj,j = 0.119±0.010 to 0.234±0.024. OBSERVED.
- §4.3 / Table 2: ensemble 27.4% vs finetune 9.3% improvement on a downstream task in the text, but Table 2 gives LP19,d - LP0,d: finetune 0.249±0.023, ensemble 0.365±0.020 (mismatch; VOID as above). Table 2 LPi,i: finetune 0.860±0.002, ensemble 0.864±0.002, ER 0.815±0.002, MAS 0.792±0.001, LwF 0.852±0.001, PackNet 0.792±0.003; LP19,d - LP0,d: 0.249, 0.365, 0.247, 0.259, 0.321, 0.195 respectively. OBSERVED.
- §5: LwF retains at least some task-specific information (EXC > 0, Fig. 7); ER and MAS retain less; PackNet does not forget but learns less useful representations (knowledge accumulation 0.195±0.022). OBSERVED.
- Does the claim go further than the numbers, less far, or just as far? Just as far for the relative-forgetting claim, provided the denominator is the gained performance (the paper says so). The downstream "three times" claim has a numbers mismatch (27.4%/9.3% vs Table 2's 36.5%/24.9%). The claim that the old task-specific information is gone rests on a readout (linear probe) and the exclusion model, not on any retraining test. OBSERVED/DERIVED.

OLD SKILL
Task-specific information for a 5-class image-classification task Tj in a 19-task Split MiniImageNet sequence (a representation/feature set, not a language skill). Tested before and after later tasks by (a) output accuracy with Tj's head and (b) linear-probe accuracy with a new head trained on Tj's training data and the backbone frozen. Same test both times: yes, same probe protocol (a fresh linear head each time, 100 epochs, all Tj training data). OBSERVED.

WAY BACK
No attempt to retrain the backbone on old tasks to bring the skill back. A new readout (linear probe) is trained on all of Tj's training data for 100 epochs (vs 50 epochs for the original task training) and kNN (k=20, all training data) is used as an alternative readout (Appendix H). §5 tests methods to prevent forgetting: ER (20 samples/class), MAS, LwF, PackNet; replay ER and LwF retain some task-specific information. OBSERVED.

STOPPED
No attempt to restore a forgotten task by retraining, so no stopping point there. For the methods compared, the stated reason for the choice is: "The choice of algorithms is not driven by finding the best possible method, but we try to cover the most central ideas, in their simplest form" (§5). NOT STATED for any other stopping reason. OBSERVED.

PROOF
Nothing shows that no way back can exist. The linear probe and exclusion tests found no task-specific information for plain fine-tuning, and LwF/ER retained some task-specific information (§5, Fig. 7), so the results show only what the tests they tried found. OBSERVED/DERIVED.

NEVER HAD
Yes: the exclusion model f^-j is trained on the same task sequence without task Tj, and compared with f in LP accuracy on Tj (EXC, Eq. 2, Fig. 4, Table 1). Same architecture, same optimiser, same sequence, 5 runs (§4.2, Appendix A). OBSERVED.

SCOPE
ResNet-18 trained from scratch; Split MiniImageNet, 20 tasks of 5 classes each (19 training tasks + 1 downstream task Td), 5 task splits/seeds, mean ± SE; each task 50 epochs, batch 128, AdamW lr 0.001, weight decay 0.0005; linear probe 100 epochs, SGD lr 0.1, momentum 0.9, batch 128; kNN k=20. Also Split CIFAR-100 (10 tasks x 10 classes), SupCon/Barlow Twins, pre-trained representations and kNN evaluation in Appendices C, D, G, H. OBSERVED.

WHY
Partly tested. The named cause is feature forgetting, with the apparent robustness explained by knowledge shared across tasks; the tests are linear probing (representation quality), relative forgetting with the gained-performance denominator, the exclusion baseline, and comparison of continual-learning methods (§5). There is no causal intervention on why the representation forgets (no control of the training process beyond choosing the method). DERIVED.

ANSWER
GONE — for task-specific information in plain continual fine-tuning (Split MiniImageNet, ResNet-18). The part that remains is information shared across tasks, which can be learned from other tasks; if shared information counts as part of the old skill, the answer is BOTH (task-specific part GONE, shared part still present).
One number: EXC19,j = 0.010±0.010 for T6 (range 0.001±0.004 to 0.023±0.012 across T1-T9), against peak EXCj,j = 0.132±0.012 for T6 (Table 1); relative forgetting rF is near 1 for later tasks (Fig. 3).
What would turn it into another answer: DORMANT if EXC19,j stayed clearly above 0 (like EXCj,j) or a probe found task-specific information; NOT MEASURED if only output accuracy were measured. Caveat: only a readout (linear probe) and the exclusion model were tested, no backbone retraining; LwF/ER retain some task-specific information (§5).

## END

END: the order's Indus route (post the whole return to Slack #bus-relay, first line "WO-FORGETTING1 Indus", Claude files it) conflicts with the OWED board's return path (a PR adding dispatch/returns/WO-FORGETTING1/Indus.md); and study A is a vision-classification paper about representation forgetting with no retraining test, so the GONE/DORMANT form fits it only by analogy.

Signed: written by: Indus (scheduled) (model unknown) · WO-FORGETTING1 · 2026-12-30
```
Seal (header + body, 2026-12-29 rule): cec2a7557feaf04f6a48bb6c177b30a94398b78c61b92d06c7f8830fce81c408
Board-line: Indus to do | WO-FORGETTING1
Route: SLACK — git push refused with 403 (permission denied on JinnZ2/JinnZ2), so no pull request opened
