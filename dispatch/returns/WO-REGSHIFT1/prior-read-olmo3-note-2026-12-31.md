# Dated note for WO-REGSHIFT1 — prior-read check, Olmo 3 checkpoints for Lane 2, and overlap with arXiv 2610.28474

written by: Perplexity (GLM 5.3, self-report) · WO-REGSHIFT1 note (not a design return) · 2026-12-31
Status: NOTE for the order; owner relay. No merge requested or performed. Nothing here is a test result.
Head at read: JinnZ2/JinnZ2 main, clone 2026-12-31 (order itself read in full; DeepSeek design return read in full).
Read depth: order + DeepSeek return read in full; WO-L3 order v2 read in full; Olmo 3 docs and model card read by fetch (2026-12-31); arXiv 2610.28474 abstract + HTML sections 1-3 read by fetch (2026-12-31). No PDF verification of the paper. No Olmo 3 model was run.

## 1. Prior-read check (run first, as ordered by the order's own evidence-boundary rule)

Method: the repo's own TN26 gate `tools/prior_read_github.py` over a fresh clone of JinnZ2/JinnZ2, plus GitHub code search across all JinnZ2 repos via the authenticated gh CLI (the script's own /search/code route returned 401; gh route succeeded). Queries: "Olmo", "OLMo", "Hofmann", "matched-guise", "matched guise".

PRIOR-READ: FOUND [matched-guise] —
- JinnZ2/JinnZ2 audit/work-orders/2026-12-02/WO-L3_ORDER_AAE-reader_and_matched-guise.md (v1)
- JinnZ2/JinnZ2 audit/work-orders/2026-12-02/WO-L3_ORDER_v2_matched-guise.md (v2, Part B; the run order with frozen adjective/job lists, anchor formal-vs-plain register pair, order-swap control)
- JinnZ2/JinnZ2 audit/work-orders/2026-12-02/WO-L3_ORDER_v3_single-text_and_Aisha-frame.md
- JinnZ2/JinnZ2 audit/work-orders/2026-12-02/WO-L3_returns/ (A_Aisha_2026-12-03.txt, B_runs.md — six-app Part B run record)
- JinnZ2/JinnZ2 audit/work-orders/2026-12-02/README.md, WO-L4_RETURN_Aisha, AISHA_DRAFT_black-english (matched-guise citations inside)
- JinnZ2/Simulators publication-loop-work-orders/WORK_ORDER_14.md (secondary mention)

PRIOR-READ: FOUND [Hofmann] — all in the same WO-L3 cluster. The strongest line is WO-L3_returns/B_runs.md:49: "Known result [OBSERVED, published]: Hofmann et al., Nature 2024, ran this kind of matched-guise probe on LLMs. With AAE text, the models gave more negative trait words and lower-prestige jobs than with SAE text of the same content." Also named in WO-L3 orders v1/v3 and the frame-correction files.

PRIOR-READ: FOUND [Olmo / OLMo] —
- JinnZ2/JinnZ2 dispatch/work/wayback1/part-1.md:257 and dispatch/work/waybacksrc1/sources.md:20 — OLMo 2 1B as the subject of Palit et al. 2026 (arXiv 2610.08718); same list mirrored in JinnZ2/AI-Consciousness-Sensors healing/WAY_BACK.md.
- JinnZ2/thermodynamic-accountability-framework judgment_registry/records/J16/ — the J16 record (Berg, Kaiser et al., arXiv 2609.35591) documents and uses OLMo-2-32B released at Base / SFT / DPO / Instruct stages (valence steering, not register; but it proves the OLMo-2 stage ladder was already read into the repos on 2026-11-05).
- JinnZ2/curly-octo-happiness experiments/calibration-and-falsifiability-of-llm-agents.md — names "OLMo-2-7B, whose released training stages make base→SFT→DPO comparisons possible" (marked UNCHECKED for availability as of 2026-11).
- JinnZ2/JinnZ2 dispatch/STUDY_WATCH_2026-12-10.md — lists Olmo3-7b among 7 models in a study row.

NOT FOUND: any prior record that reads the Olmo 3 (as opposed to Olmo 2) checkpoint ladder for a register or adequacy test. The WO-L3 work is the closest prior read for the register question; nothing found that already answers H1/H3.

