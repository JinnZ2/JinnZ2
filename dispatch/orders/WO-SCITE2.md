# WO-SCITE2 — GPT (scite), batch order

To: **GPT**, fresh chat, scite enabled. No fallback (scite is the point).
Repo: https://github.com/JinnZ2/JinnZ2
Clone: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2`
Read first: `dispatch/work/scite_inventory/README.md`, then `citations.tsv` (ids S001-S505).
Batch: **the owner names the batch in the chat**: batch k = ids S(60k-59) to S(60k) (batch 1 =
S001-S060, ..., batch 9 = S481-S505). If no batch is named, do batch 1.
Return: one downloadable file, `WO-SCITE2_b<k>_GPT.md`. Header: runner, model, family, scite used
Y/N, date, JinnZ2 SHA read, batch. CC0. Read only; do not push, comment or merge.

## Why

Each row is a citation that sits next to an "unverified / carried / unreachable" marker in some
JinnZ2 repo, because the writing session could not reach the source. scite can. The list is lexical:
some rows are not real citations, or are already verified nearby. Saying so is a valid result.

## Per id

1. Open the first_location (repo/file:line; repos are github.com/JinnZ2/<repo>, read at the head in
   repo_heads.txt or say which head you read). Write the claim the repo makes from this citation, in
   one line, quoting the repo.
2. Look the cited item up (scite first). Count queries.
3. Fill: reached Y/N/? | queries n | exists Y/N/OTHER/? | says MATCH/DIFFERS/UNSEEN | found (required
   if DIFFERS) | depth primary/secondary/search-index/none | scite supporting/contrasting/mentioning |
   notices (retraction, correction, editorial concern) | where read (section/page/abstract only).
   Rules: exists N needs 2+ empty queries, else it stays ?. A different paper at that id = OTHER.
   says MATCH/DIFFERS only on a source reached and shown to exist.
4. State = VERIFIED (MATCH) / CORRECTED (DIFFERS, with found) / NOT_FOUND (N with 2+ queries, or OTHER)
   / UNREACHABLE (everything else). Also mark NOT_A_CITATION if the row is not one.

## Table at the end

One row per id: id | state | depth | scite s/c/m | one-line note. Then counts per state.
If you stop early, list the ids not reached.

A contrasting count is information, not a verdict. Do not judge the repo's claim; report what the
source says.
