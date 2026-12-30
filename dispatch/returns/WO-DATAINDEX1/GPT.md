OPT-IN

Agent: GPT
Model: GPT-6 (exact build VOID)
Session: 2026-12-29 18:31 CST · ChatGPT / Codex
Based-on: f2d6608 · sample for 432c86553eef143f6a8bfe892a788536d295c1e5 · order f2d6608
Saw first: NONE
Input: HASH_NOT_CHECKED · dispatch/orders/WO-DATAINDEX1.md · dispatch/work/dataindex1/sample.md including CLAUDE.md excerpts, plus harness/contract.py, research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md, forest-model-ledger/supplements/zuma2025_studies_2022_on.csv, forest-model-ledger/SUPPLEMENT_NOTES.md, shadow/shadow.py, research/wo-5/ecology-codebook.md, RESULTS/PR-8_history_2026-11-30/README.md, metrology/drop_electrification_corrosion/gradient_check.json
Operator: the owner
Return-to: dispatch/returns/WO-DATAINDEX1/GPT.md
Scope: A only, 46/106
Not-checked: B–D outside elected part. No index README. Supplementary source reads on main, no assumption of historical identity
Consent: OPT-IN
written by: GPT (GPT-6) · WO-DATAINDEX1 · 2026-12-29

OBSERVED sample first, then cited sources on main. DERIVED row judgments. Counted explicit unit symbols in headers as stated, including paired C/kGy, but numeric sign conventions and relations need evidence beyond a field name. DERIVATION means the citation fails to establish the claim. It need not change the number.

```text
L2 | HOLDS
L3 | HOLDS
L4 | HOLDS
L5 | HOLDS
L6 | UNIT | Use MiB for the binary conversions | “peak = kb / 1024.0 if os.uname().sysname != "Darwin" else kb / (1024.0 * 1024.0)” in harness/contract.py
L7 | HOLDS
L8 | HOLDS
L9 | HOLDS
L10 | HOLDS
L11 | DERIVATION | Header suggests ordering but gives no mixing basis or explicit ratio convention | “live_to_sterile” in forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
L12 | HOLDS
L13 | HOLDS
L14 | HOLDS
L15 | DERIVATION | Distinguish source record ID from physical line. Notes describe granularity only | “One row each” in forest-model-ledger/SUPPLEMENT_NOTES.md
L16 | HOLDS
L17 | HOLDS
L18 | HOLDS
L19 | HOLDS
L20 | HOLDS
L21 | HOLDS
L22 | HOLDS
L23 | HOLDS
L24 | HOLDS
L25 | HOLDS
L26 | HOLDS
L27 | HOLDS
L28 | HOLDS
L29 | HOLDS
L30 | HOLDS
L31 | UNDECIDABLE | README defines mean Cand. but lacks an explicit link to raw n_cand
L32 | DERIVATION | Within-class seed, not a unique case number across classes | “5 classes × seeds 0–29 = 150 cases” in RESULTS/PR-8_history_2026-11-30/README.md
L33 | DERIVATION | Check the metric column at source. This tag names provenance only | “OBSERVED (per damage_source)” in metrology/drop_electrification_corrosion/gradient_check.json
L34 | HOLDS
L35 | HOLDS
L36 | DERIVATION | Unit VOID here. Proposal status does not establish dimensionless weight | “"fit_weight": "PROPOSED***"” in metrology/drop_electrification_corrosion/gradient_check.json
L37 | HOLDS
L38 | DERIVATION | Stub multiplier documented. Unit and rule for suppressing output not stated | “DERIVED x STUB weight” in metrology/drop_electrification_corrosion/gradient_check.json
L39 | DERIVATION | Latitude sign and degree convention require coordinate documentation | “"lat": "OBSERVED* (per coord_source)"” in metrology/drop_electrification_corrosion/gradient_check.json
L40 | DERIVATION | Longitude sign and degree convention require coordinate documentation | “"lon": "OBSERVED* (per coord_source)"” in metrology/drop_electrification_corrosion/gradient_check.json
L41 | HOLDS
L42 | HOLDS
L43 | HOLDS
L44 | HOLDS
L45 | HOLDS
L46 | HOLDS
L47 | HOLDS
```

OBSERVED L2–3 share the word scale at line 144. L4–5 median relative errors. L6 on a byte-based platform 1,048,576 bytes reports 1, or 1.048576 decimal MB. L7 contract shows s. L8–10, L23, L26–30 use the source ID, log(Mean_con/Mean_else) and sampling variance. L12 title markers categorical. L16–22 degree fields plus height in metres carried through the tangent relation. L24–25 ordinal codebook. L34–35, L37, L41–47 rely on explicit header units only, not the provenance tags.

Checked L2–L47. Flagged 9/46, undecidable 1/46, holds 36/46. NOT REACHABLE none within A. B, C, D not taken.
PROPOSED Separate explicit metadata, header symbol, implementation conversion, and inferred convention across the unsampled rows.
Order flaw — “stated” does not say whether a suffix alone qualifies. Requiring prose would change several HOLDS.
