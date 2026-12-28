# WO-SCITE3-PREP-KIMI (Kimi) - Claude filing note, 2026-12-08

Line 1 is the header; the model is not named in the file. Coverage checked mechanically: 95 of 95
assigned rows, none extra, no duplicates. States: RESOLVED 86, MISMATCH 6, NOT_FOUND 3.
Every DOI has an evidence_url; every NOT_FOUND lists 2+ searches. Not re-read here (egress).

## Against the Perplexity (Gemini) cross-check: 6 of 8 agree, 2 differ
- S128 Fahrenholz 1989: Kimi RESOLVED, cross-check MISMATCH, same DOI. Kimi's own note says the repo
  title is a paraphrase of the real title. The order defines MISMATCH as a work that exists but differs
  from the repo line, and Kimi coded the same situation MISMATCH on S153. Reading: MISMATCH; Kimi's
  RESOLVED is inconsistent with its own rule use.
- S214 Piao 2024: Kimi RESOLVED, cross-check MISMATCH, same DOI. Kimi matched the first_location line,
  which names no venue; the cross-check read SOURCE_DROP_V2.md:117, which says "Nature" (it is Scientific
  Reports). Both readings hold for the line each read. The venue error is real at :117, which already
  marks it unconfirmed.
Cross-check rows now total 36: 34 agree, 2 differ, both explained above.

## Mismatches and not-found (single reader unless noted)
- S132, S153 (cross-checked), S224, S248: octopus-arm titles in Living-Intelligence-Database
  docs/existence_check.md:128-132 are paraphrases; S224 is a cuttlefish paper, not octopus. The file's
  own flags already mark these NOT_FOUND_INDEXED.
- S188, S189: no Nature 2025 "AI Model Degradation Study" exists; the 91% figure traces to Vela et al.
  2022, Scientific Reports. Location: Simulators falsifier-survey batch_7_hits.jsonl:191 (raw survey
  hits; recorded, not edited).
- S270, S271 Yun et al. 2014 (Simulators optical-switching-constraint-chain): not found after three
  searches; queued for that folder's citation sweep.
- S243: the repo line is itself a fabricated-citation example (AI-Consciousness-Sensors
  hallucinations.json:1425); NOT_FOUND is the expected reading.
