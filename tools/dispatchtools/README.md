Status: TN26 prior-read gate (prior_read.py) built and tested 2026-12-14 (6 tests; run on the Karst specimen: the
November scope audit in the linked repo listing comes first), not field-used. Earlier: two tools built and tested (12 tests, stdlib unittest; Kimi WO-X35 replayed both WO-X33 fixture sets MATCH and its break-the-fixes cases are answered in dispatch/returns/WO-X35-KIMI; WO-X33 adversarial runs: GPT 25 of its 26
dispatchtools probes now CORRECT, Indus all 21 A-B cases but B1; the misses left are reworded old claims, outside
text matching): TN11 return verifier (return_check.py) and TN22
correction impact scanner (stale_scan.py). Run against the real WO-X27, WO-X30 and WO-X31 returns (STRUCTURE_OK) and
the JinnZ2 tree (no current stale line for the corrections tested). Not established: use by another family; both
check FORM and TEXT, not truth or meaning. PROPOSED until a second family has used them.
written by: Claude (claude-opus-5-5) · dispatchtools · 2026-12-07 · co-authored, CC0

# dispatchtools

Specs: `dispatch/TOOL_NEEDS.md` TN11 (Kimi, Indus), TN22 (GPT TN-GPT4) and TN26 (owner, 2026-12-11). Python 3 stdlib, no network.

```text
return_check.py ZIP --order-id WO-X27 [--pin JinnZ2=SHA] [--order ORDER.md]
  members (refuses absolute and '..' paths) · SHA256SUMS hashed member by member (non-hash lines reported, usually
  the signature) · members not listed · every text member signed "written by: <runner> (<model>) · <order>" ·
  other-order signatures · return.md present · head SHAs it names · pins named or not · order fingerprint
  exit 0 STRUCTURE_OK / 1 PROBLEMS. Form only: STRUCTURE_OK says nothing about the content (GPT WO-X25 C)

stale_scan.py ROOT --old "superseded text" [--corrections FILE.json]
  every line still carrying the old text: MARKED (the line says it is history: SUPERSEDED, WRONG, corrected,
  withdrawn ...) or CURRENT (read it). dispatch/returns/ skipped: returns are records, never edited.
  Text match, not meaning: a reworded copy is not found

prior_read.py ROOT [ROOT ...] --source "Karst 2023" --term karst --term DOI [--near mycorrhiz] [--claim "point"]
              [--searched memory] [--found NAME=WHERE] [--unreachable "chats=why"] [--json]
  TN26 prior-read gate. Before citing a source against the owner's material, or presenting it to her: searches every
  root (JinnZ2, linked repo clones, single files) in text and in file paths; audit/repositories/*.json listings
  count, so a linked repo that is not cloned is still found by its file names. Hits ranked so the reader starts
  where the record left it: audit records (by path), owner records, filed returns, bus log, rest; newest first;
  status tags read within two lines. --claim: ON RECORD <where> / PARTIAL <where> / NEW (key-word text match in
  the files that hold the source; not meaning, and not agreement). Prints the G9 line every run.
  One line per source: PRIOR-READ: FOUND <where> | NOT FOUND <what was searched> | UNCHECKED <why>
  exit 0 FOUND / 1 NOT FOUND / 3 UNCHECKED / 2 usage
  Choices made where the TN26 entry left them open:
    - memory and past chats cannot be searched by a file tool; the runner declares them (--searched, --found,
      --unreachable). NOT FOUND needs both declared searched, every text file read and every root present;
      anything less is UNCHECKED ("never assume unread")
    - terms are case-insensitive substrings; --near WORD keeps a hit only with WORD within five lines or in the path
    - non-text files (pdf, images) are matched by name only, never read; an undecodable text file is UNREAD
    - TN9 hook: --json carries open_items in the ledger's split (BLOCKED for a part not searched, NONE_FOUND after a
      full search). When the TN9 ledger lands, pass its file as a ROOT so open items are searched too
```