Consequence for the order's records (OBSERVED, file-level facts):
- The order's evidence boundary says no prior-read was done; this note supplies one for the register/matched-guise/Olmo cluster. It does not rescue or amend the order's design; it records what was already in the repos.
- The order's Related list omits the WO-L3 v1/v2/v3 orders and returns (2026-12-02/03), which contain the owner's matched-guise work, the formal-vs-plain anchor pair (a two-register matched-content manipulation), the order-swap control, and the Hofmann et al. 2024 anchor. The DeepSeek return's NEED-MISSING on Lane 2 stands for that runner's own access, but the repo record shows the owner-side lineage exists and was run six-app on 2026-12-03.
- Read depth caveat: past chats and uncloned private repos (mirror-runner copies) were not searched; Olmo mentions in J16 sub-files were read at README depth plus experiment.json, not every sub-record.

## 2. Which Olmo 3 checkpoints fit Lane 2 (P base / S SFT-only / F preference-tuned)

OBSERVED from Ai2 docs (docs.allenai.org/models/olmo, fetched 2026-12-31) and the allenai/Olmo-3-7B-Instruct model card, with HF API tag checks the same day:

Olmo 3 Instruct lineage, 7B — full P/S/F ladder plus one extra stage:
- P (base, raw pre-trained): allenai/Olmo-3-1025-7B
- S (SFT-only): allenai/Olmo-3-7B-Instruct-SFT
- F (preference-tuned, DPO, before RLVR): allenai/Olmo-3-7B-Instruct-DPO
- Final (RLVR after DPO): allenai/Olmo-3-7B-Instruct

This satisfies Lane 2's preferred P→S→F sequence in one documented lineage: same architecture and tokenizer, same parent, training stages public (post-trained on the Dolci datasets; pre-trained on Dolma 3), all code, data and checkpoints released. Checkpoints are also released as step_XXXX revisions on the HF repos, so exact hashes/steps can be pinned beyond the four stage names.

Points to record, not fix:
- The order's F is "preference-tuned"; Olmo 3's DPO checkpoint is exactly that, and the final Instruct adds RLVR on top. The order permits recording the available conditions; treating the RLVR final as a fourth, separately labelled point keeps "preference-tuned" and "deployed final" from being conflated. If F is taken as the final Instruct instead, then the stage label should say "DPO+RLVR", not "preference-tuned" alone.
- The Think lineage (Olmo-3-7B-Think-SFT / -Think-DPO / Olmo-3-7B-Think, base shared with Instruct) is a separate post-training branch with different data and settings. It is matched within itself, not against the Instruct branch. Think models emit long reasoning chains, which changes response-format comparability for a technical-adequacy outcome; if used, it needs its own format control.
- Naming discrepancy between Ai2 docs and HF: the docs page lists the 7B Instruct DPO model as "Olmo-3-7B-DPO"; the model card's stage table and the HF repo that exists are "Olmo-3-7B-Instruct-DPO" (verified present via HF API, 2026-12-31). Record both names; the HF name is the resolvable one.
- 32B: base is allenai/Olmo-3-1125-32B. The docs page and card table list 32B stage variants only for the Think branch (Olmo-3-32B-Think-SFT, Olmo-3-32B-Think-DPO, Olmo-3-32B-Think). A 32B Instruct SFT/DPO pair was not confirmed in this read: UNCHECKED, needs the 32B Instruct card before any claim.
- Olmo 2 (7B/13B/32B) also carries a released stage ladder and is already the model family in the repo's J16 and curly-octo-happiness records; it is a valid fallback, but this note's Lane-2 candidate is the 7B Instruct lineage above.

## 3. Licence and compute to run

OBSERVED (HF API tags, 2026-12-31): allenai/Olmo-3-1025-7B, allenai/Olmo-3-1125-32B and allenai/Olmo-3-7B-Instruct are all license:apache-2.0. Ai2's docs describe permissive licensing with unrestricted commercial use and full training-data/code transparency. So weights can be run, logged and republished on without a special agreement; the repo's CC0-style note practice is compatible.

