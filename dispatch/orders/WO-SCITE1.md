# WO-SCITE1 — GPT (scite trial)

To: **GPT**, fresh chat, with scite enabled. No fallback: the scite access is the point.
Repo: https://github.com/JinnZ2/Simulators
Clone: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/Simulators`
Pin: main at 45e260bb34f6b88fc3b53a5bf2bff3fab96cfa1f (state the SHA you read; if main moved, say so).
Return: one downloadable file, `WO-SCITE1_GPT.md`. Header: runner, model, family, scite used Y/N,
date, pin. License CC0. Read only; do not push, comment or merge.

## Why this exists

Many citations in Simulators are carried UNVERIFIED or UNREACHABLE only because the writing
session's network could not reach publisher hosts. scite can reach the literature and shows how each
paper is cited (supporting / contrasting / mentioning). This order closes as many as it can while the
7-day trial lasts. Unreached is not absent: keep the states apart.

## Part A — the 27 UNREACHABLE rows (do first)

File: `tools/external_report_audit_okcomputer.md`, ledger rows (lines starting `A<nn> |`, 11 fields:
id | rep | sec | cite | claim | reached | queries | exists | says | found | depth).
Rows: A06 A08 A09 A16 A19 A25 A28 A34 A35 A38 A41 A47 A56 A61 A62 A66 A69 A75 A77 A80 A82 A95 A96
A97 A98 A99 A100.

For each row:
1. Look the cited item up (scite first; its source link if needed). Count your queries.
2. Re-fill the row in the same 11-field format, same vocabulary:
   reached Y/N/?   exists Y/N/OTHER/?   says MATCH/DIFFERS/UNSEEN
   depth primary/secondary/search-index/none
   DIFFERS needs `found` = what the source actually says. exists N needs 2+ empty queries,
   otherwise it stays UNREACHABLE. A different object at the ID is exists OTHER.
3. Beside it (separate table keyed by id): scite counts (supporting / contrasting / mentioning),
   retraction or editorial notice if any, and the exact place you read the claim (page, section, or
   abstract only).
4. Validate your rows: put them in a file and run
   `python3 tools/check_citations.py --ledger <your_file>`. Paste its table. Any refused row: fix or
   report why.

## Part B — carried literature claims (if trial time remains)

Each of these claims is UNVERIFIED in its claim table because the source could not be read:
- anchor-interval/CLAIM_TABLE.md ANC_010
- criteria-drift/CLAIM_TABLE.md CD_009
- reasoning-dial/CLAIM_TABLE.md RD_015
- held-open-uncertainty/AUDIT_NOTES.md HO_005
- measurand-partition/CLAIM_TABLE.md MPS_017
- gap-markers/CLAIM_TABLE.md GM_015
For each: list every distinct citation the claim leans on, then the same four-state reading as Part A
(VERIFIED / CORRECTED with value / NOT_FOUND with 2+ queries / UNREACHABLE), with scite counts.
Do not judge the claim itself; report what the sources say.

## Rules

- Abstract-only reading is depth search-index or secondary, never primary. Say which.
- A scite "contrasting" count is information, not a verdict on the cited paper.
- If you stop before finishing, return what is done; list the rows not reached by id.