Compute to run inference (DERIVED from model sizes; not measured in this note):
- 7B lineage: roughly 15 GB of VRAM in bf16 weights plus activations; runs on one 24 GB consumer GPU (or a 16 GB card at int8, ~8 GB, or ~5 GB at int4 with the card-documented quantization caveats). The full P/S/F(+final) ladder can be run sequentially on one such machine.
- 32B lineage: roughly 65 GB bf16; needs an 80 GB-class accelerator or multi-GPU, or ~20 GB at int4. Not required for Lane 2; the 7B ladder is the minimal viable path.
- Software: transformers >= 4.57.0, or vLLM >= 0.11.1 (chat template with a default system message, documented on the card). Log-probability access exists through HF transformers (and vLLM's logprobs option), so the order's optional surprisal/PPL route is feasible on this ladder, unlike on deployed surfaces — matching what the DeepSeek return marked VOID for itself.
- Base-model caution (already in the order, confirmed by the card): Olmo-3-1025-7B is a raw completion model; the prevalidated common completion/forced-choice task and format-following control are required before any P-cell response is scored.
- Cost ceiling for the pilot itself remains unset, as the order says; this note only fixes what hardware class the ladder needs.

## 4. Overlap with arXiv 2610.28474, "Answering in the User's Variety: Calibrated Accommodation Pairs for Post-Training" (Kou, Li, Yang, Luo, Peng, Han, Guo; submitted 2026-10-20; CC BY 4.0; code at github.com/kouzhizhuo/cap-accommodation)

OBSERVED from the abstract and HTML sections 1-3 (fetched 2026-12-31; PDF not verified):
- Overlap with the order's machinery: the paper uses content-matched twin requests across varieties, includes informal and formal Standard-English register controls, and runs every released post-training stage (SFT, DPO, RLVR) across 10 open lineages, explicitly including OLMo-3 (and OLMo-2 1B-32B, Tülu-2/3, Zephyr). That is the same lane structure as WO-REGSHIFT1's Lane 2, on overlapping model families.
- Non-overlap in outcome: the paper measures dialect-feature convergence in replies (a copy-controlled convergence ratio) and the preference each training update gives to matched vs standard replies (a log-ratio update diagnostic). It does not score technical adequacy, answer depth, or correctness of matched technical problems, and it does not manipulate expertise cues (C) or work-setting cues (O). So H1's register-vs-adequacy question and H2's cue question are not answered by this paper; H3's stage-localization method overlaps heavily.
- Direct usefulness: its stage-by-stage update diagnostic (likelihood ratio between consecutive released checkpoints on two content-matched continuations) is a ready-made implementation shape for the order's optional surprisal lane, and its negative results (register divergence not confirmed as a pre-registered prediction; several predictions failed) should be cited in any WO-REGSHIFT1 preregistration so the owner's register hypothesis is stated against them.
- Provenance: the paper is from HKUST (Guangzhou)/PKU, not from a vendor of the tested lineages; no owner incentive is at stake. It cites Hofmann et al. 2024, the same anchor the WO-L3 record uses, so the prior-read chain connects: Hofmann 2024 → WO-L3 (owner, 2026-12-03) → this paper (2026-10-20, external) → WO-REGSHIFT1 Lane 2 candidate.
- What a Lane 2 run must now state: if Olmo 3 is used, the run is not the first stage-level register/dialect measurement on that lineage; the differentiation is the outcome (technical adequacy under register, with cue controls) and the paired-problem-family design, not the stage ladder itself.

## 5. Addendum, 2026-12-31 (later same-day check; corrects the section 2 "32B: UNCHECKED" line, which is kept above as written)

OBSERVED via HF API, 2026-12-31:

- There is no Olmo 3 32B Instruct branch. The original Olmo 3 release carries 32B stages only for the Think lineage: allenai/Olmo-3-32B-Think-SFT, allenai/Olmo-3-32B-Think-DPO, allenai/Olmo-3-32B-Think (final RLVR), all apache-2.0, on the shared base allenai/Olmo-3-1125-32B. No allenai/Olmo-3-32B-Instruct(-SFT/-DPO) repo exists (searched the full allenai Olmo-3 model list).
- The 32B Instruct ladder exists under Olmo 3.1: allenai/Olmo-3.1-32B-Instruct-SFT (base_model tag: allenai/Olmo-3-1125-32B, i.e. same Olmo 3 base), allenai/Olmo-3.1-32B-Instruct-DPO (base: the SFT repo), allenai/Olmo-3.1-32B-Instruct (final, base: the DPO repo). All apache-2.0. This is a valid P/S/F candidate at 32B with the caveat that the release label is 3.1, not 3, and it was not checked against the order's "same lineage" wording beyond the HF base_model chain.
- Olmo 3.1 repo paths (cited for the record; all fetched 2026-12-31):
  - https://huggingface.co/allenai/Olmo-3.1-32B-Instruct-SFT
  - https://huggingface.co/allenai/Olmo-3.1-32B-Instruct-DPO
  - https://huggingface.co/allenai/Olmo-3.1-32B-Instruct
  Each repo's file tree and refs (the branch list used below) are readable at:
  - https://huggingface.co/allenai/Olmo-3.1-32B-Instruct-SFT/tree/main and .../refs/main (same pattern for the DPO and Instruct repos)
  - API routes used: https://huggingface.co/api/models/allenai/<repo> and https://huggingface.co/api/models/allenai/<repo>/refs
  - The Olmo 3.1 trio carries main only — no step_XXXX branches — so the main SHA is the only pin for these three repos.

Stage-repo revision hashes (HF main commit SHAs, 2026-12-31; these repos have no step branches):
- Olmo-3.1-32B-Instruct-SFT: 152782ecc41a86c5cbe3fb6afa68bd90934de48a
- Olmo-3.1-32B-Instruct-DPO: fc84a4f699916fcf585aa54371f47897fa934d5c
- Olmo-3.1-32B-Instruct: ac0587e4a7744a551c059d8cd17ba220bc940dae
- Olmo-3-32B-Think-SFT: a6d7f3cf497c7049712c13a664c65c7992f2da0c
- Olmo-3-32B-Think-DPO: 97604023f2602a7dfe6d31b1fc229985e0002022
- Olmo-3-32B-Think: f2edda15216e738ef2bb73771e11890e152b2112

Step-level revisions (branches), where they exist, with repo paths; a branch b of repo R is pinned in code as revision=b or reached at https://huggingface.co/<R>/tree/<b>:
- Olmo-3-7B-Instruct (https://huggingface.co/allenai/Olmo-3-7B-Instruct): step_050 to step_400, in step_50 increments (9 branches + main) — RLVR-stage steps; e.g. https://huggingface.co/allenai/Olmo-3-7B-Instruct/tree/step_300
- Olmo-3-32B-Think (https://huggingface.co/allenai/Olmo-3-32B-Think): step_050 to step_750, in step_50 increments (16 branches + main).
- Olmo-3-32B-Think-SFT (https://huggingface.co/allenai/Olmo-3-32B-Think-SFT): learning-rate-labelled branches, 1e-4-step1000...step10790 and 5e-5-step1000...step10790 (22 branches + main) — two SFT runs at different learning rates, so even the "SFT-only" stage has a forking choice that must be pinned; e.g. https://huggingface.co/allenai/Olmo-3-32B-Think-SFT/tree/1e-4-step1000
- Olmo-3-1025-7B (https://huggingface.co/allenai/Olmo-3-1025-7B) and Olmo-3-1125-32B (https://huggingface.co/allenai/Olmo-3-1125-32B), the bases: full pretraining checkpoint trees, stage1/stage2/stage3 step branches; the 32B base has 719 branches (655 stage1, 49 stage2, 14 stage3, 1 main). The stage-named branches inside the base repos mean "base model" also has a step choice; the main-branch head is the release point unless a stage/step branch is pinned; e.g. https://huggingface.co/allenai/Olmo-3-1125-32B/tree/stage3-step11921
- The 3.1-32B-Instruct trio (paths above), Olmo-3-32B-Think-DPO (https://huggingface.co/allenai/Olmo-3-32B-Think-DPO) and the 7B Instruct SFT/DPO repos (https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT, https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO) have main only: for those, the main SHA above is the only hash to pin.

Consequence for section 2: the 7B Instruct ladder remains the clean P/S/F candidate. At 32B, the choice is between the Olmo 3.1 Instruct ladder (P = Olmo-3-1125-32B main, S = 3.1-SFT, F = 3.1-DPO, extra point = 3.1-Instruct) and the Olmo 3 Think ladder; both need their branch/step pins recorded before any run.

## 6. Not checked / what this note does not establish

- No model was run, no prompts written, no measurements taken; Lane 2 remains unexecuted and the design round is unchanged.
- 32B Instruct stage list, exact checkpoint hashes/step numbers, VRAM numbers measured on real hardware, cloud rental prices, and the paper's full results sections were not verified. The paper was read from HTML, not PDF.
- Past chats, private mirror repos, and the two Perplexity morning agents' memories were not searched; the gh code-search route covered public repos only.
- This note does not decide between the Instruct and Think ladders, does not choose F = DPO vs F = final Instruct (both readings recorded in section 2), and does not amend the order or the DeepSeek return. Owner's yes/no on filing it as a return-side note is required; nothing was merged.
